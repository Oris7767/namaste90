/**
 * Batch Remotion MP4 Renderer for Namaste 90
 * Supports: 48 Lessons (l1..l48), 8 Communication Scenarios (comm_<slug>), 16 Readings (reading_<slug>)
 * Usage:
 *   node scripts/render_remotion_videos.mjs l1 l12 comm_market reading_diwali
 *   node scripts/render_remotion_videos.mjs reading_all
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

const READING_IDS = [
  "reading_dincharya",
  "reading_phalwala",
  "reading_mithaiwala",
  "reading_allahabad_sadak",
  "reading_diwali",
  "reading_kala_niketan",
  "reading_dhobi_kasur",
  "reading_shakuntala",
  "reading_seth_ji_ka_naukar",
  "reading_agra_taj_mahal",
  "reading_delhi_station_haridwar",
  "reading_bhoot_aur_mahabhoot",
  "reading_jaipur_gulabi_shahar",
  "reading_fatehpur_sikri",
  "reading_lucknow_eid",
  "reading_akashvani_samachar",
];

const args = process.argv.slice(2);
let targets = args.length ? args : ["l1"];

if (targets.includes("all")) {
  targets = [...Array.from({ length: 48 }, (_, i) => `l${i + 1}`), ...COMM_IDS, ...READING_IDS];
} else if (targets.includes("comm_all")) {
  targets = COMM_IDS;
} else if (targets.includes("reading_all")) {
  targets = READING_IDS;
}

for (const id of targets) {
  let compId = `Lesson-${id}`;
  if (id.startsWith("comm_")) {
    compId = `Comm-${id.replace(/^comm_/, "")}`;
  } else if (id.startsWith("reading_")) {
    compId = `Reading-${id.replace(/^reading_/, "").replace(/_/g, "-")}`;
  }
  const outPath = path.join(OUT_DIR, `${id}.mp4`);
  console.log(`\n[Remotion] Rendering ${compId} -> ${outPath}`);
  execSync(
    `npx remotion render src/remotion/index.ts ${compId} "${outPath}" --public-dir=public --codec=h264 --crf=26`,
    { stdio: "inherit" }
  );
}

console.log("\n[Remotion] Video rendering complete.");
