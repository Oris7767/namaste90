import React, { useEffect, useMemo, useState } from "react";
import { useSearchParams } from "react-router-dom";
import {
  Award,
  Check,
  CheckCircle2,
  Clock,
  Hash,
  Repeat,
  RotateCcw,
  Volume2,
} from "lucide-react";
import { CHECKPOINTS, FSI_DRILLS, NUMBERS_TIME } from "../lib/data";
import { playAudioFile, stopGlobalAudio } from "../lib/audio";
import { useProgress } from "../context/ProgressContext";
import { readJsonStorage, writeJsonStorage } from "../lib/storage";

interface SavedCheckpointState {
  answers: Record<string, number>;
  submitted: boolean;
}

const CHECKPOINT_ANSWERS_KEY = "namaste90_checkpoint_answers_v1";

function loadCheckpointAnswers(cpId: string): SavedCheckpointState {
  const all = readJsonStorage<Record<string, SavedCheckpointState>>(CHECKPOINT_ANSWERS_KEY, {});
  const item = all[cpId];
  return item && typeof item === "object"
    ? { answers: item.answers ?? {}, submitted: Boolean(item.submitted) }
    : { answers: {}, submitted: false };
}

function saveCheckpointAnswers(cpId: string, state: SavedCheckpointState): void {
  const all = readJsonStorage<Record<string, SavedCheckpointState>>(CHECKPOINT_ANSWERS_KEY, {});
  all[cpId] = state;
  writeJsonStorage(CHECKPOINT_ANSWERS_KEY, all);
}

type LabTab = "numbers" | "clock" | "fsi" | "checkpoints";

const AnalogClockSvg: React.FC<{ hour: number; minute: number; label: string }> = ({
  hour,
  minute,
  label,
}) => {
  const minuteAngle = minute * 6;
  const hourAngle = ((hour % 12) + minute / 60) * 30;
  return (
    <div className="flex flex-col items-center">
      <svg viewBox="0 0 220 220" className="w-48 h-48">
        <circle cx="110" cy="110" r="102" fill="#ffffff" stroke="#111111" strokeWidth="3" />
        <circle cx="110" cy="110" r="95" fill="none" stroke="#111111" strokeWidth="1" />
        {Array.from({ length: 12 }, (_, idx) => {
          const deg = idx * 30;
          const rad = ((deg - 90) * Math.PI) / 180;
          const x1 = 110 + 82 * Math.cos(rad);
          const y1 = 110 + 82 * Math.sin(rad);
          const x2 = 110 + 92 * Math.cos(rad);
          const y2 = 110 + 92 * Math.sin(rad);
          const tx = 110 + 68 * Math.cos(rad);
          const ty = 110 + 68 * Math.sin(rad) + 4;
          const num = idx === 0 ? 12 : idx;
          return (
            <g key={idx}>
              <line
                x1={x1}
                y1={y1}
                x2={x2}
                y2={y2}
                stroke="#111111"
                strokeWidth={idx % 3 === 0 ? 2.5 : 1.2}
              />
              <text
                x={tx}
                y={ty}
                textAnchor="middle"
                fontSize="12"
                fontFamily="IBM Plex Mono, monospace"
                fontWeight={idx % 3 === 0 ? "700" : "400"}
                fill="#111111"
              >
                {num}
              </text>
            </g>
          );
        })}
        {/* Hour hand */}
        <line
          x1="110"
          y1="110"
          x2={110 + 50 * Math.cos(((hourAngle - 90) * Math.PI) / 180)}
          y2={110 + 50 * Math.sin(((hourAngle - 90) * Math.PI) / 180)}
          stroke="#111111"
          strokeWidth="4.5"
          strokeLinecap="square"
        />
        {/* Minute hand */}
        <line
          x1="110"
          y1="110"
          x2={110 + 74 * Math.cos(((minuteAngle - 90) * Math.PI) / 180)}
          y2={110 + 74 * Math.sin(((minuteAngle - 90) * Math.PI) / 180)}
          stroke="#111111"
          strokeWidth="2.5"
          strokeLinecap="square"
        />
        <circle cx="110" cy="110" r="5" fill="#111111" />
      </svg>
      <span className="font-mono-academic text-sm font-bold border border-[#111111] px-3 py-0.5 mt-2 bg-white">
        {label}
      </span>
    </div>
  );
};

export const PracticeLabPage: React.FC = () => {
  const [searchParams, setSearchParams] = useSearchParams();
  const initialTab = (searchParams.get("tab") as LabTab) || "numbers";
  const [tab, setTab] = useState<LabTab>(
    ["numbers", "clock", "fsi", "checkpoints"].includes(initialTab) ? initialTab : "numbers"
  );
  const { progress, toggleDrillComplete, recordCheckpointScore } = useProgress();

  // Audio playback state
  const [playingUrl, setPlayingUrl] = useState<string | null>(null);

  // Numbers tab state
  const [numRange, setNumRange] = useState<"0-20" | "21-50" | "51-80" | "81-100" | "all">("0-20");
  const [numQuizIndex, setNumQuizIndex] = useState<number>(14);
  const [numQuizChoice, setNumQuizChoice] = useState<number | null>(null);

  // Clock tab state
  const [selectedClockId, setSelectedClockId] = useState(NUMBERS_TIME.clockExamples[3].id);

  // FSI tab state
  const [fsiTrack, setFsiTrack] = useState<"all" | 1 | 2>("all");
  const [selectedFsiId, setSelectedFsiId] = useState(FSI_DRILLS[0].id);

  // Checkpoint tab state (persisted per checkpoint)
  const [cpTrack, setCpTrack] = useState<"all" | 1 | 2>("all");
  const [selectedCpId, setSelectedCpId] = useState(CHECKPOINTS[0].id);
  const [loadedCpId, setLoadedCpId] = useState(CHECKPOINTS[0].id);
  const [cpAnswers, setCpAnswers] = useState<Record<string, number>>(
    () => loadCheckpointAnswers(CHECKPOINTS[0].id).answers
  );
  const [cpSubmitted, setCpSubmitted] = useState<boolean>(
    () => loadCheckpointAnswers(CHECKPOINTS[0].id).submitted
  );

  useEffect(() => {
    if (loadedCpId !== selectedCpId) return;
    saveCheckpointAnswers(selectedCpId, { answers: cpAnswers, submitted: cpSubmitted });
  }, [selectedCpId, loadedCpId, cpAnswers, cpSubmitted]);

  const visibleFsi = useMemo(
    () =>
      fsiTrack === "all"
        ? FSI_DRILLS
        : FSI_DRILLS.filter((u) => (fsiTrack === 1 ? u.phase <= 6 : u.phase >= 7)),
    [fsiTrack]
  );

  const visibleCheckpoints = useMemo(
    () =>
      cpTrack === "all"
        ? CHECKPOINTS
        : CHECKPOINTS.filter((c) => (cpTrack === 1 ? c.phase <= 6 : c.phase >= 7)),
    [cpTrack]
  );

  useEffect(() => {
    const paramTab = searchParams.get("tab") as LabTab | null;
    if (paramTab && ["numbers", "clock", "fsi", "checkpoints"].includes(paramTab)) {
      setTab(paramTab);
    }
  }, [searchParams]);

  useEffect(() => {
    return () => stopGlobalAudio();
  }, []);

  const switchTab = (next: LabTab) => {
    setTab(next);
    setSearchParams({ tab: next }, { replace: true });
    stopGlobalAudio();
    setPlayingUrl(null);
  };

  const handlePlay = (url: string, rate = 1.0) => {
    setPlayingUrl(url);
    playAudioFile(url, {
      playbackRate: rate,
      onEnd: () => setPlayingUrl(null),
      onError: () => setPlayingUrl(null),
    });
  };

  // Filtered numbers
  const filteredNumbers = useMemo(() => {
    return NUMBERS_TIME.numbers.filter((n) => {
      if (numRange === "0-20") return n.value <= 20;
      if (numRange === "21-50") return n.value >= 21 && n.value <= 50;
      if (numRange === "51-80") return n.value >= 51 && n.value <= 80;
      if (numRange === "81-100") return n.value >= 81;
      return true;
    });
  }, [numRange]);

  // Listening number quiz options (deterministic + varied around numQuizIndex)
  const numQuizItem = NUMBERS_TIME.numbers[numQuizIndex] ?? NUMBERS_TIME.numbers[14];
  const numQuizOptions = useMemo(() => {
    const pool = new Set<number>([numQuizItem.value]);
    const offsets = [-10, -2, -1, 1, 2, 10, 12, -12];
    for (const off of offsets) {
      if (pool.size >= 4) break;
      const cand = numQuizItem.value + off;
      if (cand >= 0 && cand <= 100) pool.add(cand);
    }
    return Array.from(pool).sort((a, b) => a - b);
  }, [numQuizItem.value]);

  const nextRandomNumberQuiz = () => {
    const next = Math.floor(Math.random() * 101);
    setNumQuizIndex(next);
    setNumQuizChoice(null);
    handlePlay(NUMBERS_TIME.numbers[next].audioUrl);
  };

  const activeClock =
    NUMBERS_TIME.clockExamples.find((c) => c.id === selectedClockId) ??
    NUMBERS_TIME.clockExamples[0];

  const activeFsi = FSI_DRILLS.find((u) => u.id === selectedFsiId) ?? FSI_DRILLS[0];
  const isFsiDone = (progress.completedDrills ?? []).includes(activeFsi.id);

  const activeCp = CHECKPOINTS.find((c) => c.id === selectedCpId) ?? CHECKPOINTS[0];
  const savedCpRecord = (progress.checkpointScores ?? {})[activeCp.id];

  const cpScore = useMemo(() => {
    if (!cpSubmitted) return 0;
    return activeCp.questions.reduce(
      (acc, q) => acc + (cpAnswers[q.id] === q.correctAnswer ? 1 : 0),
      0
    );
  }, [cpSubmitted, activeCp.questions, cpAnswers]);

  return (
    <div className="space-y-8">
      {/* Page Masthead */}
      <section className="border-b-2 border-[#111111] pb-5">
        <p className="font-mono-academic text-xs uppercase tracking-widest text-[#52525b]">
          Phòng Thí Nghiệm Ngôn Ngữ Học · UT Austin &amp; FSI Active Introduction
        </p>
        <h1 className="font-serif-academic text-3xl sm:text-4xl font-bold mt-1">
          Luyện Số đếm, Đồng hồ, {FSI_DRILLS.length} Bài FSI &amp; {CHECKPOINTS.length} Kỳ thi Chặng
        </h1>
        <p className="text-sm text-[#3f3f46] mt-2 max-w-3xl">
          Bốn công cụ chuyên sâu cho toàn bộ lộ trình 180 ngày (Tập I &amp; II): bảng số bất quy tắc 0–100, cách xem giờ Ấn Độ (सवा/डेढ़/ढाई/साढ़े/पौने), {FSI_DRILLS.length} bài khoan phản xạ FSI (từ Chào hỏi đến Giả định, Sai khiến, Bị động &amp; Phân từ) và {CHECKPOINTS.length} bài thi đánh giá từng chặng 15 ngày.
        </p>
      </section>

      {/* Monochrome Tab Switcher */}
      <div className="grid grid-cols-2 lg:grid-cols-4 gap-2">
        {(
          [
            ["numbers", "I. Số đếm 0–100", Hash],
            ["clock", "II. Đồng hồ & Phân số", Clock],
            ["fsi", `III. ${FSI_DRILLS.length} Bài FSI`, Repeat],
            ["checkpoints", `IV. ${CHECKPOINTS.length} Bài thi Chặng`, Award],
          ] as const
        ).map(([key, label, Icon]) => {
          const active = tab === key;
          return (
            <button
              key={key}
              type="button"
              onClick={() => switchTab(key)}
              className={`px-4 py-3 text-xs sm:text-sm font-mono-academic uppercase tracking-wider border-2 flex items-center justify-center gap-2 cursor-pointer transition-colors ${active
                ? "bg-[#111111] text-white border-[#111111]"
                : "bg-white text-[#111111] border-[#d4d4d8] hover:border-[#111111]"
                }`}
            >
              <Icon className="w-4 h-4 shrink-0" />
              <span>{label}</span>
            </button>
          );
        })}
      </div>

      {/* TAB I: NUMBERS 0-100 */}
      {tab === "numbers" && (
        <div className="space-y-8">
          {/* Interactive Listening Dictation Box */}
          <section className="border-2 border-[#111111] bg-[#fafafa] p-5 space-y-4">
            <div className="flex flex-wrap items-center justify-between gap-3">
              <div>
                <p className="font-mono-academic text-xs uppercase tracking-widest text-[#52525b]">
                  Luyện nghe số bất quy tắc 0–100 (Phản xạ đi chợ &amp; nghe giá tiền)
                </p>
                <h2 className="font-serif-academic text-xl font-bold mt-0.5">
                  Nghe âm bản xứ và chọn đúng con số
                </h2>
              </div>
              <div className="flex items-center gap-2">
                <button
                  type="button"
                  onClick={() => handlePlay(numQuizItem.audioUrl)}
                  className="btn-ink px-4 py-2 text-xs font-mono-academic uppercase flex items-center gap-1.5 cursor-pointer"
                >
                  <Volume2 className="w-3.5 h-3.5" />
                  <span>Nghe số hiện tại</span>
                </button>
                <button
                  type="button"
                  onClick={nextRandomNumberQuiz}
                  className="btn-outline-ink px-3.5 py-2 text-xs font-mono-academic uppercase cursor-pointer"
                >
                  Đổi số ngẫu nhiên
                </button>
              </div>
            </div>

            <div className="grid grid-cols-2 sm:grid-cols-4 gap-2.5">
              {numQuizOptions.map((val) => {
                const chosen = numQuizChoice === val;
                const isCorrect = val === numQuizItem.value;
                let cls = "bg-white text-[#111111] border-[#111111] hover:bg-[#f4f4f5]";
                if (numQuizChoice !== null) {
                  if (isCorrect) cls = "bg-[#111111] text-white border-[#111111]";
                  else if (chosen) cls = "bg-[#e4e4e7] text-[#52525b] border-[#111111] line-through";
                }
                const info = NUMBERS_TIME.numbers[val];
                return (
                  <button
                    key={val}
                    type="button"
                    onClick={() => setNumQuizChoice(val)}
                    className={`p-3 border text-center cursor-pointer transition-colors ${cls}`}
                  >
                    <p className="font-mono-academic text-xl font-bold">
                      {val} ({info.devanagariDigit})
                    </p>
                    {numQuizChoice !== null && (
                      <p className="font-devanagari text-sm mt-0.5">{info.hi}</p>
                    )}
                  </button>
                );
              })}
            </div>

            {numQuizChoice !== null && (
              <p className="text-xs font-mono-academic border-l-2 border-[#111111] pl-3">
                {numQuizChoice === numQuizItem.value ? "Chính xác! " : "Chưa chính xác. "}
                Đáp án: {numQuizItem.value} ({numQuizItem.devanagariDigit}) — {numQuizItem.hi} ({numQuizItem.ro}) · {numQuizItem.patternNote}
              </p>
            )}
          </section>

          {/* Filter & Grid 0-100 */}
          <section className="space-y-4">
            <div className="flex flex-wrap items-center justify-between gap-3">
              <h3 className="font-serif-academic text-xl font-bold">
                Bảng đầy đủ 0–100 (Chính tả chuẩn UT Austin Part 1, tr. 221)
              </h3>
              <div className="flex flex-wrap gap-1.5">
                {(["0-20", "21-50", "51-80", "81-100", "all"] as const).map((r) => (
                  <button
                    key={r}
                    type="button"
                    onClick={() => setNumRange(r)}
                    className={`px-3 py-1.5 text-xs font-mono-academic border cursor-pointer ${numRange === r
                      ? "bg-[#111111] text-white border-[#111111]"
                      : "bg-white text-[#111111] border-[#d4d4d8]"
                      }`}
                  >
                    {r === "all" ? "Tất cả (101)" : r}
                  </button>
                ))}
              </div>
            </div>

            <div className="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-5 gap-2.5">
              {filteredNumbers.map((item) => {
                const isPlaying = playingUrl === item.audioUrl;
                return (
                  <button
                    key={item.value}
                    type="button"
                    onClick={() => handlePlay(item.audioUrl)}
                    className={`p-3 border text-left transition-colors cursor-pointer ${isPlaying
                      ? "bg-[#111111] text-white border-[#111111]"
                      : "bg-white text-[#111111] border-[#d4d4d8] hover:border-[#111111]"
                      }`}
                  >
                    <div className="flex items-center justify-between font-mono-academic text-xs">
                      <span className="font-bold">{item.value}</span>
                      <span className="font-devanagari text-sm">{item.devanagariDigit}</span>
                    </div>
                    <p className="font-devanagari text-xl font-bold mt-1">{item.hi}</p>
                    {!progress.hideRomanization && (
                      <p className={`font-mono-academic text-[11px] ${isPlaying ? "text-[#d4d4d8]" : "text-[#52525b]"}`}>
                        {item.ro}
                      </p>
                    )}
                    <p className={`text-[11px] mt-1 ${isPlaying ? "text-[#e4e4e7]" : "text-[#3f3f46]"}`}>
                      {item.vi}
                    </p>
                  </button>
                );
              })}
            </div>
          </section>

          {/* Indian Big Numbers System */}
          <section className="border-2 border-[#111111] bg-white p-5 space-y-3">
            <h3 className="font-serif-academic text-xl font-bold">
              Hệ đơn vị lớn Ấn Độ: Sau · Hazar · Lakh · Crore
            </h3>
            <p className="text-xs text-[#52525b]">
              Hệ thống viết số Ấn Độ tách 3 chữ số ở hàng nghìn rồi tách 2 chữ số cho các hàng tiếp theo: 1,00,000 = 1 Lakh (100 nghìn); 1,00,00,000 = 1 Crore (10 triệu).
            </p>
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-3">
              {NUMBERS_TIME.bigNumbers.map((b) => (
                <div key={b.id} className="border border-[#d4d4d8] p-3.5 bg-[#fafafa] space-y-1.5">
                  <div className="flex items-center justify-between">
                    <span className="font-mono-academic text-xs font-bold">{b.valueLabel}</span>
                    <button
                      type="button"
                      onClick={() => handlePlay(b.audioUrl)}
                      className="p-1.5 border border-[#111111] bg-white hover:bg-[#111111] hover:text-white cursor-pointer"
                    >
                      <Volume2 className="w-3.5 h-3.5" />
                    </button>
                  </div>
                  <p className="font-devanagari text-2xl font-bold">{b.hi}</p>
                  <p className="text-xs text-[#3f3f46]">{b.vi}</p>
                  <p className="font-devanagari text-sm border-t border-[#e4e4e7] pt-1.5">
                    {b.exampleHi}
                  </p>
                  <p className="text-[11px] text-[#52525b]">{b.exampleVi}</p>
                </div>
              ))}
            </div>
          </section>
        </div>
      )}

      {/* TAB II: INDIAN CLOCK & FRACTIONS */}
      {tab === "clock" && (
        <div className="space-y-8">
          {/* Interactive Monochrome Analog Clock */}
          <section className="border-2 border-[#111111] bg-white p-6 grid grid-cols-1 md:grid-cols-12 gap-6 items-center">
            <div className="md:col-span-4 flex justify-center">
              <AnalogClockSvg
                hour={activeClock.hour}
                minute={activeClock.minute}
                label={activeClock.timeLabel}
              />
            </div>

            <div className="md:col-span-8 space-y-4">
              <p className="font-mono-academic text-xs uppercase tracking-widest text-[#52525b]">
                Đồng hồ Ấn Độ tương tác · UT Austin Part 1 §29
              </p>
              <div className="space-y-1.5">
                <p className="font-devanagari text-3xl sm:text-4xl font-bold">{activeClock.hi}</p>
                {!progress.hideRomanization && (
                  <p className="font-mono-academic text-sm text-[#52525b]">{activeClock.ro}</p>
                )}
                <p className="text-base font-medium text-[#111111]">{activeClock.vi}</p>
              </div>
              <p className="text-xs font-mono-academic bg-[#fafafa] border-l-2 border-[#111111] pl-3 py-2">
                Quy tắc: {activeClock.ruleNote}
              </p>
              <button
                type="button"
                onClick={() => handlePlay(activeClock.audioUrl)}
                className="btn-ink px-4 py-2 text-xs font-mono-academic uppercase flex items-center gap-2 cursor-pointer"
              >
                <Volume2 className="w-3.5 h-3.5" />
                <span>Nghe đọc giờ chuẩn bản xứ</span>
              </button>

              <div className="grid grid-cols-4 sm:grid-cols-8 gap-1.5 pt-2 border-t border-[#e4e4e7]">
                {NUMBERS_TIME.clockExamples.map((c) => (
                  <button
                    key={c.id}
                    type="button"
                    onClick={() => {
                      setSelectedClockId(c.id);
                      handlePlay(c.audioUrl);
                    }}
                    className={`py-1.5 text-xs font-mono-academic border cursor-pointer ${c.id === activeClock.id
                      ? "bg-[#111111] text-white border-[#111111]"
                      : "bg-white text-[#111111] border-[#d4d4d8] hover:border-[#111111]"
                      }`}
                  >
                    {c.timeLabel}
                  </button>
                ))}
              </div>
            </div>
          </section>

          {/* 7 Fractions Table */}
          <section className="space-y-3">
            <h3 className="font-serif-academic text-xl font-bold border-b border-[#111111] pb-2">
              7 Phân số đặc biệt tiếng Hindi (Dùng cho Giờ giấc, Cân đo &amp; Tiền bạc)
            </h3>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
              {NUMBERS_TIME.fractions.map((f) => (
                <div key={f.id} className="border border-[#111111] p-4 bg-white space-y-2">
                  <div className="flex items-center justify-between">
                    <span className="font-mono-academic text-xs uppercase font-bold px-2 py-0.5 bg-[#111111] text-white">
                      {f.fractionLabel}
                    </span>
                    <button
                      type="button"
                      onClick={() => handlePlay(f.audioUrl)}
                      className="px-2.5 py-1 text-xs font-mono-academic border border-[#111111] flex items-center gap-1 cursor-pointer hover:bg-[#f4f4f5]"
                    >
                      <Volume2 className="w-3 h-3" />
                      <span>Nghe ví dụ</span>
                    </button>
                  </div>
                  <p className="font-devanagari text-2xl font-bold">{f.hi}</p>
                  {!progress.hideRomanization && (
                    <p className="font-mono-academic text-xs text-[#52525b]">{f.ro}</p>
                  )}
                  <p className="text-sm font-medium">{f.vi}</p>
                  <p className="text-xs text-[#3f3f46]">{f.rule}</p>
                  <div className="border-t border-[#e4e4e7] pt-2 text-xs">
                    <p className="font-devanagari text-base">{f.exampleHi}</p>
                    <p className="text-[#52525b]">{f.exampleVi}</p>
                  </div>
                </div>
              ))}
            </div>
          </section>

          {/* Parts of Day & Postposition Rules */}
          <section className="space-y-3">
            <h3 className="font-serif-academic text-xl font-bold border-b border-[#111111] pb-2">
              Quy tắc dùng giới từ với Buổi trong ngày &amp; Thứ ngày
            </h3>
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-3">
              {NUMBERS_TIME.dayParts.map((d) => (
                <div key={d.id} className="border border-[#d4d4d8] p-4 bg-[#fafafa] space-y-2">
                  <div className="flex items-center justify-between">
                    <p className="font-devanagari text-xl font-bold">{d.hi}</p>
                    <button
                      type="button"
                      onClick={() => handlePlay(d.audioUrl)}
                      className="p-1.5 border border-[#111111] bg-white cursor-pointer"
                    >
                      <Volume2 className="w-3.5 h-3.5" />
                    </button>
                  </div>
                  <p className="text-sm font-medium">{d.vi}</p>
                  <p className="text-xs font-mono-academic text-[#3f3f46]">{d.postpositionRule}</p>
                  <p className="font-devanagari text-sm border-t border-[#e4e4e7] pt-2">{d.exampleHi}</p>
                  <p className="text-xs text-[#52525b]">{d.exampleVi}</p>
                </div>
              ))}
            </div>
          </section>
        </div>
      )}

      {/* TAB III: 12 FSI ACTIVE REFLEX DRILLS */}
      {tab === "fsi" && (
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-6 items-start">
          <aside className="lg:col-span-4 space-y-1.5">
            <p className="font-mono-academic text-[11px] uppercase tracking-widest text-[#52525b] mb-2">
              {FSI_DRILLS.length} Bài Phản xạ FSI ({(progress.completedDrills ?? []).length}/{FSI_DRILLS.length} hoàn thành)
            </p>
            <div className="grid grid-cols-3 gap-1 mb-2">
              {(
                [
                  ["all", "Tất cả"],
                  [1, "Tập I (1–12)"],
                  [2, "Tập II (13–20)"],
                ] as const
              ).map(([val, lbl]) => (
                <button
                  key={String(val)}
                  type="button"
                  onClick={() => setFsiTrack(val)}
                  className={`px-2 py-1.5 text-[11px] font-mono-academic uppercase border cursor-pointer ${fsiTrack === val
                    ? "bg-[#111111] text-white border-[#111111]"
                    : "bg-white text-[#111111] border-[#d4d4d8]"
                    }`}
                >
                  {lbl}
                </button>
              ))}
            </div>
            {visibleFsi.map((u) => {
              const active = u.id === activeFsi.id;
              const done = (progress.completedDrills ?? []).includes(u.id);
              return (
                <button
                  key={u.id}
                  type="button"
                  onClick={() => setSelectedFsiId(u.id)}
                  className={`w-full text-left p-3 border cursor-pointer transition-colors ${active
                    ? "bg-[#111111] text-white border-[#111111]"
                    : "bg-white text-[#111111] border-[#d4d4d8] hover:border-[#111111]"
                    }`}
                >
                  <div className="flex items-center justify-between text-[11px] font-mono-academic uppercase">
                    <span>FSI {String(u.number).padStart(2, "0")} · Chặng {u.phase}</span>
                    {done && <Check className="w-3.5 h-3.5" />}
                  </div>
                  <p className="font-devanagari text-base font-bold mt-0.5">{u.hindiTitle}</p>
                  <p className={`text-xs ${active ? "text-[#d4d4d8]" : "text-[#52525b]"}`}>{u.title}</p>
                </button>
              );
            })}
          </aside>

          <div className="lg:col-span-8 space-y-6">
            <div className="border-2 border-[#111111] p-5 bg-white space-y-3">
              <div className="flex flex-wrap items-center justify-between gap-2 border-b border-[#d4d4d8] pb-3">
                <span className="font-mono-academic text-xs uppercase text-[#52525b]">
                  {activeFsi.fsiLessonRef}
                </span>
                <button
                  type="button"
                  onClick={() => toggleDrillComplete(activeFsi.id)}
                  className={`px-3 py-1.5 text-xs font-mono-academic uppercase border flex items-center gap-1.5 cursor-pointer ${isFsiDone
                    ? "bg-[#111111] text-white border-[#111111]"
                    : "bg-white text-[#111111] border-[#111111]"
                    }`}
                >
                  <CheckCircle2 className="w-3.5 h-3.5" />
                  <span>{isFsiDone ? "Đã luyện xong" : "Đánh dấu đã luyện"}</span>
                </button>
              </div>
              <h2 className="font-devanagari text-3xl font-bold">{activeFsi.hindiTitle}</h2>
              <h3 className="font-serif-academic text-xl font-semibold">{activeFsi.title}</h3>
              <p className="text-sm text-[#3f3f46]">{activeFsi.grammarFocus}</p>
            </div>

            {/* Step 1: Backwards Buildup */}
            <section className="border border-[#111111] bg-[#fafafa] p-5 space-y-3">
              <h4 className="font-mono-academic text-xs uppercase tracking-widest font-bold">
                Giai đoạn 1 · Backwards Buildup (Đọc ngược từ cuối câu SOV lên đầu câu)
              </h4>
              <div className="space-y-2">
                {activeFsi.backwardsBuildup.map((b) => (
                  <div
                    key={b.id}
                    className="bg-white border border-[#d4d4d8] p-3 flex items-center justify-between gap-3"
                  >
                    <div>
                      <span className="font-mono-academic text-[11px] uppercase text-[#52525b]">
                        Bước {b.step}
                      </span>
                      <p className="font-devanagari text-xl font-bold">{b.hi}</p>
                      {!progress.hideRomanization && (
                        <p className="font-mono-academic text-xs text-[#52525b]">{b.ro}</p>
                      )}
                      <p className="text-xs text-[#27272a]">{b.vi}</p>
                    </div>
                    <button
                      type="button"
                      onClick={() => handlePlay(b.audioUrl)}
                      className="btn-outline-ink px-3 py-1.5 text-xs font-mono-academic flex items-center gap-1 cursor-pointer shrink-0"
                    >
                      <Volume2 className="w-3.5 h-3.5" />
                      <span>Nghe</span>
                    </button>
                  </div>
                ))}
              </div>
            </section>

            {/* Step 2: M-Phase Substitution Drills */}
            <section className="border border-[#111111] bg-white p-5 space-y-3">
              <h4 className="font-mono-academic text-xs uppercase tracking-widest font-bold">
                Giai đoạn 2 · M-Phase (Luyện thay thế khung mẫu phản xạ)
              </h4>
              <div className="grid grid-cols-1 gap-2.5">
                {activeFsi.mPhasePatterns.map((m) => (
                  <div
                    key={m.id}
                    className="border border-[#d4d4d8] p-3.5 flex items-center justify-between gap-3"
                  >
                    <div className="space-y-0.5">
                      <span className="inline-block font-mono-academic text-[10px] uppercase border border-[#111111] px-1.5 py-0.5 mb-1">
                        Điểm chốt: {m.slotHighlight}
                      </span>
                      <p className="font-devanagari text-xl font-bold">{m.hi}</p>
                      {!progress.hideRomanization && (
                        <p className="font-mono-academic text-xs text-[#52525b]">{m.ro}</p>
                      )}
                      <p className="text-xs text-[#27272a]">{m.vi}</p>
                    </div>
                    <button
                      type="button"
                      onClick={() => handlePlay(m.audioUrl)}
                      className="btn-ink px-3 py-1.5 text-xs font-mono-academic flex items-center gap-1 cursor-pointer shrink-0"
                    >
                      <Volume2 className="w-3.5 h-3.5" />
                      <span>Phát</span>
                    </button>
                  </div>
                ))}
              </div>
            </section>

            {/* Step 3: C-Phase Communicative Q&A */}
            <section className="border border-[#111111] bg-white p-5 space-y-3">
              <h4 className="font-mono-academic text-xs uppercase tracking-widest font-bold">
                Giai đoạn 3 · C-Phase (Đối thoại ứng dụng 2 vai)
              </h4>
              <div className="space-y-2.5">
                {activeFsi.cPhaseDialogue.map((ln) => (
                  <div
                    key={ln.id}
                    className="border border-[#d4d4d8] p-3.5 bg-[#fafafa] flex items-center justify-between gap-3"
                  >
                    <div>
                      <p className="font-mono-academic text-[11px] uppercase text-[#52525b]">
                        {ln.speaker} ({ln.voice === "female" ? "Giọng nữ" : "Giọng nam"})
                      </p>
                      <p className="font-devanagari text-xl font-semibold mt-0.5">{ln.hi}</p>
                      {!progress.hideRomanization && (
                        <p className="font-mono-academic text-xs text-[#52525b]">{ln.ro}</p>
                      )}
                      <p className="text-xs text-[#27272a] mt-0.5">{ln.vi}</p>
                    </div>
                    <button
                      type="button"
                      onClick={() => handlePlay(ln.audioUrl)}
                      className="btn-outline-ink px-3 py-1.5 text-xs font-mono-academic flex items-center gap-1 cursor-pointer shrink-0"
                    >
                      <Volume2 className="w-3.5 h-3.5" />
                      <span>Nghe</span>
                    </button>
                  </div>
                ))}
              </div>
            </section>
          </div>
        </div>
      )}

      {/* TAB IV: 6 PHASE CHECKPOINT EXAMS */}
      {tab === "checkpoints" && (
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-6 items-start">
          <aside className="lg:col-span-4 space-y-2">
            <p className="font-mono-academic text-[11px] uppercase tracking-widest text-[#52525b] mb-2">
              {CHECKPOINTS.length} Kỳ thi Đánh giá Chặng (Ngày 15–180 · Mốc đạt: 75%)
            </p>
            <div className="grid grid-cols-3 gap-1 mb-2">
              {(
                [
                  ["all", "Tất cả (12)"],
                  [1, "Tập I (C1–C6)"],
                  [2, "Tập II (C7–C12)"],
                ] as const
              ).map(([val, lbl]) => (
                <button
                  key={String(val)}
                  type="button"
                  onClick={() => setCpTrack(val)}
                  className={`px-2 py-1.5 text-[11px] font-mono-academic uppercase border cursor-pointer ${cpTrack === val
                    ? "bg-[#111111] text-white border-[#111111]"
                    : "bg-white text-[#111111] border-[#d4d4d8]"
                    }`}
                >
                  {lbl}
                </button>
              ))}
            </div>
            {visibleCheckpoints.map((cp) => {
              const active = cp.id === activeCp.id;
              const rec = (progress.checkpointScores ?? {})[cp.id];
              return (
                <button
                  key={cp.id}
                  type="button"
                  onClick={() => {
                    setSelectedCpId(cp.id);
                    const saved = loadCheckpointAnswers(cp.id);
                    setCpAnswers(saved.answers);
                    setCpSubmitted(saved.submitted);
                    setLoadedCpId(cp.id);
                  }}
                  className={`w-full text-left p-3.5 border cursor-pointer transition-colors ${active
                    ? "bg-[#111111] text-white border-[#111111]"
                    : "bg-white text-[#111111] border-[#d4d4d8] hover:border-[#111111]"
                    }`}
                >
                  <div className="flex items-center justify-between text-[11px] font-mono-academic uppercase">
                    <span>Chặng {cp.phase} · Ngày {cp.day}</span>
                    {rec && (
                      <span>
                        {rec.score}/{rec.total} {rec.passed ? "(ĐẠT)" : "(CHƯA ĐẠT)"}
                      </span>
                    )}
                  </div>
                  <p className="font-serif-academic text-sm font-bold mt-1">{cp.title}</p>
                </button>
              );
            })}
          </aside>

          <div className="lg:col-span-8 border-2 border-[#111111] bg-white p-6 space-y-6">
            <div className="border-b border-[#d4d4d8] pb-4 flex flex-wrap items-start justify-between gap-3">
              <div>
                <p className="font-mono-academic text-xs uppercase tracking-widest text-[#52525b]">
                  Chặng {activeCp.phase} · Mốc Ngày {activeCp.day} · Chuẩn đạt &ge; {activeCp.passScorePercent}%
                </p>
                <h2 className="font-devanagari text-2xl font-bold mt-1">{activeCp.hindiTitle}</h2>
                <h3 className="font-serif-academic text-xl font-bold">{activeCp.title}</h3>
                <p className="text-xs text-[#52525b] mt-1">{activeCp.scopeSummary}</p>
              </div>

              {savedCpRecord && (
                <div className="border border-[#111111] px-3 py-2 bg-[#fafafa] text-right font-mono-academic text-xs">
                  <p className="font-bold">
                    Lần gần nhất: {savedCpRecord.score}/{savedCpRecord.total}
                  </p>
                  <p>{savedCpRecord.passed ? "TRẠNG THÁI: ĐẠT CHUẨN" : "CẦN ÔN THÊM"}</p>
                  <p className="text-[10px] text-[#52525b]">{savedCpRecord.date}</p>
                </div>
              )}
            </div>

            <div className="space-y-5">
              {activeCp.questions.map((q, idx) => {
                const chosen = cpAnswers[q.id];
                return (
                  <div key={q.id} className="border border-[#d4d4d8] p-4 space-y-3">
                    <div className="flex flex-wrap items-center justify-between gap-2">
                      <span className="font-mono-academic text-[11px] uppercase px-2 py-0.5 border border-[#111111]">
                        Câu {String(idx + 1).padStart(2, "0")} · {q.category}
                      </span>
                      {q.audioUrl && (
                        <button
                          type="button"
                          onClick={() => handlePlay(q.audioUrl!)}
                          className="btn-ink px-3 py-1 text-xs font-mono-academic flex items-center gap-1.5 cursor-pointer"
                        >
                          <Volume2 className="w-3.5 h-3.5" />
                          <span>Nghe đề âm thanh</span>
                        </button>
                      )}
                    </div>

                    <p className="text-sm font-medium">{q.prompt}</p>

                    {q.hindiContext && (
                      <p className="font-devanagari text-xl bg-[#fafafa] border-l-2 border-[#111111] pl-3 py-2">
                        {q.hindiContext}
                      </p>
                    )}

                    <div className="grid grid-cols-1 sm:grid-cols-2 gap-2">
                      {q.options.map((opt, oIdx) => {
                        const isSel = chosen === oIdx;
                        const isRight = oIdx === q.correctAnswer;
                        let cls = "bg-white text-[#111111] border-[#d4d4d8] hover:border-[#111111]";
                        if (!cpSubmitted && isSel) {
                          cls = "bg-[#111111] text-white border-[#111111]";
                        } else if (cpSubmitted) {
                          if (isRight) cls = "bg-[#111111] text-white border-[#111111] font-semibold";
                          else if (isSel && !isRight)
                            cls = "bg-[#f4f4f5] text-[#52525b] border-[#111111] line-through";
                        }
                        return (
                          <button
                            key={opt}
                            type="button"
                            disabled={cpSubmitted}
                            onClick={() => setCpAnswers((prev) => ({ ...prev, [q.id]: oIdx }))}
                            className={`text-left px-3.5 py-2.5 text-sm border cursor-pointer ${cls}`}
                          >
                            <span className="font-mono-academic text-xs mr-2 opacity-75">
                              {String.fromCharCode(65 + oIdx)}.
                            </span>
                            {opt}
                          </button>
                        );
                      })}
                    </div>

                    {cpSubmitted && (
                      <p className="text-xs font-mono-academic bg-[#fafafa] border-l-2 border-[#111111] pl-3 py-1.5 text-[#27272a]">
                        Giải thích: {q.explanation}
                      </p>
                    )}
                  </div>
                );
              })}
            </div>

            <div className="flex flex-wrap items-center justify-between gap-3 pt-3 border-t border-[#d4d4d8]">
              {!cpSubmitted ? (
                <button
                  type="button"
                  disabled={Object.keys(cpAnswers).length < activeCp.questions.length}
                  onClick={() => {
                    setCpSubmitted(true);
                    const score = activeCp.questions.reduce(
                      (acc, q) => acc + (cpAnswers[q.id] === q.correctAnswer ? 1 : 0),
                      0
                    );
                    recordCheckpointScore(
                      activeCp.id,
                      score,
                      activeCp.questions.length,
                      activeCp.passScorePercent
                    );
                  }}
                  className="btn-ink px-6 py-2.5 text-xs font-mono-academic uppercase tracking-wider cursor-pointer disabled:opacity-40"
                >
                  Nộp bài &amp; Lưu điểm Chặng {activeCp.phase}
                </button>
              ) : (
                <div className="flex flex-wrap items-center gap-4">
                  <div className="font-mono-academic text-sm font-bold px-3.5 py-2 bg-[#111111] text-white">
                    Điểm: {cpScore}/{activeCp.questions.length} (
                    {Math.round((cpScore / activeCp.questions.length) * 100)}%) —{" "}
                    {Math.round((cpScore / activeCp.questions.length) * 100) >=
                      activeCp.passScorePercent
                      ? "ĐẠT CHUẨN"
                      : "CHƯA ĐẠT"}
                  </div>
                  <button
                    type="button"
                    onClick={() => {
                      setCpAnswers({});
                      setCpSubmitted(false);
                    }}
                    className="btn-outline-ink px-4 py-2 text-xs font-mono-academic uppercase flex items-center gap-1.5 cursor-pointer"
                  >
                    <RotateCcw className="w-3.5 h-3.5" />
                    <span>Thi lại</span>
                  </button>
                </div>
              )}
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

