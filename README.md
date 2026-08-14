# Jonesie

Mix-and-match styling toy for [@jonesrevival](https://poshmark.com/closet/jonesrevival) — Rachel's real Poshmark closet as three flickable reels (top / bottom / layer). Whatever sits in the centre of each reel is the outfit. Every piece is one of one: live or gone, never duplicated, kept-and-marked when sold. Checkout is a hand-off to Poshmark — Jonesie never takes payment.

**Live:** https://nickpeets.github.io/jonsie/

## What this is

- `index.html` — the P0 mixer, single file, no build step
- `data/items.json` — the closet feed (bounded one-pass ingest, per-item provenance)
- `data/cutouts/` — pipeline-cut, human-verified garment cutouts (600×800 webp)
- `tools/` — feed gate, ingest with one-of-one locks, cutout benchmark + scorer, browser proof suite
- `METHOD.md` — the working record: rulings, corrections, defects, measured numbers
- `canon/` — Build Brief, Backend Spec, standing orders, rulings of record

## Repo history note

This repo (`jonsie`, no 'e') previously held the superseded **Jonsie brand-site** concept — a storefront site replaced by this product (the **Jonesie** mixer). The old site is preserved in git history; the name mismatch is recorded once in METHOD and deliberately kept, because renaming would break the Pages URL.

Product spelling: **Jonesie**. Repo spelling: **jonsie**. Closet: **@jonesrevival**.
