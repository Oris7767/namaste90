import React, { useEffect, useMemo, useState } from "react";
import { Check, Delete, RotateCcw, Volume2, X } from "lucide-react";
import type { ExerciseItem, ExerciseType, Lesson } from "../types/curriculum";
import { playAudioFile } from "../lib/audio";
import { useProgress } from "../context/ProgressContext";
import { readJsonStorage, writeJsonStorage } from "../lib/storage";

interface SavedLessonExercises {
  answers: Record<string, string | number>;
  submitted: Record<string, boolean>;
  scrambleState: Record<string, number[]>;
}

const EXERCISES_STORAGE_KEY = "namaste90_exercises_v1";

function loadLessonExerciseState(lessonId: string): SavedLessonExercises {
  const all = readJsonStorage<Record<string, SavedLessonExercises>>(EXERCISES_STORAGE_KEY, {});
  const saved = all[lessonId];
  if (!saved || typeof saved !== "object") {
    return { answers: {}, submitted: {}, scrambleState: {} };
  }
  return {
    answers: saved.answers ?? {},
    submitted: saved.submitted ?? {},
    scrambleState: saved.scrambleState ?? {},
  };
}

function saveLessonExerciseState(lessonId: string, state: SavedLessonExercises): void {
  const all = readJsonStorage<Record<string, SavedLessonExercises>>(EXERCISES_STORAGE_KEY, {});
  all[lessonId] = state;
  writeJsonStorage(EXERCISES_STORAGE_KEY, all);
}

interface Props {
  lesson: Lesson;
}

const TYPE_LABELS: Record<ExerciseType, string> = {
  mcq: "Trắc nghiệm ngữ pháp",
  fill: "Điền từ biến cách",
  dictation: "Nghe hiểu & Chép âm",
  scramble: "Xây dựng câu SOV",
  transform: "Biến đổi cấu trúc (Snell / Jain)",
  minimal_pair: "Phân biệt cặp âm tối thiểu",
};

const QUICK_DEVANAGARI_KEYS = [
  "अ", "आ", "इ", "ई", "उ", "ऊ", "ए", "ऐ", "ओ", "औ",
  "ा", "ि", "ी", "ु", "ू", "े", "ै", "ो", "ौ", "ं", "ँ", "्", "़",
  "क", "ख", "ग", "च", "ज", "ट", "ठ", "ड", "त", "थ", "द", "ध", "न",
  "प", "फ", "ब", "भ", "म", "य", "र", "ल", "व", "श", "स", "ह", "।",
];

function normalizeHindi(input: string): string {
  return input
    .trim()
    .replace(/\s+/g, " ")
    .replace(/[।.?!,]+$/g, "")
    .trim();
}

export const ExerciseEngine: React.FC<Props> = ({ lesson }) => {
  const { recordExerciseScore } = useProgress();
  const [loadedLessonId, setLoadedLessonId] = useState<string>(lesson.id);
  const [answers, setAnswers] = useState<Record<string, string | number>>(
    () => loadLessonExerciseState(lesson.id).answers
  );
  const [submitted, setSubmitted] = useState<Record<string, boolean>>(
    () => loadLessonExerciseState(lesson.id).submitted
  );
  const [scrambleState, setScrambleState] = useState<Record<string, number[]>>(
    () => loadLessonExerciseState(lesson.id).scrambleState
  );
  const [activeKeypadId, setActiveKeypadId] = useState<string | null>(null);

  // Hydrate saved state when lesson changes
  useEffect(() => {
    if (loadedLessonId === lesson.id) return;
    const saved = loadLessonExerciseState(lesson.id);
    setAnswers(saved.answers);
    setSubmitted(saved.submitted);
    setScrambleState(saved.scrambleState);
    setActiveKeypadId(null);
    setLoadedLessonId(lesson.id);
  }, [lesson.id, loadedLessonId]);

  // Persist only after state is synchronized with the current lesson.id
  useEffect(() => {
    if (loadedLessonId !== lesson.id) return;
    saveLessonExerciseState(lesson.id, { answers, submitted, scrambleState });
  }, [lesson.id, loadedLessonId, answers, submitted, scrambleState]);

  const checkCorrect = (ex: ExerciseItem): boolean => {
    if (ex.type === "mcq" || ex.type === "dictation" || ex.type === "minimal_pair") {
      return answers[ex.id] === ex.correctAnswer;
    }
    if (ex.type === "scramble") {
      const picked = scrambleState[ex.id] ?? [];
      const built = picked.map((idx) => ex.tokens?.[idx] ?? "").join(" ");
      return normalizeHindi(built) === normalizeHindi(String(ex.correctAnswer));
    }
    // fill or transform
    const userVal = normalizeHindi(String(answers[ex.id] ?? ""));
    if (!userVal) return false;
    const accepted = ex.acceptedAnswers ?? [String(ex.correctAnswer)];
    return accepted.some((acc) => normalizeHindi(acc) === userVal);
  };

  const summary = useMemo(() => {
    const total = lesson.exercises.length;
    const done = lesson.exercises.filter((e) => submitted[e.id]).length;
    const correct = lesson.exercises.filter((e) => submitted[e.id] && checkCorrect(e)).length;
    return { total, done, correct };
  }, [lesson.exercises, submitted, answers, scrambleState]);

  useEffect(() => {
    if (loadedLessonId === lesson.id && summary.done > 0) {
      recordExerciseScore(lesson.id, summary.correct, summary.total);
    }
  }, [loadedLessonId, summary.done, summary.correct, summary.total, lesson.id, recordExerciseScore]);

  const submitQuestion = (id: string) => {
    setSubmitted((prev) => ({ ...prev, [id]: true }));
  };

  const resetAll = () => {
    setAnswers({});
    setSubmitted({});
    setScrambleState({});
    saveLessonExerciseState(lesson.id, { answers: {}, submitted: {}, scrambleState: {} });
  };

  const appendChar = (exId: string, ch: string) => {
    setAnswers((prev) => ({
      ...prev,
      [exId]: `${String(prev[exId] ?? "")}${ch}`,
    }));
  };

  const backspaceChar = (exId: string) => {
    setAnswers((prev) => {
      const cur = String(prev[exId] ?? "");
      return { ...prev, [exId]: cur.slice(0, -1) };
    });
  };

  // Build dynamic quick-insert chips for text inputs so learners without Hindi IME can answer smoothly
  const getContextualTokens = (ex: ExerciseItem): string[] => {
    const raw = `${ex.sourceSentence ?? ""} ${String(ex.correctAnswer ?? "")}`;
    const words = Array.from(
      new Set(
        raw
          .replace(/[.,?!।]/g, "")
          .split(/\s+/)
          .filter((w) => /[\u0900-\u097F]/.test(w))
      )
    );
    return words;
  };

  return (
    <div className="space-y-6">
      {/* Header Score Ledger */}
      <div className="border-2 border-[#111111] bg-[#fafafa] p-4 sm:p-5 flex flex-wrap items-center justify-between gap-4">
        <div>
          <p className="font-mono-academic text-[11px] uppercase tracking-widest text-[#52525b]">
            HỆ THỐNG BÀI TẬP THỰC HÀNH HỌC THUẬT · {lesson.textbookRef}
          </p>
          <h3 className="font-serif-academic text-xl font-semibold mt-0.5">
            Kiểm tra hiểu bài &amp; Rèn phản xạ ngữ pháp ({lesson.exercises.length} câu)
          </h3>
        </div>

        <div className="flex items-center gap-3">
          <div className="border border-[#111111] bg-white px-3.5 py-2 text-center">
            <div className="font-mono-academic text-[10px] uppercase text-[#52525b]">Kết quả</div>
            <div className="font-mono-academic text-lg font-semibold">
              {summary.correct} / {summary.total}
            </div>
          </div>
          {summary.done > 0 && (
            <button
              type="button"
              onClick={resetAll}
              className="btn-outline-ink px-3 py-2 text-xs font-mono-academic uppercase tracking-wider flex items-center gap-1.5 min-h-[44px] cursor-pointer"
            >
              <RotateCcw className="w-3.5 h-3.5" />
              <span>Làm lại</span>
            </button>
          )}
        </div>
      </div>

      {/* Exercise Cards */}
      <div className="space-y-5">
        {lesson.exercises.map((ex, idx) => {
          const isSubmitted = Boolean(submitted[ex.id]);
          const isRight = isSubmitted && checkCorrect(ex);
          const pickedIndices = scrambleState[ex.id] ?? [];

          return (
            <div key={ex.id} className="border border-[#111111] bg-white">
              {/* Top Meta Strip */}
              <div className="px-5 py-3 border-b border-[#e4e4e7] bg-[#fafafa] flex flex-wrap items-center justify-between gap-2">
                <div className="flex items-center gap-2.5">
                  <span className="font-mono-academic text-xs font-semibold bg-[#111111] text-white px-2 py-0.5">
                    CÂU 0{idx + 1}
                  </span>
                  <span className="font-mono-academic text-xs uppercase tracking-wider text-[#111111]">
                    {TYPE_LABELS[ex.type]}
                  </span>
                </div>
                {ex.pedagogySource && (
                  <span className="font-mono-academic text-[11px] text-[#52525b]">
                    {ex.pedagogySource}
                  </span>
                )}
              </div>

              <div className="p-5 space-y-4">
                <p className="font-serif-academic text-lg font-medium text-[#111111] leading-relaxed">
                  {ex.prompt}
                </p>

                {/* Source sentence for Transformation Drill */}
                {ex.sourceSentence && (
                  <div className="border-l-4 border-[#111111] bg-[#fafafa] px-4 py-3">
                    <p className="font-mono-academic text-[10px] uppercase tracking-widest text-[#52525b]">
                      CÂU GỐC CẦN BIẾN ĐỔI
                    </p>
                    <p className="font-devanagari text-2xl font-semibold text-[#111111] mt-1">
                      {ex.sourceSentence}
                    </p>
                    {ex.sourceRoman && (
                      <p className="font-mono-academic text-xs text-[#52525b] mt-1">
                        {ex.sourceRoman}
                      </p>
                    )}
                  </div>
                )}

                {/* Audio Buttons for Dictation / Minimal Pair */}
                {ex.audioUrl && (
                  <div className="flex flex-wrap items-center gap-2">
                    <button
                      type="button"
                      onClick={() => playAudioFile(ex.audioUrl!)}
                      className="btn-ink px-4 py-2.5 text-xs font-mono-academic uppercase tracking-wider flex items-center gap-2 min-h-[44px] cursor-pointer"
                    >
                      <Volume2 className="w-4 h-4" />
                      <span>Nghe âm thanh câu hỏi</span>
                    </button>

                    {ex.audioPairUrls && (
                      <>
                        <button
                          type="button"
                          onClick={() => playAudioFile(ex.audioPairUrls![0])}
                          className="btn-outline-ink px-3 py-2 text-xs font-mono-academic flex items-center gap-1.5 min-h-[44px] cursor-pointer"
                        >
                          <Volume2 className="w-3.5 h-3.5" />
                          <span>So sánh A</span>
                        </button>
                        <button
                          type="button"
                          onClick={() => playAudioFile(ex.audioPairUrls![1])}
                          className="btn-outline-ink px-3 py-2 text-xs font-mono-academic flex items-center gap-1.5 min-h-[44px] cursor-pointer"
                        >
                          <Volume2 className="w-3.5 h-3.5" />
                          <span>So sánh B</span>
                        </button>
                      </>
                    )}
                  </div>
                )}

                {/* MCQ / Dictation / Minimal Pair Options */}
                {(ex.type === "mcq" || ex.type === "dictation" || ex.type === "minimal_pair") &&
                  ex.options && (
                    <div className="grid grid-cols-1 sm:grid-cols-2 gap-2.5">
                      {ex.options.map((opt, oIdx) => {
                        const isSelected = answers[ex.id] === oIdx;
                        const isCorrectOpt = ex.correctAnswer === oIdx;
                        let style =
                          "bg-white text-[#111111] border-[#d4d4d8] hover:border-[#111111]";
                        if (isSubmitted) {
                          if (isCorrectOpt) {
                            style = "bg-[#111111] text-white border-[#111111] font-medium";
                          } else if (isSelected && !isCorrectOpt) {
                            style =
                              "bg-[#f4f4f5] text-[#52525b] border-[#111111] line-through";
                          }
                        } else if (isSelected) {
                          style = "bg-[#111111] text-white border-[#111111]";
                        }

                        return (
                          <button
                            key={oIdx}
                            type="button"
                            disabled={isSubmitted}
                            onClick={() => {
                              setAnswers((prev) => ({ ...prev, [ex.id]: oIdx }));
                            }}
                            className={`text-left px-4 py-3 border transition-colors duration-150 min-h-[48px] flex items-center gap-3 cursor-pointer disabled:cursor-default ${style}`}
                          >
                            <span className="font-mono-academic text-xs shrink-0 opacity-75">
                              {String.fromCharCode(65 + oIdx)}.
                            </span>
                            <span className="font-devanagari text-lg leading-snug">{opt}</span>
                          </button>
                        );
                      })}
                    </div>
                  )}

                {/* Fill-in-the-blank & Transformation Text Input + Devanagari Keypad */}
                {(ex.type === "fill" || ex.type === "transform") && (
                  <div className="space-y-3">
                    <div className="flex flex-col sm:flex-row gap-2">
                      <input
                        type="text"
                        disabled={isSubmitted}
                        value={String(answers[ex.id] ?? "")}
                        onFocus={() => setActiveKeypadId(ex.id)}
                        onChange={(e) =>
                          setAnswers((prev) => ({ ...prev, [ex.id]: e.target.value }))
                        }
                        placeholder="Nhập chữ Devanagari hoặc chọn từ bàn phím ảo bên dưới..."
                        className="flex-1 border border-[#111111] px-4 py-3 font-devanagari text-xl bg-white focus:outline-none focus:ring-2 focus:ring-[#111111] disabled:bg-[#fafafa]"
                      />
                      {!isSubmitted && (
                        <button
                          type="button"
                          onClick={() =>
                            setActiveKeypadId((cur) => (cur === ex.id ? null : ex.id))
                          }
                          className="btn-outline-ink px-3.5 py-2 text-xs font-mono-academic uppercase tracking-wider min-h-[44px] cursor-pointer"
                        >
                          {activeKeypadId === ex.id ? "Ẩn bàn phím" : "Bàn phím Devanagari"}
                        </button>
                      )}
                    </div>

                    {/* Quick Word Bank for Transformation Drills */}
                    {!isSubmitted && ex.type === "transform" && (
                      <div className="flex flex-wrap items-center gap-1.5">
                        <span className="text-[11px] font-mono-academic uppercase text-[#52525b] mr-1">
                          Gợi ý chèn nhanh:
                        </span>
                        {getContextualTokens(ex).map((tok, tIdx) => (
                          <button
                            key={tIdx}
                            type="button"
                            onClick={() => {
                              const cur = String(answers[ex.id] ?? "").trim();
                              const sep = cur ? " " : "";
                              setAnswers((prev) => ({
                                ...prev,
                                [ex.id]: `${cur}${sep}${tok}`,
                              }));
                            }}
                            className="px-2.5 py-1 border border-[#d4d4d8] bg-[#fafafa] hover:border-[#111111] font-devanagari text-base cursor-pointer"
                          >
                            {tok}
                          </button>
                        ))}
                      </div>
                    )}

                    {/* Virtual Devanagari Character Keypad */}
                    {!isSubmitted && activeKeypadId === ex.id && (
                      <div className="border border-[#111111] bg-[#fafafa] p-3 space-y-2">
                        <div className="flex items-center justify-between text-[11px] font-mono-academic uppercase text-[#52525b]">
                          <span>Bàn phím ảo Devanagari</span>
                          <div className="flex items-center gap-2">
                            <button
                              type="button"
                              onClick={() => appendChar(ex.id, " ")}
                              className="px-2 py-1 border border-[#111111] bg-white text-[#111111] cursor-pointer"
                            >
                              Khoảng trắng
                            </button>
                            <button
                              type="button"
                              onClick={() => backspaceChar(ex.id)}
                              className="px-2 py-1 border border-[#111111] bg-white text-[#111111] flex items-center gap-1 cursor-pointer"
                            >
                              <Delete className="w-3.5 h-3.5" /> Xóa
                            </button>
                          </div>
                        </div>
                        <div className="flex flex-wrap gap-1">
                          {QUICK_DEVANAGARI_KEYS.map((ch) => (
                            <button
                              key={ch}
                              type="button"
                              onClick={() => appendChar(ex.id, ch)}
                              className="min-w-[36px] h-9 border border-[#d4d4d8] bg-white hover:bg-[#111111] hover:text-white font-devanagari text-lg flex items-center justify-center cursor-pointer"
                            >
                              {ch}
                            </button>
                          ))}
                        </div>
                      </div>
                    )}
                  </div>
                )}

                {/* SOV Scramble Interactive Builder */}
                {ex.type === "scramble" && ex.tokens && (
                  <div className="space-y-3">
                    {/* Answer Assembly Box */}
                    <div className="min-h-[60px] border-2 border-dashed border-[#111111] bg-[#fafafa] p-3 flex flex-wrap items-center gap-2">
                      {pickedIndices.length === 0 ? (
                        <span className="text-xs font-mono-academic text-[#71717a]">
                          Nhấp lần lượt các khối từ bên dưới để ghép thành câu chuẩn SOV...
                        </span>
                      ) : (
                        pickedIndices.map((tokenIdx, pos) => (
                          <button
                            key={`${tokenIdx}-${pos}`}
                            type="button"
                            disabled={isSubmitted}
                            onClick={() => {
                              setScrambleState((prev) => ({
                                ...prev,
                                [ex.id]: (prev[ex.id] ?? []).filter((_, i) => i !== pos),
                              }));
                            }}
                            className="px-3 py-1.5 bg-[#111111] text-white font-devanagari text-xl cursor-pointer disabled:cursor-default"
                          >
                            {ex.tokens![tokenIdx]}
                          </button>
                        ))
                      )}
                    </div>

                    {/* Available Tokens */}
                    <div className="flex flex-wrap gap-2">
                      {ex.tokens.map((tok, tIdx) => {
                        const used = pickedIndices.includes(tIdx);
                        return (
                          <button
                            key={tIdx}
                            type="button"
                            disabled={used || isSubmitted}
                            onClick={() => {
                              setScrambleState((prev) => ({
                                ...prev,
                                [ex.id]: [...(prev[ex.id] ?? []), tIdx],
                              }));
                            }}
                            className={`px-3.5 py-2 border font-devanagari text-xl min-h-[44px] cursor-pointer transition-colors ${
                              used
                                ? "border-[#e4e4e7] text-[#a1a1aa] bg-[#fafafa] cursor-default"
                                : "border-[#111111] bg-white text-[#111111] hover:bg-[#111111] hover:text-white"
                            }`}
                          >
                            {tok}
                          </button>
                        );
                      })}
                    </div>
                  </div>
                )}

                {/* Check Button & Result Explanation */}
                <div className="pt-2 flex flex-wrap items-center justify-between gap-3">
                  {!isSubmitted ? (
                    <button
                      type="button"
                      onClick={() => submitQuestion(ex.id)}
                      className="btn-ink px-5 py-2.5 text-xs font-mono-academic uppercase tracking-wider min-h-[44px] cursor-pointer"
                    >
                      Kiểm tra đáp án
                    </button>
                  ) : (
                    <div className="w-full border-t border-[#111111] pt-3 space-y-2">
                      <div className="flex items-center gap-2 font-mono-academic text-xs uppercase tracking-wider font-semibold">
                        {isRight ? (
                          <span className="inline-flex items-center gap-1.5 bg-[#111111] text-white px-2.5 py-1">
                            <Check className="w-3.5 h-3.5" /> Chính xác
                          </span>
                        ) : (
                          <span className="inline-flex items-center gap-1.5 border border-[#111111] bg-white text-[#111111] px-2.5 py-1">
                            <X className="w-3.5 h-3.5" /> Chưa chính xác
                          </span>
                        )}
                        {!isRight && (
                          <span className="font-devanagari text-base normal-case tracking-normal text-[#111111]">
                            Đáp án đúng:{" "}
                            <strong>
                              {ex.options && typeof ex.correctAnswer === "number"
                                ? ex.options[ex.correctAnswer]
                                : String(ex.correctAnswer)}
                            </strong>
                          </span>
                        )}
                      </div>
                      <p className="text-sm text-[#3f3f46] leading-relaxed">
                        <strong className="text-[#111111]">Giải thích học thuật:</strong>{" "}
                        {ex.explanation}
                      </p>
                    </div>
                  )}
                </div>
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
};

