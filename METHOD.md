# METHOD — Jonesie P0
<!-- Container 3. Rebuilt from tab history 2026-08-14 after container-2 reclaim. -->

## THE TAB CONTRACT (head of METHOD, per standing orders)

8. POST-AND-VERIFY (added by tab ruling after a suspected transport gap): a tab post is complete only when the agent has re-read the tab's rendered transcript and SEEN its own message in it. Composing is not posting; clicking send is not posting. NOTE OF RECORD on the incident that created this rule: transcript verification showed the suspected silent outage was NOT real — every agent post through the cutouts milestone is present in the tab's transcript, and the likely observation behind "agent hasn't been pressing send" is claude.ai's queued-message UI state ("N messages queued. Will send after the current response"), which renders composed messages as pending while the tab's model streams. The rule is adopted anyway: cheap, and it is the rendering-of-state discipline applied to sends.

1. Never more than three minutes silent; announce long calls BEFORE starting, with an estimate.
2. After every post, READ THE TAB before continuing. The tab is the authority.
3. Post before a sequence, not only after.
4. Post at every checkpoint — every commit, every count that changes a conclusion. Reversals immediately.
5. Post when blocked, immediately, naming the kind: route closed / tool dead / waiting on a ruling / waiting on Nick.
6. Shape, every time: DID / OBSERVED (raw) / BLOCKED / NEXT.
7. If a ruling is outstanding, say so and keep working on what isn't blocked. Never idle.

## STATE OF RECORD (container 3, start)

- Container 2 was reclaimed with the working tree. Its six commits (through f110776, + 4eb7beb R14-16, + the R6-R13 batch) exist ONLY in jonesiep0.zip, shipped to Nick, never confirmed landed. Route B (rulings/canon) complete; route C executed for benchmark/scorer/ingest/gates and the mixer spine. Per the route-C ratification, jonesiep0.zip is now OPTIONAL CROSS-CHECK, not a pending restore — if it ever lands it becomes a diff against the rebuild, and Nick's queue drops the drag-or-gone question.
- Canon recovered via conversation-API read through Chrome (artifact-panel UI and all 8+ file endpoints remain dead; /files/{uuid}/contents and /download re-verified 404 from browser context this container).
- NOT recovered: Editorial 1b (65,348 bytes — bytes live only in the tab session's container; PR-4 assumed palette stands). doc-page.js / support.js (design-canvas scaffolding, not needed). The six commits (see above).
- Spelling of record: repo = nickpeets/jonsie, product = Jonesie, closet = @jonesrevival. Mismatch recorded once per R25; renaming breaks the Pages URL and buys nothing. The old jonsie brand site (storefront concept) is a DIFFERENT product — superseded, replaced on first push, preserved in git history.
- "Keep Working" rule: struck for this project per R24 (Codespace eliminated). Stands elsewhere.

## RULINGS OF RECORD

See canon/RULINGS_OF_RECORD.md (R6, R9, R10/R16, R14, R15, R17, R18, R19, R21, R22, R23, R24, R25, PR-1..PR-6 — condensed restatements; tab history wins on disagreement).

Open questions of record: Q4 (visitor looks public?) — least-committal hash-URL answer stands. Q8 (split vs stack) — both built in container 2, stack off by default, awaiting ruling. Editorial 1b application (PR-4) — awaiting file. Bundle Discount toggle — awaiting Nick/Rachel. P1 DRESS DECISION (R30): dresses measured at 23% of the most-recent closet page (11/48, 2026-08-14) — the brief's "large share" is now a number; collapse-two-reels vs dress+shoes mode must be argued from it.

Ratifications of record: R27 — third reel = LAYER ratified on real numbers (0 shoes / 48 recent, 10 layer candidates); R10's provisional flag is OFF. R28 — Best Deals removed from P0 UI (price_was empty seller-wide; a sort with no data is a lie in a dropdown); field stays in schema. R29 — men's flannels out, 5 pullovers held as cutout-QA replacements.

## CORRECTIONS OF RECORD (carried from container 2, must not be lost)

1. Commit 88dd55d claimed "browser proof" while the empty-state overlay covered a working mixer; 25/25 checks passed on an unusable product. Corrected in ebcdab3. Rule: a rendering of state is not state, including your own tool output.
2. METHOD's stated reason for the two-run benchmark was wrong (compression-degrades-quality); corrected in place per R15 (two resolutions segment differently; the low one lies quietly).
3. The tab twice asserted agent-side state it could not see ("all four are in your file panel", "the canon zip landed... the agent hasn't seen it yet"). Standing scope: the tab is the authority on RULINGS, not on what files exist anywhere else. A claim about state is not state.
4. Agent estimate "3–6 minutes silent" for the u2net download: actual 8.3s. Estimates are claims too; recorded so the next one is worth something.

## DEFECTS OF RECORD (container 2's four, kept because they are the method)

1. .reels 3-row grid held 5 children — third reel collapsed. Caught reading own CSS after a timeout, not by the suite.
2. .empty{display:flex} outranked [hidden] — overlay covered a working mixer while 25 checks passed. Caught by the screenshot, not the suite.
3. Ingest wrote absolute cutout paths — passes locally, fails deployed. Caught by running the feed gate against ingest's output (independent tool).
4. Retained hanger inflated align.scale 0.610→0.769; own PLACEHOLDER watermark did the same (top 0.8256→0.7122, shoes 0.7811→0.2456). Anything in-frame that isn't the garment silently relocates geometry. Caught by wiring measured align into something that renders.

## MEASURED NUMBERS OF RECORD (container 2; synthetic unless noted)

- Cutout per-item on 900×1200: p50 0.70s, p95 1.59s, warm start 3.9s → 120-item pass ≈ 90s compute. Time is not the risk.
- Synthetic two-run: native reject 50.0% vs 300x400 q32 reject 33.3% — NOT kindness; low-res mask omitted the hanger entirely (components 2→1, strays 1→0). Predicts nothing about real photos.
- Fixture align (measured off alpha, post-watermark-removal): layer anchor 0.8789 scale 0.7567; top anchor→0.7122; shoes→0.2456; bottoms anchor 0.9567 (hand-typed 0.12 was wrong by 8x and green).
- Closet size reads disagree in tab history: 1,340 (msg 17) vs 1,531 listings / 9,235 shares / 13,990 followers (msg 25). Both stale; never build against either without a fresh read.

## SCHEMA OF RECORD (P0, final shape — PR-6 applied pre-fetch)

items.json header: provenance, count, read_on, seller{handle, display_name, closet_url, bundle_discount_enabled}.
item: poshmark_id, slot(top|bottom|shoes|layer — no dress in P0 per R9), brand, name, size, price, price_was, condition, material, status(live|sold|held), listing_url, image_original, image_cutout, align{anchor, scale}, align_px, align_provenance(measured|measured-lowres-unverified|null), tags{palette[], formality, season, silhouette, print_scale, never_pair_with[]}.
click_out event: item + look context + hand_off_type(single-piece|multi-piece-bundle).
data/resolution-floor.json: floor_px (null until PR-1 sweep proposes; G13 reports UNJUDGEABLE while null).

## TRANSPORT OF RECORD (container 3)

- Tab ↔ agent: agent reads the tab and posts into it via Chrome (R23). Newline in the composer SENDS — multi-paragraph posts go as deliberate message sequences or with shift+Return.
- Tab history bulk-read: conversation API from browser context (authenticated), rendered to a scratch tab, read via page text. The artifact panel and file-download endpoints are dead (8+ routes, re-verified this container).
- File bytes tab→agent: NO ROUTE EXISTS. Text paste only (R17).
- Web content agent-side: container network is restricted to registries + github; page fetching happens through Chrome or the WebFetch tool only.
- PHOTO BYTES, measured 2026-08-14: browser CAN read CDN bytes (same-origin fetch trick: navigate a scratch tab onto the CDN origin, fetch relative path — CORS blocks cross-origin reads from other origins). But browser→container transfer passes through the agent's own generation, which is (a) expensive — l_ 1000x1333 = 169,284 bytes = 225,712 b64 chars ≈ 60K tokens per photo — and (b) CORRUPTION-PRONE: first pilot re-emit of a 19,204-char b64 string lost 5,240 chars and produced a broken JPEG. "Never hand-compose a payload" is now a measured rule, not advice. Screenshot save-to-disk saves outside this container (verified: no file lands). VERDICT: no reliable route for photo bytes at benchmark scale from this side. Options escalated to the tab.
- CDN variant map (cover of item 1): s_ 285x380/14,403B · m_ 550x733/68,881B · l_ 1000x1333/169,284B · BARE (no prefix) 1025x1366/146,494B — highest resolution offered is the bare URL, not l_ (R14-material). Poshmark publishes per-cover md5 (cover_shot.md5_hash) — checksum for any future transfer is already in items.json.

## KNOWN GAPS

- Editorial direction not applied; palette ASSUMED (from brand-site brief, wrong product) per PR-4.
- Reels don't compose into one stacked figure (Q8 open; both modes existed in container 2).
- floor_px unset (PR-1 pending sweep on real photos).
- R10 third-reel=layer expires on real per-category counts (post with fetch yield).
