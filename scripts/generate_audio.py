"""
Namaste 90 — Free Native Hindi Audio Pipeline (edge-tts + ffmpeg)
Voices:
  - Female: hi-IN-SwaraNeural (Khari Boli Modern Standard Hindi)
  - Male:   hi-IN-MadhurNeural (Khari Boli Modern Standard Hindi)

Generates all static .mp3 assets into public/media/audio/ and shadowing timestamps.
"""

import asyncio
import json
import subprocess
import sys
import tempfile
from pathlib import Path
import edge_tts

ROOT = Path(__file__).resolve().parent.parent
CONTENT_DIR = ROOT / "content"
PUBLIC_DIR = ROOT / "public"
AUDIO_DIR = PUBLIC_DIR / "media" / "audio"

VOICE_FEMALE = "hi-IN-SwaraNeural"
VOICE_MALE = "hi-IN-MadhurNeural"

SEM = asyncio.Semaphore(10)


def probe_duration(path: Path) -> float:
    cmd = [
        "ffprobe",
        "-v", "error",
        "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1",
        str(path),
    ]
    out = subprocess.check_output(cmd, text=True).strip()
    return round(float(out), 3)


def make_silence(duration_sec: float, dest: Path):
    subprocess.run(
        [
            "ffmpeg", "-y", "-loglevel", "error",
            "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono",
            "-t", f"{duration_sec:.3f}",
            "-c:a", "libmp3lame", "-b:a", "48k",
            str(dest),
        ],
        check=True,
    )


def concat_mp3(files: list[Path], dest: Path):
    dest.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as tf:
        for f in files:
            escaped = str(f.resolve()).replace("'", "'\\''")
            tf.write(f"file '{escaped}'\n")
        list_path = tf.name
    try:
        subprocess.run(
            [
                "ffmpeg", "-y", "-loglevel", "error",
                "-f", "concat", "-safe", "0", "-i", list_path,
                "-c:a", "libmp3lame", "-ar", "24000", "-ac", "1", "-b:a", "48k",
                str(dest),
            ],
            check=True,
        )
    finally:
        Path(list_path).unlink(missing_ok=True)


async def synth(text: str, dest: Path, voice: str = VOICE_FEMALE, rate: str = "+0%"):
    if dest.exists() and dest.stat().st_size > 600:
        return
    dest.parent.mkdir(parents=True, exist_ok=True)
    async with SEM:
        for attempt in range(4):
            try:
                comm = edge_tts.Communicate(text=text, voice=voice, rate=rate)
                await comm.save(str(dest))
                if dest.exists() and dest.stat().st_size > 400:
                    return
            except Exception as exc:
                if attempt == 3:
                    print(f"[ERROR] Failed {dest.name} ({text}): {exc}", file=sys.stderr)
                    raise
                await asyncio.sleep(1.2 * (attempt + 1))


def url_to_path(url: str) -> Path:
    return PUBLIC_DIR / url.lstrip("/")


async def generate_all():
    dev = json.loads((CONTENT_DIR / "devanagari.json").read_text(encoding="utf-8"))
    lessons = json.loads((CONTENT_DIR / "curriculum_24.json").read_text(encoding="utf-8"))
    t2_path = CONTENT_DIR / "curriculum_track2.json"
    if t2_path.exists():
        lessons = lessons + json.loads(t2_path.read_text(encoding="utf-8"))
    vocab = json.loads((CONTENT_DIR / "vocab_core_1000.json").read_text(encoding="utf-8"))

    tasks = []

    # 1. Devanagari chars (vowels, consonants, nukta, conjuncts)
    for v in dev["vowels"]:
        # Speak vowel + example word cleanly if single symbol is ambiguous
        spoken = f"{v['char']} ... {v['exampleWord']}" if v["id"] in ("v_am", "v_ah", "v_ri") else v["char"]
        tasks.append(synth(spoken, url_to_path(v["audioUrl"]), VOICE_FEMALE, "-15%"))

    for c in dev["consonants"]:
        tasks.append(synth(c["char"], url_to_path(c["audioUrl"]), VOICE_FEMALE, "-15%"))

    for n in dev["nukta"]:
        tasks.append(synth(n["exampleHi"], url_to_path(n["audioUrl"]), VOICE_FEMALE, "-15%"))

    for cj in dev["conjuncts"]:
        tasks.append(synth(cj["exampleHi"], url_to_path(cj["audioUrl"]), VOICE_FEMALE, "-15%"))

    # 2. Minimal pairs
    for mp in dev["minimalPairs"]:
        tasks.append(synth(mp["a"]["hi"], url_to_path(mp["a"]["audioUrl"]), VOICE_FEMALE, "-12%"))
        tasks.append(synth(mp["b"]["hi"], url_to_path(mp["b"]["audioUrl"]), VOICE_FEMALE, "-12%"))

    # 3. Lesson examples (normal 1.0x + slow 0.75x) & Dialogues
    for lesson in lessons:
        base_voice = VOICE_FEMALE if lesson["number"] % 2 == 1 else VOICE_MALE
        for ex in lesson["examples"]:
            tasks.append(synth(ex["hi"], url_to_path(ex["audioNormalUrl"]), base_voice, "+0%"))
            tasks.append(synth(ex["hi"], url_to_path(ex["audioSlowUrl"]), base_voice, "-26%"))

        if "dialogue" in lesson:
            for line in lesson["dialogue"]["lines"]:
                v = VOICE_FEMALE if line["voice"] == "female" else VOICE_MALE
                tasks.append(synth(line["hi"], url_to_path(line["audioUrl"]), v, "-4%"))

        if "patternDrill" in lesson:
            for slot in lesson["patternDrill"]["slots"]:
                tasks.append(synth(slot["hi"], url_to_path(slot["audioUrl"]), base_voice, "-6%"))

    # 4. Vocabulary words + examples
    for card in vocab:
        tasks.append(synth(card["hi"], url_to_path(card["audioUrl"]), VOICE_FEMALE, "-8%"))
        tasks.append(synth(card["exampleHi"], url_to_path(card["exampleAudioUrl"]), VOICE_FEMALE, "-4%"))

    # 4b. Situational Communication scenarios (phrases normal/slow + 2-speaker dialogues)
    comm_path = CONTENT_DIR / "communication_scenarios.json"
    comm_scenarios = json.loads(comm_path.read_text(encoding="utf-8")) if comm_path.exists() else []
    for sc in comm_scenarios:
        base_voice = VOICE_FEMALE if sc["number"] % 2 == 1 else VOICE_MALE
        for p in sc["phrases"]:
            tasks.append(synth(p["hi"], url_to_path(p["audioNormalUrl"]), base_voice, "+0%"))
            tasks.append(synth(p["hi"], url_to_path(p["audioSlowUrl"]), base_voice, "-25%"))
        for line in sc["dialogue"]["lines"]:
            v = VOICE_FEMALE if line["voice"] == "female" else VOICE_MALE
            tasks.append(synth(line["hi"], url_to_path(line["audioUrl"]), v, "-3%"))

    # 4c. 8 Graded Readings (paragraphs)
    readings_path = CONTENT_DIR / "readings.json"
    readings = json.loads(readings_path.read_text(encoding="utf-8")) if readings_path.exists() else []
    for rd in readings:
        v = VOICE_FEMALE if rd["number"] % 2 == 1 else VOICE_MALE
        for p in rd["paragraphs"]:
            # Strip speaker prefix before colon if present for natural reading
            spoken = p["hi"]
            tasks.append(synth(spoken, url_to_path(p["audioUrl"]), v, "-8%"))

    # 4d. Numbers 0-100, Big Numbers, Fractions, Clock & Day Parts
    nt_path = CONTENT_DIR / "numbers_time.json"
    if nt_path.exists():
        nt = json.loads(nt_path.read_text(encoding="utf-8"))
        for item in nt["numbers"]:
            tasks.append(synth(item["hi"], url_to_path(item["audioUrl"]), VOICE_FEMALE, "-10%"))
        for item in nt["bigNumbers"]:
            tasks.append(synth(f"{item['hi']}। {item['exampleHi']}", url_to_path(item["audioUrl"]), VOICE_MALE, "-8%"))
        for item in nt["fractions"]:
            tasks.append(synth(item["exampleHi"], url_to_path(item["audioUrl"]), VOICE_FEMALE, "-8%"))
        for item in nt["clockExamples"]:
            tasks.append(synth(item["hi"], url_to_path(item["audioUrl"]), VOICE_MALE, "-8%"))
        for item in nt["dayParts"]:
            tasks.append(synth(item["exampleHi"], url_to_path(item["audioUrl"]), VOICE_FEMALE, "-6%"))

    # 4e. 12 FSI Active Reflex Drills
    fsi_path = CONTENT_DIR / "fsi_drills.json"
    fsi_units = json.loads(fsi_path.read_text(encoding="utf-8")) if fsi_path.exists() else []
    for unit in fsi_units:
        v_main = VOICE_MALE if unit["number"] % 2 == 1 else VOICE_FEMALE
        for bb in unit["backwardsBuildup"]:
            tasks.append(synth(bb["hi"], url_to_path(bb["audioUrl"]), v_main, "-10%"))
        for mp in unit["mPhasePatterns"]:
            tasks.append(synth(mp["hi"], url_to_path(mp["audioUrl"]), v_main, "-5%"))
        for line in unit["cPhaseDialogue"]:
            v = VOICE_FEMALE if line["voice"] == "female" else VOICE_MALE
            tasks.append(synth(line["hi"], url_to_path(line["audioUrl"]), v, "-4%"))

    # 4f. Checkpoint Listening Exam Audio Clips
    checkpoint_listening_texts = {
        "/media/audio/checkpoints/cp1_l1.mp3": ("फल", VOICE_FEMALE, "-14%"),
        "/media/audio/checkpoints/cp1_l2.mp3": ("बाज़ार", VOICE_MALE, "-14%"),
        "/media/audio/checkpoints/cp1_l3.mp3": ("साठ", VOICE_FEMALE, "-14%"),
        "/media/audio/checkpoints/cp2_l1.mp3": ("क्या आप वियतनाम से हैं?", VOICE_MALE, "-8%"),
        "/media/audio/checkpoints/cp2_l2.mp3": ("वह मेरी छोटी बहन है।", VOICE_FEMALE, "-8%"),
        "/media/audio/checkpoints/cp3_l1.mp3": ("अभी ढाई बजे हैं।", VOICE_MALE, "-8%"),
        "/media/audio/checkpoints/cp3_l2.mp3": ("आधा किलो पेड़े देना।", VOICE_FEMALE, "-8%"),
        "/media/audio/checkpoints/cp4_l1.mp3": ("यहाँ हिंदी की किताबें कहाँ मिलती हैं?", VOICE_MALE, "-8%"),
        "/media/audio/checkpoints/cp4_l2.mp3": ("इस यात्रा में तीन घंटे लगेंगे।", VOICE_FEMALE, "-8%"),
        "/media/audio/checkpoints/cp5_l1.mp3": ("उन्होंने तीन नई किताबें लिखीं।", VOICE_MALE, "-8%"),
        "/media/audio/checkpoints/cp5_l2.mp3": ("मेरा गिलास टूट गया।", VOICE_FEMALE, "-8%"),
        "/media/audio/checkpoints/cp6_l1.mp3": ("तीन महीने पहले मैंने हिंदी सीखना शुरू किया।", VOICE_MALE, "-6%"),
        "/media/audio/checkpoints/cp6_l2.mp3": ("अगले साल मैं भारत की यात्रा करूँगा।", VOICE_FEMALE, "-6%"),
    }
    t2_cp_path = ROOT / "scripts" / "track2_checkpoint_audio.json"
    if t2_cp_path.exists():
        t2_cp_map = json.loads(t2_cp_path.read_text(encoding="utf-8"))
        for idx, (cid, txt) in enumerate(t2_cp_map.items()):
            v = VOICE_MALE if idx % 2 == 0 else VOICE_FEMALE
            checkpoint_listening_texts[f"/media/audio/checkpoints/{cid}.mp3"] = (txt, v, "-6%")
    for url, (text, voice, rate) in checkpoint_listening_texts.items():
        tasks.append(synth(text, url_to_path(url), voice, rate))

    print(f"Synthesizing / checking {len(tasks)} native Hindi MP3 clips via edge-tts...")
    await asyncio.gather(*tasks)
    print("Base MP3 synthesis complete.")

    # 5. Stitch 2-speaker full dialogues (400ms gap between turns)
    with tempfile.TemporaryDirectory() as tmpdir:
        tmp = Path(tmpdir)
        gap_400 = tmp / "gap_400ms.mp3"
        make_silence(0.4, gap_400)

        for lesson in lessons:
            if "dialogue" not in lesson:
                continue
            full_dest = url_to_path(lesson["dialogue"]["fullAudioUrl"])
            if full_dest.exists() and full_dest.stat().st_size > 1000:
                continue
            parts: list[Path] = []
            for idx, line in enumerate(lesson["dialogue"]["lines"]):
                parts.append(url_to_path(line["audioUrl"]))
                if idx < len(lesson["dialogue"]["lines"]) - 1:
                    parts.append(gap_400)
            concat_mp3(parts, full_dest)

        # 6. Stitch 24 Shadowing tracks with calculated repetition silences + timestamps.json
        for lesson in lessons:
            shadow_dest = url_to_path(lesson["shadowingAudio"]["url"])
            ts_dest = url_to_path(lesson["shadowingAudio"]["timestampsUrl"])
            if shadow_dest.exists() and shadow_dest.stat().st_size > 2000 and ts_dest.exists():
                continue

            parts = []
            timestamps = []
            cursor = 0.0

            for idx, ex in enumerate(lesson["examples"]):
                slow_p = url_to_path(ex["audioSlowUrl"])
                norm_p = url_to_path(ex["audioNormalUrl"])
                slow_dur = probe_duration(slow_p)
                norm_dur = probe_duration(norm_p)

                pause_slow_dur = max(1.6, round(slow_dur * 1.15, 2))
                pause_norm_dur = max(1.4, round(norm_dur * 1.10, 2))

                ps_file = tmp / f"{lesson['id']}_{idx}_ps.mp3"
                pn_file = tmp / f"{lesson['id']}_{idx}_pn.mp3"
                make_silence(pause_slow_dur, ps_file)
                make_silence(pause_norm_dur, pn_file)

                # Slow reading
                parts.append(slow_p)
                timestamps.append({
                    "index": idx, "exampleId": ex["id"],
                    "hi": ex["hi"], "ro": ex["ro"], "vi": ex["vi"],
                    "phase": "slow",
                    "startSec": round(cursor, 2),
                    "endSec": round(cursor + slow_dur, 2),
                })
                cursor += slow_dur

                # Pause for slow repeat
                parts.append(ps_file)
                timestamps.append({
                    "index": idx, "exampleId": ex["id"],
                    "hi": ex["hi"], "ro": ex["ro"], "vi": ex["vi"],
                    "phase": "pause_slow",
                    "startSec": round(cursor, 2),
                    "endSec": round(cursor + pause_slow_dur, 2),
                })
                cursor += pause_slow_dur

                # Normal reading
                parts.append(norm_p)
                timestamps.append({
                    "index": idx, "exampleId": ex["id"],
                    "hi": ex["hi"], "ro": ex["ro"], "vi": ex["vi"],
                    "phase": "normal",
                    "startSec": round(cursor, 2),
                    "endSec": round(cursor + norm_dur, 2),
                })
                cursor += norm_dur

                # Pause for normal repeat
                parts.append(pn_file)
                timestamps.append({
                    "index": idx, "exampleId": ex["id"],
                    "hi": ex["hi"], "ro": ex["ro"], "vi": ex["vi"],
                    "phase": "pause_normal",
                    "startSec": round(cursor, 2),
                    "endSec": round(cursor + pause_norm_dur, 2),
                })
                cursor += pause_norm_dur

            concat_mp3(parts, shadow_dest)
            ts_dest.parent.mkdir(parents=True, exist_ok=True)
            ts_dest.write_text(json.dumps(timestamps, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

        # 7. Stitch Communication scenario dialogues & shadowing tracks
        for sc in comm_scenarios:
            full_dest = url_to_path(sc["dialogue"]["fullAudioUrl"])
            if not (full_dest.exists() and full_dest.stat().st_size > 1000):
                d_parts: list[Path] = []
                for idx, line in enumerate(sc["dialogue"]["lines"]):
                    d_parts.append(url_to_path(line["audioUrl"]))
                    if idx < len(sc["dialogue"]["lines"]) - 1:
                        d_parts.append(gap_400)
                concat_mp3(d_parts, full_dest)

            shadow_dest = url_to_path(sc["shadowingAudio"]["url"])
            ts_dest = url_to_path(sc["shadowingAudio"]["timestampsUrl"])
            if shadow_dest.exists() and shadow_dest.stat().st_size > 2000 and ts_dest.exists():
                continue

            parts = []
            timestamps = []
            cursor = 0.0
            for idx, ph in enumerate(sc["phrases"]):
                slow_p = url_to_path(ph["audioSlowUrl"])
                norm_p = url_to_path(ph["audioNormalUrl"])
                slow_dur = probe_duration(slow_p)
                norm_dur = probe_duration(norm_p)
                pause_slow_dur = max(1.5, round(slow_dur * 1.12, 2))
                pause_norm_dur = max(1.3, round(norm_dur * 1.08, 2))

                ps_file = tmp / f"{sc['id']}_{idx}_ps.mp3"
                pn_file = tmp / f"{sc['id']}_{idx}_pn.mp3"
                make_silence(pause_slow_dur, ps_file)
                make_silence(pause_norm_dur, pn_file)

                parts.append(slow_p)
                timestamps.append({
                    "index": idx, "exampleId": ph["id"],
                    "hi": ph["hi"], "ro": ph["ro"], "vi": ph["vi"],
                    "phase": "slow", "startSec": round(cursor, 2), "endSec": round(cursor + slow_dur, 2),
                })
                cursor += slow_dur

                parts.append(ps_file)
                timestamps.append({
                    "index": idx, "exampleId": ph["id"],
                    "hi": ph["hi"], "ro": ph["ro"], "vi": ph["vi"],
                    "phase": "pause_slow", "startSec": round(cursor, 2), "endSec": round(cursor + pause_slow_dur, 2),
                })
                cursor += pause_slow_dur

                parts.append(norm_p)
                timestamps.append({
                    "index": idx, "exampleId": ph["id"],
                    "hi": ph["hi"], "ro": ph["ro"], "vi": ph["vi"],
                    "phase": "normal", "startSec": round(cursor, 2), "endSec": round(cursor + norm_dur, 2),
                })
                cursor += norm_dur

                parts.append(pn_file)
                timestamps.append({
                    "index": idx, "exampleId": ph["id"],
                    "hi": ph["hi"], "ro": ph["ro"], "vi": ph["vi"],
                    "phase": "pause_normal", "startSec": round(cursor, 2), "endSec": round(cursor + pause_norm_dur, 2),
                })
                cursor += pause_norm_dur

            concat_mp3(parts, shadow_dest)
            ts_dest.parent.mkdir(parents=True, exist_ok=True)
            ts_dest.write_text(json.dumps(timestamps, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

        # 8. Stitch 8 Graded Reading full tracks (550ms pause between paragraphs)
        gap_550 = tmp / "gap_550ms.mp3"
        make_silence(0.55, gap_550)
        for rd in readings:
            full_dest = url_to_path(rd["fullAudioUrl"])
            if full_dest.exists() and full_dest.stat().st_size > 1500:
                continue
            r_parts: list[Path] = []
            for idx, p in enumerate(rd["paragraphs"]):
                r_parts.append(url_to_path(p["audioUrl"]))
                if idx < len(rd["paragraphs"]) - 1:
                    r_parts.append(gap_550)
            concat_mp3(r_parts, full_dest)

    print(
        f"All audio tracks ({len(lessons)} lessons, {len(comm_scenarios)} scenarios, {len(readings)} readings, numbers 0-100, {len(fsi_units)} FSI units, checkpoints, {len(vocab)} vocab) ready."
    )


if __name__ == "__main__":
    asyncio.run(generate_all())

