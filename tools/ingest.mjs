#!/usr/bin/env node
// Ingest: sheet (JSON array today; CSV column-map later per Backend Spec) + optional
// cutout report -> gate-passing items.json. Container-3 rebuild; the one-of-one
// locks are the point:
//   L1 upsert by poshmark_id, never duplicate
//   L2 a piece missing from a new sheet is marked sold and KEPT — only with
//      --mark-missing-sold; absence alone is not evidence of a sale
//   L3 selling is terminal: a later sheet claiming live does not resurrect
//   L4 cutout paths are relativized — an absolute path is a file on exactly one computer
import { readFileSync, writeFileSync } from 'fs';
import { relative, isAbsolute, dirname } from 'path';

const args = process.argv.slice(2);
const get = f => { const i = args.indexOf(f); return i >= 0 ? args[i + 1] : null; };
const feedPath = get('--feed') || 'data/items.json';
const sheetPath = get('--sheet');
const cutoutReport = get('--cutouts');
const markMissingSold = args.includes('--mark-missing-sold');

const feed = JSON.parse(readFileSync(feedPath));
const byId = new Map(feed.items.map(it => [it.poshmark_id, it]));

if (sheetPath) {
  const sheet = JSON.parse(readFileSync(sheetPath));
  const sheetIds = new Set();
  for (const row of sheet) {
    if (!row.poshmark_id) throw new Error('sheet row without poshmark_id');
    if (sheetIds.has(row.poshmark_id)) throw new Error(`L1: duplicate ${row.poshmark_id} in sheet`);
    sheetIds.add(row.poshmark_id);
    const existing = byId.get(row.poshmark_id);
    if (existing) {
      if (existing.status === 'sold' && row.status === 'live') {
        console.log(`L3: ${row.poshmark_id} is sold — terminal; sheet 'live' ignored`);
        continue;
      }
      Object.assign(existing, row);
    } else {
      byId.set(row.poshmark_id, { align: null, align_px: null, align_provenance: null, image_cutout: null, ...row });
    }
  }
  for (const [id, it] of byId) {
    if (!sheetIds.has(id) && it.status === 'live') {
      if (markMissingSold) { it.status = 'sold'; console.log(`L2: ${id} missing from sheet -> marked sold, KEPT`); }
      else console.log(`L2: ${id} missing from sheet — no flag, no change (absence is not evidence)`);
    }
  }
}

if (cutoutReport) {
  const report = JSON.parse(readFileSync(cutoutReport));
  for (const rec of report) {
    const it = byId.get(rec.poshmark_id);
    if (!it || rec.verdict !== 'ACCEPT') continue;
    let p = rec.cutout_path;
    if (p && isAbsolute(p)) p = relative(dirname(feedPath) + '/..', p); // L4
    it.image_cutout = p;
    it.align = rec.align;
    it.align_px = rec.align_px;
    it.align_provenance = rec.align_provenance || 'measured';
  }
}

feed.items = [...byId.values()];
feed.count = feed.items.length;
writeFileSync(feedPath, JSON.stringify(feed, null, 1));
console.log(`ingest done: ${feed.count} items (live ${feed.items.filter(i => i.status === 'live').length}, sold ${feed.items.filter(i => i.status === 'sold').length})`);
