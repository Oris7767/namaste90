import React, { useMemo, useRef, useState } from "react";
import { Link } from "react-router-dom";
import {
  ArrowRight,
  BookOpen,
  Check,
  Clock,
  Download,
  Mic,
  Upload,
} from "lucide-react";
import {
  CHECKPOINTS,
  COMMUNICATION_SCENARIOS,
  DAILY_PLAN_180,
  FSI_DRILLS,
  LESSONS,
  PHASES,
  READINGS,
  VOCAB_CARDS,
} from "../lib/data";
import { useProgress } from "../context/ProgressContext";
import { isCardDue, isCardMastered } from "../lib/sm2";

export const DashboardPage: React.FC = () => {
  const {
    progress,
    srsMap,
    storageAvailable,
    toggleDay,
    currentDayNumber,
    isPastDay21,
    setHideRomanization,
    exportBackupJson,
    importBackupJson,
  } = useProgress();

  const fileInputRef = useRef<HTMLInputElement>(null);
  const [backupNotice, setBackupNotice] = useState<string | null>(null);
  const [activeTrackGrid, setActiveTrackGrid] = useState<1 | 2>(currentDayNumber > 90 ? 2 : 1);
  const [syllabusTrack, setSyllabusTrack] = useState<"all" | 1 | 2>("all");
  const [inspectedDay, setInspectedDay] = useState<number>(currentDayNumber);

  const inspectedPlan = useMemo(
    () => DAILY_PLAN_180.find((d) => d.day === inspectedDay) ?? DAILY_PLAN_180[0],
    [inspectedDay]
  );

  const passedCheckpoints = useMemo(
    () =>
      Object.values(progress.checkpointScores ?? {}).filter((r) => r.passed).length,
    [progress.checkpointScores]
  );

  const currentPhase = useMemo(() => {
    const idx = Math.min(PHASES.length - 1, Math.floor((currentDayNumber - 1) / 15));
    return PHASES[idx];
  }, [currentDayNumber]);

  const masteredCount = useMemo(
    () => VOCAB_CARDS.filter((c) => isCardMastered(srsMap[c.id])).length,
    [srsMap]
  );

  const dueCount = useMemo(
    () => VOCAB_CARDS.filter((c) => isCardDue(srsMap[c.id])).length,
    [srsMap]
  );

  const nextLesson = useMemo(() => {
    return (
      LESSONS.find((l) => !progress.completedLessons.includes(l.id)) ?? LESSONS[0]
    );
  }, [progress.completedLessons]);

  const lessonPct = Math.round((progress.completedLessons.length / LESSONS.length) * 100);
  const dayPct = Math.round((progress.completedDays.length / 180) * 100);

  const visiblePhases = useMemo(
    () =>
      syllabusTrack === "all"
        ? PHASES
        : PHASES.filter((p) => p.track === syllabusTrack),
    [syllabusTrack]
  );

  const gridDays = useMemo(() => {
    const start = activeTrackGrid === 1 ? 1 : 91;
    return Array.from({ length: 90 }, (_, i) => start + i);
  }, [activeTrackGrid]);

  const handleExport = () => {
    const data = exportBackupJson();
    const blob = new Blob([data], { type: "application/json" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = `namaste90-backup-${new Date().toISOString().slice(0, 10)}.json`;
    a.click();
    URL.revokeObjectURL(url);
    setBackupNotice("Đã xuất tệp sao lưu tiến độ JSON.");
  };

  const handleImport = (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (!file) return;
    file.text().then((txt) => {
      const ok = importBackupJson(txt);
      setBackupNotice(
        ok ? "Đã khôi phục tiến độ thành công." : "Tệp JSON không hợp lệ."
      );
    });
  };

  return (
    <div className="space-y-10">
      {/* Classic Monograph Opening Header */}
      <section className="border-b-2 border-[#111111] pb-6">
        <div className="flex flex-col lg:flex-row lg:items-end justify-between gap-6">
          <div className="space-y-2 max-w-3xl">
            <p className="font-mono-academic text-xs uppercase tracking-[0.16em] text-[#52525b]">
              CHƯƠNG TRÌNH HỌC THUẬT 180 NGÀY (TẬP I &amp; TẬP II) · A0 → B1 · 60 PHÚT MỖI NGÀY
            </p>
            <h1 className="font-serif-academic text-3xl sm:text-4xl font-bold tracking-tight text-[#111111]">
              Lộ Trình Chinh Phục Tiếng Hindi Chuẩn Học Thuật
            </h1>
            <p className="text-sm sm:text-base text-[#3f3f46] leading-relaxed">
              Lộ trình trọn bộ 180 ngày (Tập I: A0→A2 · Tập II: A2→B1) gồm 12 chặng, {LESSONS.length} bài giảng chuyên sâu
              (288 mẫu câu, 384 bài tập), {READINGS.length} bài đọc hiểu văn hóa phân cấp, {COMMUNICATION_SCENARIOS.length} tình huống giao tiếp thực tế,
              bảng số 0–100 &amp; đồng hồ Ấn Độ, {FSI_DRILLS.length} bài khoan phản xạ FSI, {CHECKPOINTS.length} kỳ thi chặng và {VOCAB_CARDS.length} thẻ SM-2
              với 100% âm thanh phát âm chuẩn bản xứ.
            </p>
          </div>

          <div className="flex flex-wrap items-center gap-2.5 shrink-0">
            <Link
              to={`/lessons/${nextLesson.id}`}
              className="btn-ink px-5 py-3 text-xs font-mono-academic uppercase tracking-wider inline-flex items-center gap-2 min-h-[44px]"
            >
              <BookOpen className="w-4 h-4" />
              <span>Học tiếp Bài {nextLesson.number}</span>
              <ArrowRight className="w-3.5 h-3.5" />
            </Link>
            <Link
              to="/timer"
              className="btn-outline-ink px-4 py-3 text-xs font-mono-academic uppercase tracking-wider inline-flex items-center gap-2 min-h-[44px]"
            >
              <Clock className="w-4 h-4" />
              <span>Phiên 60 phút</span>
            </Link>
          </div>
        </div>
      </section>

      {/* 4-Column Academic Ledger Metrics */}
      <section className="grid grid-cols-2 lg:grid-cols-4 border-t border-l border-[#111111]">
        <div className="border-r border-b border-[#111111] p-5 bg-white">
          <p className="font-mono-academic text-[11px] uppercase tracking-wider text-[#52525b]">
            Chặng hiện tại
          </p>
          <p className="font-serif-academic text-2xl sm:text-3xl font-bold mt-1">
            Chặng {currentPhase.roman}
          </p>
          <p className="text-xs text-[#3f3f46] mt-1">{currentPhase.title}</p>
        </div>

        <div className="border-r border-b border-[#111111] p-5 bg-white">
          <p className="font-mono-academic text-[11px] uppercase tracking-wider text-[#52525b]">
            Hoàn thành bài giảng
          </p>
          <p className="font-mono-academic text-2xl sm:text-3xl font-semibold mt-1">
            {progress.completedLessons.length}
            <span className="text-base text-[#71717a]"> / {LESSONS.length}</span>
          </p>
          <div className="w-full h-1.5 bg-[#e4e4e7] mt-2.5">
            <div className="h-full bg-[#111111]" style={{ width: `${lessonPct}%` }} />
          </div>
        </div>

        <div className="border-r border-b border-[#111111] p-5 bg-white">
          <p className="font-mono-academic text-[11px] uppercase tracking-wider text-[#52525b]">
            Kỷ luật 180 ngày · Streak
          </p>
          <p className="font-mono-academic text-2xl sm:text-3xl font-semibold mt-1">
            {progress.completedDays.length}
            <span className="text-base text-[#71717a]"> / 180 ({progress.streakCount} liên tiếp)</span>
          </p>
          <div className="w-full h-1.5 bg-[#e4e4e7] mt-2.5">
            <div className="h-full bg-[#111111]" style={{ width: `${dayPct}%` }} />
          </div>
        </div>

        <div className="border-r border-b border-[#111111] p-5 bg-white">
          <p className="font-mono-academic text-[11px] uppercase tracking-wider text-[#52525b]">
            Từ vựng SM-2 đã thuộc
          </p>
          <p className="font-mono-academic text-2xl sm:text-3xl font-semibold mt-1">
            {masteredCount}
            <span className="text-base text-[#71717a]"> / {VOCAB_CARDS.length}</span>
          </p>
          <p className="text-xs text-[#3f3f46] mt-1 font-mono-academic">
            Đến hạn ôn hôm nay: {dueCount} thẻ
          </p>
        </div>
      </section>

      {/* 90-Day Discipline Grid + Weekly Checkpoint */}
      <section className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        <div className="lg:col-span-2 border-2 border-[#111111] bg-white p-5 sm:p-6 space-y-5">
          <div className="flex flex-wrap items-center justify-between gap-3 border-b border-[#d4d4d8] pb-3">
            <div>
              <p className="font-mono-academic text-[11px] uppercase tracking-widest text-[#52525b]">
                BIỂU ĐỒ KỶ LUẬT 180 NGÀY · NHẤP Ô ĐỂ XEM GIÁO ÁN &amp; CHỐT TIẾN ĐỘ
              </p>
              <h2 className="font-serif-academic text-2xl font-semibold mt-0.5">
                {activeTrackGrid === 1
                  ? "Tập I: Ngày 1–90 (A0 → A1+/A2)"
                  : "Tập II: Ngày 91–180 (A2 → B1)"}
              </h2>
            </div>
            <div className="flex items-center gap-1.5">
              <button
                type="button"
                onClick={() => {
                  setActiveTrackGrid(1);
                  if (inspectedDay > 90) setInspectedDay(1);
                }}
                className={`px-3 py-1.5 text-xs font-mono-academic uppercase border cursor-pointer ${activeTrackGrid === 1
                  ? "bg-[#111111] text-white border-[#111111]"
                  : "bg-white text-[#111111] border-[#111111] hover:bg-[#fafafa]"
                  }`}
              >
                Tập I (1–90)
              </button>
              <button
                type="button"
                onClick={() => {
                  setActiveTrackGrid(2);
                  if (inspectedDay <= 90) setInspectedDay(91);
                }}
                className={`px-3 py-1.5 text-xs font-mono-academic uppercase border cursor-pointer ${activeTrackGrid === 2
                  ? "bg-[#111111] text-white border-[#111111]"
                  : "bg-white text-[#111111] border-[#111111] hover:bg-[#fafafa]"
                  }`}
              >
                Tập II (91–180)
              </button>
            </div>
          </div>

          <div className="grid grid-cols-6 sm:grid-cols-10 md:grid-cols-15 gap-1.5">
            {gridDays.map((day) => {
              const done = progress.completedDays.includes(day);
              const isSunday = day % 7 === 0;
              const isMilestone = day === 21 || day % 15 === 0;
              return (
                <button
                  key={day}
                  type="button"
                  onClick={() => setInspectedDay(day)}
                  title={`Ngày ${day}: ${DAILY_PLAN_180[day - 1]?.title ?? ""}`}
                  className={`h-9 text-xs font-mono-academic flex flex-col items-center justify-center border transition-colors cursor-pointer relative ${inspectedDay === day
                    ? "ring-2 ring-offset-1 ring-[#111111] " +
                    (done
                      ? "bg-[#111111] text-white border-[#111111] font-bold"
                      : "bg-[#f4f4f2] text-[#111111] border-[#111111] font-bold")
                    : done
                      ? "bg-[#111111] text-white border-[#111111] font-semibold"
                      : isMilestone
                        ? "bg-[#f4f4f2] text-[#111111] border-2 border-[#111111] font-semibold"
                        : isSunday
                          ? "bg-white text-[#111111] border-[#111111]"
                          : "bg-white text-[#52525b] border-[#d4d4d8] hover:border-[#111111] hover:text-[#111111]"
                    }`}
                >
                  <span>{day}</span>
                  {isSunday && !done && (
                    <span className="w-1 h-1 rounded-full bg-[#111111] absolute bottom-1" />
                  )}
                </button>
              );
            })}
          </div>

          {/* Interactive Day Plan Inspector */}
          {inspectedPlan && (
            <div className="border-2 border-[#111111] bg-[#fafafa] p-4 sm:p-5 space-y-3">
              <div className="flex flex-wrap items-start justify-between gap-3 border-b border-[#d4d4d8] pb-3">
                <div>
                  <p className="font-mono-academic text-[11px] uppercase tracking-widest text-[#52525b]">
                    LỊCH HỌC CHI TIẾT NGÀY {String(inspectedPlan.day).padStart(2, "0")}/180 ·{" "}
                    {inspectedPlan.phase <= 6 ? "TẬP I" : "TẬP II"} · CHẶNG{" "}
                    {inspectedPlan.phase} · TUẦN {inspectedPlan.week}
                  </p>
                  <h3 className="font-serif-academic text-lg sm:text-xl font-bold mt-0.5">
                    {inspectedPlan.title}
                  </h3>
                  <p className="text-xs sm:text-sm text-[#3f3f46] mt-1">
                    {inspectedPlan.focusSummary}
                  </p>
                </div>
                <button
                  type="button"
                  onClick={() => toggleDay(inspectedPlan.day)}
                  className={`px-3.5 py-2 text-xs font-mono-academic uppercase border min-h-[38px] cursor-pointer shrink-0 ${progress.completedDays.includes(inspectedPlan.day)
                    ? "bg-[#111111] text-white border-[#111111]"
                    : "bg-white text-[#111111] border-[#111111] hover:bg-[#111111] hover:text-white"
                    }`}
                >
                  {progress.completedDays.includes(inspectedPlan.day)
                    ? "Đã chốt Ngày " + inspectedPlan.day
                    : "Chốt hoàn thành Ngày " + inspectedPlan.day}
                </button>
              </div>

              <div className="grid grid-cols-1 sm:grid-cols-2 gap-2">
                {inspectedPlan.tasks.map((t, i) => (
                  <Link
                    key={i}
                    to={t.linkTo}
                    className="border border-[#d4d4d8] bg-white px-3.5 py-2.5 flex items-center justify-between gap-2 hover:border-[#111111] transition-colors"
                  >
                    <div className="min-w-0">
                      <span className="font-mono-academic text-[10px] uppercase text-[#52525b]">
                        {t.minutes} phút
                      </span>
                      <p className="text-xs font-medium text-[#111111] truncate">{t.label}</p>
                    </div>
                    <ArrowRight className="w-3.5 h-3.5 shrink-0 text-[#52525b]" />
                  </Link>
                ))}
              </div>
            </div>
          )}

          <p className="text-xs text-[#52525b] leading-relaxed">
            Ghi chú sư phạm: Nhấp bất kỳ ô ngày nào (1–180) để xem giáo án 60 phút cụ thể và chốt tiến độ. Mốc <strong>Ngày 21</strong> là điểm cắt phiên âm Latinh; các mốc bội số của 15 (15, 30, …, 180) là <strong>12 Kỳ thi Chặng</strong> chuẩn học thuật.
          </p>
        </div>

        {/* Right Side Discipline Panel */}
        <div className="space-y-5">
          {/* Sunday Speaking Checkpoint */}
          <div className="border-2 border-[#111111] bg-[#fafafa] p-5 space-y-3">
            <p className="font-mono-academic text-[11px] uppercase tracking-widest text-[#52525b]">
              CHỐT SỔ CHỦ NHẬT · ĐỊNH KỲ
            </p>
            <h3 className="font-serif-academic text-xl font-semibold">
              Thu âm bài nói 2 phút định kỳ
            </h3>
            <p className="text-sm text-[#3f3f46] leading-relaxed">
              Mỗi Chủ Nhật, ghi âm một đoạn tự sự ngắn bằng tiếng Hindi và đối chiếu sóng âm với giọng
              bản xứ để kiểm tra độ bật hơi và ngữ điệu.
            </p>
            <Link
              to="/speaking"
              className="btn-ink w-full py-2.5 text-xs font-mono-academic uppercase tracking-wider inline-flex items-center justify-center gap-2 min-h-[44px]"
            >
              <Mic className="w-4 h-4" />
              <span>Mở phòng thu âm</span>
            </Link>
          </div>

          {/* Day 21 Romanization Control */}
          <div className="border border-[#111111] bg-white p-5 space-y-3">
            <p className="font-mono-academic text-[11px] uppercase tracking-widest text-[#52525b]">
              CHẾ ĐỘ KỶ LUẬT NGÀY 21+
            </p>
            <h3 className="font-serif-academic text-lg font-semibold">
              {progress.hideRomanization
                ? "Đang ẩn phiên âm Latinh toàn app"
                : "Phiên âm Latinh đang hiển thị"}
            </h3>
            <p className="text-xs text-[#3f3f46] leading-relaxed">
              {isPastDay21
                ? "Bạn đã đạt mốc Ngày 21+. Duy trì ẩn phiên âm giúp não bộ nhận diện trực tiếp hệ chữ Devanagari."
                : "Trong 20 ngày đầu, phiên âm hỗ trợ đọc đúng trường độ nguyên âm và Schwa. Từ Ngày 21 hãy tắt hoàn toàn."}
            </p>
            <button
              type="button"
              onClick={() => setHideRomanization(!progress.hideRomanization)}
              className="btn-outline-ink w-full py-2 text-xs font-mono-academic uppercase tracking-wider min-h-[40px] cursor-pointer"
            >
              {progress.hideRomanization ? "Hiện lại phiên âm Latinh" : "Ẩn phiên âm Latinh ngay"}
            </button>
          </div>

          {/* Local Backup & Restore */}
          <div className="border border-[#d4d4d8] bg-white p-5 space-y-3">
            <div className="flex items-center justify-between gap-2">
              <p className="font-mono-academic text-[11px] uppercase tracking-widest text-[#52525b]">
                LƯU TRỮ DỮ LIỆU CÁ NHÂN
              </p>
              <span
                className={`font-mono-academic text-[10px] uppercase px-1.5 py-0.5 border ${
                  storageAvailable
                    ? "border-[#111111] bg-[#fafafa] text-[#111111]"
                    : "border-[#111111] bg-[#111111] text-white"
                }`}
              >
                {storageAvailable ? "Đã bật lưu trình duyệt" : "Trình duyệt chặn lưu"}
              </span>
            </div>
            {!storageAvailable ? (
              <p className="text-xs text-[#111111] border-l-2 border-[#111111] bg-[#fafafa] pl-2.5 py-1.5 leading-relaxed">
                Trình duyệt hiện tại (chế độ Ẩn danh hoặc cửa sổ nhúng hạn chế bộ nhớ) đang chặn
                lưu trữ cục bộ. Hãy mở bằng trình duyệt thông thường hoặc xuất tệp JSON trước khi
                đóng trang.
              </p>
            ) : (
              <p className="text-xs text-[#3f3f46]">
                Tiến độ 180 ngày, đồng hồ 60 phút, bài tập và thẻ SM-2 tự động lưu bền vững trên
                trình duyệt này. Bạn có thể xuất/nhập tệp JSON để đồng bộ giữa các thiết bị.
              </p>
            )}
            <div className="flex gap-2">
              <button
                type="button"
                onClick={handleExport}
                className="flex-1 btn-outline-ink py-2 text-xs font-mono-academic inline-flex items-center justify-center gap-1.5 min-h-[38px] cursor-pointer"
              >
                <Download className="w-3.5 h-3.5" /> Xuất JSON
              </button>
              <button
                type="button"
                onClick={() => fileInputRef.current?.click()}
                className="flex-1 btn-outline-ink py-2 text-xs font-mono-academic inline-flex items-center justify-center gap-1.5 min-h-[38px] cursor-pointer"
              >
                <Upload className="w-3.5 h-3.5" /> Nhập JSON
              </button>
              <input
                ref={fileInputRef}
                type="file"
                accept="application/json"
                onChange={handleImport}
                className="hidden"
              />
            </div>
            {backupNotice && (
              <p className="font-mono-academic text-[11px] text-[#111111]">{backupNotice}</p>
            )}
          </div>
        </div>
      </section>

      {/* Complete 12-Phase Academic Syllabus Index (Track I + Track II) */}
      <section className="space-y-4">
        <div className="academic-rule-double" />
        <div className="flex flex-wrap items-end justify-between gap-3">
          <div>
            <h2 className="font-serif-academic text-2xl sm:text-3xl font-bold">
              Mục Lục Giáo Trình 12 Chặng · {LESSONS.length} Bài Học (Tập I &amp; Tập II)
            </h2>
            <p className="font-mono-academic text-xs text-[#52525b] mt-1">
              288 mẫu câu · {VOCAB_CARDS.length} từ vựng SM-2 · 384 bài tập · {READINGS.length} bài đọc · {FSI_DRILLS.length} bài FSI · {passedCheckpoints}/{CHECKPOINTS.length} kỳ thi chặng đạt
            </p>
          </div>
          <div className="flex items-center gap-1.5">
            {(
              [
                ["all", "Tất cả (12 Chặng)"],
                [1, "Tập I (C1–C6)"],
                [2, "Tập II (C7–C12)"],
              ] as const
            ).map(([val, lbl]) => (
              <button
                key={String(val)}
                type="button"
                onClick={() => setSyllabusTrack(val)}
                className={`px-3 py-1.5 text-xs font-mono-academic uppercase border cursor-pointer ${syllabusTrack === val
                  ? "bg-[#111111] text-white border-[#111111]"
                  : "bg-white text-[#111111] border-[#d4d4d8] hover:border-[#111111]"
                  }`}
              >
                {lbl}
              </button>
            ))}
          </div>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          {visiblePhases.map((phase) => {
            const phaseLessons = LESSONS.filter((l) => l.phase === phase.id);
            const doneCount = phaseLessons.filter((l) =>
              progress.completedLessons.includes(l.id)
            ).length;

            return (
              <div key={phase.id} className="border border-[#111111] bg-white flex flex-col">
                <div className="p-4 border-b border-[#111111] bg-[#fafafa] flex items-start justify-between gap-3">
                  <div>
                    <p className="font-mono-academic text-[11px] uppercase tracking-widest text-[#52525b]">
                      CHẶNG {phase.roman} · {phase.days}
                    </p>
                    <h3 className="font-serif-academic text-lg font-bold mt-0.5">
                      {phase.title}
                    </h3>
                  </div>
                  <span className="font-mono-academic text-xs border border-[#111111] px-2 py-0.5 bg-white shrink-0">
                    {doneCount}/{phaseLessons.length}
                  </span>
                </div>

                <p className="px-4 py-2.5 text-xs text-[#52525b] border-b border-[#e4e4e7]">
                  {phase.goal}
                </p>

                <div className="divide-y divide-[#e4e4e7] flex-1">
                  {phaseLessons.map((lesson) => {
                    const completed = progress.completedLessons.includes(lesson.id);
                    const score = progress.exerciseScores[lesson.id];
                    return (
                      <Link
                        key={lesson.id}
                        to={`/lessons/${lesson.id}`}
                        className="px-4 py-3 flex items-center justify-between gap-3 hover:bg-[#fafafa] transition-colors group"
                      >
                        <div className="flex items-start gap-3 min-w-0">
                          <span
                            className={`w-6 h-6 shrink-0 border flex items-center justify-center font-mono-academic text-[11px] mt-0.5 ${completed
                              ? "bg-[#111111] text-white border-[#111111]"
                              : "border-[#111111] text-[#111111]"
                              }`}
                          >
                            {completed ? <Check className="w-3.5 h-3.5" /> : lesson.number}
                          </span>
                          <div className="min-w-0">
                            <p className="text-sm font-medium text-[#111111] group-hover:underline truncate">
                              Bài {lesson.number}: {lesson.title}
                            </p>
                            <p className="font-devanagari text-sm text-[#52525b] truncate">
                              {lesson.hindiTitle}
                            </p>
                          </div>
                        </div>

                        <div className="text-right shrink-0">
                          {score && (
                            <span className="font-mono-academic text-[11px] text-[#52525b] block">
                              BT: {score.correct}/{score.total}
                            </span>
                          )}
                          <span className="font-mono-academic text-[11px] text-[#71717a]">
                            {lesson.dayRange}
                          </span>
                        </div>
                      </Link>
                    );
                  })}
                </div>
              </div>
            );
          })}
        </div>
      </section>

      {/* Situational Everyday Communication Shelf (8 Topics) */}
      <section className="space-y-4">
        <div className="academic-rule-double" />
        <div className="flex flex-wrap items-baseline justify-between gap-2">
          <div>
            <h2 className="font-serif-academic text-2xl sm:text-3xl font-bold">
              Chuyên Mục Giao Tiếp Thực Tế (8 Tình Huống · 80 Mẫu Câu)
            </h2>
            <p className="text-sm text-[#52525b] mt-1">
              Giao tiếp thường ngày, Sân bay, Đi chợ mặc cả, Trường học, Nhà hàng, Giao thông, Khách sạn và Y tế — đầy đủ Audio 2 tốc độ &amp; Video mô phỏng khẩu hình.
            </p>
          </div>
          <Link
            to="/communication"
            className="btn-outline-ink px-4 py-2 text-xs font-mono-academic uppercase tracking-wider"
          >
            Mở toàn bộ →
          </Link>
        </div>

        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
          {COMMUNICATION_SCENARIOS.map((sc) => (
            <Link
              key={sc.id}
              to={`/communication/${sc.slug}`}
              className="border border-[#111111] bg-white p-4 hover:bg-[#111111] hover:text-white transition-colors group flex flex-col justify-between gap-3"
            >
              <div>
                <div className="flex items-center justify-between font-mono-academic text-[11px] opacity-70">
                  <span>TÌNH HUỐNG 0{sc.number}</span>
                  <span>{sc.level}</span>
                </div>
                <p className="font-devanagari text-xl font-bold mt-2">{sc.hindiTitle}</p>
                <h3 className="font-serif-academic text-base font-semibold mt-1 leading-snug">
                  {sc.title}
                </h3>
              </div>
              <p className="font-mono-academic text-[11px] uppercase tracking-wider opacity-75">
                10 mẫu câu · Hội thoại · Video →
              </p>
            </Link>
          ))}
        </div>
      </section>

      {/* Graded Readings & Practice Lab Quick Access */}
      <section className="space-y-4">
        <div className="academic-rule-double" />
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
          <div className="border-2 border-[#111111] bg-white p-5 space-y-4">
            <div className="flex items-baseline justify-between gap-2 border-b border-[#d4d4d8] pb-3">
              <div>
                <p className="font-mono-academic text-[11px] uppercase tracking-widest text-[#52525b]">
                  THƯ VIỆN ĐỌC HIỂU PHÂN CẤP · UT AUSTIN &amp; MSU
                </p>
                <h2 className="font-serif-academic text-2xl font-bold mt-0.5">
                  {READINGS.length} Bài đọc Văn hóa &amp; Truyện kể (A0+ → B1)
                </h2>
              </div>
              <Link
                to="/readings"
                className="font-mono-academic text-xs underline underline-offset-4"
              >
                Mở tất cả →
              </Link>
            </div>
            <div className="divide-y divide-[#e4e4e7]">
              {[READINGS[0], READINGS[3], READINGS[8], READINGS[11], READINGS[15]].filter(Boolean).map((rd) => (
                <Link
                  key={rd.id}
                  to={`/readings/${rd.id}`}
                  className="py-2.5 flex items-center justify-between gap-3 hover:underline"
                >
                  <div className="min-w-0">
                    <p className="font-devanagari text-base font-bold truncate">{rd.hindiTitle}</p>
                    <p className="text-xs text-[#52525b] truncate">
                      Tập {rd.phase <= 6 ? "I" : "II"} · {rd.title}
                    </p>
                  </div>
                  <span className="font-mono-academic text-[11px] border border-[#111111] px-2 py-0.5 shrink-0">
                    {rd.level}
                  </span>
                </Link>
              ))}
            </div>
          </div>

          <div className="border-2 border-[#111111] bg-[#fafafa] p-5 space-y-4">
            <div className="flex items-baseline justify-between gap-2 border-b border-[#d4d4d8] pb-3">
              <div>
                <p className="font-mono-academic text-[11px] uppercase tracking-widest text-[#52525b]">
                  PHÒNG THÍ NGHIỆM THỰC HÀNH &amp; KIỂM TRA
                </p>
                <h2 className="font-serif-academic text-2xl font-bold mt-0.5">
                  Số đếm, Đồng hồ, {FSI_DRILLS.length} FSI &amp; {CHECKPOINTS.length} Kỳ thi
                </h2>
              </div>
              <Link
                to="/practice"
                className="font-mono-academic text-xs underline underline-offset-4"
              >
                Vào phòng lab →
              </Link>
            </div>
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-2.5">
              <Link to="/practice?tab=numbers" className="border border-[#111111] bg-white p-3 hover:bg-[#111111] hover:text-white transition-colors">
                <p className="font-mono-academic text-[11px] uppercase opacity-75">Mục I</p>
                <p className="font-serif-academic font-bold text-sm mt-0.5">Số đếm 0–100 &amp; Lakh/Crore</p>
              </Link>
              <Link to="/practice?tab=clock" className="border border-[#111111] bg-white p-3 hover:bg-[#111111] hover:text-white transition-colors">
                <p className="font-mono-academic text-[11px] uppercase opacity-75">Mục II</p>
                <p className="font-serif-academic font-bold text-sm mt-0.5">Đồng hồ Ấn &amp; Phân số सवा/साढ़े</p>
              </Link>
              <Link to="/practice?tab=fsi" className="border border-[#111111] bg-white p-3 hover:bg-[#111111] hover:text-white transition-colors">
                <p className="font-mono-academic text-[11px] uppercase opacity-75">Mục III</p>
                <p className="font-serif-academic font-bold text-sm mt-0.5">{FSI_DRILLS.length} Bài Khoan Phản xạ FSI</p>
              </Link>
              <Link to="/practice?tab=checkpoints" className="border border-[#111111] bg-white p-3 hover:bg-[#111111] hover:text-white transition-colors">
                <p className="font-mono-academic text-[11px] uppercase opacity-75">
                  Mục IV ({passedCheckpoints}/{CHECKPOINTS.length} ĐẠT)
                </p>
                <p className="font-serif-academic font-bold text-sm mt-0.5">{CHECKPOINTS.length} Kỳ thi Chặng (Ngày 15–180)</p>
              </Link>
            </div>
          </div>
        </div>
      </section>
    </div>
  );
};

