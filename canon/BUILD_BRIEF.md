# JONESIE BUILD BRIEF
<!-- provenance: canon-from-zip-via-text-extraction -->
<!-- source file: "Jonesie Build Brief.dc.html" (15,561 bytes), md5 1c7c87cdc96774f66ae059ac619bca8d -->
<!-- prose verbatim; tables flattened, visual layout lost. If the source file ever lands, re-read and correct — the phase table and data-model table are likeliest to have suffered in flattening. Recovered from tab history (R17 paste, msg 49) via conversation-API read, 2026-08-14. -->

Jonesie — build brief

Mix-and-match outfit builder for Jones Revival · prepared for planning · 13 Aug 2026

Jonesie is a styling toy built on top of one reseller's inventory. Three horizontal reels — top, bottom, shoes — stack vertically and flick independently. Whatever sits in the centre of each reel is the outfit, assembled live. Every look can be bought, piece by piece, on Poshmark. The product's job is to make browsing 1,500 one-of-one items feel like play instead of scrolling a grid.

This brief covers purpose, the phases worth building in, how listings get from Poshmark into Jonesie, and the backend that eventually lets Rachel list directly into Jonesie first.

## 1. Why this shape fits this closet

The closet is @jonesrevival on Poshmark: RachelJ, Portland OR, Posh Ambassador, roughly 1,531 active listings and 14k followers. Inventory skews toward the brands her buyers already trust — MOTHER, RE/DONE, Sezane, Isabel Marant, Christy Dawn, Ace & Jig, The Great, Quince.

Three facts drive every design decision below:

- Everything is one of one. One size, one unit. No "add to cart, pick a size" — a piece is either there or gone. Sold state is a first-class part of the UI, not an edge case.
- Poshmark owns checkout. Jonesie never takes payment. Its terminal action is a hand-off to a listing page, and bundling (a real Poshmark behaviour for one seller) is how a three-piece look gets bought at once.
- Volume is the discovery problem. 1,500 items is too many to browse and far too few to need a recommender. Random-with-taste beats search here.

## 2. What makes it sticky (and what kills it)

The entire product rests on one question: does the assembled combination look good on screen? Two things decide that, and neither is frontend work.

Image consistency. Poshmark photos are on-model, on-hanger and flat-lay, mixed backgrounds, mixed crops. Stacked into three reels they look like a junk drawer. Jonesie needs one canonical cutout per item: garment isolated, transparent or uniform background, consistent framing and vertical alignment so a top sits above a bottom convincingly. This is the highest-risk dependency in the whole build.

Pairing sanity. Pure randomness produces enough nonsense to break trust. A light tag layer (palette, formality, weight/season, silhouette) plus a small set of hard rules is enough — no ML. Rachel's own eye is the asset; the system should encode it, not replace it.

## 3. Phases

P0 — Toy
SHIPS: Mixer, shop-this-look, lookbook. 60–120 hand-picked items, cutouts done by hand, data in a flat file. Links out to real listings.
PROVES: That people flick, and that click-outs happen.

P1 — Live closet
SHIPS: Backend, item database, nightly sync of the closet (price, sold state, new listings), admin tagging screen, image pipeline.
PROVES: That it stays accurate without Rachel maintaining two systems.

P2 — List here first
SHIPS: Listing composer in Jonesie: photos, measurements, size, price, tags. Jonesie becomes the record; Poshmark becomes one output channel.
PROVES: That Jonesie saves her time rather than adding a step.

## 4. Getting listings out of Poshmark

Poshmark publishes no public API for closet data, so this needs deciding early and honestly — it shapes the schedule more than any UI choice. Options, roughly in order of preference:

- Seller-authorised export. Rachel's own account data, pulled with her credentials and consent, or from any bulk-export/cross-listing tool she already uses (Vendoo, List Perfectly, PosherVA all hold structured copies of her listings and export CSV). Cleanest path: her data, her permission, no scraping question.
- Public closet ingest. Read the public closet pages for title, price, size, status and photo URLs. Workable and simple, but it's automated collection against a platform whose terms restrict it — worth a legal read before it becomes load-bearing, and it will break when their markup changes.
- Manual entry for P0. 60–120 items typed once, no infrastructure. Correct choice for proving the toy.

Whichever path, the sync job's contract is the same: upsert by Poshmark listing id; update price and availability; mark disappeared listings as sold rather than deleting them, because sold pieces still live inside saved looks. Poshmark gives no purchase attribution back, so Jonesie measures its own click-outs and infers conversion by watching which clicked items go sold within a window.

## 5. Data model (starting point)

item — poshmark_id, title, brand, size, price, price_history, condition, material, slot (top / bottom / shoes / dress / layer), status (live / sold / held), listing_url, source (sync / composed)
item_media — original_url, cutout_url, alignment (anchor point + scale so pieces stack), review_state
item_tags — palette, neutral/colour, formality, season/weight, silhouette, print scale, never_pair_with
look — item ids per slot, name (user-given), author (visitor or Rachel), created_at, share_slug, visibility
event — flick, look_assembled, look_saved, look_shared, click_out (item + look context), session

## 6. Architecture

Deliberately small. A mobile web app (no native app — the whole point is a link Rachel can drop in a Posh Show, an Instagram story, or a bundle message). A managed Postgres with a thin API, object storage plus a CDN for cutouts, one scheduled sync worker, and an admin surface only Rachel sees. Sessions are anonymous by default; a look can be saved and shared without an account, which keeps the toy frictionless.

The admin surface carries three jobs, in priority order: approve/fix cutouts, tag items, and curate — pin looks to the shelf, hide pieces from the mixer, force or forbid pairings.

## 7. Listing directly into Jonesie (P2)

The end state flips the direction of data. Rachel photographs a piece, composes the listing once in Jonesie — photos, brand, size, measurements, condition, price, tags — and Jonesie holds the record. It generates the cutout, drops the piece into the reels immediately, and produces a ready-to-publish Poshmark listing (title in her house format, description, category, size mapping) that she publishes to Poshmark as a channel.

Two constraints to design around: publishing to Poshmark may stay a copy-out-and-paste step rather than a true API push, and sold state still originates on Poshmark, so the sync job never goes away — it just narrows to availability and price.

If it doesn't save her minutes per listing, P2 is not worth building; that's the acceptance test.

## 8. What to decide before building

- Which ingest path is sanctioned — her own export, an existing cross-lister's CSV, or public pages.
- Dresses. They're a large share of the closet and don't fit three reels. Either a dress collapses the top two reels into one, or dresses live in a separate two-reel mode (dress + shoes).
- Shoes and accessories: how deep is that part of the closet, really? If it's thin, the third reel should be a layer (cardigan, jacket) instead.
- Who cuts out images at volume, and what the per-item time budget is.
- Whether visitor-made looks are public. Sharing is the growth loop, but it also means Rachel's inventory circulates in other people's compositions.

Visual direction is a separate decision, already in progress: four styled candidates exist (playful, editorial, gamified, and a receipt/dial wildcard). The editorial direction is furthest along and currently carries the full app — home, mixer, item hand-off, lookbook, shelf of other people's looks, piece drawer, price watch, share card.
