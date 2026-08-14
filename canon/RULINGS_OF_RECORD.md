# RULINGS OF RECORD — condensed restatements
<!-- Source: tab rulings re-issue (msg 77) + R17/R18 (msg 51) + R23 relay + R24/R25 (tab posts), recovered via conversation-API read 2026-08-14. The tab's history versions win over these condensations if they ever disagree. R1–R5, R7-R8, R11-R13, R20 originals live upstream in tab history only; their effects are captured in code/METHOD where applied. -->

R6 — BUNDLE HAND-OFF. No prefill-bundle URL exists on Poshmark; bundles are built by the BUYER via Add to Bundle per listing, single-closet only. The hand-off is a PANEL: live pieces with direct listing links + one line of instruction naming Add to Bundle and @jonesrevival. Degrade-on-sold behavior kept. Never a redirect (T9/T10 gates lock this).

R9 — DRESSES OUT OF P0. Excluded from schema for P0 (G12 enforced, forged red on a planted dress row). Note in METHOD: dresses are a large share of the closet per the brief — exclusion is scope discipline, not oversight. P1 decision.

R10/R16 — THIRD REEL = LAYER (jacket/cardigan/overshirt), PROVISIONAL. Expires the moment real per-category counts exist; post counts when the fetch lands and the tab confirms or flips.

R14 — RESOLUTION / GEOMETRY. Low-res masks can omit foreign objects ENTIRELY (hanger: components 2→1, strays 1→0 at 300x400). The defect is hidden, not filtered — the item ACCEPTS with confident wrong geometry, worse than a rejection because it's invisible. Therefore: align is computed from the highest-resolution image available. Items whose align was measured below a resolution floor carry provenance measured-lowres-unverified, are flagged for human review, never silently trusted. A gate fails if measured align sits below floor without that flag. floor_px is UNSET until derived from real data (PR-1 governs proposal). Schema carries align_px (resolution measured from) + align_provenance (measured | measured-lowres-unverified | null).

R15 — TWO-RUN BENCHMARK, reason corrected: not because compression degrades quality, but because two resolutions SEGMENT DIFFERENTLY and the low one lies quietly. Every benchmark reports both runs — native and CDN-downscaled — and no reject rate ever travels without the resolution it was measured at (px_median, size_min, size_max on every summary).

R17 — PASTE IS SANCTIONED. Text transfer over drag. Provenance labels: canon-from-zip-via-text-extraction (Build Brief, source md5 1c7c87cd...), canon-by-authorship (Backend Spec, md5 6a1946b9...). Editorial 1b (65KB) stays with the file; not on critical path while Q8's compositor is deferred.

R18 — HALT WORK APPROVED: scale at 120 items, Pages subpath, 320px/landscape viewports — measurable with zero inputs. Subpath ranked first. Post numbers, not adjectives.

R19 — GATE-UNJUDGEABLE, standing rule: any gate whose threshold/floor/reference is unset REPORTS UNJUDGEABLE, never passes by default. Guessing a confidence is guessing a number — provenance stays null rather than assumed.

R21 — BOUNDED FETCH, exact scope. SANCTIONED: one-time fetch of the PUBLIC @jonesrevival closet, 25–30 items, public listing pages only, no auth, no private endpoints, no login. >=2s between requests, single-threaded, real UA, honour robots.txt where it speaks to what you touch. Fields: title, brand, size, price, price_was, status, listing_url, photo URLs. Fetch photos at the HIGHEST resolution offered (R14 makes this material). Provenance: ingest-public-closet-bounded-P0. ONE PASS; persist; never re-run on a schedule; second pass requires a new ruling. NOT SANCTIONED: recurring crawler, nightly public-page sync, anything load-bearing on scraping. P1 remains seller-authorized CSV only. WALLS: challenge page / empty render / JS-gated content = STOP AND POST verbatim. No proxy rotation, no CAPTCHA solving, no fingerprint spoofing — a wall is a stop condition, not a puzzle. (PR-2 refines: single-listing 404 or missing photo is a soft failure — log, skip, continue.)

R22 — SELLER BLOCK. Seller identity is a FIELD, never a constant. items.json carries seller{handle, display_name, closet_url, bundle_discount_enabled}. Bundle hand-off, closet URL, share copy all read the field. No tenancy, no accounts, no config system. Plus: click_out events carry hand-off type — single-piece vs multi-piece(bundle). A field, not a feature; no dashboard.

R23 — AUTONOMOUS LOOP + adoptions: transfer rules (ONE artifact, ONE checksum, string-compared both ends; never hand-compose a payload); never restructure a request past a safety classifier — report verbatim refusal and stop; test the push on FIRST commit; rebuilt/new docs posted full to the tab after committing; blocked kinds include route closed / tool dead / waiting on a ruling / waiting on Nick.

R24 — CODESPACE ELIMINATED. Push over HTTPS from the container using a fine-grained PAT (Nick supplies), scoped to nickpeets/jonsie only, Contents read/write. Never commit it, never echo it, never write it into any file that could land in the repo; if it ever appears in output, say so immediately so Nick revokes it. Test push on first commit; 401/403 expected until token arrives — report verbatim, keep working locally. "Keep Working" rule struck for this project. [Refinement adopted into R24's record: the PAT goes into the AGENT panel only, never the tab transcript.]

R25 — REPO EXISTS. Target nickpeets/jonsie (no 'e'), public, ~2 commits, holds SUPERSEDED brand site (README.md + index.html), Pages already deployed once. Path A: take over on first push — normal commit that deletes/replaces, NOT force-push. New README names the product (Jonesie mixer), links METHOD, notes prior brand-site history. After first push VERIFY which branch/path Pages actually serves (read the deployed URL itself) and confirm subpath behaviour at nickpeets.github.io/jonsie/. Record the jonsie/Jonesie spelling mismatch in METHOD once, then stop caring.

R26 — BYTES COME THROUGH NICK. Tab CDN test: option A dead (tab egress 403 x-deny-reason: host_not_allowed for the Poshmark CDN; github 200). Primary route: agent posts a copy-paste-runnable curl block; Nick fetches the 28 bare + 28 s_ files (~4MB) on his own machine, zips, drags photos.zip into the AGENT panel; agent md5-verifies every file against Poshmark's published cover hashes; any mismatch = re-request that file only. Option C (degraded in-context transfer) REFUSED unless Nick's route fails twice.

R27 — R10 RATIFIED: third reel = LAYER, no longer provisional. Evidence: 0 shoes / 48 most recent listings; 10 layer candidates. Provisional flag off.

R28 — BEST DEALS DIES AS A P0 FEATURE. price_was empty seller-wide (original_price_amount 0.0 on all 48). Remove the sort from P0 mixer UI; keep price_was in schema (P1 CSV may populate). Product fact of record: this seller does not set compare-at prices.

R29 — TWO MEN'S FLANNELS EXCLUDED (dept mismatch + slot ambiguity; 28 clears the bar). The 5 spare crew pullovers are held as replacements if any of the 28 fails cutout QA — that is their job.

R30 — DRESS FACT ESCALATED: 23% of most-recent page measured. P0 exclusion stands (R9); P1 dress decision written into METHOD open questions with the number attached.

R31 — FLOOR_PX RATIFIED at 416,875, caveat and all. Provenance floor-ratified-R31. Revisits if a future batch shows strays surviving above it.

R32 — SHIP AT 18. The loop's proof is the flick and the click-out, not catalogue depth. P0 does not wait on depth.

R33 — SECOND BOUNDED FETCH SANCTIONED (the new ruling R21 requires). Scope: photos for the 5 spare pullovers already in hand as metadata; metadata+photos for LAYER candidates specifically, up to 10 more items; same R21 terms; provenance ingest-public-closet-bounded-P0-r33. Flannels may enter as LAYERS (overshirt = layer by definition; R29's ambiguity dissolves in the layer slot) if photos cut clean. Enrichment, not a gate — runs parallel to ship.

R34 — UNCUT PIECES STAY IN DATA, OUT OF REELS. The feed is the record of the closet, not the record of what cut clean. Do not reverse.

METHOD promotion of record: a foreign object ATTACHED to the mask is invisible to every stray signal by construction; only the eyeball catches it. PR-5's human pass is load-bearing, permanently — no automation proposal removes it without a new ruling citing this defect.

## PRE-RULINGS (R23 relay, standing)

PR-1 — floor_px: propose a floor WITH the resolution-sweep data in the same post. Clean knee → knee + 25% margin, proceed, mark floor-provisional-agent-set; tab ratifies or adjusts. No clean knee → hold and say so.
PR-2 — fetch wall: challenge page / empty render / JS-gated content = stop-and-post, never a puzzle. Soft failure (one listing 404s, one photo missing) = log, skip, continue.
PR-3 — fetch yield: fewer than 25 usable items → do not re-run; post the count and proceed. P0's loop can be proven on 20.
PR-4 — Editorial 1b: if the file ever reaches the agent panel, read it and apply the editorial direction to palette/type/layout in one commit, marked canon-from-zip. Until then the ASSUMED palette stands; do not redesign twice.
PR-5 — hand cutouts: for the P0 set, scorer-ACCEPTed rembg output counts as "hand-done" once eyeballed each against the original — intent is human-verified quality. Any REJECT gets a manual pass or the item is dropped. Post accept/reject/dropped counts.
PR-6 — seller block + click_out hand-off type field: done BEFORE the fetch, so fetched data lands in the final schema, no migration.
