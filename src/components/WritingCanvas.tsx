import React, { useEffect, useRef, useState } from "react";
import { Eraser, Eye, EyeOff, Undo2, Volume2 } from "lucide-react";
import { playAudioFile } from "../lib/audio";

interface Props {
  character: string;
  roman: string;
  ipa: string;
  strokeNotes: string;
  audioUrl: string;
}

interface Stroke {
  points: { x: number; y: number }[];
  width: number;
}

export const WritingCanvas: React.FC<Props> = ({
  character,
  roman,
  ipa,
  strokeNotes,
  audioUrl,
}) => {
  const canvasRef = useRef<HTMLCanvasElement>(null);
  const [strokes, setStrokes] = useState<Stroke[]>([]);
  const [drawing, setDrawing] = useState(false);
  const [showGuide, setShowGuide] = useState(true);
  const [brushSize, setBrushSize] = useState<4 | 7 | 11>(7);
  const currentStrokeRef = useRef<Stroke | null>(null);

  // Clear strokes when selected character changes
  useEffect(() => {
    setStrokes([]);
  }, [character]);

  const redraw = (list: Stroke[], activeStroke?: Stroke | null) => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const ctx = canvas.getContext("2d");
    if (!ctx) return;

    const w = canvas.width;
    const h = canvas.height;
    ctx.clearRect(0, 0, w, h);

    // Classic calligraphic guidelines (Shirorekha top bar at 28% height + baseline at 76%)
    ctx.save();
    ctx.strokeStyle = "rgba(17, 17, 17, 0.16)";
    ctx.lineWidth = 1;
    ctx.setLineDash([6, 6]);
    ctx.beginPath();
    ctx.moveTo(24, h * 0.28);
    ctx.lineTo(w - 24, h * 0.28);
    ctx.moveTo(24, h * 0.76);
    ctx.lineTo(w - 24, h * 0.76);
    ctx.stroke();
    ctx.restore();

    // Faint Devanagari Tracing Guide
    if (showGuide) {
      ctx.save();
      ctx.fillStyle = "rgba(17, 17, 17, 0.11)";
      ctx.font = "600 210px 'Noto Serif Devanagari', 'Noto Sans Devanagari', serif";
      ctx.textAlign = "center";
      ctx.textBaseline = "middle";
      ctx.fillText(character, w / 2, h / 2 + 12);
      ctx.restore();
    }

    // Draw all strokes
    const all = activeStroke ? [...list, activeStroke] : list;
    ctx.save();
    ctx.strokeStyle = "#111111";
    ctx.lineCap = "round";
    ctx.lineJoin = "round";
    for (const s of all) {
      if (s.points.length === 0) continue;
      ctx.lineWidth = s.width;
      ctx.beginPath();
      ctx.moveTo(s.points[0].x, s.points[0].y);
      for (let i = 1; i < s.points.length; i++) {
        ctx.lineTo(s.points[i].x, s.points[i].y);
      }
      if (s.points.length === 1) {
        ctx.lineTo(s.points[0].x + 0.1, s.points[0].y + 0.1);
      }
      ctx.stroke();
    }
    ctx.restore();
  };

  useEffect(() => {
    redraw(strokes, null);
  }, [strokes, character, showGuide]);

  const getCoords = (e: React.PointerEvent<HTMLCanvasElement>) => {
    const canvas = canvasRef.current!;
    const rect = canvas.getBoundingClientRect();
    const scaleX = canvas.width / rect.width;
    const scaleY = canvas.height / rect.height;
    return {
      x: (e.clientX - rect.left) * scaleX,
      y: (e.clientY - rect.top) * scaleY,
    };
  };

  const handlePointerDown = (e: React.PointerEvent<HTMLCanvasElement>) => {
    e.currentTarget.setPointerCapture(e.pointerId);
    const pt = getCoords(e);
    const stroke: Stroke = { points: [pt], width: brushSize };
    currentStrokeRef.current = stroke;
    setDrawing(true);
    redraw(strokes, stroke);
  };

  const handlePointerMove = (e: React.PointerEvent<HTMLCanvasElement>) => {
    if (!drawing || !currentStrokeRef.current) return;
    const pt = getCoords(e);
    currentStrokeRef.current.points.push(pt);
    redraw(strokes, currentStrokeRef.current);
  };

  const handlePointerUp = () => {
    if (!drawing || !currentStrokeRef.current) return;
    const finished = currentStrokeRef.current;
    currentStrokeRef.current = null;
    setDrawing(false);
    setStrokes((prev) => [...prev, finished]);
  };

  return (
    <div className="border-2 border-[#111111] bg-white">
      <div className="px-4 py-3 border-b border-[#111111] bg-[#fafafa] flex flex-wrap items-center justify-between gap-2">
        <div>
          <span className="font-mono-academic text-[11px] uppercase tracking-widest text-[#52525b]">
            BẢNG TẬP VIẾT THƯ PHÁP DEVANAGARI
          </span>
          <div className="flex items-baseline gap-2.5 mt-0.5">
            <span className="font-devanagari text-3xl font-bold">{character}</span>
            <span className="font-mono-academic text-sm text-[#3f3f46]">
              {roman} · {ipa}
            </span>
          </div>
        </div>
        <button
          type="button"
          onClick={() => playAudioFile(audioUrl)}
          className="btn-ink px-3.5 py-2 text-xs font-mono-academic uppercase tracking-wider flex items-center gap-1.5 min-h-[40px] cursor-pointer"
        >
          <Volume2 className="w-4 h-4" />
          <span>Nghe âm chuẩn</span>
        </button>
      </div>

      {/* Canvas Area */}
      <div className="p-4">
        <div className="border border-[#111111] canvas-grid-bg overflow-hidden touch-none">
          <canvas
            ref={canvasRef}
            width={520}
            height={320}
            onPointerDown={handlePointerDown}
            onPointerMove={handlePointerMove}
            onPointerUp={handlePointerUp}
            onPointerCancel={handlePointerUp}
            className="w-full h-[260px] sm:h-[300px] cursor-crosshair block"
          />
        </div>

        {/* Canvas Controls */}
        <div className="mt-3 flex flex-wrap items-center justify-between gap-2">
          <div className="flex items-center gap-1.5">
            <button
              type="button"
              onClick={() => setStrokes((prev) => prev.slice(0, -1))}
              disabled={strokes.length === 0}
              className="btn-outline-ink px-3 py-1.5 text-xs font-mono-academic flex items-center gap-1.5 min-h-[38px] disabled:opacity-40 cursor-pointer"
            >
              <Undo2 className="w-3.5 h-3.5" />
              <span>Hoàn tác</span>
            </button>
            <button
              type="button"
              onClick={() => setStrokes([])}
              disabled={strokes.length === 0}
              className="btn-outline-ink px-3 py-1.5 text-xs font-mono-academic flex items-center gap-1.5 min-h-[38px] disabled:opacity-40 cursor-pointer"
            >
              <Eraser className="w-3.5 h-3.5" />
              <span>Xóa bảng</span>
            </button>
            <button
              type="button"
              onClick={() => setShowGuide((v) => !v)}
              className="btn-outline-ink px-3 py-1.5 text-xs font-mono-academic flex items-center gap-1.5 min-h-[38px] cursor-pointer"
            >
              {showGuide ? <EyeOff className="w-3.5 h-3.5" /> : <Eye className="w-3.5 h-3.5" />}
              <span>{showGuide ? "Ẩn nét mờ" : "Hiện nét mờ"}</span>
            </button>
          </div>

          <div className="flex items-center gap-1">
            <span className="font-mono-academic text-[11px] uppercase text-[#52525b] mr-1">
              Nét bút:
            </span>
            {([4, 7, 11] as const).map((sz) => (
              <button
                key={sz}
                type="button"
                onClick={() => setBrushSize(sz)}
                className={`px-2.5 py-1 text-xs font-mono-academic border min-h-[34px] cursor-pointer ${
                  brushSize === sz
                    ? "bg-[#111111] text-white border-[#111111]"
                    : "bg-white text-[#111111] border-[#d4d4d8]"
                }`}
              >
                {sz === 4 ? "Mảnh" : sz === 7 ? "Vừa" : "Đậm"}
              </button>
            ))}
          </div>
        </div>

        {/* Stroke Order Guidance */}
        <p className="mt-3 text-xs text-[#3f3f46] border-t border-[#e4e4e7] pt-3 leading-relaxed">
          <strong className="text-[#111111] font-mono-academic uppercase tracking-wider text-[11px]">
            Quy tắc viết nét:{" "}
          </strong>
          {strokeNotes}
        </p>
      </div>
    </div>
  );
};

