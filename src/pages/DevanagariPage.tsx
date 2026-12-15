import React, { useMemo, useState } from "react";
import { Check, Volume2, X } from "lucide-react";
import { DEVANAGARI } from "../lib/data";
import { playAudioFile } from "../lib/audio";
import { WritingCanvas } from "../components/WritingCanvas";
import { getArticulationForChar } from "../lib/hindiPhonetics";
import { ArticulatoryDiagram } from "../remotion/ArticulatoryDiagram";
import type { DevanagariConsonant } from "../types/curriculum";
import { readJsonStorage, writeJsonStorage } from "../lib/storage";

const DEVANAGARI_QUIZ_KEY = "namaste90_devanagari_quiz_v1";

type LabTab = "vowels" | "consonants" | "nukta" | "quiz";

const CONSONANT_GROUPS: {
  key: DevanagariConsonant["group"];
  label: string;
  desc: string;
}[] = [
    { key: "velar", label: "I. Hàng Vòm mềm (Velar)", desc: "Cuống lưỡi chạm ngạc mềm" },
    { key: "palatal", label: "II. Hàng Ngạc cứng (Palatal)", desc: "Mặt lưỡi chạm vòm cứng" },
    { key: "retroflex", label: "III. Hàng Uốn lưỡi (Retroflex)", desc: "Đầu lưỡi uốn ngược chạm vòm cứng" },
    { key: "dental", label: "IV. Hàng Răng (Dental)", desc: "Đầu lưỡi chạm mặt sau răng cửa trên" },
    { key: "labial", label: "V. Hàng Môi (Labial)", desc: "Khép hai môi tạo âm tắc" },
    { key: "semivowel", label: "VI. Bán nguyên âm (Antahstha)", desc: "Âm trượt & âm lỏng" },
    { key: "sibilant", label: "VII. Âm xát & Hơi thở (Ushman)", desc: "Luồng hơi xát & âm h hữu thanh" },
  ];

export const DevanagariPage: React.FC = () => {
  const [activeTab, setActiveTab] = useState<LabTab>("vowels");
  const [selected, setSelected] = useState<{
    char: string;
    roman: string;
    ipa: string;
    strokeNotes: string;
    audioUrl: string;
    viHint: string;
    example: string;
  }>({
    char: DEVANAGARI.vowels[0].char,
    roman: DEVANAGARI.vowels[0].roman,
    ipa: DEVANAGARI.vowels[0].ipa,
    strokeNotes: DEVANAGARI.vowels[0].strokeNotes,
    audioUrl: DEVANAGARI.vowels[0].audioUrl,
    viHint: DEVANAGARI.vowels[0].viHint,
    example: `${DEVANAGARI.vowels[0].exampleWord} (${DEVANAGARI.vowels[0].exampleRoman}) — ${DEVANAGARI.vowels[0].exampleVi}`,
  });

  // Minimal-pair listening quiz state (persisted score)
  const [quizIdx, setQuizIdx] = useState(0);
  const [quizTarget, setQuizTarget] = useState<"a" | "b">("a");
  const [quizPicked, setQuizPicked] = useState<"a" | "b" | null>(null);
  const [quizScore, setQuizScore] = useState<{ right: number; total: number }>(() =>
    readJsonStorage(DEVANAGARI_QUIZ_KEY, { right: 0, total: 0 })
  );

  const currentPair = DEVANAGARI.minimalPairs[quizIdx];

  const groupedConsonants = useMemo(() => {
    return CONSONANT_GROUPS.map((g) => ({
      ...g,
      items: DEVANAGARI.consonants.filter((c) => c.group === g.key),
    }));
  }, []);

  const nextQuizItem = () => {
    const nextIdx = (quizIdx + 1) % DEVANAGARI.minimalPairs.length;
    setQuizIdx(nextIdx);
    setQuizTarget(Math.random() > 0.5 ? "a" : "b");
    setQuizPicked(null);
  };

  const handleQuizPick = (side: "a" | "b") => {
    if (quizPicked) return;
    setQuizPicked(side);
    setQuizScore((prev) => {
      const next = {
        right: prev.right + (side === quizTarget ? 1 : 0),
        total: prev.total + 1,
      };
      writeJsonStorage(DEVANAGARI_QUIZ_KEY, next);
      return next;
    });
  };

  return (
    <div className="space-y-8">
      {/* Header */}
      <header className="border-b-2 border-[#111111] pb-5 space-y-2">
        <p className="font-mono-academic text-xs uppercase tracking-[0.16em] text-[#52525b]">
          PHÒNG THÍ NGHIỆM CHỮ VIẾT &amp; NGỮ ÂM HỌC · 46 KÝ TỰ CHUẨN PĀṆINI
        </p>
        <h1 className="font-serif-academic text-3xl sm:text-4xl font-bold">
          Hệ Thống Chữ Devanagari &amp; Bảng Tập Viết Tay
        </h1>
        <p className="text-sm text-[#3f3f46] max-w-3xl">
          Nhấp vào bất kỳ chữ cái nào để nghe phát âm chuẩn bản xứ, xem hoạt họa hướng dẫn thứ tự
          từng nét viết và thực hành tô tay ngay trên bảng bên phải. Các phụ âm <strong>Bật hơi (ASP.)</strong> và{" "}
          <strong>Uốn lưỡi (RETRO.)</strong> được đánh dấu rõ ràng theo ma trận cấu âm cổ điển.
        </p>
      </header>

      {/* Tabs */}
      <div className="flex flex-wrap border border-[#111111] bg-white">
        {(
          [
            { id: "vowels", label: "I. Nguyên âm & Matra (13)" },
            { id: "consonants", label: "II. Phụ âm theo vị trí lưỡi (33)" },
            { id: "nukta", label: "III. Nukta (7) & Phụ âm ghép (8)" },
            { id: "quiz", label: "IV. Luyện nghe cặp âm tối thiểu" },
          ] as const
        ).map((t) => (
          <button
            key={t.id}
            type="button"
            onClick={() => setActiveTab(t.id)}
            className={`flex-1 min-w-[180px] px-4 py-3 text-xs font-mono-academic uppercase tracking-wider border-r last:border-r-0 border-b lg:border-b-0 border-[#111111] min-h-[44px] cursor-pointer ${activeTab === t.id
              ? "bg-[#111111] text-white font-semibold"
              : "bg-white text-[#111111] hover:bg-[#fafafa]"
              }`}
          >
            {t.label}
          </button>
        ))}
      </div>

      {/* Main 2-Column Workspace */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-8 items-start">
        {/* Left: Matrix / Tables */}
        <div className="lg:col-span-7 space-y-6">
          {activeTab === "vowels" && (
            <div className="grid grid-cols-2 sm:grid-cols-3 gap-3">
              {DEVANAGARI.vowels.map((v) => {
                const isSel = selected.char === v.char;
                return (
                  <button
                    key={v.id}
                    type="button"
                    onClick={() => {
                      setSelected({
                        char: v.char,
                        roman: v.roman,
                        ipa: v.ipa,
                        strokeNotes: v.strokeNotes,
                        audioUrl: v.audioUrl,
                        viHint: v.viHint,
                        example: `${v.exampleWord} (${v.exampleRoman}) — ${v.exampleVi}`,
                      });
                      playAudioFile(v.audioUrl);
                    }}
                    className={`p-4 border text-left transition-colors cursor-pointer ${isSel
                      ? "bg-[#111111] text-white border-[#111111]"
                      : "bg-white text-[#111111] border-[#d4d4d8] hover:border-[#111111]"
                      }`}
                  >
                    <div className="flex items-start justify-between">
                      <span className="font-devanagari text-5xl font-bold leading-none">
                        {v.char}
                      </span>
                      <div className="text-right font-mono-academic text-xs">
                        <span className="block font-semibold">{v.roman}</span>
                        <span className={isSel ? "text-[#d4d4d8]" : "text-[#71717a]"}>
                          {v.ipa}
                        </span>
                      </div>
                    </div>

                    <div
                      className={`mt-3 pt-2 border-t flex items-center justify-between text-xs ${isSel ? "border-[#3f3f46] text-[#d4d4d8]" : "border-[#e4e4e7] text-[#3f3f46]"
                        }`}
                    >
                      <span>
                        Matra: <strong className="font-devanagari text-base">{v.matra}</strong>
                      </span>
                      <span>
                        Với क: <strong className="font-devanagari text-lg">{v.withKa}</strong>
                      </span>
                    </div>
                  </button>
                );
              })}
            </div>
          )}

          {activeTab === "consonants" && (
            <div className="space-y-6">
              {/* Monochrome Legend */}
              <div className="flex flex-wrap items-center gap-3 text-[11px] font-mono-academic border border-[#d4d4d8] bg-[#fafafa] px-4 py-2.5">
                <span className="uppercase text-[#52525b]">Chú giải ký hiệu:</span>
                <span className="px-1.5 py-0.5 bg-[#111111] text-white">ASP. = Bật hơi</span>
                <span className="px-1.5 py-0.5 border border-[#111111] bg-white text-[#111111]">
                  RETRO. = Uốn lưỡi
                </span>
                <span className="text-[#52525b]">[V] = Hữu thanh · [M] = Âm mũi</span>
              </div>

              {groupedConsonants.map((group) => (
                <div key={group.key} className="border border-[#111111] bg-white">
                  <div className="px-4 py-2.5 border-b border-[#111111] bg-[#fafafa] flex flex-wrap items-baseline justify-between gap-2">
                    <h3 className="font-serif-academic text-base font-bold">{group.label}</h3>
                    <span className="text-xs text-[#52525b]">{group.desc}</span>
                  </div>
                  <div className="grid grid-cols-5 divide-x divide-[#e4e4e7]">
                    {group.items.map((c) => {
                      const isSel = selected.char === c.char;
                      return (
                        <button
                          key={c.id}
                          type="button"
                          onClick={() => {
                            setSelected({
                              char: c.char,
                              roman: c.roman,
                              ipa: c.ipa,
                              strokeNotes: c.strokeNotes,
                              audioUrl: c.audioUrl,
                              viHint: c.viHint,
                              example: `${c.exampleWord} (${c.exampleRoman}) — ${c.exampleVi}`,
                            });
                            playAudioFile(c.audioUrl);
                          }}
                          className={`p-3 text-center transition-colors cursor-pointer flex flex-col items-center justify-between min-h-[112px] ${isSel
                            ? "bg-[#111111] text-white"
                            : "bg-white text-[#111111] hover:bg-[#fafafa]"
                            }`}
                        >
                          <span className="font-devanagari text-4xl font-bold leading-tight">
                            {c.char}
                          </span>
                          <span className="font-mono-academic text-xs mt-1">{c.roman}</span>
                          <div className="flex flex-wrap justify-center gap-1 mt-1.5">
                            {c.aspirated && (
                              <span
                                className={`text-[9px] font-mono-academic px-1 py-0.5 ${isSel
                                  ? "bg-white text-[#111111]"
                                  : "bg-[#111111] text-white"
                                  }`}
                              >
                                ASP.
                              </span>
                            )}
                            {c.retroflex && (
                              <span
                                className={`text-[9px] font-mono-academic px-1 py-0.5 border ${isSel ? "border-white text-white" : "border-[#111111] text-[#111111]"
                                  }`}
                              >
                                RETRO.
                              </span>
                            )}
                          </div>
                        </button>
                      );
                    })}
                  </div>
                </div>
              ))}
            </div>
          )}

          {activeTab === "nukta" && (
            <div className="space-y-6">
              {/* Nukta Table */}
              <div className="border border-[#111111] bg-white">
                <div className="px-4 py-3 border-b border-[#111111] bg-[#fafafa]">
                  <h3 className="font-serif-academic text-lg font-bold">
                    7 Phụ âm mang dấu chấm Nukta (़)
                  </h3>
                </div>
                <div className="divide-y divide-[#e4e4e7]">
                  {DEVANAGARI.nukta.map((n) => (
                    <div
                      key={n.id}
                      className="px-4 py-3 flex items-center justify-between gap-4 hover:bg-[#fafafa]"
                    >
                      <div className="flex items-center gap-4">
                        <span className="font-devanagari text-3xl text-[#71717a]">{n.base}</span>
                        <span className="font-mono-academic text-xs">→</span>
                        <span className="font-devanagari text-4xl font-bold">{n.dotted}</span>
                        <div>
                          <p className="font-mono-academic text-xs font-semibold">
                            {n.roman} · {n.ipa} ({n.origin})
                          </p>
                          <p className="text-sm text-[#3f3f46]">
                            <span className="font-devanagari text-lg font-medium text-[#111111]">
                              {n.exampleHi}
                            </span>{" "}
                            ({n.exampleRo}) — {n.exampleVi}
                          </p>
                        </div>
                      </div>
                      <button
                        type="button"
                        onClick={() => playAudioFile(n.audioUrl)}
                        className="btn-outline-ink p-2.5 min-w-[40px] min-h-[40px] flex items-center justify-center cursor-pointer"
                        title="Nghe từ mẫu"
                      >
                        <Volume2 className="w-4 h-4" />
                      </button>
                    </div>
                  ))}
                </div>
              </div>

              {/* Core Conjuncts */}
              <div className="border border-[#111111] bg-white">
                <div className="px-4 py-3 border-b border-[#111111] bg-[#fafafa]">
                  <h3 className="font-serif-academic text-lg font-bold">
                    8 Phụ âm ghép (Samyuktakshar) trọng yếu
                  </h3>
                </div>
                <div className="grid grid-cols-1 sm:grid-cols-2 divide-y sm:divide-y-0 sm:gap-px bg-[#e4e4e7]">
                  {DEVANAGARI.conjuncts.map((cj) => (
                    <div
                      key={cj.id}
                      className="bg-white p-4 flex items-center justify-between gap-3"
                    >
                      <div>
                        <p className="font-devanagari text-sm text-[#52525b]">{cj.formula} =</p>
                        <div className="flex items-baseline gap-2.5">
                          <span className="font-devanagari text-4xl font-bold">{cj.result}</span>
                          <span className="font-mono-academic text-xs text-[#52525b]">
                            ({cj.roman})
                          </span>
                        </div>
                        <p className="text-xs text-[#3f3f46] mt-1">
                          <span className="font-devanagari text-base font-medium text-[#111111]">
                            {cj.exampleHi}
                          </span>{" "}
                          — {cj.exampleVi}
                        </p>
                      </div>
                      <button
                        type="button"
                        onClick={() => playAudioFile(cj.audioUrl)}
                        className="btn-outline-ink p-2.5 min-w-[40px] min-h-[40px] flex items-center justify-center cursor-pointer"
                      >
                        <Volume2 className="w-4 h-4" />
                      </button>
                    </div>
                  ))}
                </div>
              </div>
            </div>
          )}

          {activeTab === "quiz" && (
            <div className="space-y-6">
              {/* Interactive Listening Discrimination Box */}
              <div className="border-2 border-[#111111] bg-white p-6 space-y-5">
                <div className="flex items-center justify-between border-b border-[#d4d4d8] pb-3">
                  <div>
                    <p className="font-mono-academic text-[11px] uppercase tracking-widest text-[#52525b]">
                      TRẮC NGHIỆM PHÂN BIỆT CẶP ÂM TỐI THIỂU · {currentPair.categoryVi}
                    </p>
                    <h3 className="font-serif-academic text-xl font-bold mt-0.5">
                      Cặp số {quizIdx + 1} / {DEVANAGARI.minimalPairs.length}
                    </h3>
                  </div>
                  <div className="font-mono-academic text-xs border border-[#111111] px-2.5 py-1">
                    Điểm: {quizScore.right}/{quizScore.total}
                  </div>
                </div>

                <div className="flex flex-wrap items-center gap-3">
                  <button
                    type="button"
                    onClick={() =>
                      playAudioFile(
                        quizTarget === "a" ? currentPair.a.audioUrl : currentPair.b.audioUrl
                      )
                    }
                    className="btn-ink px-5 py-3 text-xs font-mono-academic uppercase tracking-wider inline-flex items-center gap-2 min-h-[44px] cursor-pointer"
                  >
                    <Volume2 className="w-4 h-4" />
                    <span>Nghe âm thanh bí mật</span>
                  </button>
                  <span className="text-xs text-[#52525b]">
                    Nghe kỹ độ bật hơi / uốn lưỡi / trường độ rồi chọn một trong hai từ dưới đây:
                  </span>
                </div>

                <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
                  {(["a", "b"] as const).map((side) => {
                    const word = currentPair[side];
                    const isPicked = quizPicked === side;
                    const isCorrect = quizTarget === side;
                    let cls = "bg-white text-[#111111] border-[#111111] hover:bg-[#fafafa]";
                    if (quizPicked) {
                      if (isCorrect) cls = "bg-[#111111] text-white border-[#111111]";
                      else if (isPicked) cls = "bg-[#f4f4f5] text-[#52525b] border-[#111111] line-through";
                    }
                    return (
                      <button
                        key={side}
                        type="button"
                        disabled={Boolean(quizPicked)}
                        onClick={() => handleQuizPick(side)}
                        className={`p-5 border text-left cursor-pointer disabled:cursor-default ${cls}`}
                      >
                        <p className="font-devanagari text-4xl font-bold">{word.hi}</p>
                        <p className="font-mono-academic text-xs mt-1 opacity-80">{word.ro}</p>
                        <p className="text-sm mt-0.5">{word.vi}</p>
                      </button>
                    );
                  })}
                </div>

                {quizPicked && (
                  <div className="border-t border-[#111111] pt-4 space-y-3">
                    <div className="flex items-center justify-between flex-wrap gap-2">
                      <span className="font-mono-academic text-xs uppercase tracking-wider font-semibold inline-flex items-center gap-1.5">
                        {quizPicked === quizTarget ? (
                          <>
                            <Check className="w-4 h-4" /> Chính xác!
                          </>
                        ) : (
                          <>
                            <X className="w-4 h-4" /> Chưa đúng — Đáp án là{" "}
                            {currentPair[quizTarget].hi} ({currentPair[quizTarget].ro})
                          </>
                        )}
                      </span>
                      <div className="flex items-center gap-2">
                        <button
                          type="button"
                          onClick={() => playAudioFile(currentPair.a.audioUrl)}
                          className="btn-outline-ink px-2.5 py-1.5 text-xs font-mono-academic cursor-pointer"
                        >
                          Nghe {currentPair.a.hi}
                        </button>
                        <button
                          type="button"
                          onClick={() => playAudioFile(currentPair.b.audioUrl)}
                          className="btn-outline-ink px-2.5 py-1.5 text-xs font-mono-academic cursor-pointer"
                        >
                          Nghe {currentPair.b.hi}
                        </button>
                        <button
                          type="button"
                          onClick={nextQuizItem}
                          className="btn-ink px-3.5 py-1.5 text-xs font-mono-academic uppercase cursor-pointer"
                        >
                          Cặp tiếp theo
                        </button>
                      </div>
                    </div>
                    <p className="text-sm text-[#3f3f46]">{currentPair.note}</p>
                  </div>
                )}
              </div>

              {/* Full Minimal Pairs Reference Ledger */}
              <div className="border border-[#111111] bg-white">
                <div className="px-4 py-3 border-b border-[#111111] bg-[#fafafa]">
                  <h4 className="font-mono-academic text-xs uppercase tracking-widest font-semibold">
                    Bảng tra cứu 10 cặp âm tối thiểu kinh điển (Rupert Snell)
                  </h4>
                </div>
                <div className="divide-y divide-[#e4e4e7]">
                  {DEVANAGARI.minimalPairs.map((mp) => (
                    <div
                      key={mp.id}
                      className="px-4 py-3 flex flex-wrap items-center justify-between gap-3"
                    >
                      <div className="flex items-center gap-3">
                        <button
                          type="button"
                          onClick={() => playAudioFile(mp.a.audioUrl)}
                          className="px-2.5 py-1 border border-[#111111] hover:bg-[#111111] hover:text-white font-devanagari text-lg cursor-pointer"
                        >
                          {mp.a.hi} ({mp.a.ro})
                        </button>
                        <span className="font-mono-academic text-xs text-[#71717a]">≠</span>
                        <button
                          type="button"
                          onClick={() => playAudioFile(mp.b.audioUrl)}
                          className="px-2.5 py-1 border border-[#111111] hover:bg-[#111111] hover:text-white font-devanagari text-lg cursor-pointer"
                        >
                          {mp.b.hi} ({mp.b.ro})
                        </button>
                      </div>
                      <span className="text-xs text-[#52525b]">
                        {mp.a.vi} vs. {mp.b.vi}
                      </span>
                    </div>
                  ))}
                </div>
              </div>
            </div>
          )}
        </div>

        {/* Right: Sticky Articulatory Mouth/Tongue Diagram + Writing Canvas */}
        <div className="lg:col-span-5 lg:sticky lg:top-20 space-y-4">
          <ArticulatoryDiagram target={getArticulationForChar(selected.char)} compact />

          <WritingCanvas
            character={selected.char}
            roman={selected.roman}
            ipa={selected.ipa}
            strokeNotes={selected.strokeNotes}
            audioUrl={selected.audioUrl}
          />

          <div className="border border-[#111111] bg-[#fafafa] p-4 space-y-2 text-sm">
            <p className="font-mono-academic text-[11px] uppercase tracking-widest text-[#52525b]">
              HƯỚNG DẪN PHÁT ÂM CHO NGƯỜI VIỆT
            </p>
            <p className="text-[#111111] leading-relaxed">{selected.viHint}</p>
            <p className="text-xs text-[#52525b] pt-1 border-t border-[#e4e4e7]">
              Từ minh họa: <strong className="text-[#111111] font-devanagari text-base">{selected.example}</strong>
            </p>
          </div>
        </div>
      </div>
    </div>
  );
};

