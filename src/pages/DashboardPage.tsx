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
  DAILY_PLAN_90,
  FSI_DRILLS,
  LESSONS,
  PHASES,
  READINGS,
  ROADMAP_180_PREVIEW,
  VOCAB_CARDS,
} from "../lib/data";
import { useProgress } from "../context/ProgressContext";
import { isCardDue, isCardMastered } from "../lib/sm2";

export const DashboardPage: React.FC = () => {
  const {
    progress,
    srsMap,
    toggleDay,
    currentDayNumber,
    isPastDay21,
    setHideRomanization,
    exportBackupJson,
    importBackupJson,
  } = useProgress();

  const fileInputRef = useRef<HTMLInputElement>(null);
  const [backupNotice, setBackupNotice] = useState<string | null>(null);
  const [inspectedDay, setInspectedDay] = useState<number>(currentDayNumber);

  const inspectedPlan = useMemo(
    () => DAILY_PLAN_90.find((d) => d.day === inspectedDay) ?? DAILY_PLAN_90[0],
    [inspectedDay]
  );

  const passedCheckpoints = useMemo(
    () =>
      Object.values(progress.checkpointScores ?? {}).filter((r) => r.passed).length,
    [progress.checkpointScores]
  );

  const currentPhase = useMemo(() => {
    const idx = Math.min(5, Math.floor((currentDayNumber - 1) / 15));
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
  const dayPct = Math.round((progress.completedDays.length / 90) * 100);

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
              CHƯƠNG TRÌNH HỌC THUẬT 90 NGÀY · A0 → A1+/A2 · 60 PHÚT MỖI NGÀY
            </p>
            <h1 className="font-serif-academic text-3xl sm:text-4xl font-bold tracking-tight text-[#111111]">
              Lộ Trình Chinh Phục Tiếng Hindi Chuẩn Học Thuật
            </h1>
            <p className="text-sm sm:text-base text-[#3f3f46] leading-relaxed">
              Tập I chuyên sâu 90 ngày gồm 6 chặng, 24 bài giảng nâng cao (144 mẫu câu, 192 bài tập),
              8 bài đọc hiểu văn hóa phân cấp, 8 tình huống giao tiếp thực tế, bảng số 0–100 &amp;
              đồng hồ Ấn Độ, 12 bài khoan phản xạ FSI, 6 kỳ thi chặng và {VOCAB_CARDS.length} thẻ SM-2
              với 100% âm thanh bản xứ Swara &amp; Madhur Neural.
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
            <span className="text-base text-[#71717a]"> / 24</span>
          </p>
          <div className="w-full h-1.5 bg-[#e4e4e7] mt-2.5">
            <div className="h-full bg-[#111111]" style={{ width: `${lessonPct}%` }} />
          </div>
        </div>

        <div className="border-r border-b border-[#111111] p-5 bg-white">
          <p className="font-mono-academic text-[11px] uppercase tracking-wider text-[#52525b]">
            Kỷ luật 90 ngày · Streak
          </p>
          <p className="font-mono-academic text-2xl sm:text-3xl font-semibold mt-1">
            {progress.completedDays.length}
            <span className="text-base text-[#71717a]"> ngày ({progress.streakCount} liên tiếp)</span>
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
          <div className="flex flex-wrap items-center justify-between gap-2 border-b border-[#d4d4d8] pb-3">
            <div>
              <p className="font-mono-academic text-[11px] uppercase tracking-widest text-[#52525b]">
                BIỂU ĐỒ KỶ LUẬT HỌC TẬP · NHẤP Ô ĐỂ ĐÁNH DẤU
              </p>
              <h2 className="font-serif-academic text-2xl font-semibold mt-0.5">
                Lưới 90 Ngày Tự Học Tiếng Hindi
              </h2>
            </div>
            <div className="flex items-center gap-3 text-[11px] font-mono-academic text-[#52525b]">
              <span className="inline-flex items-center gap-1.5">
                <span className="w-3 h-3 bg-[#111111] inline-block" /> Đã chốt
              </span>
              <span className="inline-flex items-center gap-1.5">
                <span className="w-3 h-3 border border-[#111111] inline-block" /> Mốc Chủ Nhật
              </span>
            </div>
          </div>

          <div className="grid grid-cols-6 sm:grid-cols-10 md:grid-cols-15 gap-1.5">
            {Array.from({ length: 90 }, (_, i) => i + 1).map((day) => {
              const done = progress.completedDays.includes(day);
              const isSunday = day % 7 === 0;
              const isDay21 = day === 21;
              return (
                <button
                  key={day}
                  type="button"
                  onClick={() => setInspectedDay(day)}
                  title={`Ngày ${day}: ${DAILY_PLAN_90[day - 1]?.title ?? ""}`}
                  className={`h-9 text-xs font-mono-academic flex flex-col items-center justify-center border transition-colors cursor-pointer relative ${
                    inspectedDay === day
                      ? "ring-2 ring-offset-1 ring-[#111111] " +
                        (done
                          ? "bg-[#111111] text-white border-[#111111] font-bold"
                          : "bg-[#f4f4f2] text-[#111111] border-[#111111] font-bold")
                      : done
                        ? "bg-[#111111] text-white border-[#111111] font-semibold"
                        : isDay21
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
                    LỊCH HỌC CHI TIẾT NGÀY {String(inspectedPlan.day).padStart(2, "0")}/90 · CHẶNG{" "}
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
                  className={`px-3.5 py-2 text-xs font-mono-academic uppercase border min-h-[38px] cursor-pointer shrink-0 ${
                    progress.completedDays.includes(inspectedPlan.day)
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
            Ghi chú sư phạm: Nhấp bất kỳ ô ngày nào (1–90) để xem giáo án 60 phút cụ thể của ngày đó và chốt tiến độ. Mốc <strong>Ngày 21</strong> (viền kép) là điểm cắt phiên âm Latinh; các ngày 15, 30, 45, 60, 75, 90 là <strong>6 Kỳ thi Chặng</strong>.
          </p>
        </div>

        {/* Right Side Discipline Panel */}
        <div className="space-y-5">
          {/* Sunday Speaking Checkpoint */}
          <div className="border-2 border-[#111111] bg-[#fafafa] p-5 space-y-3">
            <p className="font-mono-academic text-[11px] uppercase tracking-widest text-[#52525b]">
              CHỐT SỔ CHỦ NHẬT · 12 TUẦN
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

          {/* Local Backup & Restore (Netlify Static Friendly) */}
          <div className="border border-[#d4d4d8] bg-white p-5 space-y-3">
            <p className="font-mono-academic text-[11px] uppercase tracking-widest text-[#52525b]">
              LƯU TRỮ DỮ LIỆU CÁ NHÂN
            </p>
            <p className="text-xs text-[#3f3f46]">
              Tiến độ 90 ngày và trạng thái thẻ SM-2 tự động lưu bền vững trên trình duyệt. Bạn có thể
              xuất/nhập tệp JSON để đồng bộ giữa các thiết bị.
            </p>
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

      {/* Complete 6-Phase Academic Syllabus Index */}
      <section className="space-y-4">
        <div className="academic-rule-double" />
        <div className="flex flex-wrap items-baseline justify-between gap-2">
          <h2 className="font-serif-academic text-2xl sm:text-3xl font-bold">
            Mục Lục Giáo Trình 6 Chặng · 24 Bài Học Cốt Lõi
          </h2>
          <span className="font-mono-academic text-xs text-[#52525b]">
            144 mẫu câu · {VOCAB_CARDS.length} từ vựng · 192 bài tập · {READINGS.length} bài đọc · {FSI_DRILLS.length} bài FSI · {passedCheckpoints}/{CHECKPOINTS.length} kỳ thi chặng đạt
          </span>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          {PHASES.map((phase) => {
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
              Giao tiếp thường ngày, Sân bay, Đi chợ mặc cả, Trường học, Nhà hàng, Giao thông, Khách sạn và Y tế — đầy đủ Audio 2 tốc độ &amp; Video khẩu hình Remotion.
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
                  8 Bài đọc Văn hóa &amp; Truyện kể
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
              {READINGS.slice(0, 4).map((rd) => (
                <Link
                  key={rd.id}
                  to={`/readings/${rd.id}`}
                  className="py-2.5 flex items-center justify-between gap-3 hover:underline"
                >
                  <div className="min-w-0">
                    <p className="font-devanagari text-base font-bold truncate">{rd.hindiTitle}</p>
                    <p className="text-xs text-[#52525b] truncate">{rd.title}</p>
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
                  Số đếm, Đồng hồ, FSI &amp; 6 Kỳ thi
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
                <p className="font-serif-academic font-bold text-sm mt-0.5">12 Bài Khoan Phản xạ FSI</p>
              </Link>
              <Link to="/practice?tab=checkpoints" className="border border-[#111111] bg-white p-3 hover:bg-[#111111] hover:text-white transition-colors">
                <p className="font-mono-academic text-[11px] uppercase opacity-75">
                  Mục IV ({passedCheckpoints}/6 ĐẠT)
                </p>
                <p className="font-serif-academic font-bold text-sm mt-0.5">6 Kỳ thi Chặng (Ngày 15–90)</p>
              </Link>
            </div>
          </div>
        </div>
      </section>

      {/* Future Expansion Preview: Track II (Days 91-180, A2 -> B1) */}
      <section className="space-y-4">
        <div className="academic-rule-double" />
        <div className="border-2 border-[#111111] bg-white p-5 sm:p-6 space-y-4">
          <div className="flex flex-wrap items-baseline justify-between gap-2 border-b border-[#d4d4d8] pb-3">
            <div>
              <p className="font-mono-academic text-[11px] uppercase tracking-widest text-[#52525b]">
                LỘ TRÌNH MỞ RỘNG GIAI ĐOẠN 2 · TẬP II (DỰA TRÊN UT AUSTIN PART 2 &amp; FSI BÀI 41–51)
              </p>
              <h2 className="font-serif-academic text-2xl font-bold mt-0.5">
                Tập II: Ngày 91–180 (A2 → B1 — Chuẩn bị triển khai)
              </h2>
            </div>
            <span className="font-mono-academic text-[11px] uppercase px-2.5 py-1 border border-[#111111] bg-[#fafafa]">
              Sắp mở sau khi hoàn tất Tập I
            </span>
          </div>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-3">
            {ROADMAP_180_PREVIEW.map((item) => (
              <div key={item.roman} className="border border-[#d4d4d8] p-3.5 bg-[#fafafa] space-y-1.5">
                <p className="font-mono-academic text-[11px] uppercase text-[#52525b]">
                  CHẶNG {item.roman} · {item.days}
                </p>
                <h3 className="font-serif-academic text-sm font-bold text-[#111111]">
                  {item.title}
                </h3>
                <p className="text-xs text-[#3f3f46]">{item.grammar}</p>
                <p className="font-devanagari text-xs text-[#52525b] border-t border-[#e4e4e7] pt-1.5">
                  Đọc hiểu: {item.readings}
                </p>
              </div>
            ))}
          </div>
        </div>
      </section>
    </div>
  );
};

