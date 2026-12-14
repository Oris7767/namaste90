import React from "react";
import {
  AbsoluteFill,
  Audio,
  Sequence,
  interpolate,
  spring,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import type { Lesson } from "../types/curriculum";
import { extractArticulationTimeline } from "../lib/hindiPhonetics";
import { ArticulatoryDiagram } from "./ArticulatoryDiagram";

export interface LessonVideoProps {
  lesson: Lesson;
  showDevanagari?: boolean;
  showRoman?: boolean;
  showVietnamese?: boolean;
  /** When rendering via Remotion CLI, staticFile resolves /public; in browser Player direct URL works */
  useStaticFile?: boolean;
}

export const VIDEO_FPS = 30;
export const VIDEO_DURATION_FRAMES = 62 * VIDEO_FPS; // 1860 frames = 62s

const ROMAN_NUMERALS = ["I", "II", "III", "IV", "V", "VI"];

function resolveAudioSrc(url: string, useStaticFile?: boolean): string {
  if (!useStaticFile) return url;
  return staticFile(url.replace(/^\//, ""));
}

const MastheadBar: React.FC<{
  lesson: Lesson;
  sectionLabel: string;
  inverted?: boolean;
}> = ({ lesson, sectionLabel, inverted = false }) => {
  const border = inverted ? "#3f3f46" : "#111111";
  const fg = inverted ? "#ffffff" : "#111111";
  const muted = inverted ? "#a1a1aa" : "#52525b";
  return (
    <div
      style={{
        display: "flex",
        justifyContent: "space-between",
        alignItems: "center",
        borderBottom: `2px solid ${border}`,
        paddingBottom: 16,
        marginBottom: 28,
        fontFamily: "'IBM Plex Mono', monospace",
        fontSize: 20,
        letterSpacing: "0.08em",
        textTransform: "uppercase",
        color: fg,
      }}
    >
      <div>
        NAMASTE 90 <span style={{ color: muted }}>|</span> CHẶNG{" "}
        {ROMAN_NUMERALS[lesson.phase - 1]} · BÀI {String(lesson.number).padStart(2, "0")}
      </div>
      <div style={{ color: muted }}>{sectionLabel}</div>
    </div>
  );
};

const IntroSegment: React.FC<{ lesson: Lesson }> = ({ lesson }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const titleSpring = spring({ frame, fps, config: { damping: 18, stiffness: 110 } });
  const formulaOpacity = interpolate(frame, [28, 55], [0, 1], { extrapolateRight: "clamp" });
  const formulaY = interpolate(frame, [28, 55], [24, 0], { extrapolateRight: "clamp" });

  return (
    <AbsoluteFill
      style={{
        backgroundColor: "#ffffff",
        color: "#111111",
        padding: "64px 88px",
        display: "flex",
        flexDirection: "column",
        justifyContent: "space-between",
      }}
    >
      <MastheadBar lesson={lesson} sectionLabel="PHẦN I · MỤC TIÊU & CÔNG THỨC" />

      <div
        style={{
          flex: 1,
          display: "flex",
          flexDirection: "column",
          justifyContent: "center",
          transform: `translateY(${interpolate(titleSpring, [0, 1], [32, 0])}px)`,
          opacity: titleSpring,
        }}
      >
        <div
          style={{
            fontFamily: "'IBM Plex Mono', monospace",
            fontSize: 22,
            letterSpacing: "0.14em",
            textTransform: "uppercase",
            color: "#52525b",
            marginBottom: 16,
          }}
        >
          {lesson.dayRange} — {lesson.textbookRef}
        </div>

        <div
          style={{
            fontFamily: "'Noto Serif Devanagari', 'Noto Sans Devanagari', serif",
            fontSize: 78,
            fontWeight: 700,
            lineHeight: 1.25,
            marginBottom: 18,
            color: "#0a0a0a",
          }}
        >
          {lesson.hindiTitle}
        </div>

        <div
          style={{
            fontFamily: "'Newsreader', 'Noto Serif', Georgia, serif",
            fontSize: 48,
            fontWeight: 600,
            lineHeight: 1.22,
            marginBottom: 40,
            color: "#111111",
            maxWidth: 1450,
          }}
        >
          Bài {lesson.number}: {lesson.title}
        </div>

        <div
          style={{
            opacity: formulaOpacity,
            transform: `translateY(${formulaY}px)`,
            borderTop: "3px solid #111111",
            borderBottom: "3px solid #111111",
            backgroundColor: "#fafafa",
            padding: "28px 36px",
          }}
        >
          <div
            style={{
              fontFamily: "'IBM Plex Mono', monospace",
              fontSize: 18,
              letterSpacing: "0.14em",
              textTransform: "uppercase",
              color: "#52525b",
              marginBottom: 10,
            }}
          >
            CÔNG THỨC TRỌNG TÂM
          </div>
          <div
            style={{
              fontFamily: "'Noto Serif Devanagari', 'Newsreader', serif",
              fontSize: 38,
              fontWeight: 600,
              color: "#111111",
              lineHeight: 1.4,
            }}
          >
            {lesson.formula}
          </div>
        </div>
      </div>

      <div
        style={{
          borderTop: "1px solid #d4d4d8",
          paddingTop: 18,
          display: "flex",
          justifyContent: "space-between",
          fontFamily: "'Inter', sans-serif",
          fontSize: 22,
          color: "#52525b",
        }}
      >
        <span>{lesson.summary}</span>
      </div>
    </AbsoluteFill>
  );
};

const BreakdownSegment: React.FC<{ lesson: Lesson; showRoman: boolean }> = ({
  lesson,
  showRoman,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const steps = lesson.video.breakdown;
  const framesPerStep = Math.floor(480 / Math.max(1, steps.length));
  const activeStepIdx = Math.min(steps.length - 1, Math.floor(frame / framesPerStep));

  return (
    <AbsoluteFill
      style={{
        backgroundColor: "#fafafa",
        color: "#111111",
        padding: "64px 88px",
        display: "flex",
        flexDirection: "column",
        justifyContent: "space-between",
      }}
    >
      <MastheadBar lesson={lesson} sectionLabel="PHẦN II · PHÂN TÍCH CẤU TRÚC NGỮ PHÁP" />

      <div style={{ flex: 1, display: "flex", flexDirection: "column", justifyContent: "center", gap: 28 }}>
        {steps.map((step, idx) => {
          const stepStart = idx * framesPerStep;
          const isVisible = frame >= stepStart;
          const isActive = idx === activeStepIdx;
          const entrance = spring({
            frame: Math.max(0, frame - stepStart),
            fps,
            config: { damping: 16, stiffness: 120 },
          });

          return (
            <div
              key={idx}
              style={{
                opacity: isVisible ? (isActive ? 1 : 0.55) : 0.12,
                transform: `translateX(${isVisible ? interpolate(entrance, [0, 1], [-24, 0]) : 0}px)`,
                border: isActive ? "2px solid #111111" : "1px solid #d4d4d8",
                backgroundColor: isActive ? "#ffffff" : "#f4f4f5",
                padding: "28px 36px",
                display: "flex",
                alignItems: "center",
                justifyContent: "space-between",
                gap: 40,
              }}
            >
              <div style={{ flex: 1 }}>
                <div
                  style={{
                    fontFamily: "'IBM Plex Mono', monospace",
                    fontSize: 18,
                    textTransform: "uppercase",
                    letterSpacing: "0.1em",
                    color: "#52525b",
                    marginBottom: 8,
                  }}
                >
                  §{lesson.number}.{idx + 1} · {step.label}
                </div>
                <div
                  style={{
                    fontFamily: "'Noto Serif Devanagari', serif",
                    fontSize: 48,
                    fontWeight: 700,
                    color: "#0a0a0a",
                    lineHeight: 1.35,
                  }}
                >
                  {step.devanagari}
                </div>
                {showRoman && (
                  <div
                    style={{
                      fontFamily: "'IBM Plex Mono', monospace",
                      fontSize: 22,
                      color: "#3f3f46",
                      marginTop: 6,
                    }}
                  >
                    {step.roman}
                  </div>
                )}
              </div>

              <div
                style={{
                  width: 560,
                  borderLeft: "1px solid #d4d4d8",
                  paddingLeft: 32,
                  fontFamily: "'Newsreader', 'Noto Serif', serif",
                  fontSize: 27,
                  lineHeight: 1.45,
                  color: "#27272a",
                }}
              >
                {step.note}
              </div>
            </div>
          );
        })}
      </div>

      <div style={{ display: "flex", gap: 12, marginTop: 24 }}>
        {steps.map((_, idx) => (
          <div
            key={idx}
            style={{
              flex: 1,
              height: 4,
              backgroundColor: idx <= activeStepIdx ? "#111111" : "#d4d4d8",
            }}
          />
        ))}
      </div>
    </AbsoluteFill>
  );
};

const ExampleSlide: React.FC<{
  lesson: Lesson;
  index: number;
  showDevanagari: boolean;
  showRoman: boolean;
  showVietnamese: boolean;
  useStaticFile?: boolean;
}> = ({ lesson, index, showDevanagari, showRoman, showVietnamese, useStaticFile }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const ex = lesson.examples[index];
  if (!ex) return null;

  const totalFrames = 195; // 6.5s per example
  const listenEnd = 102; // 3.4s listening, then 3.1s repeat prompt
  const isShadowingPhase = frame >= listenEnd;
  const enter = spring({ frame, fps, config: { damping: 18, stiffness: 120 } });
  const repeatProgress = interpolate(frame, [listenEnd, totalFrames], [0, 100], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  // Dynamic syllable-to-phoneme articulatory sync + karaoke word highlight
  const articTimeline = extractArticulationTimeline(ex.hi);
  const words = ex.hi.split(" ");
  const activeRatio = Math.min(0.999, (frame % listenEnd) / listenEnd);
  const activeTarget =
    articTimeline[Math.floor(activeRatio * articTimeline.length)] ?? articTimeline[0];
  const activeWordIdx = Math.floor(activeRatio * words.length);
  const pulse = (Math.sin(frame * 0.45) + 1) / 2;

  return (
    <AbsoluteFill
      style={{
        backgroundColor: "#ffffff",
        color: "#111111",
        padding: "56px 76px",
        display: "flex",
        flexDirection: "column",
        justifyContent: "space-between",
      }}
    >
      <Audio src={resolveAudioSrc(ex.audioNormalUrl, useStaticFile)} />

      <MastheadBar
        lesson={lesson}
        sectionLabel={`PHẦN III · LUYỆN NGHE – NHẠI & KHẨU HÌNH · CÂU ${index + 1} / 4`}
      />

      <div
        style={{
          flex: 1,
          display: "flex",
          alignItems: "center",
          gap: 52,
          opacity: enter,
          transform: `translateY(${interpolate(enter, [0, 1], [18, 0])}px)`,
        }}
      >
        {/* Left: Sentence + Karaoke Highlight + Gloss */}
        <div style={{ flex: 1.25, display: "flex", flexDirection: "column", justifyContent: "center" }}>
          <div
            style={{
              display: "inline-flex",
              alignSelf: "flex-start",
              padding: "8px 18px",
              border: "1.5px solid #111111",
              backgroundColor: isShadowingPhase ? "#111111" : "#ffffff",
              color: isShadowingPhase ? "#ffffff" : "#111111",
              fontFamily: "'IBM Plex Mono', monospace",
              fontSize: 18,
              letterSpacing: "0.1em",
              textTransform: "uppercase",
              marginBottom: 28,
            }}
          >
            {isShadowingPhase
              ? "ĐẾN LƯỢT BẠN · NHẠI LẠI THEO KHẨU HÌNH"
              : "NGHE MẪU BẢN XỨ · QUAN SÁT VỊ TRÍ LƯỠI"}
          </div>

          {showDevanagari && (
            <div
              style={{
                fontFamily: "'Noto Serif Devanagari', 'Noto Sans Devanagari', serif",
                fontSize: 64,
                fontWeight: 700,
                lineHeight: 1.42,
                color: "#0a0a0a",
                marginBottom: 22,
                display: "flex",
                flexWrap: "wrap",
                gap: "8px 16px",
              }}
            >
              {words.map((w, wIdx) => {
                const isCur = wIdx === activeWordIdx;
                return (
                  <span
                    key={wIdx}
                    style={{
                      padding: "2px 8px",
                      backgroundColor: isCur ? "#111111" : "transparent",
                      color: isCur ? "#ffffff" : "#0a0a0a",
                    }}
                  >
                    {w}
                  </span>
                );
              })}
            </div>
          )}

          {showRoman && (
            <div
              style={{
                fontFamily: "'IBM Plex Mono', monospace",
                fontSize: 28,
                color: "#3f3f46",
                marginBottom: 20,
              }}
            >
              {ex.ro}
            </div>
          )}

          {showVietnamese && (
            <div
              style={{
                fontFamily: "'Newsreader', 'Noto Serif', Georgia, serif",
                fontSize: 34,
                color: "#111111",
                borderLeft: "4px solid #111111",
                paddingLeft: 24,
                marginBottom: 20,
              }}
            >
              {ex.vi}
            </div>
          )}

          {ex.gloss && (
            <div
              style={{
                fontFamily: "'Inter', sans-serif",
                fontSize: 20,
                color: "#52525b",
              }}
            >
              Phân tích hình thái: {ex.gloss}
            </div>
          )}
        </div>

        {/* Right: Live Animated Sagittal Vocal Tract & Front Lip Aperture */}
        <div style={{ width: 610, flexShrink: 0 }}>
          <ArticulatoryDiagram target={activeTarget} pulse={pulse} />
        </div>
      </div>

      <div>
        <div
          style={{
            display: "flex",
            justifyContent: "space-between",
            fontFamily: "'IBM Plex Mono', monospace",
            fontSize: 18,
            color: "#52525b",
            marginBottom: 10,
          }}
        >
          <span>MẪU CÂU 0{index + 1} · ÂM ĐANG PHÁT: {activeTarget.symbol} ({activeTarget.labelVi})</span>
          <span>{isShadowingPhase ? "KHOẢNG NGHỈ NHẠI LẠI" : "ĐANG PHÁT AUDIO BẢN XỨ"}</span>
        </div>
        <div style={{ width: "100%", height: 6, backgroundColor: "#e4e4e7" }}>
          <div
            style={{
              width: `${isShadowingPhase ? repeatProgress : (frame / listenEnd) * 100}%`,
              height: "100%",
              backgroundColor: "#111111",
            }}
          />
        </div>
      </div>
    </AbsoluteFill >
  );
};

const ChallengeSegment: React.FC<{ lesson: Lesson; showRoman: boolean }> = ({
  lesson,
  showRoman,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const ch = lesson.video.challenge;
  const revealFrame = 150; // 5s countdown, then 5s reveal
  const secondsLeft = Math.max(0, Math.ceil((revealFrame - frame) / fps));
  const revealed = frame >= revealFrame;
  const revealSpring = spring({
    frame: Math.max(0, frame - revealFrame),
    fps,
    config: { damping: 16, stiffness: 120 },
  });

  return (
    <AbsoluteFill
      style={{
        backgroundColor: "#111111",
        color: "#ffffff",
        padding: "64px 88px",
        display: "flex",
        flexDirection: "column",
        justifyContent: "space-between",
      }}
    >
      <MastheadBar lesson={lesson} sectionLabel="PHẦN IV · THỬ THÁCH CUỐI BÀI" inverted />

      <div style={{ flex: 1, display: "flex", flexDirection: "column", justifyContent: "center" }}>
        <div
          style={{
            fontFamily: "'IBM Plex Mono', monospace",
            fontSize: 20,
            letterSpacing: "0.14em",
            textTransform: "uppercase",
            color: "#a1a1aa",
            marginBottom: 20,
          }}
        >
          CÂU HỎI KIỂM TRA PHẢN XẠ
        </div>

        <div
          style={{
            fontFamily: "'Newsreader', 'Noto Serif', serif",
            fontSize: 44,
            lineHeight: 1.35,
            color: "#ffffff",
            marginBottom: 48,
            maxWidth: 1500,
          }}
        >
          {ch.prompt}
        </div>

        {!revealed ? (
          <div
            style={{
              display: "flex",
              alignItems: "center",
              gap: 32,
              border: "1px solid #3f3f46",
              padding: "32px 44px",
              alignSelf: "flex-start",
            }}
          >
            <div
              style={{
                fontFamily: "'IBM Plex Mono', monospace",
                fontSize: 72,
                fontWeight: 600,
                lineHeight: 1,
                width: 80,
                textAlign: "center",
              }}
            >
              0{secondsLeft}
            </div>
            <div style={{ fontFamily: "'Inter', sans-serif", fontSize: 24, color: "#d4d4d8" }}>
              Suy nghĩ và đọc to đáp án của bạn trước khi đồng hồ về 00...
            </div>
          </div>
        ) : (
          <div
            style={{
              backgroundColor: "#ffffff",
              color: "#111111",
              padding: "36px 44px",
              opacity: revealSpring,
              transform: `translateY(${interpolate(revealSpring, [0, 1], [18, 0])}px)`,
            }}
          >
            <div
              style={{
                fontFamily: "'IBM Plex Mono', monospace",
                fontSize: 18,
                letterSpacing: "0.12em",
                textTransform: "uppercase",
                color: "#52525b",
                marginBottom: 12,
              }}
            >
              ĐÁP ÁN CHUẨN
            </div>
            <div
              style={{
                fontFamily: "'Noto Serif Devanagari', serif",
                fontSize: 64,
                fontWeight: 700,
                lineHeight: 1.3,
              }}
            >
              {ch.answerHi}
            </div>
            {showRoman && (
              <div
                style={{
                  fontFamily: "'IBM Plex Mono', monospace",
                  fontSize: 26,
                  color: "#3f3f46",
                  marginTop: 8,
                }}
              >
                {ch.answerRo}
              </div>
            )}
            <div
              style={{
                fontFamily: "'Newsreader', 'Noto Serif', serif",
                fontSize: 28,
                color: "#27272a",
                marginTop: 14,
              }}
            >
              {ch.answerVi}
            </div>
          </div>
        )}
      </div>

      <div
        style={{
          borderTop: "1px solid #3f3f46",
          paddingTop: 18,
          display: "flex",
          justifyContent: "space-between",
          fontFamily: "'IBM Plex Mono', monospace",
          fontSize: 18,
          color: "#a1a1aa",
        }}
      >
        <span>NAMASTE 90 · CHƯƠNG TRÌNH TIẾNG HINDI HỌC THUẬT</span>
        <span>CHUYỂN SANG PHẦN BÀI TẬP THỰC HÀNH</span>
      </div>
    </AbsoluteFill>
  );
};

export const LessonLectureVideo: React.FC<LessonVideoProps> = ({
  lesson,
  showDevanagari = true,
  showRoman = true,
  showVietnamese = true,
  useStaticFile = false,
}) => {
  return (
    <AbsoluteFill style={{ backgroundColor: "#ffffff" }}>
      {/* Segment 1: Intro & Formula (0s - 10s, frames 0 - 300) */}
      <Sequence from={0} durationInFrames={300}>
        <IntroSegment lesson={lesson} />
      </Sequence>

      {/* Segment 2: Visual Morphology Breakdown (10s - 26s, frames 300 - 780) */}
      <Sequence from={300} durationInFrames={480}>
        <BreakdownSegment lesson={lesson} showRoman={showRoman} />
      </Sequence>

      {/* Segment 3: 4 Native Examples Shadowing (26s - 52s, 195 frames each) */}
      {lesson.examples.slice(0, 4).map((ex, idx) => (
        <Sequence key={ex.id} from={780 + idx * 195} durationInFrames={195}>
          <ExampleSlide
            lesson={lesson}
            index={idx}
            showDevanagari={showDevanagari}
            showRoman={showRoman}
            showVietnamese={showVietnamese}
            useStaticFile={useStaticFile}
          />
        </Sequence>
      ))}

      {/* Segment 4: Final Quick Challenge (52s - 62s, frames 1560 - 1860) */}
      <Sequence from={1560} durationInFrames={300}>
        <ChallengeSegment lesson={lesson} showRoman={showRoman} />
      </Sequence>
    </AbsoluteFill>
  );
};

