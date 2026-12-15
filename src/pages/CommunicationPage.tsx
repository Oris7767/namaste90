import React, { useEffect, useRef, useState } from "react";
import { Link, useNavigate, useParams } from "react-router-dom";
import {
  Check,
  ClipboardCheck,
  Film,
  Headphones,
  MessageSquare,
  Pause,
  Play,
  Volume2,
  X,
} from "lucide-react";
import { COMMUNICATION_SCENARIOS, getScenarioById } from "../lib/data";
import { useProgress } from "../context/ProgressContext";
import { playAudioFile } from "../lib/audio";
import { CommunicationVideoPlayer } from "../components/CommunicationVideoPlayer";
import { pickKeyArticulation } from "../lib/hindiPhonetics";
import { ArticulatoryDiagram } from "../remotion/ArticulatoryDiagram";
import type { ShadowingTimestamp } from "../types/curriculum";
import { readJsonStorage, writeJsonStorage } from "../lib/storage";

interface SavedCommQuiz {
  answers: Record<string, number>;
  submitted: Record<string, boolean>;
}

const COMM_QUIZ_KEY = "namaste90_comm_quizzes_v1";

function loadCommQuiz(scenarioId: string): SavedCommQuiz {
  const all = readJsonStorage<Record<string, SavedCommQuiz>>(COMM_QUIZ_KEY, {});
  const item = all[scenarioId];
  return item && typeof item === "object"
    ? { answers: item.answers ?? {}, submitted: item.submitted ?? {} }
    : { answers: {}, submitted: {} };
}

function saveCommQuiz(scenarioId: string, state: SavedCommQuiz): void {
  const all = readJsonStorage<Record<string, SavedCommQuiz>>(COMM_QUIZ_KEY, {});
  all[scenarioId] = state;
  writeJsonStorage(COMM_QUIZ_KEY, all);
}

type CommTab = "video" | "phrases" | "dialogue" | "quiz";

export const CommunicationPage: React.FC = () => {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();
  const { progress } = useProgress();

  const scenario = (id ? getScenarioById(id) : COMMUNICATION_SCENARIOS[0]) ?? COMMUNICATION_SCENARIOS[0];
  const [tab, setTab] = useState<CommTab>("video");
  const [selectedPhraseId, setSelectedPhraseId] = useState<string>(scenario.phrases[0].id);

  // Shadowing audio player state for phrases
  const shadowRef = useRef<HTMLAudioElement>(null);
  const [shadowPlaying, setShadowPlaying] = useState(false);
  const [shadowTime, setShadowTime] = useState(0);
  const [timestamps, setTimestamps] = useState<ShadowingTimestamp[]>([]);

  // Quiz state (persisted per scenario)
  const [loadedScenarioId, setLoadedScenarioId] = useState<string>(scenario.id);
  const [quizAns, setQuizAns] = useState<Record<string, number>>(
    () => loadCommQuiz(scenario.id).answers
  );
  const [quizSub, setQuizSub] = useState<Record<string, boolean>>(
    () => loadCommQuiz(scenario.id).submitted
  );

  useEffect(() => {
    if (!id) {
      navigate(`/communication/${COMMUNICATION_SCENARIOS[0].slug}`, { replace: true });
    }
  }, [id, navigate]);

  useEffect(() => {
    setSelectedPhraseId(scenario.phrases[0].id);
    setShadowPlaying(false);
    setShadowTime(0);
    const saved = loadCommQuiz(scenario.id);
    setQuizAns(saved.answers);
    setQuizSub(saved.submitted);
    setLoadedScenarioId(scenario.id);

    let active = true;
    fetch(scenario.shadowingAudio.timestampsUrl)
      .then((r) => (r.ok ? r.json() : []))
      .then((d: ShadowingTimestamp[]) => {
        if (active) setTimestamps(d);
      })
      .catch(() => {
        if (active) setTimestamps([]);
      });
    return () => {
      active = false;
    };
  }, [scenario]);

  useEffect(() => {
    if (loadedScenarioId !== scenario.id) return;
    saveCommQuiz(scenario.id, { answers: quizAns, submitted: quizSub });
  }, [scenario.id, loadedScenarioId, quizAns, quizSub]);

  const activePhrase =
    scenario.phrases.find((p) => p.id === selectedPhraseId) ?? scenario.phrases[0];
  const keyArtic = pickKeyArticulation(activePhrase.hi);
  const activeSeg = timestamps.find((t) => shadowTime >= t.startSec && shadowTime < t.endSec);

  const toggleShadow = () => {
    const el = shadowRef.current;
    if (!el) return;
    if (el.paused) {
      el.play();
      setShadowPlaying(true);
    } else {
      el.pause();
      setShadowPlaying(false);
    }
  };

  return (
    <div className="grid grid-cols-1 lg:grid-cols-12 gap-8 items-start">
      {/* Left Sidebar: 8 Real-World Scenarios */}
      <aside className="lg:col-span-4 xl:col-span-3 border border-[#111111] bg-white lg:sticky lg:top-20">
        <div className="p-4 border-b border-[#111111] bg-[#fafafa]">
          <p className="font-mono-academic text-[11px] uppercase tracking-widest text-[#52525b]">
            8 CHỦ ĐỀ · 80 MẪU CÂU THỰC CHIẾN
          </p>
          <h2 className="font-serif-academic text-lg font-bold mt-0.5">
            Giao Tiếp Tiếng Hindi Thực Tế
          </h2>
        </div>

        <div className="divide-y divide-[#e4e4e7]">
          {COMMUNICATION_SCENARIOS.map((sc) => {
            const active = sc.id === scenario.id;
            return (
              <Link
                key={sc.id}
                to={`/communication/${sc.slug}`}
                className={`block px-4 py-3 transition-colors ${active ? "bg-[#111111] text-white" : "bg-white text-[#111111] hover:bg-[#fafafa]"
                  }`}
              >
                <div className="flex items-start gap-3">
                  <span
                    className={`font-mono-academic text-xs px-1.5 py-0.5 border shrink-0 mt-0.5 ${active ? "border-white text-white" : "border-[#111111] text-[#111111]"
                      }`}
                  >
                    0{sc.number}
                  </span>
                  <div className="min-w-0">
                    <p className="text-xs font-semibold leading-snug">{sc.title}</p>
                    <p
                      className={`font-devanagari text-sm mt-0.5 ${active ? "text-[#d4d4d8]" : "text-[#52525b]"
                        }`}
                    >
                      {sc.hindiTitle}
                    </p>
                  </div>
                </div>
              </Link>
            );
          })}
        </div>
      </aside>

      {/* Main Content Area */}
      <div className="lg:col-span-8 xl:col-span-9 space-y-6 min-w-0">
        {/* Scenario Monograph Header */}
        <header className="border-b-2 border-[#111111] pb-5 space-y-3">
          <div className="flex flex-wrap items-center justify-between gap-2 font-mono-academic text-xs uppercase tracking-widest text-[#52525b]">
            <span>TÌNH HUỐNG 0{scenario.number} / 08 · TRÌNH ĐỘ {scenario.level}</span>
            <span>10 MẪU CÂU · HỘI THOẠI 2 GIỌNG · VIDEO KHẨU HÌNH</span>
          </div>

          <p className="font-devanagari text-3xl sm:text-4xl font-bold text-[#0a0a0a]">
            {scenario.hindiTitle}
          </p>
          <h1 className="font-serif-academic text-2xl sm:text-3xl font-bold">
            {scenario.title}
          </h1>
          <p className="text-sm sm:text-base text-[#3f3f46] leading-relaxed">
            {scenario.summary}
          </p>

          {/* Key Vocabulary Strip */}
          <div className="grid grid-cols-2 sm:grid-cols-5 gap-2 pt-1">
            {scenario.keyVocab.map((kv, i) => (
              <div key={i} className="border border-[#111111] bg-[#fafafa] px-3 py-2">
                <p className="font-devanagari text-xl font-bold text-[#111111]">{kv.hi}</p>
                {!progress.hideRomanization && (
                  <p className="font-mono-academic text-[11px] text-[#52525b]">
                    {kv.ro} {kv.gender ? `[${kv.gender}.]` : ""}
                  </p>
                )}
                <p className="text-xs text-[#27272a] mt-0.5">{kv.vi}</p>
              </div>
            ))}
          </div>

          <div className="border-l-4 border-[#111111] bg-[#fafafa] px-4 py-2.5 text-xs text-[#3f3f46]">
            <strong className="font-mono-academic uppercase text-[#111111]">
              Lưu ý văn hóa &amp; ứng xử:{" "}
            </strong>
            {scenario.culturalNote}
          </div>
        </header>

        {/* 4 Tabs */}
        <div className="grid grid-cols-2 sm:grid-cols-4 border border-[#111111] bg-white">
          {(
            [
              { id: "video", label: "1. Video Khẩu hình", icon: Film },
              { id: "phrases", label: "2. 10 Mẫu câu & Shadowing", icon: Headphones },
              { id: "dialogue", label: "3. Hội thoại 2 giọng", icon: MessageSquare },
              { id: "quiz", label: "4. Phản xạ nghe", icon: ClipboardCheck },
            ] as const
          ).map((t) => {
            const Icon = t.icon;
            return (
              <button
                key={t.id}
                type="button"
                onClick={() => setTab(t.id)}
                className={`px-3 py-3 text-xs font-mono-academic uppercase tracking-wider flex items-center justify-center gap-1.5 border-r last:border-r-0 border-b sm:border-b-0 border-[#111111] min-h-[46px] cursor-pointer ${tab === t.id
                  ? "bg-[#111111] text-white font-semibold"
                  : "bg-white text-[#111111] hover:bg-[#fafafa]"
                  }`}
              >
                <Icon className="w-3.5 h-3.5 shrink-0" />
                <span className="truncate">{t.label}</span>
              </button>
            );
          })}
        </div>

        {/* Tab 1: Remotion Video with Live Articulatory Diagram */}
        {tab === "video" && <CommunicationVideoPlayer scenario={scenario} />}

        {/* Tab 2: 10 Situational Phrases + Continuous Shadowing + Articulatory Inspector */}
        {tab === "phrases" && (
          <div className="space-y-6">
            {/* Continuous Shadowing Master Track */}
            <div className="border-2 border-[#111111] bg-white p-4 sm:p-5 flex flex-wrap items-center justify-between gap-4">
              <div>
                <p className="font-mono-academic text-[11px] uppercase tracking-widest text-[#52525b]">
                  TRACK SHADOWING 10 MẪU CÂU ({activeSeg ? `CÂU ${activeSeg.index + 1}` : "0.75x → NGHỈ → 1.0x → NGHỈ"})
                </p>
                <h3 className="font-serif-academic text-lg font-bold mt-0.5">
                  Nghe – nhại liên hoàn toàn bộ mẫu câu chủ đề này
                </h3>
              </div>
              <button
                type="button"
                onClick={toggleShadow}
                className="btn-ink px-4 py-2.5 text-xs font-mono-academic uppercase tracking-wider flex items-center gap-2 min-h-[44px] cursor-pointer"
              >
                {shadowPlaying ? <Pause className="w-4 h-4" /> : <Play className="w-4 h-4" />}
                <span>{shadowPlaying ? "Tạm dừng" : "Phát Track Shadowing"}</span>
              </button>
              <audio
                ref={shadowRef}
                src={scenario.shadowingAudio.url}
                onTimeUpdate={(e) => setShadowTime(e.currentTarget.currentTime)}
                onEnded={() => setShadowPlaying(false)}
                className="hidden"
              />
            </div>

            {/* Live Articulatory Diagram for Selected Phrase */}
            <ArticulatoryDiagram target={keyArtic} compact />

            {/* 10 Phrase Rows */}
            <div className="border border-[#111111] divide-y divide-[#d4d4d8] bg-white">
              {scenario.phrases.map((ph, idx) => {
                const isSelected = ph.id === activePhrase.id;
                const isShadowActive = shadowPlaying && activeSeg?.index === idx;
                return (
                  <div
                    key={ph.id}
                    onClick={() => setSelectedPhraseId(ph.id)}
                    className={`p-4 sm:p-5 flex flex-col md:flex-row md:items-center justify-between gap-4 cursor-pointer transition-colors ${isShadowActive || isSelected ? "bg-[#f4f4f2]" : "bg-white hover:bg-[#fafafa]"
                      }`}
                  >
                    <div className="space-y-1 flex-1">
                      <div className="flex items-center gap-2">
                        <span className="font-mono-academic text-[11px] font-semibold border border-[#111111] px-1.5 py-0.5">
                          {String(idx + 1).padStart(2, "0")}
                        </span>
                        <span className="text-xs text-[#52525b]">{ph.contextNote}</span>
                      </div>
                      <p className="font-devanagari text-2xl font-semibold text-[#111111]">
                        {ph.hi}
                      </p>
                      {!progress.hideRomanization && (
                        <p className="font-mono-academic text-xs text-[#52525b]">{ph.ro}</p>
                      )}
                      <p className="font-serif-academic text-base text-[#111111]">{ph.vi}</p>
                    </div>

                    <div className="flex items-center gap-1.5 shrink-0">
                      <button
                        type="button"
                        onClick={(e) => {
                          e.stopPropagation();
                          setSelectedPhraseId(ph.id);
                          playAudioFile(ph.audioNormalUrl);
                        }}
                        className="btn-ink px-3 py-2 text-xs font-mono-academic inline-flex items-center gap-1.5 min-h-[40px] cursor-pointer"
                      >
                        <Volume2 className="w-3.5 h-3.5" /> 1.0x
                      </button>
                      <button
                        type="button"
                        onClick={(e) => {
                          e.stopPropagation();
                          setSelectedPhraseId(ph.id);
                          playAudioFile(ph.audioSlowUrl);
                        }}
                        className="btn-outline-ink px-3 py-2 text-xs font-mono-academic inline-flex items-center gap-1.5 min-h-[40px] cursor-pointer"
                      >
                        <Volume2 className="w-3.5 h-3.5" /> 0.75x
                      </button>
                    </div>
                  </div>
                );
              })}
            </div>
          </div>
        )}

        {/* Tab 3: Full 2-Speaker Dialogue */}
        {tab === "dialogue" && (
          <div className="border-2 border-[#111111] bg-white">
            <div className="p-5 border-b border-[#111111] bg-[#fafafa] flex flex-wrap items-center justify-between gap-4">
              <div>
                <p className="font-mono-academic text-[11px] uppercase tracking-widest text-[#52525b]">
                  HỘI THOẠI TÌNH HUỐNG 2 GIỌNG (NAM &amp; NỮ)
                </p>
                <h3 className="font-serif-academic text-xl font-bold mt-0.5">
                  {scenario.dialogue.title}
                </h3>
                <p className="text-xs text-[#52525b] mt-1">{scenario.dialogue.setting}</p>
              </div>
              <button
                type="button"
                onClick={() => playAudioFile(scenario.dialogue.fullAudioUrl)}
                className="btn-ink px-4 py-2.5 text-xs font-mono-academic uppercase tracking-wider flex items-center gap-2 min-h-[44px] cursor-pointer"
              >
                <Volume2 className="w-4 h-4" /> Nghe toàn bộ hội thoại
              </button>
            </div>

            <div className="divide-y divide-[#e4e4e7]">
              {scenario.dialogue.lines.map((line) => (
                <div
                  key={line.id}
                  className="p-4 sm:px-5 flex flex-col sm:flex-row sm:items-center justify-between gap-3"
                >
                  <div className="flex items-start gap-4 flex-1">
                    <span
                      className={`w-24 text-center shrink-0 font-mono-academic text-[11px] uppercase px-2 py-1 border mt-1 ${line.voice === "female"
                        ? "bg-[#111111] text-white border-[#111111]"
                        : "bg-white text-[#111111] border-[#111111]"
                        }`}
                    >
                      {line.speaker}
                    </span>
                    <div className="space-y-1">
                      <p className="font-devanagari text-xl font-semibold text-[#111111]">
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
                    onClick={() => playAudioFile(line.audioUrl)}
                    className="btn-outline-ink px-3 py-2 text-xs font-mono-academic inline-flex items-center gap-1.5 min-h-[40px] self-start sm:self-center cursor-pointer"
                  >
                    <Volume2 className="w-3.5 h-3.5" /> Nghe
                  </button>
                </div>
              ))}
            </div>
          </div>
        )}

        {/* Tab 4: Situational Listening Quiz */}
        {tab === "quiz" && (
          <div className="space-y-5">
            {scenario.quiz.map((q, idx) => {
              const done = Boolean(quizSub[q.id]);
              const picked = quizAns[q.id];
              const right = done && picked === q.correctAnswer;
              return (
                <div key={q.id} className="border border-[#111111] bg-white p-5 space-y-4">
                  <div className="flex items-center justify-between gap-3">
                    <span className="font-mono-academic text-xs bg-[#111111] text-white px-2 py-0.5">
                      PHẢN XẠ 0{idx + 1}
                    </span>
                    <button
                      type="button"
                      onClick={() => playAudioFile(q.audioUrl)}
                      className="btn-ink px-3.5 py-2 text-xs font-mono-academic uppercase inline-flex items-center gap-1.5 min-h-[40px] cursor-pointer"
                    >
                      <Volume2 className="w-3.5 h-3.5" /> Nghe câu tình huống
                    </button>
                  </div>

                  <p className="font-serif-academic text-lg font-medium">{q.prompt}</p>

                  <div className="grid grid-cols-1 sm:grid-cols-2 gap-2.5">
                    {q.options.map((opt, oi) => {
                      let cls = "bg-white text-[#111111] border-[#d4d4d8] hover:border-[#111111]";
                      if (done) {
                        if (oi === q.correctAnswer) cls = "bg-[#111111] text-white border-[#111111]";
                        else if (oi === picked) cls = "bg-[#f4f4f5] text-[#71717a] line-through border-[#111111]";
                      } else if (oi === picked) {
                        cls = "bg-[#111111] text-white border-[#111111]";
                      }
                      return (
                        <button
                          key={oi}
                          type="button"
                          disabled={done}
                          onClick={() => setQuizAns((p) => ({ ...p, [q.id]: oi }))}
                          className={`text-left px-4 py-3 border font-devanagari text-lg min-h-[48px] cursor-pointer disabled:cursor-default ${cls}`}
                        >
                          {String.fromCharCode(65 + oi)}. {opt}
                        </button>
                      );
                    })}
                  </div>

                  {!done ? (
                    <button
                      type="button"
                      onClick={() => setQuizSub((p) => ({ ...p, [q.id]: true }))}
                      className="btn-ink px-4 py-2 text-xs font-mono-academic uppercase min-h-[40px] cursor-pointer"
                    >
                      Kiểm tra
                    </button>
                  ) : (
                    <div className="border-t border-[#111111] pt-3 space-y-1.5 text-sm">
                      <p className="font-mono-academic text-xs uppercase font-semibold inline-flex items-center gap-1.5">
                        {right ? (
                          <>
                            <Check className="w-4 h-4" /> Chính xác
                          </>
                        ) : (
                          <>
                            <X className="w-4 h-4" /> Chưa chính xác
                          </>
                        )}
                      </p>
                      <p className="text-[#3f3f46]">{q.explanation}</p>
                    </div>
                  )}
                </div>
              );
            })}
          </div>
        )}
      </div>
    </div>
  );
};
