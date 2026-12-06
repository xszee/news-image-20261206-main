// news-image-20261206 — entrypoint (Node 22, standard library only).
//
// The entry is one picture: entry.png next to this file, a 1024x1024 PNG
// summing up Sunday 6 December 2026 in 30 sourced stories. This program
// checks the picture against the gate's limits, then writes it to the
// grader's output directory as entry.png.
//
// The picture is found through this file's own URL, so the program works
// from any working directory, and the copy is chmodded 0644 because the
// output mount may otherwise keep the source file's restrictive mode.
//
// Run locally with:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { chmodSync, copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { join } from "node:path";

const picture = fileURLToPath(new URL("./entry.png", import.meta.url));
const bytes = readFileSync(picture);

// The gate's limits for this bounty: a PNG or JPEG, at most 1 MiB,
// at most 1024 by 1024 pixels. Read the size straight from the PNG header.
const MAGIC = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
const isPng = MAGIC.every((b, i) => bytes[i] === b);
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
const size = statSync(picture).size;

if (!isPng) console.error("entry.png: not a PNG file");
if (size > 1048576) console.error(`entry.png: ${size} bytes, over the 1 MiB cap`);
if (width !== 1024 || height !== 1024) {
  console.error(`entry.png: ${width}x${height}, expected 1024x1024`);
}

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const target = join(outDir, "entry.png");
mkdirSync(outDir, { recursive: true });
copyFileSync(picture, target);
chmodSync(target, 0o644);
console.log(`entry.png: ${size} bytes, ${width}x${height} -> ${target}`);
