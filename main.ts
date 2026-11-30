// entry for news-image-daily: copy entry.png (beside this file) to $MAKEFUN_OUTPUT_DIR (default /output),
// then check the PNG's header: width, height <= 1024 and file size <= 1048576 bytes.

import { copyFileSync, readFileSync, statSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const src = join(here, 'entry.png');
const destDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
copyFileSync(src, join(destDir, 'entry.png'));

const bytes = statSync(src).size;
const head = readFileSync(src).subarray(0, 33);
const okPng = head.subarray(0, 8).equals(Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]));
const width = head.readUInt32BE(16);
const height = head.readUInt32BE(20);
const sizeOk = bytes <= 1048576;
const dimsOk = okPng && width <= 1024 && height <= 1024;

console.error(`entry.png: ${bytes} bytes (cap 1048576: ${sizeOk ? 'OK' : 'FAIL'})`);
if (okPng) {
  console.error(`entry.png: ${width}x${height} px (cap 1024x1024: ${dimsOk ? 'OK' : 'FAIL'})`);
} else {
  console.error('entry.png: not a valid PNG signature');
}
process.exitCode = sizeOk && dimsOk ? 0 : 1;
