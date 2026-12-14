import React, { useEffect, useRef, useState } from "react";
import { Mic, Play, Square, Trash2, Volume2 } from "lucide-react";
import { LESSONS } from "../lib/data";
import { playAudioFile } from "../lib/audio";
import {
  deleteWeeklyRecording,
  listWeeklyRecordings,
  saveWeeklyRecording,
  type WeeklyRecording,
} from "../lib/recordingsDb";
import { useProgress } from "../context/ProgressContext";

const PRONUNCIATION_RUBRIC = [
  {
    num: "01",
    title: "Độ bật hơi (Aspiration)",
    detail:
      "Đặt bàn tay trước miệng khi đọc ख, घ, छ, झ, ठ, ढ, थ, ध, फ, भ — phải cảm nhận rõ luồng hơi ấm thoát ra so với âm không bật hơi.",
  },
  {
    num: "02",
    title: "Âm uốn lưỡi vs. Âm răng",
    detail:
      "Nhóm ट, ठ, ड, ढ uốn đầu lưỡi chạm vòm cứng trên; nhóm त, थ, द, ध chạm nhẹ mặt sau răng cửa trên.",
  },
  {
    num: "03",
    title: "Trường độ nguyên âm",
    detail:
      "Phân biệt rõ nguyên âm ngắn (अ, इ, उ) và nguyên âm dài (आ, ई, ऊ — ngân gấp đôi) để tránh nhầm nghĩa như कम (ít) và काम (công việc).",
  },
  {
    num: "04",
    title: "Nhịp ngắt cuối câu SOV",
    detail:
      "Giữ cụm động từ cuối câu (हूँ, है, हैं, रहा था...) liên mạch, không ngắt quãng gượng gạo giữa động từ chính và trợ động từ.",
  },
];

export const SpeakingPage: React.FC = () => {
  const { progress } = useProgress();
  const [lessonId, setLessonId] = useState("l6");
  const [exampleIdx, setExampleIdx] = useState(0);
  const [selectedWeek, setSelectedWeek] = useState(1);

  // Recorder state
  const [isRecording, setIsRecording] = useState(false);
  const [recSeconds, setRecSeconds] = useState(0);
  const [lastBlob, setLastBlob] = useState<Blob | null>(null);
  const [lastUrl, setLastUrl] = useState<string | null>(null);
  const [recError, setRecError] = useState<string | null>(null);
  const [abStatus, setAbStatus] = useState<string | null>(null);

  // Saved Sunday archive
  const [archive, setArchive] = useState<WeeklyRecording[]>([]);

  const mediaRecorderRef = useRef<MediaRecorder | null>(null);
  const chunksRef = useRef<Blob[]>([]);
  const streamRef = useRef<MediaStream | null>(null);
  const canvasRef = useRef<HTMLCanvasElement>(null);
  const rafRef = useRef<number>(0);
  const timerRef = useRef<number>(0);

  const lesson = LESSONS.find((l) => l.id === lessonId) ?? LESSONS[0];
  const example = lesson.examples[exampleIdx] ?? lesson.examples[0];

  useEffect(() => {
    listWeeklyRecordings()
      .then(setArchive)
      .catch(() => setArchive([]));
  }, []);

  useEffect(() => {
    return () => {
      cancelAnimationFrame(rafRef.current);
      window.clearInterval(timerRef.current);
      streamRef.current?.getTracks().forEach((t) => t.stop());
      if (lastUrl) URL.revokeObjectURL(lastUrl);
    };
  }, [lastUrl]);

  const startRecording = async () => {
    setRecError(null);
    setAbStatus(null);
    try {
      const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
      streamRef.current = stream;

      const mime = MediaRecorder.isTypeSupported("audio/webm")
        ? "audio/webm"
        : MediaRecorder.isTypeSupported("audio/mp4")
          ? "audio/mp4"
          : "";
      const recorder = new MediaRecorder(stream, mime ? { mimeType: mime } : undefined);
      chunksRef.current = [];

      recorder.ondataavailable = (ev) => {
        if (ev.data.size > 0) chunksRef.current.push(ev.data);
      };

      recorder.onstop = () => {
        const blob = new Blob(chunksRef.current, { type: recorder.mimeType || "audio/webm" });
        if (lastUrl) URL.revokeObjectURL(lastUrl);
        setLastBlob(blob);
        setLastUrl(URL.createObjectURL(blob));
        stream.getTracks().forEach((t) => t.stop());
      };

      // Live Monochrome Waveform visualizer
      const AudioCtx =
        window.AudioContext ||
        (window as unknown as { webkitAudioContext: typeof AudioContext }).webkitAudioContext;
      const audioCtx = new AudioCtx();
      const source = audioCtx.createMediaStreamSource(stream);
      const analyser = audioCtx.createAnalyser();
      analyser.fftSize = 1024;
      source.connect(analyser);
      const buffer = new Uint8Array(analyser.fftSize);

      const drawWave = () => {
        const canvas = canvasRef.current;
        if (!canvas) return;
        const ctx = canvas.getContext("2d");
        if (!ctx) return;
        analyser.getByteTimeDomainData(buffer);

        ctx.fillStyle = "#ffffff";
        ctx.fillRect(0, 0, canvas.width, canvas.height);

        // Center hairline
        ctx.strokeStyle = "#e4e4e7";
        ctx.lineWidth = 1;
        ctx.beginPath();
        ctx.moveTo(0, canvas.height / 2);
        ctx.lineTo(canvas.width, canvas.height / 2);
        ctx.stroke();

        // Waveform stroke in crisp black ink
        ctx.strokeStyle = "#111111";
        ctx.lineWidth = 2;
        ctx.beginPath();
        const sliceWidth = canvas.width / buffer.length;
        let x = 0;
        for (let i = 0; i < buffer.length; i++) {
          const v = buffer[i] / 128.0;
          const y = (v * canvas.height) / 2;
          if (i === 0) ctx.moveTo(x, y);
          else ctx.lineTo(x, y);
          x += sliceWidth;
        }
        ctx.stroke();
        rafRef.current = requestAnimationFrame(drawWave);
      };

      recorder.start();
      mediaRecorderRef.current = recorder;
      setIsRecording(true);
      setRecSeconds(0);
      drawWave();
      timerRef.current = window.setInterval(() => {
        setRecSeconds((s) => s + 1);
      }, 1000);
    } catch {
      setRecError(
        "Không thể truy cập micro. Vui lòng cấp quyền Microphone trong trình duyệt để thu âm."
      );
    }
  };

  const stopRecording = () => {
    cancelAnimationFrame(rafRef.current);
    window.clearInterval(timerRef.current);
    if (mediaRecorderRef.current && mediaRecorderRef.current.state !== "inactive") {
      mediaRecorderRef.current.stop();
    }
    setIsRecording(false);
  };

  const playABComparison = () => {
    if (!lastUrl) return;
    setAbStatus("Bước 1/2: Đang phát giọng bản xứ...");
    playAudioFile(example.audioNormalUrl, {
      onEnd: () => {
        setAbStatus("Bước 2/2: Đang phát bản thu giọng của bạn...");
        const selfAudio = new Audio(lastUrl);
        selfAudio.onended = () => setAbStatus("Hoàn tất đối chiếu Bản xứ → Của tôi.");
        selfAudio.play().catch(() => setAbStatus(null));
      },
      onError: () => setAbStatus(null),
    });
  };

  const handleSaveWeekly = async () => {
    if (!lastBlob) return;
    const rec: WeeklyRecording = {
      id: `week-${selectedWeek}-${Date.now()}`,
      week: selectedWeek,
      title: `Chốt sổ Tuần ${selectedWeek} — Bài ${lesson.number}`,
      createdAt: new Date().toISOString(),
      durationSec: Math.max(1, recSeconds),
      mimeType: lastBlob.type || "audio/webm",
      blob: lastBlob,
    };
    await saveWeeklyRecording(rec);
    setArchive(await listWeeklyRecordings());
  };

  const handleDeleteArchive = async (id: string) => {
    await deleteWeeklyRecording(id);
    setArchive(await listWeeklyRecordings());
  };

  const playArchiveItem = (rec: WeeklyRecording) => {
    const url = URL.createObjectURL(rec.blob);
    const a = new Audio(url);
    a.onended = () => URL.revokeObjectURL(url);
    a.play();
  };

  return (
    <div className="space-y-8">
      {/* Header */}
      <header className="border-b-2 border-[#111111] pb-5 space-y-2">
        <p className="font-mono-academic text-xs uppercase tracking-[0.16em] text-[#52525b]">
          PHÒNG THU ÂM ĐỐI CHIẾU SÓNG ÂM &amp; CHỐT SỔ PHÁT ÂM CHỦ NHẬT
        </p>
        <h1 className="font-serif-academic text-3xl sm:text-4xl font-bold">
          Luyện Nói &amp; Đối Chiếu Giọng Bản Xứ
        </h1>
        <p className="text-sm text-[#3f3f46] max-w-3xl">
          Nghe mẫu câu chuẩn ở tốc độ 0.75x và 1.0x, thu âm giọng đọc của bạn và phát nối tiếp A/B để tự chỉnh độ bật hơi, âm uốn lưỡi và ngữ điệu. Lưu lại bản thu Chủ Nhật hằng tuần để theo dõi tiến bộ qua 180 ngày.
        </p>
      </header>

      <div className="grid grid-cols-1 lg:grid-cols-12 gap-8 items-start">
        {/* Left: Recording & A/B Comparison Studio */}
        <div className="lg:col-span-7 space-y-6">
          <div className="border-2 border-[#111111] bg-white p-5 sm:p-6 space-y-5">
            {/* Sentence Selector */}
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
              <div>
                <label className="block font-mono-academic text-[11px] uppercase tracking-wider text-[#52525b] mb-1">
                  Chọn bài học
                </label>
                <select
                  value={lessonId}
                  onChange={(e) => {
                    setLessonId(e.target.value);
                    setExampleIdx(0);
                  }}
                  className="w-full border border-[#111111] px-3 py-2 text-xs font-mono-academic bg-white min-h-[40px]"
                >
                  {LESSONS.map((l) => (
                    <option key={l.id} value={l.id}>
                      Bài {l.number}: {l.title}
                    </option>
                  ))}
                </select>
              </div>

              <div>
                <label className="block font-mono-academic text-[11px] uppercase tracking-wider text-[#52525b] mb-1">
                  Chọn câu mẫu luyện nói
                </label>
                <select
                  value={exampleIdx}
                  onChange={(e) => setExampleIdx(Number(e.target.value))}
                  className="w-full border border-[#111111] px-3 py-2 text-xs font-mono-academic bg-white min-h-[40px]"
                >
                  {lesson.examples.map((ex, i) => (
                    <option key={ex.id} value={i}>
                      Câu 0{i + 1}: {ex.vi}
                    </option>
                  ))}
                </select>
              </div>
            </div>

            {/* Target Sentence Plate */}
            <div className="border border-[#111111] bg-[#fafafa] p-5 space-y-2">
              <p className="font-devanagari text-3xl font-bold text-[#111111]">{example.hi}</p>
              {!progress.hideRomanization && (
                <p className="font-mono-academic text-sm text-[#52525b]">{example.ro}</p>
              )}
              <p className="font-serif-academic text-base text-[#27272a]">{example.vi}</p>
              <div className="pt-2 flex flex-wrap gap-2">
                <button
                  type="button"
                  onClick={() => playAudioFile(example.audioNormalUrl)}
                  className="btn-outline-ink px-3.5 py-2 text-xs font-mono-academic inline-flex items-center gap-1.5 min-h-[40px] cursor-pointer"
                >
                  <Volume2 className="w-3.5 h-3.5" /> Nghe mẫu 1.0x
                </button>
                <button
                  type="button"
                  onClick={() => playAudioFile(example.audioSlowUrl)}
                  className="btn-outline-ink px-3.5 py-2 text-xs font-mono-academic inline-flex items-center gap-1.5 min-h-[40px] cursor-pointer"
                >
                  <Volume2 className="w-3.5 h-3.5" /> Nghe chậm 0.75x
                </button>
              </div>
            </div>

            {/* Waveform Canvas */}
            <div className="border border-[#111111] bg-white p-3">
              <div className="flex items-center justify-between font-mono-academic text-[11px] uppercase text-[#52525b] mb-2">
                <span>{isRecording ? "ĐANG THU ÂM TRỰC TIẾP" : "MÀN HÌNH SÓNG ÂM (WAVEFORM)"}</span>
                <span>00:{String(recSeconds).padStart(2, "0")}</span>
              </div>
              <canvas
                ref={canvasRef}
                width={600}
                height={90}
                className="w-full h-[90px] border border-[#e4e4e7] block bg-white"
              />
            </div>

            {recError && (
              <p className="text-xs font-mono-academic border border-[#111111] p-3 bg-[#fafafa]">
                {recError}
              </p>
            )}

            {/* Recording & A/B Actions */}
            <div className="flex flex-wrap items-center gap-2.5">
              {!isRecording ? (
                <button
                  type="button"
                  onClick={startRecording}
                  className="btn-ink px-5 py-3 text-xs font-mono-academic uppercase tracking-wider inline-flex items-center gap-2 min-h-[44px] cursor-pointer"
                >
                  <Mic className="w-4 h-4" />
                  <span>Bắt đầu thu âm</span>
                </button>
              ) : (
                <button
                  type="button"
                  onClick={stopRecording}
                  className="btn-outline-ink px-5 py-3 text-xs font-mono-academic uppercase tracking-wider inline-flex items-center gap-2 min-h-[44px] cursor-pointer"
                >
                  <Square className="w-4 h-4" />
                  <span>Dừng thu âm</span>
                </button>
              )}

              {lastUrl && !isRecording && (
                <button
                  type="button"
                  onClick={playABComparison}
                  className="btn-outline-ink px-4 py-3 text-xs font-mono-academic uppercase tracking-wider inline-flex items-center gap-2 min-h-[44px] cursor-pointer"
                >
                  <Play className="w-4 h-4" />
                  <span>Phát đối chiếu: Bản xứ → Của tôi</span>
                </button>
              )}
            </div>

            {abStatus && (
              <p className="font-mono-academic text-xs bg-[#111111] text-white px-3 py-2">
                {abStatus}
              </p>
            )}

            {/* Save to Sunday Archive */}
            {lastBlob && !isRecording && (
              <div className="border-t border-[#111111] pt-4 flex flex-wrap items-center justify-between gap-3">
                <div className="flex items-center gap-2">
                  <label className="font-mono-academic text-xs uppercase text-[#52525b]">
                    Lưu vào Chốt sổ:
                  </label>
                  <select
                    value={selectedWeek}
                    onChange={(e) => setSelectedWeek(Number(e.target.value))}
                    className="border border-[#111111] px-2.5 py-1.5 text-xs font-mono-academic bg-white"
                  >
                    {Array.from({ length: 26 }, (_, i) => i + 1).map((w) => (
                      <option key={w} value={w}>
                        Tuần {w} (Ngày {Math.min(180, w * 7)})
                      </option>
                    ))}
                  </select>
                </div>
                <button
                  type="button"
                  onClick={handleSaveWeekly}
                  className="btn-ink px-4 py-2 text-xs font-mono-academic uppercase tracking-wider min-h-[40px] cursor-pointer"
                >
                  Lưu bản thu Tuần {selectedWeek}
                </button>
              </div>
            )}
          </div>

          {/* 4-Criteria Pronunciation Self-Check Guide */}
          <section className="border border-[#111111] bg-[#fafafa] p-5 space-y-4">
            <div>
              <p className="font-mono-academic text-[11px] uppercase tracking-widest text-[#52525b]">
                BẢNG TỰ KIỂM PHÁT ÂM KHI ĐỐI CHIẾU A/B
              </p>
              <h2 className="font-serif-academic text-xl font-bold mt-0.5">
                4 Tiêu Chí So Sánh Giọng Chuẩn Hindi
              </h2>
            </div>
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
              {PRONUNCIATION_RUBRIC.map((item) => (
                <div key={item.num} className="border border-[#d4d4d8] bg-white p-3.5 space-y-1">
                  <div className="flex items-center gap-2">
                    <span className="font-mono-academic text-[11px] font-semibold bg-[#111111] text-white px-1.5 py-0.5">
                      {item.num}
                    </span>
                    <h3 className="font-serif-academic text-sm font-bold text-[#111111]">
                      {item.title}
                    </h3>
                  </div>
                  <p className="text-xs text-[#3f3f46] leading-relaxed">{item.detail}</p>
                </div>
              ))}
            </div>
          </section>
        </div>

        {/* Right: Weekly Sunday Archive */}
        <div className="lg:col-span-5 border-2 border-[#111111] bg-white">
          <div className="px-5 py-3.5 border-b border-[#111111] bg-[#fafafa]">
            <p className="font-mono-academic text-[11px] uppercase tracking-widest text-[#52525b]">
              KHO LƯU TRỮ CHỐT SỔ CHỦ NHẬT
            </p>
            <h3 className="font-serif-academic text-xl font-bold mt-0.5">
              Lịch sử bản thu Tuần 1 → Tuần 26
            </h3>
          </div>

          {archive.length === 0 ? (
            <div className="p-6 text-sm text-[#52525b] leading-relaxed">
              Chưa có bản thu nào được lưu. Mỗi Chủ Nhật, hãy thu âm một đoạn nói ngắn (hoặc đọc lại
              mẫu câu trọng tâm) và lưu tại đây để nghe lại sự tiến bộ rõ rệt xuyên suốt 180 ngày học.
            </div>
          ) : (
            <div className="divide-y divide-[#e4e4e7]">
              {archive.map((rec) => (
                <div
                  key={rec.id}
                  className="px-5 py-3.5 flex items-center justify-between gap-3"
                >
                  <div>
                    <p className="text-sm font-semibold text-[#111111]">{rec.title}</p>
                    <p className="font-mono-academic text-[11px] text-[#71717a]">
                      {new Date(rec.createdAt).toLocaleDateString("vi-VN")} · {rec.durationSec}s
                    </p>
                  </div>
                  <div className="flex items-center gap-1.5">
                    <button
                      type="button"
                      onClick={() => playArchiveItem(rec)}
                      className="btn-outline-ink p-2 min-w-[38px] min-h-[38px] flex items-center justify-center cursor-pointer"
                      title="Nghe lại"
                    >
                      <Play className="w-4 h-4" />
                    </button>
                    <button
                      type="button"
                      onClick={() => handleDeleteArchive(rec.id)}
                      className="border border-[#d4d4d8] p-2 min-w-[38px] min-h-[38px] flex items-center justify-center hover:border-[#111111] cursor-pointer"
                      title="Xóa bản thu"
                    >
                      <Trash2 className="w-4 h-4" />
                    </button>
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  );
};
