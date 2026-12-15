import React, { useEffect, useLayoutEffect, useMemo, useRef, useState } from "react";
import {
  ChevronLeft,
  ChevronRight,
  Hash,
  Pause,
  Play,
  Repeat,
  RotateCcw,
} from "lucide-react";
import type { CharacterStrokeGuide } from "../lib/devanagariStrokes";

interface Props {
  guide: CharacterStrokeGuide;
  onStartPractice?: () => void;
}

interface StrokeMetrics {
  length: number;
  startX: number;
  startY: number;
  angleDeg: number;
  badgeX: number;
  badgeY: number;
}

const SPEEDS = [
  { value: 0.6, label: "0.6x" },
  { value: 1, label: "1.0x" },
  { value: 1.5, label: "1.5x" },
] as const;

/** Compute small offsets if multiple strokes share almost the exact same starting point */
function computeBadgePositions(raw: { startX: number; startY: number }[]): { x: number; y: number }[] {
  const placed: { x: number; y: number }[] = [];
  for (let i = 0; i < raw.length; i++) {
    let bx = raw[i].startX - 10;
    let by = raw[i].startY - 10;
    // Avoid overlapping existing badges
    for (let attempt = 0; attempt < 6; attempt++) {
      const collides = placed.some((p) => Math.hypot(p.x - bx, p.y - by) < 16);
      if (!collides) break;
      const angle = (attempt + 1) * (Math.PI / 3);
      bx = raw[i].startX + Math.cos(angle) * 14;
      by = raw[i].startY + Math.sin(angle) * 14;
    }
    // Keep strictly inside viewBox 0..200
    bx = Math.max(12, Math.min(188, bx));
    by = Math.max(12, Math.min(188, by));
    placed.push({ x: bx, y: by });
  }
  return placed;
}

export const StrokeOrderAnimator: React.FC<Props> = ({ guide, onStartPractice }) => {
  const strokes = guide.strokes;
  const pathRefs = useRef<(SVGPathElement | null)[]>([]);
  const [metrics, setMetrics] = useState<StrokeMetrics[]>([]);

  // Animation state
  const [playing, setPlaying] = useState(true);
  const [loop, setLoop] = useState(true);
  const [speed, setSpeed] = useState<0.6 | 1 | 1.5>(1);
  const [showNumbers, setShowNumbers] = useState(true);
  const [activeIdx, setActiveIdx] = useState(0);
  const [strokeProgress, setStrokeProgress] = useState(0); // 0..1 within activeIdx
  const [nibPoint, setNibPoint] = useState<{ x: number; y: number } | null>(null);

  // Refs for smooth rAF loop without re-binding closures every frame
  const stateRef = useRef({
    activeIdx: 0,
    elapsedMs: 0,
    phase: "draw" as "draw" | "gap" | "endPause",
  });

  // Measure SVG paths whenever character changes
  useLayoutEffect(() => {
    const raw: { length: number; startX: number; startY: number; angleDeg: number }[] = [];
    for (let i = 0; i < strokes.length; i++) {
      const el = pathRefs.current[i];
      if (!el) {
        raw.push({ length: 1, startX: 100, startY: 100, angleDeg: 0 });
        continue;
      }
      const len = Math.max(0.1, el.getTotalLength());
      const p0 = el.getPointAtLength(0);
      const p1 = el.getPointAtLength(Math.min(10, len));
      const angleDeg = (Math.atan2(p1.y - p0.y, p1.x - p0.x) * 180) / Math.PI;
      raw.push({ length: len, startX: p0.x, startY: p0.y, angleDeg });
    }
    const badges = computeBadgePositions(raw);
    const measured: StrokeMetrics[] = raw.map((r, i) => ({
      ...r,
      badgeX: badges[i].x,
      badgeY: badges[i].y,
    }));
    setMetrics(measured);

    // Reset & auto-play on character switch
    stateRef.current = { activeIdx: 0, elapsedMs: 0, phase: "draw" };
    setActiveIdx(0);
    setStrokeProgress(0);
    setNibPoint(measured[0] ? { x: measured[0].startX, y: measured[0].startY } : null);
    setPlaying(true);
  }, [guide.char, strokes.length]);

  // Duration per stroke based on length + speed
  const strokeDurationsMs = useMemo(() => {
    return strokes.map((s, i) => {
      if (s.isDot) return Math.round(360 / speed);
      const len = metrics[i]?.length ?? 100;
      // Constant ~155 SVG units per second at 1.0x, clamped for comfortable reading
      const base = Math.max(460, Math.min(1550, (len / 155) * 1000));
      return Math.round(base / speed);
    });
  }, [strokes, metrics, speed]);

  // requestAnimationFrame motion loop
  useEffect(() => {
    if (!playing || metrics.length === 0) return;

    let rafId = 0;
    let lastTs = performance.now();

    const tick = (now: number) => {
      const dt = Math.min(64, now - lastTs);
      lastTs = now;

      const st = stateRef.current;
      const gapMs = Math.round(280 / speed);
      const endPauseMs = Math.round(1150 / speed);

      if (st.phase === "draw") {
        const dur = strokeDurationsMs[st.activeIdx] ?? 700;
        st.elapsedMs += dt;
        const t = Math.min(1, st.elapsedMs / dur);
        // Subtle ease-in-out cubic for natural calligraphic hand motion
        const eased = t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2;

        setActiveIdx(st.activeIdx);
        setStrokeProgress(eased);

        const el = pathRefs.current[st.activeIdx];
        const m = metrics[st.activeIdx];
        if (el && m) {
          const pt = el.getPointAtLength(m.length * eased);
          setNibPoint({ x: pt.x, y: pt.y });
        }

        if (t >= 1) {
          st.elapsedMs = 0;
          if (st.activeIdx < strokes.length - 1) {
            st.phase = "gap";
          } else {
            st.phase = "endPause";
            setActiveIdx(strokes.length);
            setNibPoint(null);
          }
        }
      } else if (st.phase === "gap") {
        st.elapsedMs += dt;
        if (st.elapsedMs >= gapMs) {
          st.elapsedMs = 0;
          st.activeIdx += 1;
          st.phase = "draw";
          setActiveIdx(st.activeIdx);
          setStrokeProgress(0);
        }
      } else if (st.phase === "endPause") {
        st.elapsedMs += dt;
        if (st.elapsedMs >= endPauseMs) {
          if (loop) {
            st.activeIdx = 0;
            st.elapsedMs = 0;
            st.phase = "draw";
            setActiveIdx(0);
            setStrokeProgress(0);
          } else {
            setPlaying(false);
            return;
          }
        }
      }

      rafId = requestAnimationFrame(tick);
    };

    rafId = requestAnimationFrame(tick);
    return () => cancelAnimationFrame(rafId);
  }, [playing, loop, speed, metrics, strokes.length, strokeDurationsMs]);

  const jumpToStroke = (idx: number, autoPlay = true) => {
    const clamped = Math.max(0, Math.min(strokes.length - 1, idx));
    stateRef.current = { activeIdx: clamped, elapsedMs: 0, phase: "draw" };
    setActiveIdx(clamped);
    setStrokeProgress(autoPlay ? 0 : 1);
    const m = metrics[clamped];
    setNibPoint(autoPlay && m ? { x: m.startX, y: m.startY } : null);
    setPlaying(autoPlay);
  };

  const handleReplay = () => {
    jumpToStroke(0, true);
  };

  const handleTogglePlay = () => {
    if (!playing && activeIdx >= strokes.length) {
      handleReplay();
      return;
    }
    setPlaying((p) => !p);
  };

  const currentStepIndex = Math.min(activeIdx, strokes.length - 1);
  const currentStep = strokes[currentStepIndex];

  return (
    <div className="space-y-3">
      {/* Animated SVG Stage */}
      <div className="relative border border-[#111111] canvas-grid-bg overflow-hidden">
        {/* Live Stroke Counter Pill */}
        <div className="absolute top-2.5 left-2.5 z-10 flex items-center gap-1.5 bg-white/95 border border-[#111111] px-2.5 py-1 font-mono-academic text-[11px]">
          <span className="font-bold tabular-nums">
            {activeIdx >= strokes.length
              ? `HOÀN TẤT (${strokes.length}/${strokes.length})`
              : `NÉT ${activeIdx + 1} / ${strokes.length}`}
          </span>
        </div>

        {/* Speed indicator badge */}
        <div className="absolute top-2.5 right-2.5 z-10 bg-white/95 border border-[#d4d4d8] px-2 py-0.5 font-mono-academic text-[10px] uppercase text-[#52525b] tabular-nums">
          {speed}x
        </div>

        <svg
          viewBox="0 0 200 200"
          className="w-full h-[260px] sm:h-[300px] block select-none"
          aria-label={`Hướng dẫn thứ tự viết chữ ${guide.char}`}
        >
          {/* Calligraphic Guidelines: Shirorekha (28% = y:56) & Baseline (76% = y:152) */}
          <line
            x1="14"
            y1="56"
            x2="186"
            y2="56"
            stroke="rgba(17, 17, 17, 0.18)"
            strokeWidth="0.9"
            strokeDasharray="4 4"
          />
          <line
            x1="14"
            y1="152"
            x2="186"
            y2="152"
            stroke="rgba(17, 17, 17, 0.18)"
            strokeWidth="0.9"
            strokeDasharray="4 4"
          />
          <line
            x1="100"
            y1="14"
            x2="100"
            y2="186"
            stroke="rgba(17, 17, 17, 0.08)"
            strokeWidth="0.8"
            strokeDasharray="2 4"
          />

          {/* Layer 1: Faint silhouette of all strokes */}
          {strokes.map((s, idx) =>
            s.isDot ? (
              <circle
                key={`ghost-${idx}`}
                cx={metrics[idx]?.startX ?? 100}
                cy={metrics[idx]?.startY ?? 100}
                r="5.5"
                fill="rgba(17, 17, 17, 0.10)"
              />
            ) : (
              <path
                key={`ghost-${idx}`}
                ref={(el) => {
                  pathRefs.current[idx] = el;
                }}
                d={s.d}
                fill="none"
                stroke="rgba(17, 17, 17, 0.11)"
                strokeWidth="9"
                strokeLinecap="round"
                strokeLinejoin="round"
              />
            )
          )}

          {/* Hidden measure paths for dot strokes so refs stay indexed 1:1 */}
          {strokes.map((s, idx) =>
            s.isDot ? (
              <path
                key={`dot-measure-${idx}`}
                ref={(el) => {
                  pathRefs.current[idx] = el;
                }}
                d={s.d}
                fill="none"
                stroke="none"
              />
            ) : null
          )}

          {/* Layer 2: Upcoming strokes dashed guide */}
          {strokes.map((s, idx) => {
            if (idx <= activeIdx || s.isDot) return null;
            return (
              <path
                key={`upcoming-${idx}`}
                d={s.d}
                fill="none"
                stroke="rgba(17, 17, 17, 0.25)"
                strokeWidth="1.5"
                strokeDasharray="2.5 3.5"
                strokeLinecap="round"
              />
            );
          })}

          {/* Layer 3: Completed strokes in solid black ink */}
          {strokes.map((s, idx) => {
            if (idx >= activeIdx) return null;
            if (s.isDot) {
              return (
                <circle
                  key={`done-${idx}`}
                  cx={metrics[idx]?.startX ?? 100}
                  cy={metrics[idx]?.startY ?? 100}
                  r="5.2"
                  fill="#111111"
                />
              );
            }
            return (
              <path
                key={`done-${idx}`}
                d={s.d}
                fill="none"
                stroke="#111111"
                strokeWidth="8.2"
                strokeLinecap="round"
                strokeLinejoin="round"
              />
            );
          })}

          {/* Layer 4: Active animated stroke + direction arrow + moving pen nib */}
          {activeIdx < strokes.length && metrics[activeIdx] && (
            <g>
              {strokes[activeIdx].isDot ? (
                <circle
                  cx={metrics[activeIdx].startX}
                  cy={metrics[activeIdx].startY}
                  r={5.5 * Math.min(1, strokeProgress * 1.25)}
                  fill="#111111"
                />
              ) : (
                <>
                  {/* Subtle halo highlighting active stroke track */}
                  <path
                    d={strokes[activeIdx].d}
                    fill="none"
                    stroke="rgba(17, 17, 17, 0.14)"
                    strokeWidth="13"
                    strokeLinecap="round"
                    strokeLinejoin="round"
                    strokeDasharray={metrics[activeIdx].length}
                    strokeDashoffset={metrics[activeIdx].length * (1 - strokeProgress)}
                  />
                  {/* Main ink stroke */}
                  <path
                    d={strokes[activeIdx].d}
                    fill="none"
                    stroke="#0a0a0a"
                    strokeWidth="8.5"
                    strokeLinecap="round"
                    strokeLinejoin="round"
                    strokeDasharray={metrics[activeIdx].length}
                    strokeDashoffset={metrics[activeIdx].length * (1 - strokeProgress)}
                  />
                  {/* Direction arrow at stroke start */}
                  <g
                    transform={`translate(${metrics[activeIdx].startX}, ${metrics[activeIdx].startY}) rotate(${metrics[activeIdx].angleDeg})`}
                  >
                    <polygon points="8,0 1,-3.5 1,3.5" fill="#111111" opacity="0.65" />
                  </g>
                </>
              )}

              {/* Moving calligraphic nib indicator */}
              {nibPoint && (
                <g transform={`translate(${nibPoint.x}, ${nibPoint.y})`}>
                  <circle r="9.5" fill="rgba(17, 17, 17, 0.16)" />
                  <circle r="5" fill="#ffffff" stroke="#111111" strokeWidth="2.4" />
                </g>
              )}
            </g>
          )}

          {/* Layer 5: Numbered stroke start badges */}
          {showNumbers &&
            metrics.map((m, idx) => {
              const isActive = idx === activeIdx;
              const isDone = idx < activeIdx;
              return (
                <g
                  key={`badge-${idx}`}
                  transform={`translate(${m.badgeX}, ${m.badgeY})`}
                  onClick={() => jumpToStroke(idx, true)}
                  className="cursor-pointer"
                >
                  <circle
                    r={isActive ? 9 : 7.5}
                    fill={isActive ? "#111111" : "#ffffff"}
                    stroke={isActive || isDone ? "#111111" : "#71717a"}
                    strokeWidth={isActive ? 1.8 : 1.2}
                    opacity={isActive ? 1 : isDone ? 0.85 : 0.72}
                  />
                  <text
                    textAnchor="middle"
                    dominantBaseline="central"
                    fontSize={isActive ? "9.5" : "8.5"}
                    fontFamily="IBM Plex Mono, monospace"
                    fontWeight="700"
                    fill={isActive ? "#ffffff" : isDone ? "#111111" : "#52525b"}
                  >
                    {idx + 1}
                  </text>
                </g>
              );
            })}
        </svg>

        {/* Active Stroke Caption Strip */}
        <div className="border-t border-[#111111] bg-[#fafafa] px-3.5 py-2 flex items-center justify-between gap-2 text-xs">
          <span className="text-[#111111] font-medium truncate">
            {activeIdx >= strokes.length ? (
              <span>Hoàn thành {strokes.length} nét — Nhấn Phát lại hoặc chuyển sang tập viết tay</span>
            ) : (
              <>
                <strong className="font-mono-academic mr-1.5">Nét {activeIdx + 1}:</strong>
                {currentStep?.label}
              </>
            )}
          </span>
        </div>
      </div>

      {/* Motion Transport Controls */}
      <div className="flex flex-wrap items-center justify-between gap-2">
        <div className="flex flex-wrap items-center gap-1.5">
          <button
            type="button"
            onClick={handleTogglePlay}
            className="btn-ink px-3 py-1.5 text-xs font-mono-academic uppercase tracking-wider inline-flex items-center gap-1.5 min-h-[38px] cursor-pointer"
          >
            {playing ? <Pause className="w-3.5 h-3.5" /> : <Play className="w-3.5 h-3.5" />}
            <span>{playing ? "Tạm dừng" : "Phát"}</span>
          </button>

          <button
            type="button"
            onClick={handleReplay}
            title="Phát lại từ Nét 1"
            className="btn-outline-ink px-2.5 py-1.5 text-xs font-mono-academic inline-flex items-center gap-1 min-h-[38px] cursor-pointer"
          >
            <RotateCcw className="w-3.5 h-3.5" />
          </button>

          <button
            type="button"
            onClick={() => jumpToStroke(Math.max(0, currentStepIndex - 1), true)}
            disabled={currentStepIndex === 0 && activeIdx === 0}
            title="Nét trước"
            className="btn-outline-ink px-2 py-1.5 text-xs font-mono-academic inline-flex items-center min-h-[38px] disabled:opacity-40 cursor-pointer"
          >
            <ChevronLeft className="w-4 h-4" />
          </button>

          <button
            type="button"
            onClick={() => jumpToStroke(Math.min(strokes.length - 1, currentStepIndex + 1), true)}
            disabled={currentStepIndex >= strokes.length - 1 && activeIdx >= strokes.length - 1}
            title="Nét tiếp theo"
            className="btn-outline-ink px-2 py-1.5 text-xs font-mono-academic inline-flex items-center min-h-[38px] disabled:opacity-40 cursor-pointer"
          >
            <ChevronRight className="w-4 h-4" />
          </button>

          <button
            type="button"
            onClick={() => setLoop((v) => !v)}
            title="Tự động lặp lại"
            className={`px-2.5 py-1.5 text-xs font-mono-academic border inline-flex items-center gap-1 min-h-[38px] cursor-pointer ${
              loop
                ? "bg-[#111111] text-white border-[#111111]"
                : "bg-white text-[#52525b] border-[#d4d4d8] hover:border-[#111111]"
            }`}
          >
            <Repeat className="w-3.5 h-3.5" />
          </button>

          <button
            type="button"
            onClick={() => setShowNumbers((v) => !v)}
            title="Hiện hoặc ẩn số thứ tự nét"
            className={`px-2.5 py-1.5 text-xs font-mono-academic border inline-flex items-center gap-1 min-h-[38px] cursor-pointer ${
              showNumbers
                ? "bg-[#111111] text-white border-[#111111]"
                : "bg-white text-[#52525b] border-[#d4d4d8] hover:border-[#111111]"
            }`}
          >
            <Hash className="w-3.5 h-3.5" />
          </button>
        </div>

        {/* Speed Selector */}
        <div className="flex items-center gap-1">
          {SPEEDS.map((sp) => (
            <button
              key={sp.value}
              type="button"
              onClick={() => setSpeed(sp.value)}
              className={`px-2 py-1 text-xs font-mono-academic border min-h-[34px] cursor-pointer ${
                speed === sp.value
                  ? "bg-[#111111] text-white border-[#111111]"
                  : "bg-white text-[#111111] border-[#d4d4d8] hover:border-[#111111]"
              }`}
            >
              {sp.label}
            </button>
          ))}
        </div>
      </div>

      {/* Clickable Stroke Sequence List */}
      <div className="border border-[#d4d4d8] divide-y divide-[#e4e4e7] bg-white">
        {strokes.map((step, idx) => {
          const isCurrent = idx === activeIdx;
          const isDone = idx < activeIdx;
          return (
            <button
              key={idx}
              type="button"
              onClick={() => jumpToStroke(idx, true)}
              className={`w-full text-left px-3 py-2 flex items-center gap-2.5 text-xs transition-colors cursor-pointer ${
                isCurrent
                  ? "bg-[#111111] text-white"
                  : isDone
                    ? "bg-[#fafafa] text-[#111111] hover:bg-[#f4f4f2]"
                    : "bg-white text-[#52525b] hover:bg-[#fafafa] hover:text-[#111111]"
              }`}
            >
              <span
                className={`w-5 h-5 shrink-0 border flex items-center justify-center font-mono-academic text-[10px] font-bold ${
                  isCurrent
                    ? "border-white text-white"
                    : isDone
                      ? "bg-[#111111] text-white border-[#111111]"
                      : "border-[#a1a1aa] text-[#52525b]"
                }`}
              >
                {idx + 1}
              </span>
              <span className="flex-1 leading-snug">{step.label}</span>
              {isCurrent && (
                <span className="font-mono-academic text-[10px] uppercase tracking-wider opacity-80">
                  Đang vẽ
                </span>
              )}
            </button>
          );
        })}
      </div>

      {guide.tip && (
        <p className="text-xs text-[#27272a] bg-[#fafafa] border-l-2 border-[#111111] px-3 py-2 leading-relaxed">
          <strong className="font-mono-academic uppercase text-[10px] tracking-wider mr-1.5">
            Mẹo viết chuẩn:
          </strong>
          {guide.tip}
        </p>
      )}

      {onStartPractice && (
        <button
          type="button"
          onClick={onStartPractice}
          className="btn-outline-ink w-full py-2.5 text-xs font-mono-academic uppercase tracking-wider min-h-[40px] cursor-pointer"
        >
          Chuyển sang tập viết tay chữ {guide.char} →
        </button>
      )}
    </div>
  );
};

