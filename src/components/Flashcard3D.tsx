import React, { useEffect } from "react";
import { RotateCw, Volume2 } from "lucide-react";
import type { SrsState, VocabCard } from "../types/curriculum";
import { previewIntervalLabel } from "../lib/sm2";
import { playAudioFile } from "../lib/audio";

interface Props {
  card: VocabCard;
  srsState: SrsState | undefined;
  flipped: boolean;
  hideFrontRoman: boolean;
  onFlip: () => void;
  onRate: (quality: 1 | 2 | 3 | 4) => void;
}

export const Flashcard3D: React.FC<Props> = ({
  card,
  srsState,
  flipped,
  hideFrontRoman,
  onFlip,
  onRate,
}) => {
  // Keyboard shortcuts: Space (flip), 1-4 (rate when flipped)
  useEffect(() => {
    const onKeyDown = (e: KeyboardEvent) => {
      if (
        e.target instanceof HTMLInputElement ||
        e.target instanceof HTMLTextAreaElement ||
        e.target instanceof HTMLSelectElement
      ) {
        return;
      }
      if (e.code === "Space") {
        e.preventDefault();
        onFlip();
      } else if (flipped && ["1", "2", "3", "4"].includes(e.key)) {
        e.preventDefault();
        onRate(Number(e.key) as 1 | 2 | 3 | 4);
      }
    };
    window.addEventListener("keydown", onKeyDown);
    return () => window.removeEventListener("keydown", onKeyDown);
  }, [flipped, onFlip, onRate]);

  return (
    <div className="space-y-5">
      {/* Archival Library Index Card */}
      <div
        onClick={onFlip}
        role="button"
        tabIndex={0}
        onKeyDown={(e) => {
          if (e.key === "Enter") onFlip();
        }}
        className="border-2 border-[#111111] bg-white min-h-[340px] flex flex-col justify-between cursor-pointer select-none transition-transform duration-150 active:scale-[0.995]"
      >
        {/* Top Metadata Bar */}
        <div className="px-6 py-3 border-b border-[#111111] bg-[#fafafa] flex flex-wrap items-center justify-between gap-2">
          <div className="flex items-center gap-2 font-mono-academic text-[11px] uppercase tracking-wider text-[#52525b]">
            <span>CHẶNG {card.phase}</span>
            <span>·</span>
            <span>{card.category}</span>
            <span>·</span>
            <span>{card.partOfSpeech}</span>
          </div>

          <div className="flex items-center gap-1.5">
            {card.gender === "m" && (
              <span className="font-mono-academic text-[11px] uppercase tracking-wider px-2 py-0.5 border border-[#111111] bg-white text-[#111111] font-semibold">
                [m.] Giống đực
              </span>
            )}
            {card.gender === "f" && (
              <span className="font-mono-academic text-[11px] uppercase tracking-wider px-2 py-0.5 border border-[#111111] bg-[#111111] text-white font-semibold">
                [f.] Giống cái
              </span>
            )}
            {card.takesNe && (
              <span
                className="font-mono-academic text-[11px] uppercase tracking-wider px-2 py-0.5 border border-[#111111] bg-[#f4f4f5] text-[#111111]"
                title="Ngoại động từ lấy tiểu từ ने ở thì quá khứ hoàn thành (chuẩn UT Austin / Rupert Snell)"
              >
                [N] Lấy ने
              </span>
            )}
            {card.takesKo && (
              <span
                className="font-mono-academic text-[11px] uppercase tracking-wider px-2 py-0.5 border border-[#111111] bg-white text-[#111111]"
                title="Vị ngữ trải nghiệm dùng chủ ngữ mang giới từ को"
              >
                [K] Chủ ngữ को
              </span>
            )}
            {card.isIntransitive && (
              <span
                className="font-mono-academic text-[11px] uppercase tracking-wider px-2 py-0.5 border border-[#71717a] bg-white text-[#52525b]"
                title="Nội động từ — không dùng tiểu từ ने ở thì quá khứ"
              >
                [I] Nội động từ
              </span>
            )}
          </div>
        </div>

        {/* Center Card Content */}
        <div className="px-6 sm:px-10 py-10 flex-1 flex flex-col items-center justify-center text-center">
          <p className="font-devanagari text-6xl sm:text-7xl font-bold text-[#0a0a0a] leading-tight">
            {card.hi}
          </p>

          {(!hideFrontRoman || flipped) && (
            <p className="font-mono-academic text-lg text-[#52525b] mt-3">{card.ro}</p>
          )}

          <button
            type="button"
            onClick={(e) => {
              e.stopPropagation();
              playAudioFile(card.audioUrl);
            }}
            className="mt-5 btn-outline-ink px-4 py-2 text-xs font-mono-academic uppercase tracking-wider inline-flex items-center gap-2 min-h-[40px] cursor-pointer"
          >
            <Volume2 className="w-4 h-4" />
            <span>Phát âm bản xứ</span>
          </button>

          {/* Back of Card */}
          {flipped && (
            <div className="w-full mt-8 pt-6 border-t-2 border-[#111111] space-y-4">
              <p className="font-serif-academic text-2xl sm:text-3xl font-semibold text-[#111111]">
                {card.vi}
              </p>

              {(card.hindiVariant || card.urduVariant) && (
                <div className="inline-flex flex-wrap items-center justify-center gap-2 border border-[#111111] bg-[#fafafa] px-3 py-1.5 text-xs font-mono-academic">
                  {card.hindiVariant && (
                    <span>
                      Từ cặp Hindi (Sanskrit):{" "}
                      <strong className="font-devanagari text-base">{card.hindiVariant}</strong>
                    </span>
                  )}
                  {card.urduVariant && (
                    <span>
                      Từ cặp Urdu (Ba Tư–Ả Rập):{" "}
                      <strong className="font-devanagari text-base">{card.urduVariant}</strong>
                    </span>
                  )}
                </div>
              )}

              <div className="bg-[#fafafa] border border-[#d4d4d8] p-4 text-left max-w-xl mx-auto">
                <div className="flex items-start justify-between gap-3">
                  <div className="space-y-1">
                    <p className="font-mono-academic text-[10px] uppercase tracking-widest text-[#52525b]">
                      CÂU VÍ DỤ NGỮ CẢNH
                    </p>
                    <p className="font-devanagari text-xl font-medium text-[#111111]">
                      {card.exampleHi}
                    </p>
                    <p className="font-mono-academic text-xs text-[#52525b]">
                      {card.exampleRo}
                    </p>
                    <p className="text-sm text-[#27272a]">{card.exampleVi}</p>
                  </div>
                  <button
                    type="button"
                    onClick={(e) => {
                      e.stopPropagation();
                      playAudioFile(card.exampleAudioUrl);
                    }}
                    className="btn-outline-ink p-2.5 shrink-0 min-w-[40px] min-h-[40px] flex items-center justify-center cursor-pointer"
                    title="Nghe câu ví dụ"
                  >
                    <Volume2 className="w-4 h-4" />
                  </button>
                </div>
              </div>
            </div>
          )}
        </div>

        {/* Footer Cue */}
        <div className="px-6 py-2.5 border-t border-[#e4e4e7] bg-[#fafafa] flex items-center justify-between text-[11px] font-mono-academic text-[#52525b]">
          <span>
            SM-2 · Ôn: {srsState?.repetitions ?? 0} lần · EF:{" "}
            {(srsState?.easeFactor ?? 2.5).toFixed(2)}
          </span>
          <span className="inline-flex items-center gap-1">
            <RotateCw className="w-3 h-3" />
            {flipped ? "Phím 1–4 để chấm điểm" : "Nhấp thẻ hoặc nhấn Space để lật"}
          </span>
        </div>
      </div>

      {/* SM-2 Rating Controls */}
      {!flipped ? (
        <button
          type="button"
          onClick={onFlip}
          className="w-full btn-ink py-3.5 text-xs font-mono-academic uppercase tracking-widest min-h-[48px] cursor-pointer"
        >
          Hiện nghĩa tiếng Việt &amp; Câu ví dụ (Phím Space)
        </button>
      ) : (
        <div className="grid grid-cols-2 sm:grid-cols-4 gap-2.5">
          {(
            [
              { q: 1 as const, label: "Quên", key: "1" },
              { q: 2 as const, label: "Khó", key: "2" },
              { q: 3 as const, label: "Tốt", key: "3" },
              { q: 4 as const, label: "Dễ", key: "4" },
            ] as const
          ).map((btn) => (
            <button
              key={btn.q}
              type="button"
              onClick={() => onRate(btn.q)}
              className={`py-3 px-3 border border-[#111111] text-center cursor-pointer transition-colors min-h-[56px] ${
                btn.q === 3
                  ? "bg-[#111111] text-white hover:bg-[#27272a]"
                  : "bg-white text-[#111111] hover:bg-[#111111] hover:text-white"
              }`}
            >
              <div className="font-mono-academic text-xs uppercase tracking-wider font-semibold">
                [{btn.key}] {btn.label}
              </div>
              <div className="font-mono-academic text-[11px] opacity-75 mt-0.5">
                {previewIntervalLabel(srsState, card.id, btn.q)}
              </div>
            </button>
          ))}
        </div>
      )}
    </div>
  );
};

