import React, { useEffect, useState } from "react";
import { Link, useNavigate, useParams } from "react-router-dom";
import {
  ArrowLeft,
  ArrowRight,
  BookOpen,
  Check,
  ClipboardCheck,
  Film,
  Headphones,
  Volume2,
} from "lucide-react";
import { LESSONS, VOCAB_CARDS, getLessonById } from "../lib/data";
import { playAudioFile } from "../lib/audio";
import { useProgress } from "../context/ProgressContext";
import { LessonVideoPlayer } from "../components/LessonVideoPlayer";
import { ShadowingAudioPlayer } from "../components/ShadowingAudioPlayer";
import { ExerciseEngine } from "../components/ExerciseEngine";

type TabId = "video" | "theory" | "shadowing" | "exercises";

const TABS: { id: TabId; numeral: string; label: string; icon: React.ComponentType<{ className?: string }> }[] = [
  { id: "video", numeral: "1", label: "Video Khẩu hình", icon: Film },
  { id: "theory", numeral: "2", label: "Lý thuyết & Từ vựng", icon: BookOpen },
  { id: "shadowing", numeral: "3", label: "Mẫu câu & Shadowing", icon: Headphones },
  { id: "exercises", numeral: "4", label: "Bài tập thực hành", icon: ClipboardCheck },
];

export const LessonsPage: React.FC = () => {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();
  const { progress, toggleLessonComplete } = useProgress();

  const lesson = (id ? getLessonById(id) : LESSONS[0]) ?? LESSONS[0];
  const [trackFilter, setTrackFilter] = useState<"all" | 1 | 2>("all");
  const [phaseFilter, setPhaseFilter] = useState<number | "all">("all");
  const [activeTab, setActiveTab] = useState<TabId>("video");

  useEffect(() => {
    if (!id) {
      navigate("/lessons/l1", { replace: true });
    }
  }, [id, navigate]);

  const filteredLessons = LESSONS.filter((l) => {
    if (trackFilter === 1 && l.phase > 6) return false;
    if (trackFilter === 2 && l.phase <= 6) return false;
    if (phaseFilter !== "all" && l.phase !== phaseFilter) return false;
    return true;
  });

  const visiblePhasePills =
    trackFilter === 1
      ? [1, 2, 3, 4, 5, 6]
      : trackFilter === 2
        ? [7, 8, 9, 10, 11, 12]
        : [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12];

  const isCompleted = progress.completedLessons.includes(lesson.id);
  const prevLesson = lesson.number > 1 ? LESSONS[lesson.number - 2] : null;
  const nextLesson = lesson.number < LESSONS.length ? LESSONS[lesson.number] : null;

  // Map 10 phase-aligned vocabulary cards to each lesson (4 lessons/phase × 10 = 40 words/phase = 240 total)
  const phaseVocab = VOCAB_CARDS.filter((v) => v.phase === lesson.phase);
  const slotInPhase = (lesson.number - 1) % 4;
  const lessonVocab = phaseVocab.slice(slotInPhase * 10, slotInPhase * 10 + 10);

  return (
    <div className="grid grid-cols-1 lg:grid-cols-12 gap-8 items-start">
      {/* Left Sidebar: 24-Lesson Index */}
      <aside className="lg:col-span-4 xl:col-span-3 border border-[#111111] bg-white lg:sticky lg:top-20">
        <div className="p-4 border-b border-[#111111] bg-[#fafafa] space-y-3">
          <div className="flex items-center justify-between">
            <h2 className="font-mono-academic text-xs uppercase tracking-widest font-semibold">
              Danh mục {LESSONS.length} bài học
            </h2>
            <span className="font-mono-academic text-xs text-[#52525b]">
              {progress.completedLessons.length}/{LESSONS.length}
            </span>
          </div>

          {/* Track I / Track II Switcher */}
          <div className="grid grid-cols-3 gap-1">
            {(
              [
                ["all", "Tất cả"],
                [1, "Tập I"],
                [2, "Tập II"],
              ] as const
            ).map(([val, lbl]) => (
              <button
                key={String(val)}
                type="button"
                onClick={() => {
                  setTrackFilter(val);
                  setPhaseFilter("all");
                }}
                className={`px-2 py-1 text-[11px] font-mono-academic uppercase border cursor-pointer ${
                  trackFilter === val
                    ? "bg-[#111111] text-white border-[#111111]"
                    : "bg-white text-[#111111] border-[#d4d4d8]"
                }`}
              >
                {lbl}
              </button>
            ))}
          </div>

          {/* Phase Filter Pills */}
          <div className="flex flex-wrap gap-1">
            <button
              type="button"
              onClick={() => setPhaseFilter("all")}
              className={`px-2 py-1 text-[11px] font-mono-academic border cursor-pointer ${phaseFilter === "all"
                  ? "bg-[#111111] text-white border-[#111111]"
                  : "bg-white text-[#111111] border-[#d4d4d8]"
                }`}
            >
              Tất cả
            </button>
            {visiblePhasePills.map((p) => (
              <button
                key={p}
                type="button"
                onClick={() => setPhaseFilter(p)}
                className={`px-2 py-1 text-[11px] font-mono-academic border cursor-pointer ${phaseFilter === p
                    ? "bg-[#111111] text-white border-[#111111]"
                    : "bg-white text-[#111111] border-[#d4d4d8]"
                  }`}
              >
                C{p}
              </button>
            ))}
          </div>
        </div>

        <div className="max-h-[420px] lg:max-h-[calc(100vh-220px)] overflow-y-auto divide-y divide-[#e4e4e7]">
          {filteredLessons.map((item) => {
            const active = item.id === lesson.id;
            const done = progress.completedLessons.includes(item.id);
            return (
              <Link
                key={item.id}
                to={`/lessons/${item.id}`}
                className={`block px-3.5 py-2.5 transition-colors ${active
                    ? "bg-[#111111] text-white"
                    : "bg-white text-[#111111] hover:bg-[#fafafa]"
                  }`}
              >
                <div className="flex items-start gap-2.5">
                  <span
                    className={`w-5 h-5 shrink-0 border flex items-center justify-center font-mono-academic text-[10px] mt-0.5 ${active
                        ? "border-white text-white"
                        : done
                          ? "bg-[#111111] text-white border-[#111111]"
                          : "border-[#a1a1aa] text-[#52525b]"
                      }`}
                  >
                    {done ? <Check className="w-3 h-3" /> : item.number}
                  </span>
                  <div className="min-w-0 flex-1">
                    <p className="text-xs font-medium leading-snug line-clamp-2">
                      Bài {item.number}: {item.title}
                    </p>
                    <p
                      className={`font-mono-academic text-[10px] mt-0.5 ${active ? "text-[#d4d4d8]" : "text-[#71717a]"
                        }`}
                    >
                      Chặng {item.phase} · {item.dayRange}
                    </p>
                  </div>
                </div>
              </Link>
            );
          })}
        </div>
      </aside>

      {/* Right Main Lesson Monograph */}
      <div className="lg:col-span-8 xl:col-span-9 space-y-6 min-w-0">
        {/* Lesson Title Plate */}
        <header className="border-b-2 border-[#111111] pb-5 space-y-3">
          <div className="flex flex-wrap items-center justify-between gap-2">
            <span className="font-mono-academic text-xs uppercase tracking-widest text-[#52525b]">
              {lesson.phase <= 6 ? "TẬP I" : "TẬP II"} · CHẶNG {lesson.phase} · BÀI {String(lesson.number).padStart(2, "0")} · {lesson.dayRange}
            </span>
            <span className="font-mono-academic text-[11px] text-[#52525b]">
              Tham chiếu: {lesson.textbookRef}
            </span>
          </div>

          <p className="font-devanagari text-3xl sm:text-4xl font-bold text-[#0a0a0a]">
            {lesson.hindiTitle}
          </p>

          <h1 className="font-serif-academic text-2xl sm:text-3xl font-bold text-[#111111]">
            Bài {lesson.number}: {lesson.title}
          </h1>

          <p className="text-sm sm:text-base text-[#3f3f46] leading-relaxed">
            {lesson.summary}
          </p>

          {/* Formula Banner */}
          <div className="border-y-2 border-[#111111] bg-[#fafafa] px-4 py-3 flex flex-col sm:flex-row sm:items-center gap-2 sm:gap-4">
            <span className="font-mono-academic text-[11px] uppercase tracking-widest text-[#52525b] shrink-0">
              CÔNG THỨC CỐT LÕI:
            </span>
            <span className="font-devanagari text-lg sm:text-xl font-semibold text-[#111111]">
              {lesson.formula}
            </span>
          </div>
        </header>

        {/* 4 Seamless Module Tabs */}
        <div className="grid grid-cols-2 sm:grid-cols-4 border border-[#111111] bg-white">
          {TABS.map((t) => {
            const Icon = t.icon;
            const active = activeTab === t.id;
            return (
              <button
                key={t.id}
                type="button"
                onClick={() => setActiveTab(t.id)}
                className={`px-3 py-3 text-xs font-mono-academic uppercase tracking-wider flex items-center justify-center gap-2 border-r last:border-r-0 border-b sm:border-b-0 border-[#111111] min-h-[46px] cursor-pointer transition-colors ${active
                    ? "bg-[#111111] text-white font-semibold"
                    : "bg-white text-[#111111] hover:bg-[#fafafa]"
                  }`}
              >
                <Icon className="w-3.5 h-3.5 shrink-0" />
                <span className="truncate">
                  {t.numeral}. {t.label}
                </span>
              </button>
            );
          })}
        </div>

        {/* Tab Body */}
        <div>
          {activeTab === "video" && <LessonVideoPlayer lesson={lesson} />}

          {activeTab === "theory" && (
            <div className="space-y-5">
              {/* 3 Monograph Concept Cards */}
              <div className="space-y-4">
                {lesson.concepts.map((c, idx) => (
                  <article
                    key={idx}
                    className="border border-[#111111] bg-white p-5 sm:p-6 space-y-2"
                  >
                    <p className="font-mono-academic text-[11px] uppercase tracking-widest text-[#52525b]">
                      MỤC §{lesson.number}.{idx + 1}
                    </p>
                    <h3 className="font-serif-academic text-xl font-bold text-[#111111]">
                      {c.heading}
                    </h3>
                    <p className="text-sm sm:text-[15px] text-[#27272a] leading-relaxed font-devanagari-sans">
                      {c.body}
                    </p>
                  </article>
                ))}
              </div>

              {/* Cultural & Vietnamese Contrastive Notes */}
              {(lesson.vietnameseContrast || lesson.culturalNote) && (
                <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                  {lesson.vietnameseContrast && (
                    <div className="border-2 border-[#111111] bg-[#fafafa] p-5 space-y-1.5">
                      <p className="font-mono-academic text-[11px] uppercase tracking-widest text-[#52525b]">
                        ĐỐI CHIẾU NGÔN NGỮ VIỆT – HINDI
                      </p>
                      <p className="text-sm text-[#111111] leading-relaxed">
                        {lesson.vietnameseContrast}
                      </p>
                    </div>
                  )}
                  {lesson.culturalNote && (
                    <div className="border border-[#111111] bg-white p-5 space-y-1.5">
                      <p className="font-mono-academic text-[11px] uppercase tracking-widest text-[#52525b]">
                        GHI CHÚ HỌC THUẬT &amp; VĂN HÓA ẤN ĐỘ
                      </p>
                      <p className="text-sm text-[#27272a] leading-relaxed">
                        {lesson.culturalNote}
                      </p>
                    </div>
                  )}
                </div>
              )}

              {/* Interactive FSI / UT Austin Substitution Pattern Drill */}
              {lesson.patternDrill && (
                <div className="border-2 border-[#111111] bg-white">
                  <div className="px-5 py-3.5 border-b border-[#111111] bg-[#111111] text-white space-y-1">
                    <div className="flex flex-wrap items-center justify-between gap-2">
                      <h3 className="font-mono-academic text-xs uppercase tracking-widest font-semibold">
                        KHUNG KHOAN PHẢN XẠ MẪU · {lesson.patternDrill.title}
                      </h3>
                      <span className="font-mono-academic text-[10px] text-[#d4d4d8]">
                        {lesson.patternDrill.source}
                      </span>
                    </div>
                    <p className="font-devanagari text-lg font-semibold text-white">
                      {lesson.patternDrill.patternHi}
                    </p>
                    <p className="text-xs text-[#d4d4d8]">{lesson.patternDrill.patternVi}</p>
                  </div>
                  <div className="divide-y divide-[#e4e4e7]">
                    {lesson.patternDrill.slots.map((slot, sIdx) => (
                      <div
                        key={slot.id}
                        className="p-4 sm:px-5 flex items-center justify-between gap-4 hover:bg-[#fafafa]"
                      >
                        <div className="space-y-0.5 min-w-0">
                          <span className="font-mono-academic text-[10px] uppercase text-[#52525b]">
                            MẪU 0{sIdx + 1}
                          </span>
                          <p className="font-devanagari text-xl font-bold text-[#111111]">
                            {slot.hi}
                          </p>
                          {!progress.hideRomanization && (
                            <p className="font-mono-academic text-xs text-[#52525b]">{slot.ro}</p>
                          )}
                          <p className="text-xs sm:text-sm text-[#27272a]">{slot.vi}</p>
                        </div>
                        <button
                          type="button"
                          onClick={() => playAudioFile(slot.audioUrl)}
                          className="btn-outline-ink px-3 py-2 text-xs font-mono-academic flex items-center gap-1.5 shrink-0 cursor-pointer"
                        >
                          <Volume2 className="w-3.5 h-3.5" />
                          <span>Nghe mẫu</span>
                        </button>
                      </div>
                    ))}
                  </div>
                </div>
              )}

              {/* Structural Visual Breakdown Table */}
              <div className="border-2 border-[#111111] bg-white">
                <div className="px-5 py-3 border-b border-[#111111] bg-[#fafafa]">
                  <h3 className="font-mono-academic text-xs uppercase tracking-widest font-semibold">
                    Bảng phân giải hình thái học trọng tâm
                  </h3>
                </div>
                <div className="divide-y divide-[#e4e4e7]">
                  {lesson.video.breakdown.map((step, i) => (
                    <div
                      key={i}
                      className="p-4 sm:px-5 grid grid-cols-1 md:grid-cols-12 gap-3 items-center"
                    >
                      <div className="md:col-span-3 font-mono-academic text-xs uppercase text-[#52525b]">
                        {step.label}
                      </div>
                      <div className="md:col-span-4">
                        <p className="font-devanagari text-xl font-semibold text-[#111111]">
                          {step.devanagari}
                        </p>
                        {!progress.hideRomanization && (
                          <p className="font-mono-academic text-xs text-[#52525b]">{step.roman}</p>
                        )}
                      </div>
                      <div className="md:col-span-5 text-sm text-[#3f3f46]">{step.note}</div>
                    </div>
                  ))}
                </div>
              </div>

              {/* Dedicated Lesson Core Vocabulary (10 words with audio + gender) */}
              {lessonVocab.length > 0 && (
                <div className="border-2 border-[#111111] bg-white">
                  <div className="px-5 py-3 border-b border-[#111111] bg-[#fafafa] flex flex-wrap items-center justify-between gap-2">
                    <h3 className="font-mono-academic text-xs uppercase tracking-widest font-semibold">
                      Từ vựng trọng tâm của Bài {lesson.number} ({lessonVocab.length} từ · Có Audio bản xứ)
                    </h3>
                    <Link
                      to="/flashcards"
                      className="font-mono-academic text-[11px] underline text-[#111111]"
                    >
                      Ôn toàn bộ {VOCAB_CARDS.length} thẻ SM-2 →
                    </Link>
                  </div>
                  <div className="divide-y divide-[#e4e4e7]">
                    {lessonVocab.map((v) => (
                      <div
                        key={v.id}
                        className="px-5 py-3 flex flex-col sm:flex-row sm:items-center justify-between gap-3 hover:bg-[#fafafa]"
                      >
                        <div className="flex flex-wrap items-baseline gap-3">
                          <span className="font-devanagari text-2xl font-bold text-[#111111] min-w-[110px]">
                            {v.hi}
                          </span>
                          {!progress.hideRomanization && (
                            <span className="font-mono-academic text-xs text-[#52525b]">
                              {v.ro}
                            </span>
                          )}
                          <span className="font-mono-academic text-[10px] border border-[#d4d4d8] px-1.5 py-0.5 text-[#52525b]">
                            {v.partOfSpeech}
                          </span>
                          {v.gender === "m" && (
                            <span className="font-mono-academic text-[10px] border border-[#111111] px-1.5 py-0.5 font-semibold">
                              m.
                            </span>
                          )}
                          {v.gender === "f" && (
                            <span className="font-mono-academic text-[10px] bg-[#111111] text-white px-1.5 py-0.5 font-semibold">
                              f.
                            </span>
                          )}
                          {v.takesNe && (
                            <span className="font-mono-academic text-[10px] border border-[#111111] bg-[#f4f4f5] px-1.5 py-0.5">
                              N
                            </span>
                          )}
                          <span className="text-sm font-medium text-[#111111]">— {v.vi}</span>
                        </div>
                        <button
                          type="button"
                          onClick={() => playAudioFile(v.audioUrl)}
                          className="btn-outline-ink px-3 py-1.5 text-xs font-mono-academic inline-flex items-center gap-1.5 self-start sm:self-center min-h-[36px] cursor-pointer"
                        >
                          <Volume2 className="w-3.5 h-3.5" /> Nghe
                        </button>
                      </div>
                    ))}
                  </div>
                </div>
              )}
            </div>
          )}

          {activeTab === "shadowing" && <ShadowingAudioPlayer lesson={lesson} />}

          {activeTab === "exercises" && <ExerciseEngine lesson={lesson} />}
        </div>

        {/* Bottom Completion & Prev/Next Bar */}
        <footer className="border-t-2 border-[#111111] pt-5 flex flex-wrap items-center justify-between gap-4">
          <button
            type="button"
            onClick={() => toggleLessonComplete(lesson.id)}
            className={`px-5 py-3 text-xs font-mono-academic uppercase tracking-wider border inline-flex items-center gap-2 min-h-[44px] cursor-pointer ${isCompleted
                ? "bg-[#111111] text-white border-[#111111]"
                : "bg-white text-[#111111] border-[#111111] hover:bg-[#111111] hover:text-white"
              }`}
          >
            <Check className="w-4 h-4" />
            <span>
              {isCompleted ? "Đã hoàn thành bài học này" : "Đánh dấu hoàn thành bài học"}
            </span>
          </button>

          <div className="flex items-center gap-2">
            {prevLesson && (
              <Link
                to={`/lessons/${prevLesson.id}`}
                className="btn-outline-ink px-4 py-2.5 text-xs font-mono-academic uppercase tracking-wider inline-flex items-center gap-1.5 min-h-[44px]"
              >
                <ArrowLeft className="w-3.5 h-3.5" />
                <span>Bài {prevLesson.number}</span>
              </Link>
            )}
            {nextLesson && (
              <Link
                to={`/lessons/${nextLesson.id}`}
                className="btn-ink px-4 py-2.5 text-xs font-mono-academic uppercase tracking-wider inline-flex items-center gap-1.5 min-h-[44px]"
              >
                <span>Bài {nextLesson.number}</span>
                <ArrowRight className="w-3.5 h-3.5" />
              </Link>
            )}
          </div>
        </footer>
      </div>
    </div>
  );
};

