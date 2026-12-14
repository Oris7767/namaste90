import React, { useCallback, useEffect, useRef, useState } from "react";
import { Link } from "react-router-dom";
import {
  Check,
  Pause,
  Play,
  RotateCcw,
  SkipForward,
  Volume2,
  VolumeX,
} from "lucide-react";
import { useProgress } from "../context/ProgressContext";

interface StudyBlock {
  id: number;
  numeral: string;
  title: string;
  durationSec: number;
  description: string;
  route: string;
  routeLabel: string;
}

const BLOCKS: StudyBlock[] = [
  {
    id: 0,
    numeral: "I",
    title: "Chữ viết Devanagari & Ngữ âm",
    durationSec: 15 * 60,
    description: "Tập viết tay 5–8 ký tự mới trên bảng Canvas và luyện phân biệt 1 cặp âm bật hơi / uốn lưỡi.",
    route: "/devanagari",
    routeLabel: "Mở Phòng Devanagari",
  },
  {
    id: 1,
    numeral: "II",
    title: "Bài giảng Video & Ngữ pháp",
    durationSec: 20 * 60,
    description: "Xem video bài giảng Remotion, ghi nhớ công thức trọng tâm và giải trọn bộ 5 bài tập biến cách.",
    route: "/lessons",
    routeLabel: "Mở Phòng học 24 bài",
  },
  {
    id: 2,
    numeral: "III",
    title: "Nghe bản xứ & Shadowing",
    durationSec: 15 * 60,
    description: "Phát track Shadowing tự động, nhại lại theo đúng nhịp nghỉ 0.75x → 1.0x và ghi âm đối chiếu.",
    route: "/speaking",
    routeLabel: "Mở Phòng thu âm",
  },
  {
    id: 3,
    numeral: "IV",
    title: "Ôn tập Flashcard SM-2",
    durationSec: 10 * 60,
    description: "Xử lý toàn bộ thẻ từ vựng đến hạn hôm nay, chú ý nhãn giống [m.]/[f.] và động từ [N].",
    route: "/flashcards",
    routeLabel: "Mở Thẻ SM-2",
  },
];

function playAcademicChime() {
  try {
    const AudioCtx =
      window.AudioContext || (window as unknown as { webkitAudioContext: typeof AudioContext }).webkitAudioContext;
    const ctx = new AudioCtx();
    const freqs = [523.25, 659.25, 783.99];
    freqs.forEach((f, idx) => {
      const osc = ctx.createOscillator();
      const gain = ctx.createGain();
      osc.type = "sine";
      osc.frequency.value = f;
      const start = ctx.currentTime + idx * 0.14;
      gain.gain.setValueAtTime(0.001, start);
      gain.gain.exponentialRampToValueAtTime(0.14, start + 0.03);
      gain.gain.exponentialRampToValueAtTime(0.001, start + 0.7);
      osc.connect(gain);
      gain.connect(ctx.destination);
      osc.start(start);
      osc.stop(start + 0.75);
    });
  } catch {
    // Web Audio API unavailable
  }
}

function formatClock(sec: number): string {
  const m = Math.floor(sec / 60);
  const s = sec % 60;
  return `${String(m).padStart(2, "0")}:${String(s).padStart(2, "0")}`;
}

export const TimerPage: React.FC = () => {
  const { markNextDayComplete, progress } = useProgress();
  const [blockIdx, setBlockIdx] = useState(0);
  const [secondsLeft, setSecondsLeft] = useState(BLOCKS[0].durationSec);
  const [running, setRunning] = useState(false);
  const [muted, setMuted] = useState(false);
  const [doneBlocks, setDoneBlocks] = useState<number[]>([]);
  const [committedDay, setCommittedDay] = useState<number | null>(null);
  const mutedRef = useRef(muted);
  mutedRef.current = muted;

  const currentBlock = BLOCKS[blockIdx];

  const advanceBlock = useCallback(() => {
    setDoneBlocks((prev) => (prev.includes(blockIdx) ? prev : [...prev, blockIdx]));
    if (!mutedRef.current) playAcademicChime();

    if (blockIdx < BLOCKS.length - 1) {
      const next = blockIdx + 1;
      setBlockIdx(next);
      setSecondsLeft(BLOCKS[next].durationSec);
    } else {
      setRunning(false);
    }
  }, [blockIdx]);

  useEffect(() => {
    if (!running) return;
    const id = window.setInterval(() => {
      setSecondsLeft((prev) => {
        if (prev <= 1) {
          advanceBlock();
          return 0;
        }
        return prev - 1;
      });
    }, 1000);
    return () => window.clearInterval(id);
  }, [running, advanceBlock]);

  const selectBlock = (idx: number) => {
    setRunning(false);
    setBlockIdx(idx);
    setSecondsLeft(BLOCKS[idx].durationSec);
  };

  const handleCommitSession = () => {
    const added = markNextDayComplete(60);
    setCommittedDay(added);
    if (!muted) playAcademicChime();
  };

  // SVG Ring math
  const radius = 122;
  const circumference = 2 * Math.PI * radius;
  const ratio = secondsLeft / currentBlock.durationSec;
  const dashOffset = circumference * (1 - ratio);

  return (
    <div className="space-y-8">
      <header className="border-b-2 border-[#111111] pb-5 flex flex-wrap items-end justify-between gap-4">
        <div>
          <p className="font-mono-academic text-xs uppercase tracking-[0.16em] text-[#52525b]">
            NHỊP HỌC KỶ LUẬT 60 PHÚT · 4 KHUNG THỜI GIAN CỐ ĐỊNH
          </p>
          <h1 className="font-serif-academic text-3xl sm:text-4xl font-bold mt-1">
            Đồng Hồ Học Thuật 60 Phút (15 · 20 · 15 · 10)
          </h1>
        </div>
        <button
          type="button"
          onClick={() => setMuted((m) => !m)}
          className="btn-outline-ink px-3.5 py-2 text-xs font-mono-academic uppercase tracking-wider inline-flex items-center gap-2 min-h-[40px] cursor-pointer"
        >
          {muted ? <VolumeX className="w-4 h-4" /> : <Volume2 className="w-4 h-4" />}
          <span>{muted ? "Chuông: Tắt" : "Chuông: Bật"}</span>
        </button>
      </header>

      <div className="grid grid-cols-1 lg:grid-cols-12 gap-8 items-start">
        {/* Left: SVG Academic Chronometer */}
        <div className="lg:col-span-6 border-2 border-[#111111] bg-white p-6 sm:p-8 flex flex-col items-center">
          <span className="font-mono-academic text-xs uppercase tracking-widest text-[#52525b]">
            KHUNG {currentBlock.numeral} / IV · {currentBlock.durationSec / 60} PHÚT
          </span>
          <h2 className="font-serif-academic text-2xl font-bold text-center mt-1">
            {currentBlock.title}
          </h2>

          {/* Monochrome SVG Dial */}
          <div className="relative w-[280px] h-[280px] my-6 flex items-center justify-center">
            <svg className="w-full h-full -rotate-90" viewBox="0 0 280 280">
              <circle
                cx="140"
                cy="140"
                r={radius}
                fill="none"
                stroke="#e4e4e7"
                strokeWidth="4"
              />
              <circle
                cx="140"
                cy="140"
                r={radius}
                fill="none"
                stroke="#111111"
                strokeWidth="6"
                strokeDasharray={circumference}
                strokeDashoffset={dashOffset}
                className="transition-[stroke-dashoffset] duration-300 ease-linear"
              />
            </svg>
            <div className="absolute inset-0 flex flex-col items-center justify-center text-center">
              <span className="font-mono-academic text-6xl font-semibold tracking-tight text-[#111111]">
                {formatClock(secondsLeft)}
              </span>
              <span className="font-mono-academic text-[11px] uppercase tracking-widest text-[#71717a] mt-2">
                {running ? "ĐANG TẬP TRUNG" : "TẠM DỪNG"}
              </span>
            </div>
          </div>

          <p className="text-sm text-[#3f3f46] text-center max-w-md mb-6 leading-relaxed">
            {currentBlock.description}
          </p>

          {/* Controls */}
          <div className="flex flex-wrap items-center justify-center gap-2.5 w-full">
            <button
              type="button"
              onClick={() => setRunning((r) => !r)}
              className="btn-ink px-6 py-3 text-xs font-mono-academic uppercase tracking-wider inline-flex items-center gap-2 min-h-[46px] cursor-pointer"
            >
              {running ? <Pause className="w-4 h-4" /> : <Play className="w-4 h-4" />}
              <span>{running ? "Tạm dừng" : "Bắt đầu khung"}</span>
            </button>

            <button
              type="button"
              onClick={advanceBlock}
              className="btn-outline-ink px-4 py-3 text-xs font-mono-academic uppercase tracking-wider inline-flex items-center gap-1.5 min-h-[46px] cursor-pointer"
            >
              <SkipForward className="w-4 h-4" />
              <span>Xong khung</span>
            </button>

            <button
              type="button"
              onClick={() => {
                setRunning(false);
                setSecondsLeft(currentBlock.durationSec);
              }}
              className="btn-outline-ink px-3.5 py-3 text-xs font-mono-academic min-h-[46px] inline-flex items-center gap-1 cursor-pointer"
              title="Đặt lại khung hiện tại"
            >
              <RotateCcw className="w-4 h-4" />
            </button>
          </div>
        </div>

        {/* Right: 4-Block Schedule & Commit Day */}
        <div className="lg:col-span-6 space-y-5">
          <div className="border border-[#111111] bg-white divide-y divide-[#d4d4d8]">
            {BLOCKS.map((b) => {
              const isCurrent = b.id === blockIdx;
              const isDone = doneBlocks.includes(b.id);
              return (
                <div
                  key={b.id}
                  onClick={() => selectBlock(b.id)}
                  className={`p-4 sm:p-5 flex items-start justify-between gap-4 cursor-pointer transition-colors ${
                    isCurrent ? "bg-[#111111] text-white" : "bg-white hover:bg-[#fafafa]"
                  }`}
                >
                  <div className="flex items-start gap-3">
                    <span
                      className={`w-7 h-7 shrink-0 border flex items-center justify-center font-mono-academic text-xs mt-0.5 ${
                        isCurrent
                          ? "border-white text-white"
                          : isDone
                          ? "bg-[#111111] text-white border-[#111111]"
                          : "border-[#111111] text-[#111111]"
                      }`}
                    >
                      {isDone ? <Check className="w-4 h-4" /> : b.numeral}
                    </span>
                    <div>
                      <p className="font-serif-academic text-lg font-semibold leading-snug">
                        {b.title}
                      </p>
                      <p
                        className={`text-xs mt-1 ${
                          isCurrent ? "text-[#d4d4d8]" : "text-[#52525b]"
                        }`}
                      >
                        {b.description}
                      </p>
                      <Link
                        to={b.route}
                        onClick={(e) => e.stopPropagation()}
                        className={`inline-block mt-2 font-mono-academic text-[11px] uppercase tracking-wider underline ${
                          isCurrent ? "text-white" : "text-[#111111]"
                        }`}
                      >
                        {b.routeLabel} →
                      </Link>
                    </div>
                  </div>
                  <span className="font-mono-academic text-sm font-semibold shrink-0">
                    {b.durationSec / 60}p
                  </span>
                </div>
              );
            })}
          </div>

          {/* Commit Study Day Box */}
          <div className="border-2 border-[#111111] bg-[#fafafa] p-5 space-y-3">
            <p className="font-mono-academic text-[11px] uppercase tracking-widest text-[#52525b]">
              HOÀN TẤT BUỔI HỌC HÔM NAY · ĐÃ ĐẠT {progress.completedDays.length}/90 NGÀY
            </p>
            <p className="text-sm text-[#3f3f46]">
              Khi hoàn thành đủ 4 khung (hoặc kết thúc buổi học tập trung hôm nay), nhấn nút bên dưới
              để tự động ghi nhận +1 ngày trên Lưới kỷ luật 90 ngày.
            </p>
            <button
              type="button"
              onClick={handleCommitSession}
              className="btn-ink w-full py-3.5 text-xs font-mono-academic uppercase tracking-widest min-h-[48px] cursor-pointer"
            >
              Chốt buổi học hôm nay (+1 ngày trên Lưới 90 ngày)
            </button>
            {committedDay !== null && (
              <p className="font-mono-academic text-xs text-[#111111] border-t border-[#d4d4d8] pt-2">
                Đã chốt thành công Ngày {committedDay}/90. Tiếp tục giữ vững nhịp độ ngày mai.
              </p>
            )}
          </div>
        </div>
      </div>
    </div>
  );
};

