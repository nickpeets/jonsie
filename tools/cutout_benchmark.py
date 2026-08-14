#!/usr/bin/env python3
"""Jonesie cutout benchmark + scorer. Container-3 rebuild of the container-2
pipeline (original lost with the six commits; decision rules reconstructed from
the tab's record: stray_blobs>0 rejects outright; main_blob_share demoted to a
coarse fragmentation backstop; border-touch and halo reject; align measured off
the alpha bbox, never typed; R15 two-run — every summary carries px stats).

Runs EITHER side (agent container or tab container): needs rembg + Pillow + numpy.
Usage:
  python3 cutout_benchmark.py --manifest manifest.json --outdir out/
Manifest: [{"poshmark_id":..., "url_native":..., "url_small":..., "md5_native":...}]
If the runner cannot fetch URLs, pre-download into --photos DIR named
<poshmark_id>_native.jpg / <poshmark_id>_small.jpg and pass --photos.
EVERY downloaded native file is md5-verified against Poshmark's own cover md5
(string-compared) before it counts — a mismatch is a hard skip, logged.
"""
import argparse, hashlib, io, json, os, sys, time
import numpy as np
from PIL import Image

def score_mask(alpha, w, h):
    """Decision signals from the alpha channel. Returns (signals, verdict, reasons)."""
    a = (np.asarray(alpha, dtype=np.uint8) > 40)
    total = a.size
    coverage = a.sum() / total
    # connected components (4-connectivity flood fill, no scipy dependency)
    labels = np.zeros(a.shape, dtype=np.int32)
    comp_sizes = []
    cur = 0
    stack = []
    for i in range(a.shape[0]):
        for j in range(a.shape[1]):
            if a[i, j] and labels[i, j] == 0:
                cur += 1
                stack.append((i, j)); labels[i, j] = cur; size = 0
                while stack:
                    y, x = stack.pop(); size += 1
                    for dy, dx in ((1,0),(-1,0),(0,1),(0,-1)):
                        ny, nx = y+dy, x+dx
                        if 0 <= ny < a.shape[0] and 0 <= nx < a.shape[1] and a[ny, nx] and labels[ny, nx] == 0:
                            labels[ny, nx] = cur; stack.append((ny, nx))
                comp_sizes.append(size)
    comp_sizes.sort(reverse=True)
    components = len(comp_sizes)
    main_share = (comp_sizes[0] / sum(comp_sizes)) if comp_sizes else 0.0
    # stray blobs: components beyond the main one that are >0.2% of foreground
    fg = sum(comp_sizes) or 1
    strays = sum(1 for s in comp_sizes[1:] if s / fg > 0.002)
    # border touch: share of border pixels that are foreground
    border = np.concatenate([a[0, :], a[-1, :], a[:, 0], a[:, -1]])
    border_touch = border.mean()
    # halo: semi-transparent fraction (alpha in 8..120 band)
    raw = np.asarray(alpha, dtype=np.uint8)
    halo = ((raw > 8) & (raw < 120)).sum() / total
    ys, xs = np.where(a)
    if len(ys):
        y0, y1 = ys.min(), ys.max()
        anchor = round(float(y1) / a.shape[0], 4)          # garment bottom as anchor
        scale = round(float(y1 - y0 + 1) / a.shape[0], 4)  # garment height share
    else:
        anchor = scale = None
    sig = dict(components=components, stray_blobs=strays,
               main_blob_share=round(main_share, 4), coverage=round(coverage, 4),
               border_touch=round(float(border_touch), 4), halo=round(float(halo), 4),
               align=dict(anchor=anchor, scale=scale), align_px=int(w * h))
    reasons = []
    if strays > 0: reasons.append(f"{strays} stray blob(s) — foreign object in frame; inflates align.scale")
    if border_touch > 0.15: reasons.append(f"border-touch {border_touch:.3f} — garment cropped by frame")
    if halo > 0.08: reasons.append(f"halo {halo:.3f} — soft matte edge")
    if coverage < 0.02: reasons.append(f"coverage {coverage:.3f} — segmentation found almost nothing")
    if main_share < 0.90: reasons.append(f"main_blob_share {main_share:.3f} — fragmented mask (coarse backstop)")
    return sig, ("REJECT" if reasons else "ACCEPT"), reasons

def run_one(img_bytes, session):
    from rembg import remove
    im = Image.open(io.BytesIO(img_bytes)); im.load()
    t0 = time.time()
    cut = remove(im, session=session)
    dt = time.time() - t0
    sig, verdict, reasons = score_mask(cut.split()[-1], im.width, im.height)
    sig.update(px=im.width * im.height, w=im.width, h=im.height, seconds=round(dt, 2))
    return cut, sig, verdict, reasons

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--photos", help="dir of pre-downloaded photos (skip fetch)")
    ap.add_argument("--outdir", default="benchmark_out")
    args = ap.parse_args()
    manifest = json.load(open(args.manifest))
    os.makedirs(args.outdir, exist_ok=True)
    from rembg import new_session
    session = new_session("u2net")
    runs = {"native": [], "small": []}
    for entry in manifest:
        pid = entry["poshmark_id"]
        for leg, key in (("native", "url_native"), ("small", "url_small")):
            path = os.path.join(args.photos or "", f"{pid}_{leg}.jpg") if args.photos else None
            data = None
            if path and os.path.exists(path):
                data = open(path, "rb").read()
            elif not args.photos:
                import urllib.request
                req = urllib.request.Request(entry[key], headers={"User-Agent": "Mozilla/5.0"})
                data = urllib.request.urlopen(req).read()
                time.sleep(2)  # R21 politeness even for CDN
            if data is None:
                print(f"SKIP {pid} {leg}: no bytes"); continue
            if leg == "native" and entry.get("md5_native"):
                got = hashlib.md5(data).hexdigest()
                if got != entry["md5_native"]:
                    print(f"SKIP {pid}: md5 mismatch got {got} want {entry['md5_native']}"); continue
            cut, sig, verdict, reasons = run_one(data, session)
            cut.save(os.path.join(args.outdir, f"{pid}_{leg}.png"))
            rec = dict(poshmark_id=pid, leg=leg, verdict=verdict, reasons=reasons, **sig)
            runs[leg].append(rec)
            print(json.dumps(rec))
    summary = {}
    for leg, rows in runs.items():
        if not rows: continue
        pxs = sorted(r["px"] for r in rows)
        rej = [r for r in rows if r["verdict"] == "REJECT"]
        summary[leg] = dict(
            n=len(rows), reject_rate=round(len(rej) / len(rows), 3),
            px_median=pxs[len(pxs)//2], size_min=min(pxs), size_max=max(pxs),
            reject_reasons={},
        )
        for r in rej:
            for reason in r["reasons"]:
                k = reason.split(" ")[0]
                summary[leg]["reject_reasons"][k] = summary[leg]["reject_reasons"].get(k, 0) + 1
    json.dump(summary, open(os.path.join(args.outdir, "summary.json"), "w"), indent=1)
    print("SUMMARY " + json.dumps(summary))

if __name__ == "__main__":
    main()
