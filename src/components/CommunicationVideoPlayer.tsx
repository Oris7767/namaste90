import React, { useEffect, useMemo, useRef, useState } from "react";
import { Player, type PlayerRef } from "@remotion/player";
import { Film, Pause, Play, RotateCcw, Subtitles } from "lucide-react";
import type { CommunicationScenario } from "../types/curriculum";
import {
  CommunicationVideo,
  COMM_VIDEO_DURATION_FRAMES,
  COMM_VIDEO_FPS,
} from "../remotion/CommunicationVideo";
import { findActiveCue, parseVtt, type VttCue } from "../lib/vtt";
import { useProgress } from "../context/ProgressContext";

interface Props {
  scenario: CommunicationScenario;
}

function fmt(sec: number): string {
  const m = Math.floor(sec / 60);
  const s = Math.floor(sec % 60);
  return `${String(m).padStart(2, "0")}:${String(s).padStart(2, "0")}`;
}

export const CommunicationVideoPlayer: React.FC<Props> = ({ scenario }) => {
  const { progress } = useProgress();
  const remotionRef = useRef<PlayerRef>(null);
  const htmlVideoRef = useRef<HTMLVideoElement>(null);

  const [mode, setMode] = useState<"remotion" | "mp4">("remotion");
  const [mp4Available, setMp4Available] = useState(false);

  const [showDevanagari, setShowDevanagari] = useState(true);
  const [showRoman, setShowRoman] = useState(!progress.hideRomanization);
  const [showVietnamese, setShowVietnamese] = useState(true);
  const [playbackRate, setPlaybackRate] = useState<0.75 | 1 | 1.25>(1);
  const [currentSec, setCurrentSec] = useState(0);
  const [isPlaying, setIsPlaying] = useState(false);

  const [cuesHi, setCuesHi] = useState<VttCue[]>([]);
  const [cuesRo, setCuesRo] = useState<VttCue[]>([]);
  const [cuesVi, setCuesVi] = useState<VttCue[]>([]);

  useEffect(() => {
    setShowRoman(!progress.hideRomanization);
  }, [progress.hideRomanization]);

  useEffect(() => {
    setMode("remotion");
    setCurrentSec(0);
    setIsPlaying(false);
    let active = true;

    fetch(scenario.video.url, { method: "HEAD" })
      .then((res) => {
        if (!active) return;
        const ct = res.headers.get("content-type") ?? "";
        setMp4Available(res.ok && (ct.includes("video") || ct.includes("octet-stream")));
      })
      .catch(() => {
        if (active) setMp4Available(false);
      });

    Promise.all([
      fetch(scenario.video.subtitles.devanagariVtt).then((r) => (r.ok ? r.text() : "")),
      fetch(scenario.video.subtitles.romanVtt).then((r) => (r.ok ? r.text() : "")),
      fetch(scenario.video.subtitles.vietnameseVtt).then((r) => (r.ok ? r.text() : "")),
    ])
      .then(([hi, ro, vi]) => {
        if (!active) return;
        setCuesHi(parseVtt(hi));
        setCuesRo(parseVtt(ro));
        setCuesVi(parseVtt(vi));
      })
      .catch(() => {
        // ignore
      });

    return () => {
      active = false;
    };
  }, [scenario]);

  useEffect(() => {
    if (mode !== "remotion") return;
    const id = window.setInterval(() => {
      const p = remotionRef.current;
      if (!p) return;
      setCurrentSec(p.getCurrentFrame() / COMM_VIDEO_FPS);
      setIsPlaying(p.isPlaying());
    }, 120);
    return () => window.clearInterval(id);
  }, [mode]);

  useEffect(() => {
    if (mode === "mp4" && htmlVideoRef.current) {
      htmlVideoRef.current.playbackRate = playbackRate;
    }
  }, [mode, playbackRate]);

  const seekToSec = (sec: number) => {
    const clamped = Math.max(0, Math.min(scenario.video.durationSec, sec));
    setCurrentSec(clamped);
    if (mode === "remotion" && remotionRef.current) {
      remotionRef.current.seekTo(Math.floor(clamped * COMM_VIDEO_FPS));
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

  const transcriptRows = useMemo(
    () =>
      cuesHi.map((c, i) => ({
        id: c.id,
        startSec: c.startSec,
        endSec: c.endSec,
        hi: c.text,
        ro: cuesRo[i]?.text ?? "",
        vi: cuesVi[i]?.text ?? "",
      })),
    [cuesHi, cuesRo, cuesVi]
  );

  const inputProps = useMemo(
    () => ({
      scenario,
      showDevanagari,
      showRoman,
      showVietnamese,
      useStaticFile: false,
    }),
    [scenario, showDevanagari, showRoman, showVietnamese]
  );

  return (
    <div className="space-y-4">
      <div className="flex flex-wrap items-center justify-between gap-3 border-b border-[#d4d4d8] pb-3">
        <div className="flex items-center gap-1.5">
          <button
            type="button"
            onClick={() => setMode("remotion")}
            className={`px-3 py-1.5 text-xs font-mono-academic uppercase tracking-wider border flex items-center gap-1.5 min-h-[38px] cursor-pointer ${
              mode === "remotion"
                ? "bg-[#111111] text-white border-[#111111]"
                : "bg-white text-[#111111] border-[#d4d4d8]"
            }`}
          >
            <Film className="w-3.5 h-3.5" />
            <span>Remotion Khẩu Hình Trực Tiếp</span>
          </button>
          {mp4Available && (
            <button
              type="button"
              onClick={() => setMode("mp4")}
              className={`px-3 py-1.5 text-xs font-mono-academic uppercase tracking-wider border flex items-center gap-1.5 min-h-[38px] cursor-pointer ${
                mode === "mp4"
                  ? "bg-[#111111] text-white border-[#111111]"
                  : "bg-white text-[#111111] border-[#d4d4d8]"
              }`}
            >
              <Film className="w-3.5 h-3.5" />
              <span>MP4 1080p</span>
            </button>
          )}
        </div>

        <div className="flex flex-wrap items-center gap-1.5">
          <span className="text-[11px] font-mono-academic uppercase text-[#52525b] flex items-center gap-1 mr-1">
            <Subtitles className="w-3.5 h-3.5" /> Phụ đề:
          </span>
          {(
            [
              ["Devanagari", showDevanagari, () => setShowDevanagari((v) => !v)],
              ["Latinh", showRoman, () => setShowRoman((v) => !v)],
              ["Tiếng Việt", showVietnamese, () => setShowVietnamese((v) => !v)],
            ] as const
          ).map(([lbl, on, toggle]) => (
            <button
              key={lbl}
              type="button"
              onClick={toggle}
              className={`px-2.5 py-1 text-xs font-mono-academic border min-h-[34px] cursor-pointer ${
                on
                  ? "bg-[#111111] text-white border-[#111111]"
                  : "bg-white text-[#52525b] border-[#d4d4d8]"
              }`}
            >
              {lbl}
            </button>
          ))}
        </div>
      </div>

      {/* Video Stage */}
      <div className="border-2 border-[#111111] bg-[#111111] overflow-hidden">
        {mode === "remotion" ? (
          <div className="w-full aspect-video bg-white">
            <Player
              ref={remotionRef}
              component={CommunicationVideo}
              inputProps={inputProps}
              durationInFrames={COMM_VIDEO_DURATION_FRAMES}
              compositionWidth={1920}
              compositionHeight={1080}
              fps={COMM_VIDEO_FPS}
              playbackRate={playbackRate}
              controls
              style={{ width: "100%", height: "100%" }}
              acknowledgeRemotionLicense
            />
          </div>
        ) : (
          <div className="w-full aspect-video bg-black">
            <video
              ref={htmlVideoRef}
              src={scenario.video.url}
              controls
              className="w-full h-full"
              onTimeUpdate={(e) => setCurrentSec(e.currentTarget.currentTime)}
              onPlay={() => setIsPlaying(true)}
              onPause={() => setIsPlaying(false)}
            />
          </div>
        )}

        {(showDevanagari || showRoman || showVietnamese) && (
          <div className="bg-[#111111] text-white px-5 py-3 border-t border-[#3f3f46] min-h-[82px] flex flex-col justify-center gap-0.5">
            {showDevanagari && (
              <p className="font-devanagari text-xl sm:text-2xl text-white">
                {activeHi?.text ?? scenario.hindiTitle}
              </p>
            )}
            {showRoman && (
              <p className="font-mono-academic text-xs sm:text-sm text-[#d4d4d8]">
                {activeRo?.text ?? scenario.title}
              </p>
            )}
            {showVietnamese && (
              <p className="text-xs sm:text-sm text-[#a1a1aa]">
                {activeVi?.text ?? scenario.summary}
              </p>
            )}
          </div>
        )}
      </div>

      {/* Transport */}
      <div className="flex flex-wrap items-center justify-between gap-3 bg-[#fafafa] border border-[#d4d4d8] px-4 py-2.5">
        <div className="flex items-center gap-2">
          <button
            type="button"
            onClick={togglePlay}
            className="btn-ink px-3.5 py-1.5 text-xs font-mono-academic uppercase tracking-wider flex items-center gap-1.5 min-h-[38px] cursor-pointer"
          >
            {isPlaying ? <Pause className="w-3.5 h-3.5" /> : <Play className="w-3.5 h-3.5" />}
            <span>{isPlaying ? "Tạm dừng" : "Phát video tình huống"}</span>
          </button>
          <button
            type="button"
            onClick={() => seekToSec(0)}
            className="btn-outline-ink px-2.5 py-1.5 text-xs font-mono-academic min-h-[38px] cursor-pointer"
          >
            <RotateCcw className="w-3.5 h-3.5" />
          </button>
          <span className="font-mono-academic text-xs text-[#3f3f46]">
            {fmt(currentSec)} / {fmt(scenario.video.durationSec)}
          </span>
        </div>

        <div className="flex items-center gap-1">
          <span className="text-[11px] font-mono-academic uppercase text-[#52525b] mr-1">Tốc độ:</span>
          {([0.75, 1, 1.25] as const).map((r) => (
            <button
              key={r}
              type="button"
              onClick={() => setPlaybackRate(r)}
              className={`px-2 py-1 text-xs font-mono-academic border min-h-[34px] cursor-pointer ${
                playbackRate === r
                  ? "bg-[#111111] text-white border-[#111111]"
                  : "bg-white text-[#111111] border-[#d4d4d8]"
              }`}
            >
              {r}x
            </button>
          ))}
        </div>
      </div>

      {/* Clickable Transcript */}
      {transcriptRows.length > 0 && (
        <div className="border border-[#d4d4d8] bg-white">
          <div className="px-4 py-2.5 border-b border-[#d4d4d8] bg-[#fafafa] flex items-center justify-between">
            <h4 className="font-mono-academic text-xs uppercase tracking-wider font-semibold">
              Phụ đề tương tác 3 lớp (Nhấp để tua đúng câu)
            </h4>
            <span className="font-mono-academic text-[11px] text-[#52525b]">
              {transcriptRows.length} câu
            </span>
          </div>
          <div className="max-h-56 overflow-y-auto divide-y divide-[#e4e4e7]">
            {transcriptRows.map((row) => {
              const active = currentSec >= row.startSec && currentSec <= row.endSec;
              return (
                <button
                  key={row.id}
                  type="button"
                  onClick={() => seekToSec(row.startSec + 0.05)}
                  className={`w-full text-left px-4 py-2.5 flex items-start gap-4 cursor-pointer ${
                    active ? "bg-[#111111] text-white" : "hover:bg-[#fafafa] text-[#111111]"
                  }`}
                >
                  <span className="font-mono-academic text-xs shrink-0 pt-1 opacity-75">
                    {fmt(row.startSec)}
                  </span>
                  <div className="flex-1 space-y-0.5">
                    {showDevanagari && <p className="font-devanagari text-lg">{row.hi}</p>}
                    {showRoman && <p className="font-mono-academic text-xs opacity-80">{row.ro}</p>}
                    {showVietnamese && <p className="text-xs opacity-85">{row.vi}</p>}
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

