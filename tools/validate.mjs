#!/usr/bin/env node
// Feed gate, container-3 rebuild. Minimal re-forge of container-2's G-series
// (originals lost with the six commits; gates re-added as code lands).
// G2 fixture-in-real-feed · G3 count-vs-array · G4 dup poshmark_id ·
// G9 align range · G12 dress-in-P0 · G13 align_px/floor (R14, R19 unjudgeable)
import { readFileSync } from 'fs';

const feed = JSON.parse(readFileSync(new URL('../data/items.json', import.meta.url)));
const floor = JSON.parse(readFileSync(new URL('../data/resolution-floor.json', import.meta.url)));
let fails = [], notes = [], unjudgeable = [];

if (/fixture/i.test(feed.provenance)) fails.push('G2: fixture provenance found in data/items.json');
if (feed.count !== feed.items.length) fails.push(`G3: header claims count=${feed.count}, array holds ${feed.items.length}`);

const seen = new Set();
feed.items.forEach((it, i) => {
  if (seen.has(it.poshmark_id)) fails.push(`G4: duplicate poshmark_id ${it.poshmark_id} at items[${i}]`);
  seen.add(it.poshmark_id);
  if (it.slot === 'dress') fails.push(`G12: dress in P0 feed at items[${i}] (R9)`);
  if (!['top','bottom','shoes','layer'].includes(it.slot)) fails.push(`G12b: unknown slot '${it.slot}' at items[${i}]`);
  if (!['live','sold','held'].includes(it.status)) fails.push(`G5: bad status at items[${i}]`);
  if (!it.listing_url || !it.listing_url.startsWith('https://poshmark.com/listing/')) fails.push(`G6: bad listing_url at items[${i}]`);
  if (it.align != null) {
    if (typeof it.align.anchor !== 'number' || it.align.anchor < 0 || it.align.anchor > 1)
      fails.push(`G9: items[${i}] align.anchor must be a number in [0,1]`);
    if (it.align_px == null) fails.push(`G13: items[${i}] has align but no align_px (R14)`);
    else if (floor.floor_px == null) unjudgeable.push(`G13: items[${i}] align measured at ${it.align_px}px — UNJUDGEABLE, floor_px unset (R19)`);
    else if (it.align_px < floor.floor_px && it.align_provenance !== 'measured-lowres-unverified')
      fails.push(`G13: items[${i}] align measured at ${it.align_px}, below floor ${floor.floor_px}, without measured-lowres-unverified flag (R14)`);
  }
  if (it.image_cutout == null) notes.push(`items[${i}] (${it.poshmark_id.slice(-6)}): no cutout yet — mixer must not render this item without a loud provenance banner`);
});
if (!feed.seller || !feed.seller.handle) fails.push('G14: seller block missing (R22/PR-6)');

console.log(`items: ${feed.items.length} · provenance: ${feed.provenance} · read_on: ${feed.read_on}`);
unjudgeable.forEach(u => console.log('UNJUDGEABLE ' + u));
notes.slice(0,3).forEach(n => console.log('note: ' + n));
if (notes.length > 3) console.log(`note: ...and ${notes.length-3} more items without cutouts`);
if (fails.length) { fails.forEach(f => console.error('FAIL ' + f)); process.exit(1); }
console.log(`PASS (${fails.length} failures, ${unjudgeable.length} unjudgeable, ${notes.length} notes)`);
