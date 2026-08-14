# JONESIE BACKEND SPEC — P0 & P1
<!-- provenance: canon-by-authorship · source md5 6a1946b96bdffc3401c5ec3cf145ffc5 -->
<!-- NOT design's material, NOT Rachel's. Written in the tab session. Recovered from tab history (msg 51) via conversation-API read, 2026-08-14. -->

Ingest strategy locked: manual entry for P0, seller-authorized CSV export for P1. No scraping. No generic/affiliate inventory — the feed is Rachel's real closet only.
[R21 later sanctioned ONE bounded public-closet fetch for P0 seed + benchmark — see RULINGS_OF_RECORD. P1 remains seller-authorized CSV only.]

## 0. THE ONE RULE EVERYTHING OBEYS

Every item is one of one. One unit, one size, either live or gone. status is a first-class field, never an afterthought. Sold pieces are KEPT (marked) inside saved looks, never deleted — because a saved look must still render after its pieces sell.

## P0 — MANUAL, FLAT-FILE, PROVE-THE-TOY

Goal: prove people flick the reels and click out to Poshmark. No database, no sync, no auth.

Data source: a single flat file (items.json) with 60–120 hand-picked pieces Rachel chooses. Typed once. Deliberate — infrastructure at this stage is wasted motion until the toy is proven.

Item schema (P0):
- id — Poshmark listing id (from the listing URL)
- slot — top | bottom | shoes | dress | layer
- brand, name, size
- price, price_was (price_was drives Best Deals / markdown)
- condition, material
- listing_url
- status — live | sold | held
- image_cutout — THE critical asset
- align { anchor, scale } — vertical stack alignment
- tags — palette[], formality, season, silhouette, print_scale, never_pair_with[]

[Post-spec schema additions of record: align_px + align_provenance (R14); seller{handle, display_name, closet_url, bundle_discount_enabled} as a FIELD never a constant (R22/PR-6); click_out events carry hand-off type single-piece | multi-piece(bundle) (R22/PR-6); dresses excluded from P0 schema (R9); third reel = layer, provisional (R10/R16).]

THE IMAGE PIPELINE IS THE ACTUAL PRODUCT (not a detail). The reels only work if a top convincingly sits above a bottom. That requires one canonical cutout per item: garment isolated, transparent/uniform background, consistent framing and vertical alignment. For P0: hand-cut 60–120 images; normalize to the same canvas ratio (e.g. 3:4), garment centered horizontally, anchored per align so stacking reads as an outfit. Highest-risk dependency in the whole build. If cutouts at volume aren't solved, nothing downstream matters. Budget a per-item minutes number now.
[PR-5: for the P0 set, rembg output that the scorer ACCEPTs counts as "hand-done" once eyeballed each against the original; any REJECT gets a manual pass or the item is dropped.]

P0 terminal actions:
- Shop → opens the piece's listing_url on Poshmark.
- Bundle → hand-off so a multi-piece look is bought together. Jonesie never takes payment. [SUPERSEDED BY R6: no prefill URL exists; bundle is a panel of direct links + "Add to Bundle" instruction, never a redirect.]
- Save to lookbook → localStorage only at P0, no account. [Prior container implemented look-as-URL-hash, no storage — least committal answer to Q4.]

P0 stack: static site. items.json + cutout images + the editorial front-end. GitHub Pages (free, no build, no Netlify credit ceiling). Zero backend.

## P1 — LIVE CLOSET VIA SELLER-AUTHORIZED EXPORT

Goal: the mixer stays accurate (price, sold state, new listings) without Rachel maintaining two systems.

Data source, priority order:
1. Cross-lister CSV — Vendoo / List Perfectly / PosherVA / Flyp hold structured copies of all listings and export CSV. Cleanest, no scraping question.
2. Poshmark account data export — with her credentials + consent if no cross-lister.
3. Manual entry remains the fallback for one-offs.

First thing to confirm with Rachel: which cross-lister, if any.

SYNC JOB CONTRACT (identical regardless of source):
- Upsert by poshmark_id — never create duplicates.
- Update price, append to price_history, update status.
- Mark disappeared listings sold, DO NOT DELETE — sold pieces live on inside saved looks.
- Run nightly. New listings enter as status live, untagged, queued for admin tagging.
- Poshmark returns NO purchase attribution, so Jonesie measures its own click_out events and infers conversion by watching which clicked items go sold within a window.

CSV → item mapping (columns vary by tool):
Listing ID / URL → poshmark_id, listing_url · Title → name (+ parse brand if not its own column) · Brand → brand · Size → size · Price → price · Original price → price_was · Status (Available/Sold) → status · Category / Department → seeds slot (needs a mapping table + human check) · Photo URLs → item_media.original_url → cutout pipeline

slot and all tags still need a HUMAN PASS — the CSV won't know a blazer is a "layer" not a "top," and carries none of the palette/formality/silhouette taste tags. That tagging is Rachel's eye encoded, and it's an asset, not overhead.

P1 stack: managed Postgres + thin API · object storage + CDN for cutouts · one scheduled sync worker · admin surface (Rachel only). Anonymous sessions by default; a look can be saved/shared without an account. Admin priority order: approve/fix cutouts → tag items → curate (pin looks, hide pieces, force/forbid pairings).

Full P1 data model:
- item — poshmark_id, title, brand, size, price, price_history, condition, material, slot, status, listing_url, source (manual/csv/sync)
- item_media — original_url, cutout_url, alignment (anchor + scale), review_state
- item_tags — palette, neutral/colour, formality, season/weight, silhouette, print_scale, never_pair_with
- look — item ids per slot, name, author, created_at, share_slug, visibility
- event — flick, look_assembled, look_saved, look_shared, click_out, session

## TWO DESIGN FORKS — decide before P1

- Dresses are a big share of the closet and break top/bottom/shoes. Either a dress collapses the top two reels into one, or dresses get a separate two-reel mode (dress + shoes). [P0: excluded per R9.]
- Shoes/accessories depth — if thin, make the third reel a LAYER (cardigan, jacket) instead. Check real closet counts before committing. [Provisionally LAYER per R10, expires on real counts.]

## WHAT NOT TO BUILD

- No generic marketplace / Amazon affiliate feed. Infinite commodity inventory destroys the one-of-one scarcity that makes the mixer feel like play.
- No payment handling. Poshmark owns checkout; terminal action is a hand-off.
- No ML recommender. Random-with-taste (light tags + a few hard pairing rules) beats a recommender at 1,500 items.
