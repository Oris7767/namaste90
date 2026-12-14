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
    t2_path = CONTENT_DIR / "curriculum_track2.json"
    if t2_path.exists():
        lessons = lessons + json.loads(t2_path.read_text(encoding="utf-8"))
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

    # Also generate 3-layer VTT subtitles for all 8 Communication scenarios (66s timeline)
    # 0-8s: Intro, 8-44s: 6 featured phrases (6s each), 44-66s: 6 dialogue lines (~3.66s each)
    comm_path = CONTENT_DIR / "communication_scenarios.json"
    comm_scenarios = json.loads(comm_path.read_text(encoding="utf-8")) if comm_path.exists() else []
    for sc in comm_scenarios:
        sid = sc["id"]
        c_hi, c_ro, c_vi = [], [], []
        c_hi.append((0.4, 7.8, f"अभ्यास {sc['number']}: {sc['hindiTitle']}"))
        c_ro.append((0.4, 7.8, f"Chủ đề {sc['number']} — {sc['title']}"))
        c_vi.append((0.4, 7.8, sc["summary"]))

        for idx, ph in enumerate(sc["phrases"][:6]):
            s = 8.0 + idx * 6.0
            e = s + 5.8
            c_hi.append((s, e, ph["hi"]))
            c_ro.append((s, e, ph["ro"]))
            c_vi.append((s, e, f"{ph['vi']} ({ph['contextNote']})"))

        lines = sc["dialogue"]["lines"][:6]
        line_dur = 22.0 / max(1, len(lines))
        for idx, ln in enumerate(lines):
            s = 44.0 + idx * line_dur
            e = s + line_dur - 0.15
            c_hi.append((s, e, f"{ln['speaker']}: {ln['hi']}"))
            c_ro.append((s, e, f"{ln['speaker']}: {ln['ro']}"))
            c_vi.append((s, e, f"{ln['speaker']}: {ln['vi']}"))

        write_vtt(SUB_DIR / f"{sid}_hi.vtt", c_hi)
        write_vtt(SUB_DIR / f"{sid}_ro.vtt", c_ro)
        write_vtt(SUB_DIR / f"{sid}_vi.vtt", c_vi)

    # Generate 3-layer VTT subtitles for all 8 Graded Readings (56s-60s timeline)
    # 0-7s: Intro, 7-(dur-8)s: 4 paragraphs evenly split, (dur-8)-dur: Cultural Note & Glossary wrap
    readings_path = CONTENT_DIR / "readings.json"
    readings = json.loads(readings_path.read_text(encoding="utf-8")) if readings_path.exists() else []
    for rd in readings:
        slug = rd["slug"]
        dur = float(rd["video"]["durationSec"])
        c_hi, c_ro, c_vi = [], [], []
        c_hi.append((0.4, 6.8, f"पठन {rd['number']}: {rd['hindiTitle']}"))
        c_ro.append((0.4, 6.8, f"Bài đọc {rd['number']} ({rd['level']}) — {rd['title']}"))
        c_vi.append((0.4, 6.8, rd["summary"]))

        body_start = 7.0
        body_end = dur - 8.0
        paras = rd["paragraphs"]
        step = (body_end - body_start) / max(1, len(paras))
        for idx, p in enumerate(paras):
            s = body_start + idx * step
            e = s + step - 0.2
            c_hi.append((s, e, p["hi"]))
            c_ro.append((s, e, p["ro"]))
            c_vi.append((s, e, p["vi"]))

        c_hi.append((body_end, dur - 0.3, f"सांस्कृतिक टिप्पणी — {rd['hindiTitle']}"))
        c_ro.append((body_end, dur - 0.3, f"Ghi chú văn hóa · {rd['source']}"))
        c_vi.append((body_end, dur - 0.3, rd["culturalNote"]))

        write_vtt(SUB_DIR / f"reading_{slug}_hi.vtt", c_hi)
        write_vtt(SUB_DIR / f"reading_{slug}_ro.vtt", c_ro)
        write_vtt(SUB_DIR / f"reading_{slug}_vi.vtt", c_vi)

    print(
        f"Generated 3-layer VTT subtitles for {len(lessons)} lessons, {len(comm_scenarios)} scenarios, and {len(readings)} readings."
    )


if __name__ == "__main__":
    main()

