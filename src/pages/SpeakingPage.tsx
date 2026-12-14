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

type SpeakingTab = "studio" | "research";

export const SpeakingPage: React.FC = () => {
  const { progress } = useProgress();
  const [tab, setTab] = useState<SpeakingTab>("studio");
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
        window.AudioContext || (window as unknown as { webkitAudioContext: typeof AudioContext }).webkitAudioContext;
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
    setAbStatus("Bước 1/2: Đang phát giọng bản xứ (hi-IN Neural)...");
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
      <header className="border-b-2 border-[#111111] pb-5 flex flex-wrap items-end justify-between gap-4">
        <div>
          <p className="font-mono-academic text-xs uppercase tracking-[0.16em] text-[#52525b]">
            PHÒNG THU ÂM ĐỐI CHIẾU SÓNG ÂM &amp; HỒ SƠ NGHIÊN CỨU GIỌNG ĐỌC HINDI
          </p>
          <h1 className="font-serif-academic text-3xl sm:text-4xl font-bold mt-1">
            Luyện Nói So Sánh Giọng &amp; Chuẩn Ngữ Âm Miễn Phí
          </h1>
        </div>

        <div className="flex border border-[#111111]">
          <button
            type="button"
            onClick={() => setTab("studio")}
            className={`px-4 py-2.5 text-xs font-mono-academic uppercase tracking-wider min-h-[42px] cursor-pointer ${
              tab === "studio" ? "bg-[#111111] text-white" : "bg-white text-[#111111]"
            }`}
          >
            Phòng thu A/B &amp; Lưu tuần
          </button>
          <button
            type="button"
            onClick={() => setTab("research")}
            className={`px-4 py-2.5 text-xs font-mono-academic uppercase tracking-wider min-h-[42px] border-l border-[#111111] cursor-pointer ${
              tab === "research" ? "bg-[#111111] text-white" : "bg-white text-[#111111]"
            }`}
          >
            Nghiên cứu TTS &amp; Giáo trình
          </button>
        </div>
      </header>

      {tab === "studio" && (
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-8 items-start">
          {/* Left: Recording & A/B Comparison Studio */}
          <div className="lg:col-span-7 space-y-5">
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
                      {Array.from({ length: 12 }, (_, i) => i + 1).map((w) => (
                        <option key={w} value={w}>
                          Tuần {w} (Ngày {w * 7})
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
          </div>

          {/* Right: 12-Week Sunday Archive */}
          <div className="lg:col-span-5 border-2 border-[#111111] bg-white">
            <div className="px-5 py-3.5 border-b border-[#111111] bg-[#fafafa]">
              <p className="font-mono-academic text-[11px] uppercase tracking-widest text-[#52525b]">
                KHO LƯU TRỮ CHỐT SỔ CHỦ NHẬT (INDEXEDDB)
              </p>
              <h3 className="font-serif-academic text-xl font-bold mt-0.5">
                Lịch sử bản thu Tuần 1 → Tuần 12
              </h3>
            </div>

            {archive.length === 0 ? (
              <div className="p-6 text-sm text-[#52525b] leading-relaxed">
                Chưa có bản thu nào được lưu. Mỗi Chủ Nhật, hãy thu âm một đoạn nói ngắn (hoặc đọc lại
                mẫu câu trọng tâm) và lưu tại đây để nghe lại sự tiến bộ rõ rệt sau 90 ngày.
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
      )}

      {/* Tab 2: Voice Research & Textbook Pedagogy Reference */}
      {tab === "research" && (
        <div className="space-y-8">
          {/* Voice Audition Strip */}
          <section className="border-2 border-[#111111] bg-white p-6 space-y-5">
            <div>
              <p className="font-mono-academic text-[11px] uppercase tracking-widest text-[#52525b]">
                NGHIÊN CỨU GIỌNG ĐỌC TIẾNG HINDI MIỄN PHÍ · HI-IN KHARI BOLI
              </p>
              <h2 className="font-serif-academic text-2xl font-bold mt-1">
                Nghe thử 2 giọng đọc Neural bản xứ được tích hợp trong Namaste 90
              </h2>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              <div className="border border-[#111111] p-4 bg-[#fafafa] flex items-center justify-between gap-4">
                <div>
                  <span className="font-mono-academic text-[10px] uppercase bg-[#111111] text-white px-2 py-0.5">
                    GIỌNG NỮ CHUẨN · PRIMARY
                  </span>
                  <h3 className="font-serif-academic text-lg font-bold mt-1.5">
                    hi-IN-SwaraNeural (Microsoft Edge TTS)
                  </h3>
                  <p className="text-xs text-[#3f3f46] mt-1">
                    Phát âm Bắc Ấn rõ bật hơi, sắc nét dấu mũi hóa và nguyên âm thuần. Dùng cho 46
                    chữ Devanagari, 120 từ vựng và vai nữ trong hội thoại.
                  </p>
                </div>
                <button
                  type="button"
                  onClick={() => playAudioFile("/media/audio/examples/l5_ex1_normal.mp3")}
                  className="btn-ink px-3.5 py-2.5 text-xs font-mono-academic shrink-0 inline-flex items-center gap-1.5 cursor-pointer"
                >
                  <Volume2 className="w-4 h-4" /> Nghe thử
                </button>
              </div>

              <div className="border border-[#111111] p-4 bg-[#fafafa] flex items-center justify-between gap-4">
                <div>
                  <span className="font-mono-academic text-[10px] uppercase border border-[#111111] bg-white text-[#111111] px-2 py-0.5">
                    GIỌNG NAM CHUẨN · DIALOGUE
                  </span>
                  <h3 className="font-serif-academic text-lg font-bold mt-1.5">
                    hi-IN-MadhurNeural (Microsoft Edge TTS)
                  </h3>
                  <p className="text-xs text-[#3f3f46] mt-1">
                    Âm vực nam trầm ấm chuẩn Delhi Khari Boli, hỗ trợ tốc độ 0.75x không méo tiếng.
                    Dùng cho vai nam hội thoại 2 người và bài học chẵn.
                  </p>
                </div>
                <button
                  type="button"
                  onClick={() => playAudioFile("/media/audio/examples/l6_ex1_normal.mp3")}
                  className="btn-outline-ink px-3.5 py-2.5 text-xs font-mono-academic shrink-0 inline-flex items-center gap-1.5 cursor-pointer"
                >
                  <Volume2 className="w-4 h-4" /> Nghe thử
                </button>
              </div>
            </div>

            {/* Comparative Table */}
            <div className="overflow-x-auto border border-[#111111]">
              <table className="w-full text-left border-collapse text-xs">
                <thead>
                  <tr className="bg-[#111111] text-white font-mono-academic uppercase tracking-wider">
                    <th className="py-2.5 px-3">Công cụ TTS</th>
                    <th className="py-2.5 px-3">Giọng hi-IN</th>
                    <th className="py-2.5 px-3">Chi phí</th>
                    <th className="py-2.5 px-3">Ngữ âm (Bật hơi / Uốn lưỡi / Schwa)</th>
                    <th className="py-2.5 px-3">Khuyến nghị</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-[#d4d4d8]">
                  <tr className="bg-[#fafafa] font-medium">
                    <td className="py-2.5 px-3 font-mono-academic">edge-tts (Azure Neural)</td>
                    <td className="py-2.5 px-3">SwaraNeural, MadhurNeural</td>
                    <td className="py-2.5 px-3">Miễn phí 100%</td>
                    <td className="py-2.5 px-3">Xuất sắc, chuẩn phòng thu, hỗ trợ chậm 0.75x tự nhiên</td>
                    <td className="py-2.5 px-3 font-mono-academic">DÙNG CHÍNH</td>
                  </tr>
                  <tr>
                    <td className="py-2.5 px-3 font-mono-academic">Kokoro-82M (Open Weights)</td>
                    <td className="py-2.5 px-3">hf_alpha, hm_omega</td>
                    <td className="py-2.5 px-3">Miễn phí (Offline)</td>
                    <td className="py-2.5 px-3">Khá tốt, nhẹ ~82M tham số, đôi khi ngắt nghỉ chưa đều</td>
                    <td className="py-2.5 px-3">Dự phòng offline</td>
                  </tr>
                  <tr>
                    <td className="py-2.5 px-3 font-mono-academic">Piper TTS (ONNX)</td>
                    <td className="py-2.5 px-3">hi_IN-rohan-medium</td>
                    <td className="py-2.5 px-3">Miễn phí (Offline)</td>
                    <td className="py-2.5 px-3">Nhanh nhưng sắc thái còn đều, hơi giọng máy</td>
                    <td className="py-2.5 px-3">Thiết bị nhúng</td>
                  </tr>
                  <tr>
                    <td className="py-2.5 px-3 font-mono-academic">gTTS / speechSynthesis</td>
                    <td className="py-2.5 px-3">1 giọng / Tùy OS</td>
                    <td className="py-2.5 px-3">Miễn phí</td>
                    <td className="py-2.5 px-3">Đơn điệu, thiếu giọng nam, không ổn định trên mọi máy</td>
                    <td className="py-2.5 px-3">Loại bỏ</td>
                  </tr>
                </tbody>
              </table>
            </div>
          </section>

          {/* Textbook Pedagogy Summary */}
          <section className="border-2 border-[#111111] bg-white p-6 space-y-4">
            <p className="font-mono-academic text-[11px] uppercase tracking-widest text-[#52525b]">
              KHUNG SƯ PHẠM BÀI TẬP THAM KHẢO TỪ CÁC GIÁO TRÌNH KINH ĐIỂN
            </p>
            <h2 className="font-serif-academic text-2xl font-bold">
              6 Dạng Bài Tập Chuẩn Đại Học (Rupert Snell · Usha Jain · Afroz Taj)
            </h2>
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4 text-sm">
              {[
                {
                  t: "1. Phân biệt cặp âm tối thiểu",
                  src: "Rupert Snell — Script & Unit 8.6",
                  d: "Luyện tai trực tiếp trên các cặp दाल/डाल, पल/फल, सात/साथ, कम/काम, बचा/बच्चा bằng audio bản xứ.",
                },
                {
                  t: "2. Biến đổi cấu trúc (Transformation)",
                  src: "Rupert Snell Ex. 2b.2, 5a.1, 11c.1",
                  d: "Rèn phản xạ biến hình: Số ít → Số nhiều, तुम → आप, Hiện tại → Tiếp diễn, thêm/bỏ को trong câu có ने.",
                },
                {
                  t: "3. Điền từ biến cách + Bàn phím ảo",
                  src: "Rupert Snell Ex. 1a & Usha Jain",
                  d: "Chọn chính xác trợ động từ होना, đuôi Cách xiên (-आ → -ए / -ओं) với bàn phím Devanagari tích hợp.",
                },
                {
                  t: "4. Xây dựng trật tự câu SOV",
                  src: "Usha Jain — Syntax Drills",
                  d: "Phá vỡ phản xạ SVO của người Việt bằng bài tập ghép khối từ theo trật tự chuẩn Hindi.",
                },
                {
                  t: "5. Nghe hiểu & Chép âm (Dictation)",
                  src: "A Door Into Hindi (NCSU)",
                  d: "Liên kết trực tiếp âm thanh Neural bản xứ với mặt chữ Devanagari, hỗ trợ cắt phiên âm từ Ngày 21.",
                },
                {
                  t: "6. Phân tích ngữ pháp (MCQ)",
                  src: "Oxford / SOAS Grammar Checks",
                  d: "Kiểm chứng các bẫy dễ sai nhất: giống ngoại lệ (पानी, आदमी), chủ ngữ को, động từ ghép लेना/देना.",
                },
              ].map((item, idx) => (
                <div key={idx} className="border border-[#111111] p-4 bg-[#fafafa] space-y-1.5">
                  <p className="font-mono-academic text-[10px] uppercase text-[#52525b]">
                    {item.src}
                  </p>
                  <h3 className="font-serif-academic text-base font-bold text-[#111111]">
                    {item.t}
                  </h3>
                  <p className="text-xs text-[#3f3f46] leading-relaxed">{item.d}</p>
                </div>
              ))}
            </div>
          </section>
        </div>
      )}
    </div>
  );
};

