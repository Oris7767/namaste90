import React, { useMemo, useState } from "react";
import { Eye, EyeOff, Volume2 } from "lucide-react";
import { VOCAB_CARDS } from "../lib/data";
import { useProgress } from "../context/ProgressContext";
import { isCardDue, isCardMastered } from "../lib/sm2";
import { Flashcard3D } from "../components/Flashcard3D";
import { playAudioFile } from "../lib/audio";
import { getTodayKey, readJsonStorage, writeJsonStorage } from "../lib/storage";

const FLASHCARD_SESSION_KEY = "namaste90_flashcard_session_v1";

function loadTodayReviewedCount(): number {
  const saved = readJsonStorage<{ date: string; count: number } | null>(FLASHCARD_SESSION_KEY, null);
  if (saved && saved.date === getTodayKey() && typeof saved.count === "number") {
    return saved.count;
  }
  return 0;
}

type StatusFilter = "due" | "all" | "new" | "mastered";
type GrammarTagFilter = "all" | "ne" | "ko" | "intransitive" | "pairs";

export const FlashcardsPage: React.FC = () => {
  const { progress, srsMap, reviewVocab } = useProgress();
  const [phaseFilter, setPhaseFilter] = useState<number | "all" | "t1" | "t2">("all");
  const [categoryFilter, setCategoryFilter] = useState<string>("all");
  const [tagFilter, setTagFilter] = useState<GrammarTagFilter>("all");
  const [statusFilter, setStatusFilter] = useState<StatusFilter>("due");
  const [hideFrontRoman, setHideFrontRoman] = useState(progress.hideRomanization);
  const [cursor, setCursor] = useState(0);
  const [flipped, setFlipped] = useState(false);
  const [sessionReviewed, setSessionReviewed] = useState<number>(() => loadTodayReviewedCount());
  const [viewMode, setViewMode] = useState<"review" | "glossary">("review");

  const categories = useMemo(() => {
    return Array.from(new Set(VOCAB_CARDS.map((c) => c.category)));
  }, []);

  const filteredCards = useMemo(() => {
    return VOCAB_CARDS.filter((c) => {
      if (phaseFilter === "t1" && c.phase > 6) return false;
      if (phaseFilter === "t2" && c.phase <= 6) return false;
      if (typeof phaseFilter === "number" && c.phase !== phaseFilter) return false;
      if (categoryFilter !== "all" && c.category !== categoryFilter) return false;
      if (tagFilter === "ne" && !c.takesNe) return false;
      if (tagFilter === "ko" && !c.takesKo) return false;
      if (tagFilter === "intransitive" && !c.isIntransitive) return false;
      if (tagFilter === "pairs" && !c.hindiVariant && !c.urduVariant) return false;
      const st = srsMap[c.id];
      if (statusFilter === "due") return isCardDue(st);
      if (statusFilter === "new") return !st;
      if (statusFilter === "mastered") return isCardMastered(st);
      return true;
    });
  }, [phaseFilter, categoryFilter, tagFilter, statusFilter, srsMap]);

  const currentCard = filteredCards[cursor % Math.max(1, filteredCards.length)];

  const handleRate = (q: 1 | 2 | 3 | 4) => {
    if (!currentCard) return;
    reviewVocab(currentCard.id, q);
    setSessionReviewed((n) => {
      const next = n + 1;
      writeJsonStorage(FLASHCARD_SESSION_KEY, { date: getTodayKey(), count: next });
      return next;
    });
    setFlipped(false);
    // When filtering by "due" and rating 2/3/4, the rated card leaves filteredCards immediately
    // so keeping cursor unchanged advances cleanly to the next due card without skipping one.
    const leavesDueList = statusFilter === "due" && q !== 1;
    if (!leavesDueList) {
      setCursor((prev) => (prev + 1) % Math.max(1, filteredCards.length));
    }
  };

  const totalDue = useMemo(
    () => VOCAB_CARDS.filter((c) => isCardDue(srsMap[c.id])).length,
    [srsMap]
  );
  const totalMastered = useMemo(
    () => VOCAB_CARDS.filter((c) => isCardMastered(srsMap[c.id])).length,
    [srsMap]
  );

  return (
    <div className="space-y-8">
      {/* Header */}
      <header className="border-b-2 border-[#111111] pb-5 flex flex-col md:flex-row md:items-end justify-between gap-4">
        <div className="space-y-1.5">
          <p className="font-mono-academic text-xs uppercase tracking-[0.16em] text-[#52525b]">
            THUẬT TOÁN LẶP LẠI NGẮT QUÃNG SM-2 · KÝ HIỆU GIỐNG [m.] / [f.] &amp; TÁC CÁCH [N]
          </p>
          <h1 className="font-serif-academic text-3xl sm:text-4xl font-bold">
            Thẻ Ghi Nhớ Từ Vựng &amp; Từ Điển Đối Chiếu
          </h1>
        </div>

        <div className="flex items-center gap-2">
          <button
            type="button"
            onClick={() => setViewMode("review")}
            className={`px-4 py-2.5 text-xs font-mono-academic uppercase tracking-wider border min-h-[42px] cursor-pointer ${
              viewMode === "review"
                ? "bg-[#111111] text-white border-[#111111]"
                : "bg-white text-[#111111] border-[#111111]"
            }`}
          >
            Ôn thẻ SM-2
          </button>
          <button
            type="button"
            onClick={() => setViewMode("glossary")}
            className={`px-4 py-2.5 text-xs font-mono-academic uppercase tracking-wider border min-h-[42px] cursor-pointer ${
              viewMode === "glossary"
                ? "bg-[#111111] text-white border-[#111111]"
                : "bg-white text-[#111111] border-[#111111]"
            }`}
          >
            Bảng từ điển ({VOCAB_CARDS.length})
          </button>
        </div>
      </header>

      {/* Filter & Stats Bar */}
      <div className="border border-[#111111] bg-[#fafafa] p-4 flex flex-wrap items-center justify-between gap-4">
        <div className="flex flex-wrap items-center gap-2">
          {/* Phase Select */}
          <select
            value={phaseFilter}
            onChange={(e) => {
              const v = e.target.value;
              setPhaseFilter(
                v === "all" || v === "t1" || v === "t2" ? v : Number(v)
              );
              setCursor(0);
              setFlipped(false);
            }}
            aria-label="Lọc theo Chặng"
            className="border border-[#111111] bg-white px-3 py-2 text-xs font-mono-academic min-h-[40px]"
          >
            <option value="all">Tất cả 12 Chặng (Tập I &amp; II)</option>
            <option value="t1">Tập I (Chặng 1–6 · A0→A2)</option>
            <option value="t2">Tập II (Chặng 7–12 · A2→B1)</option>
            {[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12].map((p) => (
              <option key={p} value={p}>
                Chặng {p} ({p <= 6 ? "Tập I" : "Tập II"})
              </option>
            ))}
          </select>

          {/* Category Select */}
          <select
            value={categoryFilter}
            onChange={(e) => {
              setCategoryFilter(e.target.value);
              setCursor(0);
              setFlipped(false);
            }}
            aria-label="Lọc theo Chủ đề"
            className="border border-[#111111] bg-white px-3 py-2 text-xs font-mono-academic min-h-[40px]"
          >
            <option value="all">Tất cả chủ đề</option>
            {categories.map((cat) => (
              <option key={cat} value={cat}>
                {cat}
              </option>
            ))}
          </select>

          {/* Grammar Tag Filter */}
          <select
            value={tagFilter}
            onChange={(e) => {
              setTagFilter(e.target.value as GrammarTagFilter);
              setCursor(0);
              setFlipped(false);
            }}
            aria-label="Lọc theo Nhãn ngữ pháp"
            className="border border-[#111111] bg-white px-3 py-2 text-xs font-mono-academic min-h-[40px]"
          >
            <option value="all">Tất cả nhãn ngữ pháp</option>
            <option value="ne">[N] Động từ lấy ने</option>
            <option value="ko">[K] Chủ ngữ trải nghiệm को</option>
            <option value="intransitive">[I] Nội động từ (không ने)</option>
            <option value="pairs">Cặp song sinh Hindi–Urdu</option>
          </select>

          {/* Status Select */}
          <select
            value={statusFilter}
            onChange={(e) => {
              setStatusFilter(e.target.value as StatusFilter);
              setCursor(0);
              setFlipped(false);
            }}
            aria-label="Lọc theo Trạng thái ôn"
            className="border border-[#111111] bg-white px-3 py-2 text-xs font-mono-academic min-h-[40px]"
          >
            <option value="due">Đến hạn ôn ({totalDue})</option>
            <option value="all">Tất cả ({VOCAB_CARDS.length})</option>
            <option value="new">Thẻ mới chưa học</option>
            <option value="mastered">Đã thuộc ({totalMastered})</option>
          </select>
        </div>

        <div className="flex items-center gap-3">
          <button
            type="button"
            onClick={() => setHideFrontRoman((v) => !v)}
            className="btn-outline-ink px-3 py-2 text-xs font-mono-academic flex items-center gap-1.5 min-h-[40px] cursor-pointer"
          >
            {hideFrontRoman ? <EyeOff className="w-3.5 h-3.5" /> : <Eye className="w-3.5 h-3.5" />}
            <span>{hideFrontRoman ? "Đang ẩn Latinh mặt trước" : "Hiện Latinh mặt trước"}</span>
          </button>

          <span className="font-mono-academic text-xs text-[#52525b]">
            Phiên này: <strong className="text-[#111111]">{sessionReviewed}</strong> thẻ
          </span>
        </div>
      </div>

      {/* Review Mode */}
      {viewMode === "review" && (
        <div className="max-w-3xl mx-auto">
          {currentCard ? (
            <div className="space-y-3">
              <div className="flex items-center justify-between font-mono-academic text-xs text-[#52525b]">
                <span>
                  THẺ {(cursor % filteredCards.length) + 1} / {filteredCards.length} TRONG BỘ LỌC
                </span>
                <span>MÃ: {currentCard.id.toUpperCase()}</span>
              </div>
              <Flashcard3D
                card={currentCard}
                srsState={srsMap[currentCard.id]}
                flipped={flipped}
                hideFrontRoman={hideFrontRoman}
                onFlip={() => setFlipped((f) => !f)}
                onRate={handleRate}
              />
            </div>
          ) : (
            <div className="border-2 border-[#111111] bg-white p-10 text-center space-y-3">
              <p className="font-serif-academic text-2xl font-bold">
                Hoàn tất toàn bộ thẻ đến hạn trong bộ lọc này
              </p>
              <p className="text-sm text-[#52525b]">
                Chuyển bộ lọc sang &ldquo;Tất cả&rdquo; để ôn bổ sung hoặc chuyển sang phân hệ Bài giảng.
              </p>
              <button
                type="button"
                onClick={() => setStatusFilter("all")}
                className="btn-ink px-5 py-2.5 text-xs font-mono-academic uppercase tracking-wider cursor-pointer"
              >
                Xem toàn bộ thẻ
              </button>
            </div>
          )}
        </div>
      )}

      {/* Academic Glossary Table Mode (Rupert Snell Style) */}
      {viewMode === "glossary" && (
        <div className="border-2 border-[#111111] bg-white overflow-x-auto">
          <table className="w-full text-left border-collapse">
            <thead>
              <tr className="border-b-2 border-[#111111] bg-[#fafafa] font-mono-academic text-[11px] uppercase tracking-wider text-[#52525b]">
                <th className="py-3 px-4">Devanagari</th>
                <th className="py-3 px-4">Phiên âm</th>
                <th className="py-3 px-4">Nhãn ngữ pháp</th>
                <th className="py-3 px-4">Nghĩa tiếng Việt</th>
                <th className="py-3 px-4">Ví dụ</th>
                <th className="py-3 px-4 text-right">Audio</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-[#e4e4e7]">
              {filteredCards.map((c) => (
                <tr key={c.id} className="hover:bg-[#fafafa]">
                  <td className="py-3 px-4 font-devanagari text-2xl font-semibold text-[#111111]">
                    {c.hi}
                  </td>
                  <td className="py-3 px-4 font-mono-academic text-xs text-[#3f3f46]">
                    {progress.hideRomanization ? "—" : c.ro}
                  </td>
                  <td className="py-3 px-4">
                    <div className="flex flex-wrap gap-1">
                      <span className="font-mono-academic text-[10px] border border-[#d4d4d8] px-1.5 py-0.5 text-[#52525b]">
                        {c.partOfSpeech}
                      </span>
                      {c.gender === "m" && (
                        <span className="font-mono-academic text-[10px] border border-[#111111] px-1.5 py-0.5 bg-white text-[#111111] font-semibold">
                          m.
                        </span>
                      )}
                      {c.gender === "f" && (
                        <span className="font-mono-academic text-[10px] border border-[#111111] px-1.5 py-0.5 bg-[#111111] text-white font-semibold">
                          f.
                        </span>
                      )}
                      {c.takesNe && (
                        <span className="font-mono-academic text-[10px] border border-[#111111] px-1.5 py-0.5 bg-[#f4f4f5] text-[#111111]">
                          N
                        </span>
                      )}
                    </div>
                  </td>
                  <td className="py-3 px-4 text-sm font-medium text-[#111111]">{c.vi}</td>
                  <td className="py-3 px-4">
                    <p className="font-devanagari text-base text-[#111111]">{c.exampleHi}</p>
                    <p className="text-xs text-[#52525b]">{c.exampleVi}</p>
                  </td>
                  <td className="py-3 px-4 text-right">
                    <button
                      type="button"
                      onClick={() => playAudioFile(c.audioUrl)}
                      className="btn-outline-ink p-2 min-w-[38px] min-h-[38px] inline-flex items-center justify-center cursor-pointer"
                      title={`Nghe từ ${c.hi}`}
                    >
                      <Volume2 className="w-4 h-4" />
                    </button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
};

