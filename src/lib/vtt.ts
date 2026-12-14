export interface VttCue {
  id: number;
  startSec: number;
  endSec: number;
  text: string;
}

function parseTimestamp(ts: string): number {
  const clean = ts.trim();
  const parts = clean.split(":");
  if (parts.length === 3) {
    const [h, m, s] = parts;
    return Number(h) * 3600 + Number(m) * 60 + Number(s);
  }
  if (parts.length === 2) {
    const [m, s] = parts;
    return Number(m) * 60 + Number(s);
  }
  return 0;
}

export function parseVtt(raw: string): VttCue[] {
  const lines = raw.replace(/\r\n/g, "\n").split("\n");
  const cues: VttCue[] = [];
  let i = 0;
  let counter = 1;

  while (i < lines.length) {
    const line = lines[i].trim();
    if (!line || line === "WEBVTT" || line.startsWith("NOTE")) {
      i++;
      continue;
    }

    let timeLine = line;
    if (!timeLine.includes("-->") && i + 1 < lines.length && lines[i + 1].includes("-->")) {
      i++;
      timeLine = lines[i].trim();
    }

    if (timeLine.includes("-->")) {
      const [startStr, endStr] = timeLine.split("-->");
      const startSec = parseTimestamp(startStr);
      const endSec = parseTimestamp(endStr.split(" ")[0]);
      i++;
      const textLines: string[] = [];
      while (i < lines.length && lines[i].trim() !== "") {
        textLines.push(lines[i].trim());
        i++;
      }
      cues.push({
        id: counter++,
        startSec,
        endSec,
        text: textLines.join(" "),
      });
    } else {
      i++;
    }
  }
  return cues;
}

export function findActiveCue(cues: VttCue[], currentSec: number): VttCue | null {
  for (const cue of cues) {
    if (currentSec >= cue.startSec && currentSec <= cue.endSec) {
      return cue;
    }
  }
  return null;
}

