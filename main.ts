// Entry for make.fun news-image-20261204: Friday 4 December 2026, following the sun east to west.
// entry.png is rendered by tools/render.py from src/ and committed; this script writes it to the output folder.
import { copyFileSync, mkdirSync, statSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

const png = fileURLToPath(new URL('./entry.png', import.meta.url));
const size = statSync(png).size;
// The gate refuses files over 1 MiB, so fail loudly here rather than submit an invalid entry.
if (size > 1048576) throw new Error(`entry.png is ${size} bytes, over the 1 MiB limit`);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(outDir, { recursive: true });
const dest = join(outDir, 'entry.png');
copyFileSync(png, dest);
console.log(`wrote ${dest} (${size} bytes): Friday 4 December 2026, east to west`);
