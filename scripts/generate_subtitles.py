"""
Generates 3-layer WebVTT subtitle files (Devanagari, Romanization, Vietnamese)
for all 24 lessons aligned to the exact 62-second Remotion LessonLectureVideo timeline:
  - 00:00 -> 00:10: Intro & Core Grammar Formula
  - 00:10 -> 00:26: Visual Morphology Breakdown (3 steps, ~5.33s each)
  - 00:26 -> 00:52: 4 Native Shadowing Examples (6.5s each)
  - 00:52 -> 01:02: Final Challenge & Answer Reveal
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT_DIR = ROOT / "content"
SUB_DIR = ROOT / "public" / "media" / "subtitles"


def fmt_ts(sec: float) -> str:
    mins = int(sec // 60)
    rem = sec - mins * 60
    whole = int(rem)
    ms = int(round((rem - whole) * 1000))
    return f"00:{mins:02d}:{whole:02d}.{ms:03d}"


def write_vtt(path: Path, cues: list[tuple[float, float, str]]):
    lines = ["WEBVTT", ""]
    for idx, (start, end, text) in enumerate(cues, start=1):
        lines.append(str(idx))
        lines.append(f"{fmt_ts(start)} --> {fmt_ts(end)}")
        lines.append(text)
        lines.append("")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines), encoding="utf-8")


def main():
    lessons = json.loads((CONTENT_DIR / "curriculum_24.json").read_text(encoding="utf-8"))
    for lesson in lessons:
        lid = lesson["id"]
        cues_hi = []
        cues_ro = []
        cues_vi = []

        # Segment 1: Intro (0-10s)
        cues_hi.append((0.5, 9.8, f"पाठ {lesson['number']}: {lesson['hindiTitle']}"))
        cues_ro.append((0.5, 9.8, f"Pāṭh {lesson['number']} — {lesson['formula']}"))
        cues_vi.append((0.5, 9.8, f"Bài {lesson['number']}: {lesson['title']}"))

        # Segment 2: Breakdown (10-26s, 3 steps)
        steps = lesson["video"]["breakdown"]
        step_len = 16.0 / max(1, len(steps))
        for i, st in enumerate(steps):
            s = 10.0 + i * step_len
            e = s + step_len - 0.2
            cues_hi.append((s, e, st["devanagari"]))
            cues_ro.append((s, e, st["roman"]))
            cues_vi.append((s, e, f"{st['label']}: {st['note']}"))

        # Segment 3: 4 Examples (26-52s, 6.5s each)
        for i, ex in enumerate(lesson["examples"][:4]):
            s = 26.0 + i * 6.5
            e = s + 6.3
            cues_hi.append((s, e, ex["hi"]))
            cues_ro.append((s, e, ex["ro"]))
            cues_vi.append((s, e, ex["vi"]))

        # Segment 4: Challenge (52-62s)
        ch = lesson["video"]["challenge"]
        cues_hi.append((52.0, 57.0, "अंतिम प्रश्न — सोचिए (5 सेकंड)"))
        cues_ro.append((52.0, 57.0, "Antim praśn — Thử thách nhanh (5 giây)"))
        cues_vi.append((52.0, 57.0, ch["prompt"]))

        cues_hi.append((57.0, 61.8, ch["answerHi"]))
        cues_ro.append((57.0, 61.8, ch["answerRo"]))
        cues_vi.append((57.0, 61.8, f"Đáp án: {ch['answerVi']}"))

        write_vtt(SUB_DIR / f"{lid}_hi.vtt", cues_hi)
        write_vtt(SUB_DIR / f"{lid}_ro.vtt", cues_ro)
        write_vtt(SUB_DIR / f"{lid}_vi.vtt", cues_vi)

    print(f"Generated 3-layer VTT subtitles for all {len(lessons)} lessons ({len(lessons) * 3} files).")


if __name__ == "__main__":
    main()

