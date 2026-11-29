// news-image-20261129 — "The World in One Day" (Node 22, standard library only).
//
// The entry is a newspaper front page summing up Sunday 29 November 2026:
// 37 dated, sourced stories (13 full stories with drawn illustrations, 24
// more in ALSO ON), 11 regions, a numbers strip, a timeline, region pills,
// a pinned world map, a date-check box and a confidence legend.
//
// The image is drawn at build time by draw.py (Pillow, no network, fully
// deterministic) and shipped in this repository as entry.png. This program
// only copies that image to the grader's output directory — it never
// redraws, never reads the network, and writes exactly the shipped bytes,
// so two runs produce the same file.

import { copyFileSync, mkdirSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const MAX_BYTES = 1048576; // 1 MiB, the competition gate cap

const here = dirname(fileURLToPath(import.meta.url));
const src = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const dest = join(outDir, "entry.png");

const bytes = statSync(src).size;
if (bytes > MAX_BYTES) {
  throw new Error(`entry.png is ${bytes} bytes, over the ${MAX_BYTES} byte cap`);
}

mkdirSync(outDir, { recursive: true });
copyFileSync(src, dest);
console.log(`copied entry.png (${bytes} bytes) to ${dest}`);
