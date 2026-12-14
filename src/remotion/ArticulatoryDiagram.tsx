import React from "react";
import type { ArticulatoryTarget, ArticulationPlace, LipShape } from "../lib/hindiPhonetics";

interface Props {
  target: ArticulatoryTarget;
  /** 0..1 animation pulse (e.g. from Remotion frame or CSS interval) for breath/voicing motion */
  pulse?: number;
  compact?: boolean;
  inverted?: boolean;
}

/**
 * Crisp Monochrome Oxford-Linguistics Sagittal Vocal-Tract & Front Lip-Aperture Diagram.
 * Shows exact Hindi tongue posture (Velar, Palatal, Retroflex curl, Dental tip, Labial closure),
 * nasal cavity airflow (velum opening), vocal-fold voicing wave, and aspiration puff lines.
 */
function getTonguePath(place: ArticulationPlace): string {
  switch (place) {
    case "velar":
      // Back of tongue raised sharply toward soft palate (velum)
      return "M 135 190 Q 142 125 162 94 Q 182 88 192 125 Q 198 158 175 182 Q 155 194 135 190 Z";
    case "palatal":
      // Tongue blade arched high toward hard palate
      return "M 132 190 Q 130 130 144 96 Q 168 84 190 120 Q 194 156 172 182 Q 152 194 132 190 Z";
    case "retroflex":
      // Classic retroflex curl: tongue tip curled upward and backward to contact the hard palate dome
      return "M 134 190 Q 126 144 136 112 Q 145 86 156 86 Q 164 88 154 110 Q 162 124 188 144 Q 192 170 172 184 Q 152 194 134 190 Z";
    case "dental":
      // Tongue tip extended forward cleanly touching back of upper teeth
      return "M 134 190 Q 112 150 96 116 Q 100 108 118 116 Q 152 126 184 140 Q 190 168 172 184 Q 152 194 134 190 Z";
    case "labial":
      // Tongue relaxed low while lips form primary closure
      return "M 135 190 Q 126 154 132 138 Q 156 132 184 142 Q 192 168 172 184 Q 152 194 135 190 Z";
    case "vowel_open":
      // Tongue lowered & jaw dropped for /ɑː/
      return "M 138 196 Q 128 168 134 156 Q 158 152 186 158 Q 194 176 174 192 Q 156 198 138 196 Z";
    case "vowel_front":
      // Front of tongue raised high toward front palate for /iː, eː/
      return "M 134 190 Q 118 140 122 106 Q 144 98 178 130 Q 188 160 172 184 Q 152 194 134 190 Z";
    case "vowel_round":
      // Back of tongue raised smoothly for /uː, oː/
      return "M 136 190 Q 134 146 152 114 Q 174 102 192 128 Q 196 160 174 184 Q 154 194 136 190 Z";
    default:
      // Neutral schwa position
      return "M 135 190 Q 126 152 132 134 Q 156 126 184 138 Q 192 166 172 184 Q 152 194 135 190 Z";
  }
}

function getContactMarker(place: ArticulationPlace): { cx: number; cy: number } | null {
  switch (place) {
    case "velar":
      return { cx: 168, cy: 90 };
    case "palatal":
      return { cx: 146, cy: 88 };
    case "retroflex":
      return { cx: 148, cy: 86 };
    case "dental":
      return { cx: 96, cy: 114 };
    case "labial":
      return { cx: 74, cy: 124 };
    default:
      return null;
  }
}

function getLipGeometry(lips: LipShape): { rx: number; ry: number; innerRy: number } {
  switch (lips) {
    case "closed":
      return { rx: 32, ry: 8, innerRy: 0.8 };
    case "open_wide":
      return { rx: 30, ry: 22, innerRy: 14 };
    case "spread":
      return { rx: 38, ry: 12, innerRy: 5 };
    case "rounded":
      return { rx: 18, ry: 17, innerRy: 9 };
    default:
      return { rx: 30, ry: 13, innerRy: 5 };
  }
}

export const ArticulatoryDiagram: React.FC<Props> = ({
  target,
  pulse = 0.5,
  compact = false,
  inverted = false,
}) => {
  const ink = inverted ? "#ffffff" : "#111111";
  const muted = inverted ? "#a1a1aa" : "#71717a";
  const surface = inverted ? "#18181b" : "#fafafa";
  const fillTongue = inverted ? "#27272a" : "#e4e4e7";

  const tonguePath = getTonguePath(target.place);
  const contact = getContactMarker(target.place);
  const lipGeom = getLipGeometry(target.lips);
  const lipsClosed = target.lips === "closed";
  const jawShift = target.lips === "open_wide" ? 8 : target.lips === "closed" ? -4 : 0;
  const puffOffset = Math.round(pulse * 12);

  return (
    <div
      style={{
        border: `1.5px solid ${ink}`,
        backgroundColor: surface,
        color: ink,
        padding: compact ? 14 : 20,
        display: "flex",
        flexDirection: "column",
        gap: compact ? 10 : 14,
      }}
    >
      {/* Header Row */}
      <div
        style={{
          display: "flex",
          justifyContent: "space-between",
          alignItems: "center",
          borderBottom: `1px solid ${muted}`,
          paddingBottom: 8,
        }}
      >
        <div
          style={{
            fontFamily: "'IBM Plex Mono', monospace",
            fontSize: compact ? 11 : 14,
            letterSpacing: "0.1em",
            textTransform: "uppercase",
            color: muted,
          }}
        >
          MÔ PHỎNG KHẨU HÌNH &amp; VỊ TRÍ LƯỠI
        </div>
        <div
          style={{
            fontFamily: "'Noto Serif Devanagari', serif",
            fontSize: compact ? 24 : 34,
            fontWeight: 700,
            lineHeight: 1,
          }}
        >
          {target.symbol}
        </div>
      </div>

      {/* Dual Visual: Sagittal Vocal Tract (left) + Front Lip Aperture (right) */}
      <div style={{ display: "flex", alignItems: "center", gap: compact ? 12 : 20 }}>
        {/* Sagittal Cross-Section SVG */}
        <svg
          viewBox="0 0 260 220"
          style={{
            width: compact ? 190 : 280,
            height: compact ? 160 : 230,
            flexShrink: 0,
            display: "block",
          }}
        >
          {/* Head & Profile Silhouette (facing left, standard IPA orientation) */}
          <path
            d="M 110 14 C 178 14 232 54 236 122 L 236 212 M 110 14 C 88 20 82 38 78 58 L 58 84 C 55 88 60 94 70 96 L 78 100"
            fill="none"
            stroke={ink}
            strokeWidth="2"
            strokeLinecap="round"
          />

          {/* Nasal Cavity */}
          <path
            d="M 88 62 C 118 46 168 46 196 68 C 206 78 210 92 210 112"
            fill="none"
            stroke={muted}
            strokeWidth="1.5"
            strokeDasharray={target.nasal ? "none" : "4 3"}
          />

          {/* Nasal Airflow Dots when nasal=true */}
          {target.nasal && (
            <path
              d="M 192 104 Q 186 70 144 58 Q 108 56 76 80"
              fill="none"
              stroke={ink}
              strokeWidth="2.2"
              strokeDasharray="4 4"
              strokeDashoffset={-puffOffset}
            />
          )}

          {/* Hard Palate -> Alveolar Ridge -> Soft Palate (Velum) */}
          <path
            d={
              target.nasal
                ? "M 92 104 Q 112 80 150 78 Q 178 78 188 104"
                : "M 92 104 Q 112 80 150 78 Q 180 78 204 94"
            }
            fill="none"
            stroke={ink}
            strokeWidth="2.4"
            strokeLinecap="round"
          />

          {/* Upper Teeth */}
          <path
            d="M 88 104 L 88 119 L 95 119 L 95 104"
            fill={surface}
            stroke={ink}
            strokeWidth="1.8"
          />

          {/* Upper Lip */}
          <path
            d={`M 78 100 Q 68 ${lipsClosed ? 116 : 112} 80 ${lipsClosed ? 122 : 118}`}
            fill="none"
            stroke={ink}
            strokeWidth="2.4"
            strokeLinecap="round"
          />

          {/* Lower Lip + Chin + Jaw (shifts with aperture) */}
          <path
            d={`M 80 ${126 + jawShift} Q 68 ${132 + jawShift} 76 ${146 + jawShift} Q 74 ${164 + jawShift} 88 ${176 + jawShift} L 116 ${186 + jawShift} L 122 212`}
            fill="none"
            stroke={ink}
            strokeWidth="2.2"
            strokeLinecap="round"
          />

          {/* Lower Teeth */}
          <path
            d={`M 88 ${132 + jawShift} L 88 ${123 + jawShift} L 95 ${123 + jawShift} L 95 ${132 + jawShift}`}
            fill={surface}
            stroke={ink}
            strokeWidth="1.6"
          />

          {/* Pharynx Back Wall & Trachea */}
          <path
            d="M 212 104 L 212 212"
            fill="none"
            stroke={ink}
            strokeWidth="2"
          />

          {/* Animated Tongue Body */}
          <path
            d={tonguePath}
            fill={fillTongue}
            stroke={ink}
            strokeWidth="2.4"
            strokeLinejoin="round"
          />

          {/* Articulatory Contact Point Ring */}
          {contact && (
            <g>
              <circle
                cx={contact.cx}
                cy={contact.cy}
                r={5 + pulse * 3}
                fill="none"
                stroke={ink}
                strokeWidth="1.8"
              />
              <circle cx={contact.cx} cy={contact.cy} r="3" fill={ink} />
            </g>
          )}

          {/* Aspiration Burst Airflow Lines (Mahaprana) */}
          {target.aspirated && (
            <g stroke={ink} strokeWidth="2" strokeLinecap="round">
              <line x1={62 - puffOffset} y1="115" x2={36 - puffOffset} y2="108" />
              <line x1={60 - puffOffset} y1="124" x2={26 - puffOffset} y2="124" />
              <line x1={62 - puffOffset} y1="133" x2={36 - puffOffset} y2="140" />
            </g>
          )}

          {/* Vocal Fold Vibration Wave (Larynx) */}
          <g transform="translate(178, 198)">
            {target.voiced ? (
              <path
                d="M -10 0 Q -5 -6 0 0 T 10 0 T 20 0"
                fill="none"
                stroke={ink}
                strokeWidth="2.2"
              />
            ) : (
              <line x1="-10" y1="0" x2="20" y2="0" stroke={muted} strokeWidth="1.5" strokeDasharray="3 3" />
            )}
          </g>

          {/* Compact Anatomical Labels */}
          <text x="148" y="38" fontSize="9" fontFamily="'IBM Plex Mono', monospace" fill={muted}>
            MŨI
          </text>
          <text x="128" y="72" fontSize="9" fontFamily="'IBM Plex Mono', monospace" fill={muted}>
            NGẠC
          </text>
          <text x="160" y="214" fontSize="9" fontFamily="'IBM Plex Mono', monospace" fill={muted}>
            {target.voiced ? "RUNG THANH" : "VÔ THANH"}
          </text>
        </svg>

        {/* Right Side: Front Lip Aperture + Feature Matrix */}
        <div style={{ flex: 1, display: "flex", flexDirection: "column", gap: compact ? 8 : 12 }}>
          {/* Front Lip Shape SVG */}
          <div style={{ display: "flex", alignItems: "center", gap: 12 }}>
            <svg viewBox="0 0 100 64" style={{ width: compact ? 78 : 104, height: compact ? 50 : 66 }}>
              <rect x="1" y="1" width="98" height="62" fill="none" stroke={muted} strokeWidth="1" />
              {/* Outer lip contour */}
              <ellipse
                cx="50"
                cy="32"
                rx={lipGeom.rx}
                ry={lipGeom.ry}
                fill="none"
                stroke={ink}
                strokeWidth="2.2"
              />
              {/* Mouth opening */}
              <ellipse
                cx="50"
                cy="32"
                rx={Math.max(4, lipGeom.rx - 9)}
                ry={lipGeom.innerRy}
                fill={lipsClosed ? ink : fillTongue}
                stroke={ink}
                strokeWidth="1.4"
              />
            </svg>
            <div>
              <div
                style={{
                  fontFamily: "'IBM Plex Mono', monospace",
                  fontSize: compact ? 10 : 12,
                  textTransform: "uppercase",
                  color: muted,
                }}
              >
                KHẨU HÌNH MÔI
              </div>
              <div
                style={{
                  fontFamily: "'Newsreader', 'Noto Serif', serif",
                  fontSize: compact ? 14 : 18,
                  fontWeight: 600,
                }}
              >
                {target.labelVi}
              </div>
            </div>
          </div>

          {/* 4 Phonetic Feature Badges (Monochrome) */}
          <div style={{ display: "flex", flexWrap: "wrap", gap: 6 }}>
            <span
              style={{
                fontFamily: "'IBM Plex Mono', monospace",
                fontSize: compact ? 10 : 12,
                padding: "3px 7px",
                border: `1px solid ${ink}`,
                backgroundColor: target.aspirated ? ink : "transparent",
                color: target.aspirated ? surface : muted,
              }}
            >
              {target.aspirated ? "BẬT HƠI: CÓ" : "BẬT HƠI: KHÔNG"}
            </span>
            <span
              style={{
                fontFamily: "'IBM Plex Mono', monospace",
                fontSize: compact ? 10 : 12,
                padding: "3px 7px",
                border: `1px solid ${ink}`,
                backgroundColor: target.retroflex ? ink : "transparent",
                color: target.retroflex ? surface : muted,
              }}
            >
              {target.retroflex ? "UỐN LƯỠI" : "KHÔNG UỐN"}
            </span>
            {target.nasal && (
              <span
                style={{
                  fontFamily: "'IBM Plex Mono', monospace",
                  fontSize: compact ? 10 : 12,
                  padding: "3px 7px",
                  border: `1px solid ${ink}`,
                  backgroundColor: ink,
                  color: surface,
                }}
              >
                ÂM MŨI
              </span>
            )}
          </div>

          {/* Articulation Guide Note */}
          <p
            style={{
              margin: 0,
              fontFamily: "'Inter', sans-serif",
              fontSize: compact ? 12 : 16,
              lineHeight: 1.45,
              color: inverted ? "#d4d4d8" : "#27272a",
            }}
          >
            {target.tipNote}
          </p>
        </div>
      </div>
    </div>
  );
};

