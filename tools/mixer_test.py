#!/usr/bin/env python3
"""Mixer proof: scale (120 fixture items), Pages SUBPATH serving, small viewports.
Numbers, not adjectives. Screenshot saved per scenario — the suite is not
trusted without the picture (defect #2 of record).
Serves the repo at /jonsie/ (Pages subpath, R25) — never at root."""
import http.server, json, os, threading, time, functools, socketserver

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PORT = 8632
socketserver.TCPServer.allow_reuse_address = True

class SubpathHandler(http.server.SimpleHTTPRequestHandler):
    requests_log = []
    def translate_path(self, path):
        # serve repo under /jonsie/ ONLY — root 404s, like Pages
        SubpathHandler.requests_log.append(path)
        if path.startswith("/jonsie/"):
            rel = path[len("/jonsie/"):] or "index.html"
            return os.path.join(ROOT, rel.split("?")[0].lstrip("/"))
        return "/nonexistent"
    def log_message(self, *a): pass

def run():
    from playwright.sync_api import sync_playwright
    srv = socketserver.TCPServer(("127.0.0.1", PORT), SubpathHandler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    out = {}
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for name, vw, vh in (("phone-390", 390, 844), ("narrow-320", 320, 690), ("landscape", 640, 360)):
            page = browser.new_page(viewport={"width": vw, "height": vh})
            errors = []
            page.on("pageerror", lambda e: errors.append(str(e)))
            fails = []
            page.on("response", lambda r: fails.append((r.url, r.status)) if r.status >= 400 else None)
            t0 = time.time()
            page.goto(f"http://127.0.0.1:{PORT}/jonsie/index.html?fixture=1")
            page.wait_for_selector("#empty.gone", state="attached", timeout=8000)
            load_s = round(time.time() - t0, 2)
            m = page.evaluate("""() => {
                const reels = [...document.querySelectorAll('.reel')];
                const boxes = reels.map(r => { const b = r.getBoundingClientRect(); return [Math.round(b.width), Math.round(b.height)]; });
                const cells = document.querySelectorAll('.cell').length;
                const visibleReels = boxes.filter(b => b[0] > 0 && b[1] > 20).length;
                const banner = document.querySelector('#banner').classList.contains('on');
                const emptyEl = document.querySelector('#empty'); const overlayGone = getComputedStyle(emptyEl).display === 'none' && emptyEl.offsetParent === null;
                const footer = document.querySelector('#total') ? document.querySelector('#total').textContent : null;
                const mem = performance.memory ? Math.round(performance.memory.usedJSHeapSize/1048576) : null;
                return { reels: reels.length, visibleReels, boxes, cells, banner, overlayGone, footer, memMB: mem };
            }""")
            # flick timing: scroll the top reel 15 snaps, measure rAF cadence
            fps = page.evaluate("""async () => {
                const reel = document.querySelector('.reel');
                let frames = 0; let done = false;
                const count = () => { frames++; if (!done) requestAnimationFrame(count); };
                requestAnimationFrame(count);
                const t0 = performance.now();
                for (let i = 0; i < 15; i++) { reel.scrollLeft += 160; await new Promise(r => setTimeout(r, 40)); }
                done = true;
                const dt = (performance.now() - t0) / 1000;
                return Math.round(frames / dt);
            }""")
            # sold-piece rule visible?
            sold = page.evaluate("""() => {
                const cells = [...document.querySelectorAll('.cell.sold')];
                return { soldCells: cells.length };
            }""")
            page.screenshot(path=os.path.join(ROOT, f"docs/proof-{name}.png"))
            out[name] = dict(load_s=load_s, scroll_fps=fps, js_errors=errors, http_fails=fails[:5], **m, **sold)
            page.close()
        browser.close()
    srv.shutdown()
    # subpath assertion: every request went under /jonsie/
    bad = [p for p in SubpathHandler.requests_log if not p.startswith("/jonsie/")]
    out["subpath"] = {"requests": len(SubpathHandler.requests_log), "outside_subpath": bad}
    print(json.dumps(out, indent=1))
    # REGRESSION LOCKS (container-2 defects #1/#2, ruled into the rebuild):
    fails = []
    for name, m in out.items():
        if name == "subpath":
            if m["outside_subpath"]: fails.append(f"LOCK-SUBPATH: requests escaped /jonsie/: {m['outside_subpath']}")
            continue
        if not m.get("overlayGone"): fails.append(f"LOCK-G-OVERLAY [{name}]: #empty still covering an adopted feed")
        if m.get("visibleReels", 0) != 3: fails.append(f"LOCK-G-REELBOX [{name}]: {m.get('visibleReels')}/3 reels have a non-zero on-screen box")
        if m.get("js_errors"): fails.append(f"LOCK-JS [{name}]: {m['js_errors'][:2]}")
    if fails:
        for f in fails: print("FAIL " + f)
        raise SystemExit(1)
    print("LOCKS: all green")

if __name__ == "__main__":
    os.makedirs(os.path.join(ROOT, "docs"), exist_ok=True)
    run()
