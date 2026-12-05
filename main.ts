// news-image-20261205 entry (Node 22, standard library only).
// The image is entry.png beside this file: a newspaper front page summing up
// the world news of Saturday 5 December 2026, drawn by generate_image.py.
// This program copies it to the output directory the grader provides.
//
// Run locally: mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync } from "node:fs";
import { join } from "node:path";

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
copyFileSync(new URL("./entry.png", import.meta.url), join(outDir, "entry.png"));
