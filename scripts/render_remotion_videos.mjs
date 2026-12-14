/**
 * Batch Remotion MP4 Renderer for Namaste 90 (24 Lessons + 8 Communication Videos)
 * Usage:
 *   node scripts/render_remotion_videos.mjs l1
 *   node scripts/render_remotion_videos.mjs comm_airport
 *   node scripts/render_remotion_videos.mjs l1 l2 l3 l4
 *   node scripts/render_remotion_videos.mjs comm_all
 *   node scripts/render_remotion_videos.mjs all
 */
import { execSync } from "node:child_process";
import fs from "node:fs";
import path from "node:path";

const ROOT = process.cwd();
const OUT_DIR = path.join(ROOT, "public", "media", "video");
fs.mkdirSync(OUT_DIR, { recursive: true });

const COMM_IDS = [
  "comm_daily",
  "comm_airport",
  "comm_market",
  "comm_school",
  "comm_restaurant",
  "comm_transport",
  "comm_hotel",
  "comm_health",
];

const args = process.argv.slice(2);
let targets = args.length ? args : ["l1"];

if (targets.includes("all")) {
  targets = [...Array.from({ length: 24 }, (_, i) => `l${i + 1}`), ...COMM_IDS];
} else if (targets.includes("comm_all")) {
  targets = COMM_IDS;
}

for (const id of targets) {
  const isComm = id.startsWith("comm_");
  const compId = isComm ? `Comm-${id.replace(/^comm_/, "")}` : `Lesson-${id}`;
  const outPath = path.join(OUT_DIR, `${id}.mp4`);
  console.log(`\n[Remotion] Rendering ${compId} -> ${outPath}`);
  execSync(
    `npx remotion render src/remotion/index.ts ${compId} "${outPath}" --public-dir=public --codec=h264 --crf=26`,
    { stdio: "inherit" }
  );
}

console.log("\n[Remotion] Video rendering complete.");
