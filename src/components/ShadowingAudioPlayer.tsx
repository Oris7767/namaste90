import React, { useEffect, useRef, useState } from "react";
import { Pause, Play, Repeat, Volume2 } from "lucide-react";
import type { Lesson, ShadowingTimestamp } from "../types/curriculum";
import { useProgress } from "../context/ProgressContext";
import { playAudioFile } from "../lib/audio";

interface Props {
  lesson: Lesson;
}

const PHASE_LABELS: Record<ShadowingTimestamp["phase"], string> = {
  slow: "NGHE CHẬM 0.75x",
  pause_slow: "NHẠI LẠI (CHẬM)",
  normal: "NGHE CHUẨN 1.0x",
  pause_normal: "NHẠI LẠI (CHUẨN)",
};

export const ShadowingAudioPlayer: React.FC<Props> = ({ lesson }) => {
  const { progress } = useProgress();
  const audioRef = useRef<HTMLAudioElement>(null);

  const [timestamps, setTimestamps] = useState<ShadowingTimestamp[]>([]);
  const [isPlaying, setIsPlaying] = useState(false);
  const [currentTime, setCurrentTime] = useState(0);
  const [duration, setDuration] = useState(0);
  const [loopSingleIdx, setLoopSingleIdx] = useState<number | null>(null);
  const [playingClipId, setPlayingClipId] = useState<string | null>(null);

  useEffect(() => {
    setIsPlaying(false);
    setCurrentTime(0);
    setLoopSingleIdx(null);

    let active = true;
    fetch(lesson.shadowingAudio.timestampsUrl)
      .then((r) => (r.ok ? r.json() : []))
      .then((data: ShadowingTimestamp[]) => {
        if (active) setTimestamps(data);
      })
      .catch(() => {
        if (active) setTimestamps([]);
      });
    return () => {
      active = false;
    };
  }, [lesson]);

  const activeSegment = timestamps.find(
    (seg) => currentTime >= seg.startSec && currentTime < seg.endSec
  );

  const handleTimeUpdate = () => {
    const el = audioRef.current;
    if (!el) return;
    const t = el.currentTime;
    setCurrentTime(t);

    if (loopSingleIdx !== null) {
      const segs = timestamps.filter((s) => s.index === loopSingleIdx);
      if (segs.length > 0) {
        const start = segs[0].startSec;
        const end = segs[segs.length - 1].endSec;
        if (t >= end - 0.08) {
          el.currentTime = start;
        }
      }
    }
  };

  const toggleShadowTrack = () => {
    const el = audioRef.current;
    if (!el) return;
    if (el.paused) {
      el.play();
      setIsPlaying(true);
    } else {
      el.pause();
      setIsPlaying(false);
    }
  };

  const jumpToExampleInShadow = (exampleIdx: number) => {
    const el = audioRef.current;
    const first = timestamps.find((t) => t.index === exampleIdx);
    if (!el || !first) return;
    el.currentTime = first.startSec;
    el.play();
    setIsPlaying(true);
  };

  const playClip = (id: string, url: string) => {
    if (audioRef.current && !audioRef.current.paused) {
      audioRef.current.pause();
      setIsPlaying(false);
    }
    setPlayingClipId(id);
    playAudioFile(url, {
      onEnd: () => setPlayingClipId(null),
      onError: () => setPlayingClipId(null),
    });
  };

  return (
    <div className="space-y-6">
      {/* Continuous Shadowing Master Track */}
      <div className="border-2 border-[#111111] bg-white p-5">
        <div className="flex flex-wrap items-center justify-between gap-4 border-b border-[#e4e4e7] pb-4">
          <div>
            <p className="font-mono-academic text-[11px] uppercase tracking-widest text-[#52525b]">
              TRACK LUYỆN SHADOWING TỰ ĐỘNG · KHOẢNG NGHỈ NHẠI LẠI
            </p>
            <h3 className="font-serif-academic text-xl font-semibold mt-1">
              Luyện phản xạ nghe – nhại liên hoàn (4 câu mẫu)
            </h3>
          </div>

          <button
            type="button"
            onClick={toggleShadowTrack}
            className="btn-ink px-4 py-2.5 text-xs font-mono-academic uppercase tracking-wider flex items-center gap-2 min-h-[44px] cursor-pointer"
          >
            {isPlaying ? <Pause className="w-4 h-4" /> : <Play className="w-4 h-4" />}
            <span>{isPlaying ? "Tạm dừng Track" : "Phát Track Shadowing"}</span>
          </button>
        </div>

        <audio
          ref={audioRef}
          src={lesson.shadowingAudio.url}
          onTimeUpdate={handleTimeUpdate}
          onLoadedMetadata={(e) => setDuration(e.currentTarget.duration)}
          onEnded={() => setIsPlaying(false)}
          className="hidden"
        />

        {/* Progress & Live Phase Status */}
        <div className="mt-4 space-y-2">
          <div className="flex items-center justify-between text-xs font-mono-academic">
            <span
              className={`px-2 py-0.5 border ${
                activeSegment?.phase.startsWith("pause")
                  ? "bg-[#111111] text-white border-[#111111]"
                  : "bg-[#fafafa] text-[#111111] border-[#111111]"
              }`}
            >
              {activeSegment
                ? `CÂU ${activeSegment.index + 1} · ${PHASE_LABELS[activeSegment.phase]}`
                : "SẴN SÀNG · CHẬM 0.75x → NGHỈ → CHUẨN 1.0x → NGHỈ"}
            </span>
            <span className="text-[#52525b]">
              {currentTime.toFixed(1)}s / {duration > 0 ? duration.toFixed(1) : "—"}s
            </span>
          </div>

          <input
            type="range"
            min={0}
            max={duration || 100}
            step={0.1}
            value={currentTime}
            onChange={(e) => {
              const v = Number(e.target.value);
              if (audioRef.current) audioRef.current.currentTime = v;
              setCurrentTime(v);
            }}
            aria-label="Thanh thời gian bài Shadowing"
            className="w-full accent-[#111111] cursor-pointer"
          />
        </div>
      </div>

      {/* Individual Sentence Drills (1.0x / 0.75x / Loop) */}
      <div className="divide-y divide-[#d4d4d8] border border-[#111111] bg-white">
        {lesson.examples.map((ex, idx) => {
          const isCurrentInShadow = activeSegment?.index === idx && isPlaying;
          const isLoopingThis = loopSingleIdx === idx;
          return (
            <div
              key={ex.id}
              className={`p-5 transition-colors duration-150 ${
                isCurrentInShadow ? "bg-[#f4f4f2]" : "bg-white"
              }`}
            >
              <div className="flex flex-col md:flex-row md:items-start justify-between gap-4">
                <div className="space-y-1.5 flex-1">
                  <div className="flex items-center gap-2">
                    <span className="font-mono-academic text-xs font-semibold border border-[#111111] px-1.5 py-0.5">
                      0{idx + 1}
                    </span>
                    {isCurrentInShadow && activeSegment && (
                      <span className="font-mono-academic text-[11px] uppercase tracking-wider bg-[#111111] text-white px-2 py-0.5">
                        {PHASE_LABELS[activeSegment.phase]}
                      </span>
                    )}
                  </div>

                  <p className="font-devanagari text-2xl sm:text-[26px] font-semibold text-[#0a0a0a] pt-1">
                    {ex.hi}
                  </p>

                  {!progress.hideRomanization && (
                    <p className="font-mono-academic text-sm text-[#52525b]">{ex.ro}</p>
                  )}

                  <p className="font-serif-academic text-base text-[#111111]">{ex.vi}</p>

                  {ex.gloss && (
                    <p className="text-xs text-[#52525b] border-l-2 border-[#d4d4d8] pl-2.5 mt-1">
                      Cấu trúc: {ex.gloss}
                    </p>
                  )}
                </div>

                {/* Audio Controls */}
                <div className="flex flex-wrap items-center gap-1.5 shrink-0">
                  <button
                    type="button"
                    onClick={() => playClip(`${ex.id}_norm`, ex.audioNormalUrl)}
                    className={`px-3 py-2 text-xs font-mono-academic border min-h-[40px] flex items-center gap-1.5 cursor-pointer ${
                      playingClipId === `${ex.id}_norm`
                        ? "bg-[#111111] text-white border-[#111111]"
                        : "bg-white text-[#111111] border-[#111111] hover:bg-[#111111] hover:text-white"
                    }`}
                  >
                    <Volume2 className="w-3.5 h-3.5" />
                    <span>1.0x</span>
                  </button>

                  <button
                    type="button"
                    onClick={() => playClip(`${ex.id}_slow`, ex.audioSlowUrl)}
                    className={`px-3 py-2 text-xs font-mono-academic border min-h-[40px] flex items-center gap-1.5 cursor-pointer ${
                      playingClipId === `${ex.id}_slow`
                        ? "bg-[#111111] text-white border-[#111111]"
                        : "bg-white text-[#111111] border-[#d4d4d8] hover:border-[#111111]"
                    }`}
                  >
                    <Volume2 className="w-3.5 h-3.5" />
                    <span>0.75x</span>
                  </button>

                  <button
                    type="button"
                    onClick={() => {
                      if (isLoopingThis) {
                        setLoopSingleIdx(null);
                      } else {
                        setLoopSingleIdx(idx);
                        jumpToExampleInShadow(idx);
                      }
                    }}
                    className={`px-3 py-2 text-xs font-mono-academic border min-h-[40px] flex items-center gap-1.5 cursor-pointer ${
                      isLoopingThis
                        ? "bg-[#111111] text-white border-[#111111]"
                        : "bg-white text-[#52525b] border-[#d4d4d8] hover:border-[#111111] hover:text-[#111111]"
                    }`}
                    title="Lặp riêng câu này trong track Shadowing"
                  >
                    <Repeat className="w-3.5 h-3.5" />
                    <span>Lặp</span>
                  </button>
                </div>
              </div>
            </div>
          );
        })}
      </div>

      {/* 2-Speaker Dialogue (Lessons 5-24) */}
      {lesson.dialogue && (
        <div className="border-2 border-[#111111] bg-white">
          <div className="p-5 border-b border-[#111111] bg-[#fafafa] flex flex-wrap items-center justify-between gap-4">
            <div>
              <p className="font-mono-academic text-[11px] uppercase tracking-widest text-[#52525b]">
                HỘI THOẠI 2 GIỌNG BẢN XỨ (SWARA NEURAL &amp; MADHUR NEURAL)
              </p>
              <h4 className="font-serif-academic text-xl font-semibold mt-0.5">
                {lesson.dialogue.title}
              </h4>
              <p className="text-xs text-[#52525b] mt-1">{lesson.dialogue.context}</p>
            </div>
            <button
              type="button"
              onClick={() =>
                playClip(`${lesson.id}_dlg_full`, lesson.dialogue!.fullAudioUrl)
              }
              className="btn-ink px-4 py-2.5 text-xs font-mono-academic uppercase tracking-wider flex items-center gap-2 min-h-[44px] cursor-pointer"
            >
              <Volume2 className="w-4 h-4" />
              <span>Nghe toàn bộ hội thoại</span>
            </button>
          </div>

          <div className="divide-y divide-[#e4e4e7]">
            {lesson.dialogue.lines.map((line) => (
              <div
                key={line.id}
                className="p-4 sm:px-5 flex flex-col sm:flex-row sm:items-center justify-between gap-3"
              >
                <div className="flex items-start gap-4 flex-1">
                  <div className="w-24 shrink-0 pt-1">
                    <span
                      className={`inline-block font-mono-academic text-[11px] uppercase tracking-wider px-2 py-0.5 border ${
                        line.voice === "female"
                          ? "bg-[#111111] text-white border-[#111111]"
                          : "bg-white text-[#111111] border-[#111111]"
                      }`}
                    >
                      {line.speaker}
                    </span>
                  </div>
                  <div className="space-y-1 flex-1">
                    <p className="font-devanagari text-xl font-medium text-[#111111]">
                      {line.hi}
                    </p>
                    {!progress.hideRomanization && (
                      <p className="font-mono-academic text-xs text-[#52525b]">{line.ro}</p>
                    )}
                    <p className="text-sm text-[#3f3f46]">{line.vi}</p>
                  </div>
                </div>
                <button
                  type="button"
                  onClick={() => playClip(line.id, line.audioUrl)}
                  className={`px-3 py-2 text-xs font-mono-academic border min-h-[40px] flex items-center gap-1.5 self-start sm:self-center cursor-pointer ${
                    playingClipId === line.id
                      ? "bg-[#111111] text-white border-[#111111]"
                      : "bg-white text-[#111111] border-[#d4d4d8] hover:border-[#111111]"
                  }`}
                >
                  <Volume2 className="w-3.5 h-3.5" />
                  <span>Nghe lượt</span>
                </button>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
};

