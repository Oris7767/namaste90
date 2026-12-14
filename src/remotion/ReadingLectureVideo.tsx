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
import type { ReadingPassage } from "../types/curriculum";
import { extractArticulationTimeline } from "../lib/hindiPhonetics";
import { ArticulatoryDiagram } from "./ArticulatoryDiagram";

export interface ReadingLectureVideoProps {
  reading: ReadingPassage;
  showDevanagari?: boolean;
  showRoman?: boolean;
  showVietnamese?: boolean;
  useStaticFile?: boolean;
}

export const READING_VIDEO_FPS = 30;

export function getReadingDurationFrames(reading: ReadingPassage): number {
  return Math.round(reading.video.durationSec * READING_VIDEO_FPS);
}

function resolveAudio(url: string, useStaticFile?: boolean): string {
  if (!useStaticFile) return url;
  return staticFile(url.replace(/^\//, ""));
}

const HeaderRule: React.FC<{
  reading: ReadingPassage;
  sectionLabel: string;
  inverted?: boolean;
}> = ({ reading, sectionLabel, inverted = false }) => (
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
      NAMASTE 90 · ĐỌC HIỂU 0{reading.number} ({reading.level})
    </div>
    <div style={{ color: inverted ? "#a1a1aa" : "#52525b" }}>{sectionLabel}</div>
  </div>
);

const ReadingIntroScene: React.FC<{ reading: ReadingPassage }> = ({ reading }) => {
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
      <HeaderRule reading={reading} sectionLabel="PHẦN I · GIỚI THIỆU VĂN BẢN & TỪ KHÓA" />

      <div
        style={{
          flex: 1,
          display: "flex",
          flexDirection: "column",
          justifyContent: "center",
          opacity: s,
          transform: `translateY(${interpolate(s, [0, 1], [24, 0])}px)`,
        }}
      >
        <div
          style={{
            fontFamily: "'IBM Plex Mono', monospace",
            fontSize: 18,
            letterSpacing: "0.1em",
            textTransform: "uppercase",
            color: "#52525b",
            marginBottom: 12,
          }}
        >
          {reading.source}
        </div>

        <div
          style={{
            fontFamily: "'Noto Serif Devanagari', serif",
            fontSize: 74,
            fontWeight: 700,
            lineHeight: 1.25,
            marginBottom: 14,
          }}
        >
          {reading.hindiTitle}
        </div>

        <div
          style={{
            fontFamily: "'Newsreader', 'Noto Serif', serif",
            fontSize: 44,
            fontWeight: 600,
            marginBottom: 20,
          }}
        >
          {reading.title}
        </div>

        <div
          style={{
            fontFamily: "'Inter', sans-serif",
            fontSize: 24,
            color: "#3f3f46",
            maxWidth: 1450,
            lineHeight: 1.45,
            marginBottom: 34,
          }}
        >
          {reading.summary}
        </div>

        <div style={{ display: "flex", flexWrap: "wrap", gap: 14 }}>
          {reading.glossary.slice(0, 5).map((g) => (
            <div
              key={g.hi}
              style={{
                border: "2px solid #111111",
                padding: "10px 18px",
                backgroundColor: "#fafafa",
              }}
            >
              <span
                style={{
                  fontFamily: "'Noto Serif Devanagari', serif",
                  fontSize: 28,
                  fontWeight: 700,
                  marginRight: 10,
                }}
              >
                {g.hi}
              </span>
              <span
                style={{
                  fontFamily: "'Inter', sans-serif",
                  fontSize: 18,
                  color: "#52525b",
                }}
              >
                {g.vi}
              </span>
            </div>
          ))}
        </div>
      </div>

      <div
        style={{
          borderTop: "1px solid #d4d4d8",
          paddingTop: 14,
          display: "flex",
          justifyContent: "space-between",
          fontFamily: "'IBM Plex Mono', monospace",
          fontSize: 16,
          color: "#52525b",
        }}
      >
        <span>{reading.paragraphs.length} ĐOẠN VĂN BẢN XỨ CÓ AUDIO &amp; KHẨU HÌNH</span>
        <span>CHẶNG {reading.phase} · NAMASTE 90</span>
      </div>
    </AbsoluteFill>
  );
};

const ParagraphSlide: React.FC<{
  reading: ReadingPassage;
  index: number;
  durationFrames: number;
  showDevanagari: boolean;
  showRoman: boolean;
  showVietnamese: boolean;
}> = ({ reading, index, durationFrames, showDevanagari, showRoman, showVietnamese }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const para = reading.paragraphs[index];

  const timeline = React.useMemo(() => extractArticulationTimeline(para.hi), [para.hi]);
  const activeStart = Math.round(fps * 0.4);
  const activeEnd = Math.max(activeStart + 10, durationFrames - Math.round(fps * 0.8));
  const progress = interpolate(frame, [activeStart, activeEnd], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const tokenIdx = Math.min(
    Math.max(0, timeline.length - 1),
    Math.floor(progress * timeline.length)
  );
  const activeToken = timeline[tokenIdx];
  const fade = spring({ frame, fps, config: { damping: 20, stiffness: 120 } });

  return (
    <AbsoluteFill
      style={{
        backgroundColor: "#ffffff",
        color: "#111111",
        padding: "48px 72px",
        display: "flex",
        flexDirection: "column",
        justifyContent: "space-between",
      }}
    >
      <HeaderRule
        reading={reading}
        sectionLabel={`PHẦN II · ĐOẠN ${index + 1} / ${reading.paragraphs.length}`}
      />

      <div
        style={{
          flex: 1,
          display: "grid",
          gridTemplateColumns: "1.35fr 0.65fr",
          gap: 44,
          alignItems: "center",
          opacity: fade,
        }}
      >
        {/* Left: Bilingual Academic Text Board */}
        <div
          style={{
            border: "2px solid #111111",
            padding: "40px 44px",
            backgroundColor: "#fafafa",
            display: "flex",
            flexDirection: "column",
            gap: 24,
          }}
        >
          <div
            style={{
              display: "flex",
              justifyContent: "space-between",
              fontFamily: "'IBM Plex Mono', monospace",
              fontSize: 16,
              textTransform: "uppercase",
              letterSpacing: "0.08em",
              color: "#52525b",
              borderBottom: "1px solid #d4d4d8",
              paddingBottom: 10,
            }}
          >
            <span>ĐOẠN 0{index + 1} · ĐỌC BẢN XỨ</span>
            <span>{reading.hindiTitle}</span>
          </div>

          {showDevanagari && (
            <div
              style={{
                fontFamily: "'Noto Serif Devanagari', serif",
                fontSize: 44,
                fontWeight: 700,
                lineHeight: 1.5,
                color: "#111111",
              }}
            >
              {para.hi}
            </div>
          )}

          {showRoman && (
            <div
              style={{
                fontFamily: "'IBM Plex Mono', monospace",
                fontSize: 22,
                lineHeight: 1.45,
                color: "#3f3f46",
                borderLeft: "3px solid #111111",
                paddingLeft: 18,
              }}
            >
              {para.ro}
            </div>
          )}

          {showVietnamese && (
            <div
              style={{
                fontFamily: "'Newsreader', 'Noto Serif', serif",
                fontSize: 28,
                lineHeight: 1.45,
                color: "#111111",
              }}
            >
              {para.vi}
            </div>
          )}
        </div>

        {/* Right: Synced Articulatory Vocal Tract */}
        <div
          style={{
            border: "2px solid #111111",
            padding: 20,
            backgroundColor: "#ffffff",
            display: "flex",
            flexDirection: "column",
            alignItems: "center",
            justifyContent: "center",
          }}
        >
          <div
            style={{
              fontFamily: "'IBM Plex Mono', monospace",
              fontSize: 14,
              letterSpacing: "0.08em",
              textTransform: "uppercase",
              color: "#52525b",
              marginBottom: 8,
            }}
          >
            MÔ PHỎNG KHẨU HÌNH ĐỒNG BỘ
          </div>
          {activeToken ? (
            <ArticulatoryDiagram target={activeToken} pulse={(frame % 18) / 18} />
          ) : null}
        </div>
      </div>

      {/* Timeline Progress Bar */}
      <div style={{ marginTop: 18 }}>
        <div
          style={{
            height: 6,
            backgroundColor: "#e4e4e7",
            width: "100%",
            overflow: "hidden",
          }}
        >
          <div
            style={{
              height: "100%",
              backgroundColor: "#111111",
              width: `${Math.round(progress * 100)}%`,
            }}
          />
        </div>
      </div>
    </AbsoluteFill>
  );
};

const CulturalWrapScene: React.FC<{ reading: ReadingPassage }> = ({ reading }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const s = spring({ frame, fps, config: { damping: 18, stiffness: 100 } });

  return (
    <AbsoluteFill
      style={{
        backgroundColor: "#111111",
        color: "#ffffff",
        padding: "56px 80px",
        display: "flex",
        flexDirection: "column",
        justifyContent: "space-between",
      }}
    >
      <HeaderRule reading={reading} sectionLabel="PHẦN III · GHI CHÚ VĂN HÓA & TỪ ĐIỂN CHỐT" inverted />

      <div
        style={{
          flex: 1,
          display: "flex",
          flexDirection: "column",
          justifyContent: "center",
          gap: 30,
          opacity: s,
        }}
      >
        <div
          style={{
            fontFamily: "'IBM Plex Mono', monospace",
            fontSize: 18,
            letterSpacing: "0.1em",
            textTransform: "uppercase",
            color: "#a1a1aa",
          }}
        >
          BỐI CẢNH VĂN HÓA ẤN ĐỘ
        </div>

        <div
          style={{
            fontFamily: "'Newsreader', 'Noto Serif', serif",
            fontSize: 38,
            lineHeight: 1.45,
            maxWidth: 1500,
            color: "#ffffff",
          }}
        >
          {reading.culturalNote}
        </div>

        <div
          style={{
            display: "grid",
            gridTemplateColumns: "repeat(3, 1fr)",
            gap: 18,
            marginTop: 10,
          }}
        >
          {reading.glossary.slice(0, 6).map((item) => (
            <div
              key={item.hi}
              style={{
                border: "1px solid #52525b",
                padding: "16px 20px",
                backgroundColor: "#18181b",
              }}
            >
              <div
                style={{
                  fontFamily: "'Noto Serif Devanagari', serif",
                  fontSize: 30,
                  fontWeight: 700,
                  marginBottom: 4,
                }}
              >
                {item.hi}
              </div>
              <div
                style={{
                  fontFamily: "'IBM Plex Mono', monospace",
                  fontSize: 15,
                  color: "#a1a1aa",
                  marginBottom: 6,
                }}
              >
                {item.ro} · {item.tag}
              </div>
              <div style={{ fontFamily: "'Inter', sans-serif", fontSize: 19, color: "#e4e4e7" }}>
                {item.vi}
              </div>
            </div>
          ))}
        </div>
      </div>

      <div
        style={{
          borderTop: "1px solid #3f3f46",
          paddingTop: 14,
          fontFamily: "'IBM Plex Mono', monospace",
          fontSize: 16,
          color: "#a1a1aa",
          display: "flex",
          justifyContent: "space-between",
        }}
      >
        <span>HOÀN THÀNH 4 CÂU HỎI ĐỌC HIỂU BÊN DƯỚI TRANG</span>
        <span>NAMASTE 90 · CHẶNG {reading.phase}</span>
      </div>
    </AbsoluteFill>
  );
};

export const ReadingLectureVideo: React.FC<ReadingLectureVideoProps> = ({
  reading,
  showDevanagari = true,
  showRoman = true,
  showVietnamese = true,
  useStaticFile = false,
}) => {
  const fps = READING_VIDEO_FPS;
  const totalFrames = getReadingDurationFrames(reading);
  const introFrames = 7 * fps;
  const wrapFrames = 8 * fps;
  const bodyFrames = Math.max(fps * 12, totalFrames - introFrames - wrapFrames);
  const paraCount = Math.max(1, reading.paragraphs.length);
  const perParaFrames = Math.floor(bodyFrames / paraCount);

  return (
    <AbsoluteFill style={{ backgroundColor: "#ffffff" }}>
      <Sequence from={0} durationInFrames={introFrames}>
        <ReadingIntroScene reading={reading} />
      </Sequence>

      {reading.paragraphs.map((p, idx) => {
        const from = introFrames + idx * perParaFrames;
        const dur =
          idx === paraCount - 1
            ? Math.max(fps * 3, totalFrames - wrapFrames - from)
            : perParaFrames;
        return (
          <Sequence key={p.id} from={from} durationInFrames={dur}>
            <ParagraphSlide
              reading={reading}
              index={idx}
              durationFrames={dur}
              showDevanagari={showDevanagari}
              showRoman={showRoman}
              showVietnamese={showVietnamese}
            />
            <Audio src={resolveAudio(p.audioUrl, useStaticFile)} />
          </Sequence>
        );
      })}

      <Sequence from={totalFrames - wrapFrames} durationInFrames={wrapFrames}>
        <CulturalWrapScene reading={reading} />
      </Sequence>
    </AbsoluteFill>
  );
};
