import React, { useEffect, useMemo, useState } from "react";
import { useNavigate, useParams } from "react-router-dom";
import {
  BookOpen,
  Check,
  CheckCircle2,
  Eye,
  EyeOff,
  Headphones,
  RotateCcw,
  Volume2,
} from "lucide-react";
import { READINGS, getReadingById } from "../lib/data";
import { playAudioFile, stopGlobalAudio } from "../lib/audio";
import { useProgress } from "../context/ProgressContext";
import { ReadingVideoPlayer } from "../components/ReadingVideoPlayer";
import { readJsonStorage, writeJsonStorage } from "../lib/storage";

interface SavedReadingQuiz {
  answers: Record<string, number>;
  submitted: boolean;
}

const READING_QUIZ_KEY = "namaste90_reading_quizzes_v1";

function loadReadingQuiz(readingId: string): SavedReadingQuiz {
  const all = readJsonStorage<Record<string, SavedReadingQuiz>>(READING_QUIZ_KEY, {});
  const item = all[readingId];
  return item && typeof item === "object"
    ? { answers: item.answers ?? {}, submitted: Boolean(item.submitted) }
    : { answers: {}, submitted: false };
}

function saveReadingQuiz(readingId: string, state: SavedReadingQuiz): void {
  const all = readJsonStorage<Record<string, SavedReadingQuiz>>(READING_QUIZ_KEY, {});
  all[readingId] = state;
  writeJsonStorage(READING_QUIZ_KEY, all);
}

export const ReadingsPage: React.FC = () => {
  const { id } = useParams<{ id?: string }>();
  const navigate = useNavigate();
  const { progress, toggleReadingComplete } = useProgress();

  const activeReading = useMemo(() => {
    if (id) return getReadingById(id) ?? READINGS[0];
    return READINGS[0];
  }, [id]);

  const [trackFilter, setTrackFilter] = useState<"all" | 1 | 2>("all");
  const [playingUrl, setPlayingUrl] = useState<string | null>(null);
  const [showVietnamese, setShowVietnamese] = useState(true);
  const [loadedQuizId, setLoadedQuizId] = useState<string>(activeReading.id);
  const [quizAnswers, setQuizAnswers] = useState<Record<string, number>>(
    () => loadReadingQuiz(activeReading.id).answers
  );
  const [quizSubmitted, setQuizSubmitted] = useState<boolean>(
    () => loadReadingQuiz(activeReading.id).submitted
  );

  const visibleReadings = useMemo(
    () =>
      trackFilter === "all"
        ? READINGS
        : READINGS.filter((r) => (trackFilter === 1 ? r.phase <= 6 : r.phase >= 7)),
    [trackFilter]
  );

  useEffect(() => {
    if (loadedQuizId === activeReading.id) return;
    const saved = loadReadingQuiz(activeReading.id);
    setQuizAnswers(saved.answers);
    setQuizSubmitted(saved.submitted);
    setLoadedQuizId(activeReading.id);
    stopGlobalAudio();
    setPlayingUrl(null);
  }, [activeReading.id, loadedQuizId]);

  useEffect(() => {
    if (loadedQuizId !== activeReading.id) return;
    saveReadingQuiz(activeReading.id, { answers: quizAnswers, submitted: quizSubmitted });
  }, [activeReading.id, loadedQuizId, quizAnswers, quizSubmitted]);

  useEffect(() => {
    return () => {
      stopGlobalAudio();
    };
  }, []);

  const handlePlay = (url: string, rate = 1.0) => {
    if (playingUrl === url) {
      stopGlobalAudio();
      setPlayingUrl(null);
      return;
    }
    setPlayingUrl(url);
    playAudioFile(url, {
      playbackRate: rate,
      onEnd: () => setPlayingUrl(null),
      onError: () => setPlayingUrl(null),
    });
  };

  const isCompleted = (progress.completedReadings ?? []).includes(activeReading.id);

  const quizScore = useMemo(() => {
    if (!quizSubmitted) return 0;
    return activeReading.questions.reduce(
      (acc, q) => acc + (quizAnswers[q.id] === q.correctAnswer ? 1 : 0),
      0
    );
  }, [quizSubmitted, activeReading.questions, quizAnswers]);

  return (
    <div className="space-y-8">
      {/* Masthead */}
      <section className="border-b-2 border-[#111111] pb-5 flex flex-col md:flex-row md:items-end justify-between gap-4">
        <div>
          <p className="font-mono-academic text-xs uppercase tracking-widest text-[#52525b]">
            Tập I &amp; Tập II · Thư viện Đọc hiểu Phân cấp (UT Austin Part 1 &amp; 2 · MSU Basic Hindi)
          </p>
          <h1 className="font-serif-academic text-3xl sm:text-4xl font-bold mt-1">
            {READINGS.length} Bài đọc Văn hóa &amp; Truyện kể (A0+ → B1)
          </h1>
          <p className="text-sm text-[#3f3f46] mt-2 max-w-2xl">
            Luyện đọc trực tiếp chữ Devanagari từ đời sống hằng ngày, khu chợ Aligarh–Mathura, Diwali, Shakuntala (Tập I) cho đến Agra, Haridwar, Bhoot aur Mahabhoot, Jaipur, Fatehpur Sikri, Lucknow–Eid và Bản tin Đài Akashvani (Tập II).
          </p>
        </div>
        <div className="font-mono-academic text-xs border border-[#111111] px-3 py-2 bg-[#fafafa]">
          Đã hoàn thành: {(progress.completedReadings ?? []).length} / {READINGS.length} bài đọc
        </div>
      </section>

      <div className="grid grid-cols-1 lg:grid-cols-12 gap-8 items-start">
        {/* Left Catalog */}
        <aside className="lg:col-span-4 space-y-2">
          <div className="space-y-2 mb-3">
            <p className="font-mono-academic text-[11px] uppercase tracking-widest text-[#52525b]">
              Mục lục {READINGS.length} bài đọc phân cấp
            </p>
            <div className="grid grid-cols-3 gap-1">
              {(
                [
                  ["all", "Tất cả (16)"],
                  [1, "Tập I (1–8)"],
                  [2, "Tập II (9–16)"],
                ] as const
              ).map(([val, lbl]) => (
                <button
                  key={String(val)}
                  type="button"
                  onClick={() => setTrackFilter(val)}
                  className={`px-2 py-1.5 text-[11px] font-mono-academic uppercase border cursor-pointer ${trackFilter === val
                    ? "bg-[#111111] text-white border-[#111111]"
                    : "bg-white text-[#111111] border-[#d4d4d8]"
                    }`}
                >
                  {lbl}
                </button>
              ))}
            </div>
          </div>
          {visibleReadings.map((rd) => {
            const active = rd.id === activeReading.id;
            const done = (progress.completedReadings ?? []).includes(rd.id);
            return (
              <button
                key={rd.id}
                type="button"
                onClick={() => navigate(`/readings/${rd.id}`)}
                className={`w-full text-left p-3.5 border transition-colors cursor-pointer ${active
                  ? "bg-[#111111] text-white border-[#111111]"
                  : "bg-white text-[#111111] border-[#d4d4d8] hover:border-[#111111]"
                  }`}
              >
                <div className="flex items-center justify-between gap-2 text-[11px] font-mono-academic uppercase">
                  <span>
                    Bài đọc {String(rd.number).padStart(2, "0")} · C{rd.phase} · {rd.level}
                  </span>
                  {done && <Check className="w-3.5 h-3.5 shrink-0" />}
                </div>
                <p className="font-devanagari text-lg font-semibold mt-1">{rd.hindiTitle}</p>
                <p className={`text-xs mt-0.5 ${active ? "text-[#d4d4d8]" : "text-[#52525b]"}`}>
                  {rd.title}
                </p>
              </button>
            );
          })}
        </aside>

        {/* Right Reading Workspace */}
        <div className="lg:col-span-8 space-y-8">
          {/* Header Card */}
          <div className="border-2 border-[#111111] p-6 bg-white space-y-4">
            <div className="flex flex-wrap items-center justify-between gap-3 border-b border-[#d4d4d8] pb-3">
              <div className="font-mono-academic text-xs uppercase tracking-wider text-[#52525b]">
                Đọc hiểu 0{activeReading.number} · Trình độ {activeReading.level} · Chặng {activeReading.phase}
              </div>
              <button
                type="button"
                onClick={() => toggleReadingComplete(activeReading.id)}
                className={`px-3 py-1.5 text-xs font-mono-academic uppercase border flex items-center gap-1.5 cursor-pointer ${isCompleted
                  ? "bg-[#111111] text-white border-[#111111]"
                  : "bg-white text-[#111111] border-[#111111] hover:bg-[#f4f4f5]"
                  }`}
              >
                <CheckCircle2 className="w-3.5 h-3.5" />
                <span>{isCompleted ? "Đã hoàn thành bài đọc" : "Đánh dấu hoàn thành"}</span>
              </button>
            </div>

            <div>
              <h2 className="font-devanagari text-3xl sm:text-4xl font-bold">
                {activeReading.hindiTitle}
              </h2>
              <h3 className="font-serif-academic text-xl font-semibold mt-1">
                {activeReading.title}
              </h3>
              <p className="text-xs font-mono-academic text-[#52525b] mt-1">
                Nguồn giáo trình: {activeReading.source}
              </p>
              <p className="text-sm text-[#3f3f46] mt-3 leading-relaxed">
                {activeReading.summary}
              </p>
            </div>

            {/* Full Audio Bar */}
            <div className="flex flex-wrap items-center justify-between gap-3 pt-2 border-t border-[#e4e4e7]">
              <div className="flex flex-wrap items-center gap-2">
                <button
                  type="button"
                  onClick={() => handlePlay(activeReading.fullAudioUrl, 1.0)}
                  className="btn-ink px-4 py-2 text-xs font-mono-academic uppercase tracking-wider flex items-center gap-2 cursor-pointer"
                >
                  <Headphones className="w-3.5 h-3.5" />
                  <span>
                    {playingUrl === activeReading.fullAudioUrl
                      ? "Dừng toàn bài"
                      : "Nghe trọn bài (1.0x)"}
                  </span>
                </button>
                <button
                  type="button"
                  onClick={() => handlePlay(activeReading.fullAudioUrl, 0.8)}
                  className="btn-outline-ink px-3 py-2 text-xs font-mono-academic uppercase tracking-wider cursor-pointer"
                >
                  Nghe chậm (0.8x)
                </button>
              </div>

              <button
                type="button"
                onClick={() => setShowVietnamese((v) => !v)}
                className="px-3 py-2 text-xs font-mono-academic border border-[#111111] flex items-center gap-1.5 cursor-pointer bg-white hover:bg-[#f4f4f5]"
              >
                {showVietnamese ? <EyeOff className="w-3.5 h-3.5" /> : <Eye className="w-3.5 h-3.5" />}
                <span>{showVietnamese ? "Ẩn bản dịch Việt" : "Hiện bản dịch Việt"}</span>
              </button>
            </div>
          </div>

          {/* Remotion Reading Video with Articulatory Diagram */}
          <section className="space-y-3">
            <h3 className="font-serif-academic text-xl font-bold border-b border-[#111111] pb-2 flex items-center gap-2">
              <BookOpen className="w-4 h-4" />
              <span>I. Video Bài đọc &amp; Mô phỏng Khẩu hình</span>
            </h3>
            <ReadingVideoPlayer reading={activeReading} />
          </section>

          {/* Paragraph-by-paragraph Bilingual Reader */}
          <section className="space-y-4">
            <h3 className="font-serif-academic text-xl font-bold border-b border-[#111111] pb-2">
              II. Văn bản nguyên gốc &amp; Audio từng đoạn
            </h3>

            <div className="space-y-4">
              {activeReading.paragraphs.map((p, idx) => {
                const isPlaying = playingUrl === p.audioUrl;
                return (
                  <article
                    key={p.id}
                    className={`border p-5 transition-colors ${isPlaying ? "border-2 border-[#111111] bg-[#fafafa]" : "border-[#d4d4d8] bg-white"
                      }`}
                  >
                    <div className="flex items-center justify-between gap-2 mb-3">
                      <span className="font-mono-academic text-xs uppercase tracking-widest text-[#52525b]">
                        Đoạn 0{idx + 1}
                      </span>
                      <div className="flex items-center gap-1.5">
                        <button
                          type="button"
                          onClick={() => handlePlay(p.audioUrl, 1.0)}
                          className={`px-3 py-1 text-xs font-mono-academic border flex items-center gap-1.5 cursor-pointer ${isPlaying
                            ? "bg-[#111111] text-white border-[#111111]"
                            : "bg-white text-[#111111] border-[#111111] hover:bg-[#f4f4f5]"
                            }`}
                        >
                          <Volume2 className="w-3.5 h-3.5" />
                          <span>{isPlaying ? "Đang phát..." : "Nghe đoạn"}</span>
                        </button>
                        <button
                          type="button"
                          onClick={() => handlePlay(p.audioUrl, 0.78)}
                          className="px-2.5 py-1 text-xs font-mono-academic border border-[#d4d4d8] hover:border-[#111111] cursor-pointer"
                        >
                          0.8x
                        </button>
                      </div>
                    </div>

                    <p className="font-devanagari text-2xl sm:text-[26px] leading-relaxed text-[#111111]">
                      {p.hi}
                    </p>

                    {!progress.hideRomanization && (
                      <p className="font-mono-academic text-xs sm:text-sm text-[#52525b] mt-2 border-l-2 border-[#111111] pl-3">
                        {p.ro}
                      </p>
                    )}

                    {showVietnamese && (
                      <p className="text-sm text-[#27272a] mt-2.5 leading-relaxed">{p.vi}</p>
                    )}
                  </article>
                );
              })}
            </div>
          </section>

          {/* Cultural Note & Vocabulary Glossary */}
          <section className="grid grid-cols-1 gap-5">
            <div className="border-2 border-[#111111] bg-[#fafafa] p-5">
              <p className="font-mono-academic text-xs uppercase tracking-widest text-[#52525b] mb-2">
                III. Ghi chú Văn hóa Ấn Độ
              </p>
              <p className="text-sm text-[#111111] leading-relaxed">{activeReading.culturalNote}</p>
            </div>

            <div className="border border-[#111111] bg-white p-5 space-y-3">
              <p className="font-mono-academic text-xs uppercase tracking-widest text-[#52525b]">
                IV. Chú giải Từ vựng cốt lõi ({activeReading.glossary.length} mục từ)
              </p>
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
                {activeReading.glossary.map((g) => (
                  <div key={g.hi} className="border border-[#d4d4d8] p-3 bg-[#fafafa]">
                    <div className="flex items-baseline justify-between gap-2">
                      <span className="font-devanagari text-xl font-bold">{g.hi}</span>
                      <span className="font-mono-academic text-[11px] text-[#52525b]">{g.tag}</span>
                    </div>
                    {!progress.hideRomanization && (
                      <p className="font-mono-academic text-xs text-[#52525b]">{g.ro}</p>
                    )}
                    <p className="text-sm text-[#111111] mt-1">{g.vi}</p>
                    {g.note && (
                      <p className="text-[11px] font-mono-academic text-[#52525b] mt-1 border-t border-[#e4e4e7] pt-1">
                        Lưu ý: {g.note}
                      </p>
                    )}
                  </div>
                ))}
              </div>
            </div>
          </section>

          {/* Reading Comprehension Quiz */}
          <section className="border-2 border-[#111111] bg-white p-6 space-y-5">
            <div className="flex flex-wrap items-center justify-between gap-3 border-b border-[#d4d4d8] pb-3">
              <div>
                <h3 className="font-serif-academic text-xl font-bold">
                  V. Kiểm tra Đọc hiểu ({activeReading.questions.length} câu hỏi)
                </h3>
                <p className="text-xs text-[#52525b] mt-0.5">
                  Kiểm tra khả năng hiểu nội dung văn bản và phân tích cấu trúc ngữ pháp trong bài đọc.
                </p>
              </div>
              {quizSubmitted && (
                <div className="font-mono-academic text-sm font-semibold px-3 py-1 bg-[#111111] text-white">
                  Kết quả: {quizScore} / {activeReading.questions.length}
                </div>
              )}
            </div>

            <div className="space-y-5">
              {activeReading.questions.map((q, qIdx) => {
                const chosen = quizAnswers[q.id];
                return (
                  <div key={q.id} className="border border-[#d4d4d8] p-4 space-y-3">
                    <p className="font-medium text-sm">
                      <span className="font-mono-academic mr-2">0{qIdx + 1}.</span>
                      {q.prompt}
                    </p>
                    <div className="grid grid-cols-1 sm:grid-cols-2 gap-2">
                      {q.options.map((opt, oIdx) => {
                        const isSelected = chosen === oIdx;
                        const isRight = oIdx === q.correctAnswer;
                        let cls = "bg-white text-[#111111] border-[#d4d4d8] hover:border-[#111111]";
                        if (!quizSubmitted && isSelected) {
                          cls = "bg-[#111111] text-white border-[#111111]";
                        } else if (quizSubmitted) {
                          if (isRight) {
                            cls = "bg-[#111111] text-white border-[#111111] font-semibold";
                          } else if (isSelected && !isRight) {
                            cls = "bg-[#f4f4f5] text-[#52525b] border-[#111111] line-through";
                          }
                        }
                        return (
                          <button
                            key={opt}
                            type="button"
                            disabled={quizSubmitted}
                            onClick={() =>
                              setQuizAnswers((prev) => ({ ...prev, [q.id]: oIdx }))
                            }
                            className={`text-left px-3.5 py-2.5 text-sm border transition-colors cursor-pointer ${cls}`}
                          >
                            <span className="font-mono-academic text-xs mr-2 opacity-75">
                              {String.fromCharCode(65 + oIdx)}.
                            </span>
                            {opt}
                          </button>
                        );
                      })}
                    </div>
                    {quizSubmitted && (
                      <p className="text-xs font-mono-academic bg-[#fafafa] border-l-2 border-[#111111] pl-3 py-1.5 text-[#27272a]">
                        Giải thích: {q.explanation}
                      </p>
                    )}
                  </div>
                );
              })}
            </div>

            <div className="flex flex-wrap items-center gap-3 pt-2">
              {!quizSubmitted ? (
                <button
                  type="button"
                  onClick={() => {
                    setQuizSubmitted(true);
                    const score = activeReading.questions.reduce(
                      (acc, q) => acc + (quizAnswers[q.id] === q.correctAnswer ? 1 : 0),
                      0
                    );
                    if (score >= 3 && !isCompleted) {
                      toggleReadingComplete(activeReading.id);
                    }
                  }}
                  disabled={Object.keys(quizAnswers).length < activeReading.questions.length}
                  className="btn-ink px-5 py-2.5 text-xs font-mono-academic uppercase tracking-wider cursor-pointer disabled:opacity-40"
                >
                  Chấm bài đọc hiểu
                </button>
              ) : (
                <button
                  type="button"
                  onClick={() => {
                    setQuizAnswers({});
                    setQuizSubmitted(false);
                  }}
                  className="btn-outline-ink px-4 py-2 text-xs font-mono-academic uppercase tracking-wider flex items-center gap-1.5 cursor-pointer"
                >
                  <RotateCcw className="w-3.5 h-3.5" />
                  <span>Làm lại</span>
                </button>
              )}
            </div>
          </section>
        </div>
      </div>
    </div>
  );
};

