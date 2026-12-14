import React, { useEffect, useMemo, useRef, useState } from "react";
import { Player, type PlayerRef } from "@remotion/player";
import { Film, Pause, Play, Repeat, RotateCcw, Subtitles, Youtube } from "lucide-react";
import type { Lesson } from "../types/curriculum";
import {
  LessonLectureVideo,
  VIDEO_DURATION_FRAMES,
  VIDEO_FPS,
} from "../remotion/LessonLectureVideo";
import { findActiveCue, parseVtt, type VttCue } from "../lib/vtt";
import { useProgress } from "../context/ProgressContext";

interface Props {
  lesson: Lesson;
}

type PlayerMode = "remotion" | "mp4" | "youtube";

function formatTime(sec: number): string {
  const m = Math.floor(sec / 60);
  const s = Math.floor(sec % 60);
  return `${String(m).padStart(2, "0")}:${String(s).padStart(2, "0")}`;
}

export const LessonVideoPlayer: React.FC<Props> = ({ lesson }) => {
  const { progress } = useProgress();
  const remotionRef = useRef<PlayerRef>(null);
  const htmlVideoRef = useRef<HTMLVideoElement>(null);

  const [mode, setMode] = useState<PlayerMode>("remotion");
  const [mp4Available, setMp4Available] = useState(false);

  // 3 independent subtitle layers
  const [showDevanagari, setShowDevanagari] = useState(true);
  const [showRoman, setShowRoman] = useState(!progress.hideRomanization);
  const [showVietnamese, setShowVietnamese] = useState(true);

  // Playback state
  const [isPlaying, setIsPlaying] = useState(false);
  const [playbackRate, setPlaybackRate] = useState<0.75 | 1 | 1.25>(1);
  const [currentSec, setCurrentSec] = useState(0);

  // A-B Loop state
  const [loopA, setLoopA] = useState<number | null>(null);
  const [loopB, setLoopB] = useState<number | null>(null);
  const [loopEnabled, setLoopEnabled] = useState(false);

  // Parsed 3-layer VTT cues
  const [cuesHi, setCuesHi] = useState<VttCue[]>([]);
  const [cuesRo, setCuesRo] = useState<VttCue[]>([]);
  const [cuesVi, setCuesVi] = useState<VttCue[]>([]);

  // Sync global romanization toggle
  useEffect(() => {
    setShowRoman(!progress.hideRomanization);
  }, [progress.hideRomanization]);

  // Reset playback and check MP4 availability when lesson changes
  useEffect(() => {
    setMode("remotion");
    setCurrentSec(0);
    setIsPlaying(false);
    setLoopA(null);
    setLoopB(null);
    setLoopEnabled(false);

    let active = true;
    fetch(lesson.video.url, { method: "HEAD" })
      .then((res) => {
        if (!active) return;
        const ct = res.headers.get("content-type") ?? "";
        setMp4Available(res.ok && (ct.includes("video") || ct.includes("octet-stream")));
      })
      .catch(() => {
        if (active) setMp4Available(false);
      });

    Promise.all([
      fetch(lesson.video.subtitles.devanagariVtt).then((r) => (r.ok ? r.text() : "")),
      fetch(lesson.video.subtitles.romanVtt).then((r) => (r.ok ? r.text() : "")),
      fetch(lesson.video.subtitles.vietnameseVtt).then((r) => (r.ok ? r.text() : "")),
    ])
      .then(([hiRaw, roRaw, viRaw]) => {
        if (!active) return;
        setCuesHi(parseVtt(hiRaw));
        setCuesRo(parseVtt(roRaw));
        setCuesVi(parseVtt(viRaw));
      })
      .catch(() => {
        // ignore
      });

    return () => {
      active = false;
    };
  }, [lesson]);

  // Poll Remotion player current frame smoothly & enforce A-B loop
  useEffect(() => {
    if (mode !== "remotion") return;
    const id = window.setInterval(() => {
      const p = remotionRef.current;
      if (!p) return;
      const frame = p.getCurrentFrame();
      const sec = frame / VIDEO_FPS;
      setCurrentSec(sec);
      setIsPlaying(p.isPlaying());

      if (loopEnabled && loopA !== null && loopB !== null && loopB > loopA && sec >= loopB) {
        p.seekTo(Math.floor(loopA * VIDEO_FPS));
      }
    }, 120);
    return () => window.clearInterval(id);
  }, [mode, loopEnabled, loopA, loopB]);

  // Sync HTML5 MP4 playbackRate & A-B loop
  useEffect(() => {
    if (mode !== "mp4" || !htmlVideoRef.current) return;
    htmlVideoRef.current.playbackRate = playbackRate;
  }, [mode, playbackRate]);

  const seekToSec = (sec: number) => {
    const clamped = Math.max(0, Math.min(lesson.video.durationSec, sec));
    setCurrentSec(clamped);
    if (mode === "remotion" && remotionRef.current) {
      remotionRef.current.seekTo(Math.floor(clamped * VIDEO_FPS));
    } else if (mode === "mp4" && htmlVideoRef.current) {
      htmlVideoRef.current.currentTime = clamped;
    }
  };

  const togglePlay = () => {
    if (mode === "remotion" && remotionRef.current) {
      if (remotionRef.current.isPlaying()) {
        remotionRef.current.pause();
        setIsPlaying(false);
      } else {
        remotionRef.current.play();
        setIsPlaying(true);
      }
    } else if (mode === "mp4" && htmlVideoRef.current) {
      if (htmlVideoRef.current.paused) {
        htmlVideoRef.current.play();
        setIsPlaying(true);
      } else {
        htmlVideoRef.current.pause();
        setIsPlaying(false);
      }
    }
  };

  const activeHi = useMemo(() => findActiveCue(cuesHi, currentSec), [cuesHi, currentSec]);
  const activeRo = useMemo(() => findActiveCue(cuesRo, currentSec), [cuesRo, currentSec]);
  const activeVi = useMemo(() => findActiveCue(cuesVi, currentSec), [cuesVi, currentSec]);

  const transcriptRows = useMemo(() => {
    return cuesHi.map((hiCue, idx) => ({
      id: hiCue.id,
      startSec: hiCue.startSec,
      endSec: hiCue.endSec,
      hi: hiCue.text,
      ro: cuesRo[idx]?.text ?? "",
      vi: cuesVi[idx]?.text ?? "",
    }));
  }, [cuesHi, cuesRo, cuesVi]);

  const inputProps = useMemo(
    () => ({
      lesson,
      showDevanagari,
      showRoman,
      showVietnamese,
      useStaticFile: false,
    }),
    [lesson, showDevanagari, showRoman, showVietnamese]
  );

  return (
    <div className="space-y-4">
      {/* Top Mode & Controls Bar */}
      <div className="flex flex-wrap items-center justify-between gap-3 border-b border-[#d4d4d8] pb-3">
        <div className="flex flex-wrap items-center gap-1.5">
          <button
            type="button"
            onClick={() => setMode("remotion")}
            className={`px-3 py-1.5 text-xs font-mono-academic uppercase tracking-wider border flex items-center gap-1.5 min-h-[38px] cursor-pointer ${
              mode === "remotion"
                ? "bg-[#111111] text-white border-[#111111]"
                : "bg-white text-[#111111] border-[#d4d4d8] hover:border-[#111111]"
            }`}
          >
            <Film className="w-3.5 h-3.5" />
            <span>Bài giảng tương tác</span>
          </button>

          {mp4Available && (
            <button
              type="button"
              onClick={() => setMode("mp4")}
              className={`px-3 py-1.5 text-xs font-mono-academic uppercase tracking-wider border flex items-center gap-1.5 min-h-[38px] cursor-pointer ${
                mode === "mp4"
                  ? "bg-[#111111] text-white border-[#111111]"
                  : "bg-white text-[#111111] border-[#d4d4d8] hover:border-[#111111]"
              }`}
            >
              <Film className="w-3.5 h-3.5" />
              <span>MP4 1080p</span>
            </button>
          )}

          {lesson.video.youtubeId && (
            <button
              type="button"
              onClick={() => setMode("youtube")}
              className={`px-3 py-1.5 text-xs font-mono-academic uppercase tracking-wider border flex items-center gap-1.5 min-h-[38px] cursor-pointer ${
                mode === "youtube"
                  ? "bg-[#111111] text-white border-[#111111]"
                  : "bg-white text-[#111111] border-[#d4d4d8] hover:border-[#111111]"
              }`}
            >
              <Youtube className="w-3.5 h-3.5" />
              <span>YouTube Thực tế</span>
            </button>
          )}
        </div>

        {/* 3-Layer Subtitle Toggles */}
        {mode !== "youtube" && (
          <div className="flex flex-wrap items-center gap-1.5">
            <span className="text-[11px] font-mono-academic uppercase tracking-wider text-[#52525b] flex items-center gap-1 mr-1">
              <Subtitles className="w-3.5 h-3.5" /> Phụ đề:
            </span>
            <button
              type="button"
              onClick={() => setShowDevanagari((v) => !v)}
              className={`px-2.5 py-1 text-xs font-mono-academic border min-h-[34px] cursor-pointer ${
                showDevanagari
                  ? "bg-[#111111] text-white border-[#111111]"
                  : "bg-white text-[#52525b] border-[#d4d4d8]"
              }`}
            >
              Devanagari
            </button>
            <button
              type="button"
              onClick={() => setShowRoman((v) => !v)}
              className={`px-2.5 py-1 text-xs font-mono-academic border min-h-[34px] cursor-pointer ${
                showRoman
                  ? "bg-[#111111] text-white border-[#111111]"
                  : "bg-white text-[#52525b] border-[#d4d4d8]"
              }`}
            >
              Latinh
            </button>
            <button
              type="button"
              onClick={() => setShowVietnamese((v) => !v)}
              className={`px-2.5 py-1 text-xs font-mono-academic border min-h-[34px] cursor-pointer ${
                showVietnamese
                  ? "bg-[#111111] text-white border-[#111111]"
                  : "bg-white text-[#52525b] border-[#d4d4d8]"
              }`}
            >
              Tiếng Việt
            </button>
          </div>
        )}
      </div>

      {/* Main 16:9 Stage */}
      <div className="border-2 border-[#111111] bg-[#111111] overflow-hidden">
        {mode === "remotion" && (
          <div className="w-full aspect-video bg-white">
            <Player
              ref={remotionRef}
              component={LessonLectureVideo}
              inputProps={inputProps}
              durationInFrames={VIDEO_DURATION_FRAMES}
              compositionWidth={1920}
              compositionHeight={1080}
              fps={VIDEO_FPS}
              playbackRate={playbackRate}
              controls
              style={{ width: "100%", height: "100%" }}
              acknowledgeRemotionLicense
            />
          </div>
        )}

        {mode === "mp4" && (
          <div className="relative w-full aspect-video bg-black">
            <video
              ref={htmlVideoRef}
              src={lesson.video.url}
              controls
              className="w-full h-full"
              onTimeUpdate={(e) => {
                const t = e.currentTarget.currentTime;
                setCurrentSec(t);
                if (loopEnabled && loopA !== null && loopB !== null && loopB > loopA && t >= loopB) {
                  e.currentTarget.currentTime = loopA;
                }
              }}
              onPlay={() => setIsPlaying(true)}
              onPause={() => setIsPlaying(false)}
            />
          </div>
        )}

        {mode === "youtube" && lesson.video.youtubeId && (
          <div className="w-full aspect-video bg-black">
            <iframe
              className="w-full h-full"
              src={`https://www.youtube.com/embed/${lesson.video.youtubeId}?rel=0`}
              title={`YouTube thực tế - ${lesson.title}`}
              allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
              allowFullScreen
            />
          </div>
        )}

        {/* Synced 3-Layer VTT Caption Strip */}
        {mode !== "youtube" && (showDevanagari || showRoman || showVietnamese) && (
          <div className="bg-[#111111] text-white px-5 py-3.5 border-t border-[#3f3f46] min-h-[86px] flex flex-col justify-center gap-1">
            {showDevanagari && (
              <p className="font-devanagari text-xl sm:text-2xl text-white leading-snug">
                {activeHi?.text ?? lesson.hindiTitle}
              </p>
            )}
            {showRoman && (
              <p className="font-mono-academic text-xs sm:text-sm text-[#d4d4d8]">
                {activeRo?.text ?? lesson.formula}
              </p>
            )}
            {showVietnamese && (
              <p className="text-xs sm:text-sm text-[#a1a1aa]">
                {activeVi?.text ?? lesson.title}
              </p>
            )}
          </div>
        )}
      </div>

      {/* Transport: Speed + A-B Loop + Timeline Jump */}
      {mode !== "youtube" && (
        <div className="flex flex-wrap items-center justify-between gap-3 bg-[#fafafa] border border-[#d4d4d8] px-4 py-2.5">
          <div className="flex items-center gap-2">
            <button
              type="button"
              onClick={togglePlay}
              className="btn-ink px-3 py-1.5 text-xs font-mono-academic uppercase tracking-wider flex items-center gap-1.5 min-h-[38px] cursor-pointer"
            >
              {isPlaying ? <Pause className="w-3.5 h-3.5" /> : <Play className="w-3.5 h-3.5" />}
              <span>{isPlaying ? "Tạm dừng" : "Phát bài giảng"}</span>
            </button>
            <button
              type="button"
              onClick={() => seekToSec(0)}
              className="btn-outline-ink px-2.5 py-1.5 text-xs font-mono-academic min-h-[38px] flex items-center gap-1 cursor-pointer"
              title="Về đầu video"
            >
              <RotateCcw className="w-3.5 h-3.5" />
            </button>
            <span className="font-mono-academic text-xs text-[#3f3f46] ml-1">
              {formatTime(currentSec)} / {formatTime(lesson.video.durationSec)}
            </span>
          </div>

          {/* Speed */}
          <div className="flex items-center gap-1">
            <span className="text-[11px] font-mono-academic uppercase text-[#52525b] mr-1">
              Tốc độ:
            </span>
            {([0.75, 1, 1.25] as const).map((rate) => (
              <button
                key={rate}
                type="button"
                onClick={() => setPlaybackRate(rate)}
                className={`px-2 py-1 text-xs font-mono-academic border min-h-[34px] cursor-pointer ${
                  playbackRate === rate
                    ? "bg-[#111111] text-white border-[#111111]"
                    : "bg-white text-[#111111] border-[#d4d4d8]"
                }`}
              >
                {rate}x
              </button>
            ))}
          </div>

          {/* A-B Loop */}
          <div className="flex items-center gap-1.5">
            <span className="text-[11px] font-mono-academic uppercase text-[#52525b] flex items-center gap-1">
              <Repeat className="w-3.5 h-3.5" /> Lặp A–B:
            </span>
            <button
              type="button"
              onClick={() => setLoopA(Number(currentSec.toFixed(1)))}
              className="px-2 py-1 text-xs font-mono-academic border border-[#111111] bg-white hover:bg-[#f4f4f5] min-h-[34px] cursor-pointer"
            >
              A {loopA !== null ? `(${formatTime(loopA)})` : ""}
            </button>
            <button
              type="button"
              onClick={() => {
                const b = Number(currentSec.toFixed(1));
                setLoopB(b);
                if (loopA !== null && b > loopA) setLoopEnabled(true);
              }}
              className="px-2 py-1 text-xs font-mono-academic border border-[#111111] bg-white hover:bg-[#f4f4f5] min-h-[34px] cursor-pointer"
            >
              B {loopB !== null ? `(${formatTime(loopB)})` : ""}
            </button>
            {loopA !== null && loopB !== null && loopB > loopA && (
              <button
                type="button"
                onClick={() => setLoopEnabled((v) => !v)}
                className={`px-2 py-1 text-xs font-mono-academic border min-h-[34px] cursor-pointer ${
                  loopEnabled ? "bg-[#111111] text-white border-[#111111]" : "bg-white border-[#d4d4d8]"
                }`}
              >
                {loopEnabled ? "Đang lặp" : "Tắt"}
              </button>
            )}
            {(loopA !== null || loopB !== null) && (
              <button
                type="button"
                onClick={() => {
                  setLoopA(null);
                  setLoopB(null);
                  setLoopEnabled(false);
                }}
                className="px-2 py-1 text-xs font-mono-academic text-[#52525b] hover:text-[#111111] cursor-pointer"
              >
                Xóa
              </button>
            )}
          </div>
        </div>
      )}

      {/* Interactive Click-to-Seek Transcript */}
      {mode !== "youtube" && transcriptRows.length > 0 && (
        <div className="border border-[#d4d4d8] bg-white">
          <div className="px-4 py-2.5 border-b border-[#d4d4d8] bg-[#fafafa] flex items-center justify-between">
            <h4 className="font-mono-academic text-xs uppercase tracking-wider font-semibold">
              Bản chép lời tương tác (Nhấp từng dòng để tua video)
            </h4>
            <span className="font-mono-academic text-[11px] text-[#52525b]">
              Phụ đề 3 lớp · {transcriptRows.length} phân đoạn
            </span>
          </div>
          <div className="max-h-60 overflow-y-auto divide-y divide-[#e4e4e7]">
            {transcriptRows.map((row) => {
              const isActive = currentSec >= row.startSec && currentSec <= row.endSec;
              return (
                <button
                  key={row.id}
                  type="button"
                  onClick={() => seekToSec(row.startSec + 0.05)}
                  className={`w-full text-left px-4 py-2.5 flex items-start gap-4 transition-colors duration-100 cursor-pointer ${
                    isActive ? "bg-[#111111] text-white" : "hover:bg-[#fafafa] text-[#111111]"
                  }`}
                >
                  <span
                    className={`font-mono-academic text-xs shrink-0 pt-1 ${
                      isActive ? "text-[#d4d4d8]" : "text-[#71717a]"
                    }`}
                  >
                    {formatTime(row.startSec)}
                  </span>
                  <div className="min-w-0 flex-1 space-y-0.5">
                    {showDevanagari && (
                      <p className="font-devanagari text-lg leading-snug">{row.hi}</p>
                    )}
                    {showRoman && (
                      <p
                        className={`font-mono-academic text-xs ${
                          isActive ? "text-[#d4d4d8]" : "text-[#52525b]"
                        }`}
                      >
                        {row.ro}
                      </p>
                    )}
                    {showVietnamese && (
                      <p
                        className={`text-xs ${
                          isActive ? "text-[#a1a1aa]" : "text-[#3f3f46]"
                        }`}
                      >
                        {row.vi}
                      </p>
                    )}
                  </div>
                </button>
              );
            })}
          </div>
        </div>
      )}
    </div>
  );
};

