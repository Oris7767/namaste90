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
import type { CommunicationScenario } from "../types/curriculum";
import { extractArticulationTimeline } from "../lib/hindiPhonetics";
import { ArticulatoryDiagram } from "./ArticulatoryDiagram";

export interface CommunicationVideoProps {
  scenario: CommunicationScenario;
  showDevanagari?: boolean;
  showRoman?: boolean;
  showVietnamese?: boolean;
  useStaticFile?: boolean;
}

export const COMM_VIDEO_FPS = 30;
export const COMM_VIDEO_DURATION_FRAMES = 66 * COMM_VIDEO_FPS; // 1980 frames = 66s

function resolveAudio(url: string, useStaticFile?: boolean): string {
  if (!useStaticFile) return url;
  return staticFile(url.replace(/^\//, ""));
}

const TopBar: React.FC<{
  scenario: CommunicationScenario;
  label: string;
  inverted?: boolean;
}> = ({ scenario, label, inverted = false }) => (
  <div
    style={{
      display: "flex",
      justifyContent: "space-between",
      alignItems: "center",
      borderBottom: `2px solid ${inverted ? "#3f3f46" : "#111111"}`,
      paddingBottom: 14,
      marginBottom: 24,
      fontFamily: "'IBM Plex Mono', monospace",
      fontSize: 19,
      letterSpacing: "0.08em",
      textTransform: "uppercase",
      color: inverted ? "#ffffff" : "#111111",
    }}
  >
    <div>
      NAMASTE 90 · GIAO TIẾP THỰC TẾ 0{scenario.number} ({scenario.level})
    </div>
    <div style={{ color: inverted ? "#a1a1aa" : "#52525b" }}>{label}</div>
  </div>
);

const ScenarioIntro: React.FC<{ scenario: CommunicationScenario }> = ({ scenario }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const s = spring({ frame, fps, config: { damping: 18, stiffness: 110 } });

  return (
    <AbsoluteFill
      style={{
        backgroundColor: "#ffffff",
        color: "#111111",
        padding: "56px 80px",
        display: "flex",
        flexDirection: "column",
        justifyContent: "space-between",
      }}
    >
      <TopBar scenario={scenario} label="PHẦN I · TÌNH HUỐNG & TỪ VỰNG CHỐT" />

      <div
        style={{
          flex: 1,
          display: "flex",
          flexDirection: "column",
          justifyContent: "center",
          opacity: s,
          transform: `translateY(${interpolate(s, [0, 1], [28, 0])}px)`,
        }}
      >
        <div
          style={{
            fontFamily: "'Noto Serif Devanagari', serif",
            fontSize: 78,
            fontWeight: 700,
            lineHeight: 1.25,
            marginBottom: 14,
          }}
        >
          {scenario.hindiTitle}
        </div>

        <div
          style={{
            fontFamily: "'Newsreader', 'Noto Serif', serif",
            fontSize: 48,
            fontWeight: 600,
            marginBottom: 22,
          }}
        >
          {scenario.title}
        </div>

        <div
          style={{
            fontFamily: "'Inter', sans-serif",
            fontSize: 25,
            color: "#3f3f46",
            maxWidth: 1450,
            lineHeight: 1.45,
            marginBottom: 38,
          }}
        >
          {scenario.summary}
        </div>

        {/* Key Vocab Strip */}
        <div style={{ display: "flex", gap: 16 }}>
          {scenario.keyVocab.slice(0, 5).map((kv, i) => (
            <div
              key={i}
              style={{
                flex: 1,
                border: "1.5px solid #111111",
                backgroundColor: "#fafafa",
                padding: "16px 20px",
              }}
            >
              <div
                style={{
                  fontFamily: "'Noto Serif Devanagari', serif",
                  fontSize: 34,
                  fontWeight: 700,
                }}
              >
                {kv.hi}
              </div>
              <div
                style={{
                  fontFamily: "'IBM Plex Mono', monospace",
                  fontSize: 16,
                  color: "#52525b",
                  marginTop: 4,
                }}
              >
                {kv.ro} {kv.gender ? `[${kv.gender}.]` : ""}
              </div>
              <div style={{ fontFamily: "'Inter', sans-serif", fontSize: 18, marginTop: 4 }}>
                {kv.vi}
              </div>
            </div>
          ))}
        </div>
      </div>

      <div
        style={{
          borderTop: "1px solid #d4d4d8",
          paddingTop: 14,
          fontFamily: "'Inter', sans-serif",
          fontSize: 20,
          color: "#52525b",
        }}
      >
        Ghi chú văn hóa: {scenario.culturalNote}
      </div>
    </AbsoluteFill>
  );
};

const PhraseDrillSlide: React.FC<{
  scenario: CommunicationScenario;
  index: number;
  showDevanagari: boolean;
  showRoman: boolean;
  showVietnamese: boolean;
  useStaticFile?: boolean;
}> = ({ scenario, index, showDevanagari, showRoman, showVietnamese, useStaticFile }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const ph = scenario.phrases[index];
  if (!ph) return null;

  const totalFrames = 180; // 6s per phrase
  const listenEnd = 100;
  const isRepeat = frame >= listenEnd;
  const enter = spring({ frame, fps, config: { damping: 18, stiffness: 120 } });

  const articSeq = extractArticulationTimeline(ph.hi);
  const words = ph.hi.split(" ");
  const ratio = Math.min(0.999, (frame % listenEnd) / listenEnd);
  const target = articSeq[Math.floor(ratio * articSeq.length)] ?? articSeq[0];
  const activeWord = Math.floor(ratio * words.length);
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
      <Audio src={resolveAudio(ph.audioNormalUrl, useStaticFile)} />

      <TopBar
        scenario={scenario}
        label={`PHẦN II · MẪU CÂU THÔNG DỤNG ${index + 1} / 6`}
      />

      <div
        style={{
          flex: 1,
          display: "flex",
          alignItems: "center",
          gap: 48,
          opacity: enter,
          transform: `translateY(${interpolate(enter, [0, 1], [16, 0])}px)`,
        }}
      >
        <div style={{ flex: 1.25 }}>
          <div
            style={{
              display: "inline-block",
              padding: "7px 16px",
              border: "1.5px solid #111111",
              backgroundColor: isRepeat ? "#111111" : "#ffffff",
              color: isRepeat ? "#ffffff" : "#111111",
              fontFamily: "'IBM Plex Mono', monospace",
              fontSize: 17,
              textTransform: "uppercase",
              letterSpacing: "0.08em",
              marginBottom: 24,
            }}
          >
            {isRepeat ? "NHẠI LẠI TO RÕ THEO KHẨU HÌNH" : "NGHE GIỌNG BẢN XỨ · QUAN SÁT KHẨU HÌNH"}
          </div>

          {showDevanagari && (
            <div
              style={{
                fontFamily: "'Noto Serif Devanagari', serif",
                fontSize: 60,
                fontWeight: 700,
                lineHeight: 1.4,
                marginBottom: 18,
                display: "flex",
                flexWrap: "wrap",
                gap: "6px 14px",
              }}
            >
              {words.map((w, wi) => (
                <span
                  key={wi}
                  style={{
                    padding: "2px 8px",
                    backgroundColor: wi === activeWord ? "#111111" : "transparent",
                    color: wi === activeWord ? "#ffffff" : "#0a0a0a",
                  }}
                >
                  {w}
                </span>
              ))}
            </div>
          )}

          {showRoman && (
            <div
              style={{
                fontFamily: "'IBM Plex Mono', monospace",
                fontSize: 27,
                color: "#3f3f46",
                marginBottom: 18,
              }}
            >
              {ph.ro}
            </div>
          )}

          {showVietnamese && (
            <div
              style={{
                fontFamily: "'Newsreader', 'Noto Serif', serif",
                fontSize: 34,
                borderLeft: "4px solid #111111",
                paddingLeft: 24,
                marginBottom: 18,
              }}
            >
              {ph.vi}
            </div>
          )}

          <div style={{ fontFamily: "'Inter', sans-serif", fontSize: 20, color: "#52525b" }}>
            Ngữ cảnh dùng: {ph.contextNote}
          </div>
        </div>

        <div style={{ width: 610, flexShrink: 0 }}>
          <ArticulatoryDiagram target={target} pulse={pulse} />
        </div>
      </div>

      <div>
        <div
          style={{
            display: "flex",
            justifyContent: "space-between",
            fontFamily: "'IBM Plex Mono', monospace",
            fontSize: 17,
            color: "#52525b",
            marginBottom: 8,
          }}
        >
          <span>MẪU CÂU 0{index + 1} · {target.symbol} — {target.labelVi}</span>
          <span>{isRepeat ? "ĐẾN LƯỢT BẠN ĐỌC" : "ĐANG PHÁT MẪU"}</span>
        </div>
        <div style={{ width: "100%", height: 6, backgroundColor: "#e4e4e7" }}>
          <div
            style={{
              width: `${interpolate(frame, [0, totalFrames], [0, 100])}%`,
              height: "100%",
              backgroundColor: "#111111",
            }}
          />
        </div>
      </div>
    </AbsoluteFill>
  );
};

const DialogueTurnSlide: React.FC<{
  scenario: CommunicationScenario;
  lineIdx: number;
  showDevanagari: boolean;
  showRoman: boolean;
  showVietnamese: boolean;
  useStaticFile?: boolean;
}> = ({ scenario, lineIdx, showDevanagari, showRoman, showVietnamese, useStaticFile }) => {
  const frame = useCurrentFrame();
  const lines = scenario.dialogue.lines.slice(0, 6);
  const current = lines[lineIdx];
  if (!current) return null;

  const articSeq = extractArticulationTimeline(current.hi);
  const target = articSeq[Math.floor(((frame % 90) / 90) * articSeq.length)] ?? articSeq[0];
  const pulse = (Math.sin(frame * 0.45) + 1) / 2;

  return (
    <AbsoluteFill
      style={{
        backgroundColor: "#111111",
        color: "#ffffff",
        padding: "56px 76px",
        display: "flex",
        flexDirection: "column",
        justifyContent: "space-between",
      }}
    >
      <Audio src={resolveAudio(current.audioUrl, useStaticFile)} />

      <TopBar
        scenario={scenario}
        label={`PHẦN III · HỘI THOẠI 2 GIỌNG (${lineIdx + 1}/${lines.length})`}
        inverted
      />

      <div style={{ flex: 1, display: "flex", alignItems: "center", gap: 48 }}>
        <div style={{ flex: 1.25, display: "flex", flexDirection: "column", gap: 18 }}>
          <div style={{ fontFamily: "'Newsreader', serif", fontSize: 28, color: "#a1a1aa" }}>
            {scenario.dialogue.title}
          </div>

          <div
            style={{
              display: "inline-flex",
              alignSelf: "flex-start",
              padding: "6px 16px",
              border: "1.5px solid #ffffff",
              backgroundColor: current.voice === "female" ? "#ffffff" : "transparent",
              color: current.voice === "female" ? "#111111" : "#ffffff",
              fontFamily: "'IBM Plex Mono', monospace",
              fontSize: 18,
              textTransform: "uppercase",
            }}
          >
            {current.speaker} · {current.voice === "female" ? "GIỌNG NỮ (SWARA)" : "GIỌNG NAM (MADHUR)"}
          </div>

          {showDevanagari && (
            <div
              style={{
                fontFamily: "'Noto Serif Devanagari', serif",
                fontSize: 58,
                fontWeight: 700,
                lineHeight: 1.38,
              }}
            >
              {current.hi}
            </div>
          )}

          {showRoman && (
            <div style={{ fontFamily: "'IBM Plex Mono', monospace", fontSize: 26, color: "#d4d4d8" }}>
              {current.ro}
            </div>
          )}

          {showVietnamese && (
            <div
              style={{
                fontFamily: "'Newsreader', 'Noto Serif', serif",
                fontSize: 32,
                color: "#e4e4e7",
                borderLeft: "4px solid #ffffff",
                paddingLeft: 24,
              }}
            >
              {current.vi}
            </div>
          )}
        </div>

        <div style={{ width: 590, flexShrink: 0 }}>
          <ArticulatoryDiagram target={target} pulse={pulse} inverted />
        </div>
      </div>

      <div
        style={{
          borderTop: "1px solid #3f3f46",
          paddingTop: 14,
          display: "flex",
          justifyContent: "space-between",
          fontFamily: "'IBM Plex Mono', monospace",
          fontSize: 17,
          color: "#a1a1aa",
        }}
      >
        <span>BỐI CẢNH: {scenario.dialogue.setting}</span>
        <span>LƯỢT LỜI 0{lineIdx + 1} / 0{lines.length}</span>
      </div>
    </AbsoluteFill>
  );
};

export const CommunicationVideo: React.FC<CommunicationVideoProps> = ({
  scenario,
  showDevanagari = true,
  showRoman = true,
  showVietnamese = true,
  useStaticFile = false,
}) => {
  const lines = scenario.dialogue.lines.slice(0, 6);
  const framesPerLine = Math.floor(660 / Math.max(1, lines.length)); // 22s = 660 frames

  return (
    <AbsoluteFill style={{ backgroundColor: "#ffffff" }}>
      {/* Segment 1: Intro (0-8s, frames 0-240) */}
      <Sequence from={0} durationInFrames={240}>
        <ScenarioIntro scenario={scenario} />
      </Sequence>

      {/* Segment 2: 6 Featured Everyday Phrases with Live Articulatory Diagram (8-44s, 180 frames each) */}
      {scenario.phrases.slice(0, 6).map((ph, idx) => (
        <Sequence key={ph.id} from={240 + idx * 180} durationInFrames={180}>
          <PhraseDrillSlide
            scenario={scenario}
            index={idx}
            showDevanagari={showDevanagari}
            showRoman={showRoman}
            showVietnamese={showVietnamese}
            useStaticFile={useStaticFile}
          />
        </Sequence>
      ))}

      {/* Segment 3: 6-Turn 2-Speaker Dialogue Stage (44-66s, frames 1320-1980) */}
      {lines.map((ln, idx) => (
        <Sequence
          key={ln.id}
          from={1320 + idx * framesPerLine}
          durationInFrames={framesPerLine}
        >
          <DialogueTurnSlide
            scenario={scenario}
            lineIdx={idx}
            showDevanagari={showDevanagari}
            showRoman={showRoman}
            showVietnamese={showVietnamese}
            useStaticFile={useStaticFile}
          />
        </Sequence>
      ))}
    </AbsoluteFill>
  );
};

