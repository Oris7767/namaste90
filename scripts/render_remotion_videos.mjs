/**
 * Batch Remotion MP4 Renderer for Namaste 90
 * Usage:
 *   node scripts/render_remotion_videos.mjs l1
 *   node scripts/render_remotion_videos.mjs l1 l2 l3 l4
 *   node scripts/render_remotion_videos.mjs all
 */
import { execSync } from "node:child_process";
import fs from "node:fs";
import path from "node:path";

const ROOT = process.cwd();
const OUT_DIR = path.join(ROOT, "public", "media", "video");
fs.mkdirSync(OUT_DIR, { recursive: true });

const args = process.argv.slice(2);
let targets = args.length ? args : ["l1"];

if (targets.includes("all")) {
  targets = Array.from({ length: 24 }, (_, i) => `l${i + 1}`);
}

for (const id of targets) {
  const compId = `Lesson-${id}`;
  const outPath = path.join(OUT_DIR, `${id}.mp4`);
  console.log(`\n[Remotion] Rendering ${compId} -> ${outPath}`);
  execSync(
    `npx remotion render src/remotion/index.ts ${compId} "${outPath}" --public-dir=public --codec=h264 --crf=26`,
    { stdio: "inherit" }
  );
}

console.log("\n[Remotion] Video rendering complete.");

