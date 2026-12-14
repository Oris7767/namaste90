/**
 * Hindi Devanagari -> Articulatory Phonetics & Viseme Mapper
 * Maps any Devanagari character or sentence into time-stepped articulatory states
 * (tongue posture, lip aperture, aspiration burst, vocal-fold vibration, nasal airflow)
 * for animated sagittal vocal-tract + front lip diagrams in Remotion and Devanagari Lab.
 */

export type ArticulationPlace =
  | "neutral"
  | "velar"
  | "palatal"
  | "retroflex"
  | "dental"
  | "labial"
  | "vowel_open"
  | "vowel_front"
  | "vowel_round";

export type LipShape = "neutral" | "closed" | "open_wide" | "spread" | "rounded";

export interface ArticulatoryTarget {
  symbol: string;
  labelVi: string;
  place: ArticulationPlace;
  lips: LipShape;
  aspirated: boolean;
  voiced: boolean;
  nasal: boolean;
  retroflex: boolean;
  tipNote: string;
}

const CHAR_ARTICULATION: Record<string, Omit<ArticulatoryTarget, "symbol">> = {
  // Vowels & Matras
  "अ": { labelVi: "Nguyên âm trung tâm /ə/", place: "neutral", lips: "neutral", aspirated: false, voiced: true, nasal: false, retroflex: false, tipNote: "Môi thả lỏng tự nhiên, lưỡi nằm giữa khoang miệng." },
  "आ": { labelVi: "Nguyên âm mở dài /ɑː/", place: "vowel_open", lips: "open_wide", aspirated: false, voiced: true, nasal: false, retroflex: false, tipNote: "Hạ hàm mở rộng miệng, giữ trường độ dài gấp đôi." },
  "ा": { labelVi: "Matra mở dài /ɑː/", place: "vowel_open", lips: "open_wide", aspirated: false, voiced: true, nasal: false, retroflex: false, tipNote: "Mở rộng hàm dưới, âm a dài rõ ràng." },
  "इ": { labelVi: "Nguyên âm trước ngắn /ɪ/", place: "vowel_front", lips: "spread", aspirated: false, voiced: true, nasal: false, retroflex: false, tipNote: "Khóe môi kéo nhẹ sang hai bên, mặt lưỡi nâng cao phía trước." },
  "ि": { labelVi: "Matra trước ngắn /ɪ/", place: "vowel_front", lips: "spread", aspirated: false, voiced: true, nasal: false, retroflex: false, tipNote: "Âm i ngắn gọn, khóe môi dẹt nhẹ." },
  "ई": { labelVi: "Nguyên âm trước dài /iː/", place: "vowel_front", lips: "spread", aspirated: false, voiced: true, nasal: false, retroflex: false, tipNote: "Khóe môi căng dẹt rộng, mặt lưỡi áp sát ngạc trước." },
  "ी": { labelVi: "Matra trước dài /iː/", place: "vowel_front", lips: "spread", aspirated: false, voiced: true, nasal: false, retroflex: false, tipNote: "Âm ī dài căng, giữ khóe môi dẹt." },
  "उ": { labelVi: "Nguyên âm tròn môi ngắn /ʊ/", place: "vowel_round", lips: "rounded", aspirated: false, voiced: true, nasal: false, retroflex: false, tipNote: "Môi chu tròn vừa phải, thân lưỡi lùi về sau." },
  "ु": { labelVi: "Matra tròn môi ngắn /ʊ/", place: "vowel_round", lips: "rounded", aspirated: false, voiced: true, nasal: false, retroflex: false, tipNote: "Môi tròn gọn, âm u ngắn." },
  "ऊ": { labelVi: "Nguyên âm tròn môi dài /uː/", place: "vowel_round", lips: "rounded", aspirated: false, voiced: true, nasal: false, retroflex: false, tipNote: "Môi chu tròn khít kéo dài, cuống lưỡi nâng cao." },
  "ू": { labelVi: "Matra tròn môi dài /uː/", place: "vowel_round", lips: "rounded", aspirated: false, voiced: true, nasal: false, retroflex: false, tipNote: "Môi chu tròn khít, giữ dài hơi." },
  "ए": { labelVi: "Nguyên âm thuần /eː/", place: "vowel_front", lips: "spread", aspirated: false, voiced: true, nasal: false, retroflex: false, tipNote: "Môi dẹt vừa, giữ nguyên khẩu hình không trượt." },
  "े": { labelVi: "Matra thuần /eː/", place: "vowel_front", lips: "spread", aspirated: false, voiced: true, nasal: false, retroflex: false, tipNote: "Âm ê thuần, cố định khẩu hình." },
  "ऐ": { labelVi: "Nguyên âm mở trước /ɛː/", place: "vowel_open", lips: "open_wide", aspirated: false, voiced: true, nasal: false, retroflex: false, tipNote: "Mở hàm rộng hơn ए, âm e rộng dài." },
  "ै": { labelVi: "Matra mở trước /ɛː/", place: "vowel_open", lips: "open_wide", aspirated: false, voiced: true, nasal: false, retroflex: false, tipNote: "Mở miệng rộng cho âm /ɛː/." },
  "ओ": { labelVi: "Nguyên âm tròn thuần /oː/", place: "vowel_round", lips: "rounded", aspirated: false, voiced: true, nasal: false, retroflex: false, tipNote: "Tròn môi ổn định cho âm ô thuần." },
  "ो": { labelVi: "Matra tròn thuần /oː/", place: "vowel_round", lips: "rounded", aspirated: false, voiced: true, nasal: false, retroflex: false, tipNote: "Tròn môi, giữ nguyên không trượt sang u." },
  "औ": { labelVi: "Nguyên âm mở tròn /ɔː/", place: "vowel_round", lips: "rounded", aspirated: false, voiced: true, nasal: false, retroflex: false, tipNote: "Mở hàm và tròn môi rộng cho âm /ɔː/." },
  "ौ": { labelVi: "Matra mở tròn /ɔː/", place: "vowel_round", lips: "rounded", aspirated: false, voiced: true, nasal: false, retroflex: false, tipNote: "Mở hàm kết hợp tròn môi." },
  "ं": { labelVi: "Mũi hóa Anusvara", place: "neutral", lips: "neutral", aspirated: false, voiced: true, nasal: true, retroflex: false, tipNote: "Hạ ngạc mềm mở luồng hơi thoát qua khoang mũi." },
  "ँ": { labelVi: "Mũi hóa Chandrabindu", place: "neutral", lips: "open_wide", aspirated: false, voiced: true, nasal: true, retroflex: false, tipNote: "Nguyên âm thoát hơi đồng thời qua cả miệng và mũi." },

  // Velar (Cuống lưỡi)
  "क": { labelVi: "Vòm mềm · Không hơi", place: "velar", lips: "neutral", aspirated: false, voiced: false, nasal: false, retroflex: false, tipNote: "Cuống lưỡi nâng chạm ngạc mềm, bật gọn không hơi." },
  "ख": { labelVi: "Vòm mềm · Bật hơi mạnh", place: "velar", lips: "open_wide", aspirated: true, voiced: false, nasal: false, retroflex: false, tipNote: "Cuống lưỡi chạm ngạc mềm rồi xả luồng hơi bật mạnh." },
  "ग": { labelVi: "Vòm mềm · Hữu thanh", place: "velar", lips: "neutral", aspirated: false, voiced: true, nasal: false, retroflex: false, tipNote: "Cuống lưỡi chạm ngạc mềm, dây thanh rung rõ." },
  "घ": { labelVi: "Vòm mềm · Hữu thanh bật hơi", place: "velar", lips: "open_wide", aspirated: true, voiced: true, nasal: false, retroflex: false, tipNote: "Dây thanh rung kèm luồng hơi thở trầm sâu từ cổ họng." },
  "ङ": { labelVi: "Vòm mềm · Âm mũi", place: "velar", lips: "neutral", aspirated: false, voiced: true, nasal: true, retroflex: false, tipNote: "Cuống lưỡi chặn khoang miệng, hơi thoát qua mũi." },

  // Palatal (Ngạc cứng)
  "च": { labelVi: "Ngạc cứng · Không hơi", place: "palatal", lips: "spread", aspirated: false, voiced: false, nasal: false, retroflex: false, tipNote: "Mặt lưỡi áp sát ngạc cứng, bật gọn âm ch không hơi." },
  "छ": { labelVi: "Ngạc cứng · Bật hơi", place: "palatal", lips: "spread", aspirated: true, voiced: false, nasal: false, retroflex: false, tipNote: "Mặt lưỡi chạm ngạc cứng kèm luồng hơi bật mạnh." },
  "ज": { labelVi: "Ngạc cứng · Hữu thanh", place: "palatal", lips: "spread", aspirated: false, voiced: true, nasal: false, retroflex: false, tipNote: "Mặt lưỡi chạm ngạc cứng, rung dây thanh." },
  "झ": { labelVi: "Ngạc cứng · Hữu thanh bật hơi", place: "palatal", lips: "open_wide", aspirated: true, voiced: true, nasal: false, retroflex: false, tipNote: "Rung dây thanh và bật hơi sâu ở vị trí ngạc cứng." },
  "ञ": { labelVi: "Ngạc cứng · Âm mũi", place: "palatal", lips: "spread", aspirated: false, voiced: true, nasal: true, retroflex: false, tipNote: "Mặt lưỡi chạm ngạc, hơi thoát qua khoang mũi." },

  // Retroflex (Uốn lưỡi)
  "ट": { labelVi: "Uốn lưỡi · Không hơi", place: "retroflex", lips: "open_wide", aspirated: false, voiced: false, nasal: false, retroflex: true, tipNote: "Uốn cong đầu lưỡi ngược ra sau chạm sâu vào vòm cứng." },
  "ठ": { labelVi: "Uốn lưỡi · Bật hơi", place: "retroflex", lips: "open_wide", aspirated: true, voiced: false, nasal: false, retroflex: true, tipNote: "Cong ngược đầu lưỡi vào vòm cứng rồi bật luồng hơi mạnh." },
  "ड": { labelVi: "Uốn lưỡi · Hữu thanh", place: "retroflex", lips: "open_wide", aspirated: false, voiced: true, nasal: false, retroflex: true, tipNote: "Cong đầu lưỡi chạm vòm cứng, rung dây thanh tạo âm đ cứng." },
  "ढ": { labelVi: "Uốn lưỡi · Hữu thanh bật hơi", place: "retroflex", lips: "open_wide", aspirated: true, voiced: true, nasal: false, retroflex: true, tipNote: "Cong đầu lưỡi kết hợp rung dây thanh và luồng hơi trầm." },
  "ण": { labelVi: "Uốn lưỡi · Âm mũi", place: "retroflex", lips: "neutral", aspirated: false, voiced: true, nasal: true, retroflex: true, tipNote: "Đầu lưỡi cong chạm vòm cứng, luồng hơi đi qua mũi." },
  "ष": { labelVi: "Xát uốn lưỡi", place: "retroflex", lips: "rounded", aspirated: false, voiced: false, nasal: false, retroflex: true, tipNote: "Đầu lưỡi uốn nhẹ tạo khe xát ở ngạc cứng." },

  // Dental (Răng)
  "त": { labelVi: "Âm răng · Không hơi", place: "dental", lips: "neutral", aspirated: false, voiced: false, nasal: false, retroflex: false, tipNote: "Đầu lưỡi chạm sát mặt sau răng cửa trên, mềm không hơi." },
  "थ": { labelVi: "Âm răng · Bật hơi", place: "dental", lips: "open_wide", aspirated: true, voiced: false, nasal: false, retroflex: false, tipNote: "Đầu lưỡi chạm răng trên rồi xả luồng hơi mạnh (như th tiếng Việt)." },
  "द": { labelVi: "Âm răng · Hữu thanh", place: "dental", lips: "neutral", aspirated: false, voiced: true, nasal: false, retroflex: false, tipNote: "Đầu lưỡi áp mặt sau răng cửa trên, rung dây thanh." },
  "ध": { labelVi: "Âm răng · Hữu thanh bật hơi", place: "dental", lips: "open_wide", aspirated: true, voiced: true, nasal: false, retroflex: false, tipNote: "Đầu lưỡi chạm răng trên kèm rung thanh và hơi thở trầm." },
  "न": { labelVi: "Âm răng · Âm mũi", place: "dental", lips: "neutral", aspirated: false, voiced: true, nasal: true, retroflex: false, tipNote: "Đầu lưỡi chạm răng trên, hơi thoát qua mũi." },
  "ल": { labelVi: "Âm bên răng /l/", place: "dental", lips: "neutral", aspirated: false, voiced: true, nasal: false, retroflex: false, tipNote: "Đầu lưỡi chạm chân răng trên, hơi thoát hai bên mép lưỡi." },
  "स": { labelVi: "Âm xát răng /s/", place: "dental", lips: "spread", aspirated: false, voiced: false, nasal: false, retroflex: false, tipNote: "Đầu lưỡi sát chân răng trên tạo khe gió mảnh." },

  // Labial (Hai môi)
  "प": { labelVi: "Hai môi · Không hơi", place: "labial", lips: "closed", aspirated: false, voiced: false, nasal: false, retroflex: false, tipNote: "Mím chặt hai môi rồi mở bật gọn, KHÔNG bật hơi." },
  "फ": { labelVi: "Hai môi · Bật hơi mạnh", place: "labial", lips: "closed", aspirated: true, voiced: false, nasal: false, retroflex: false, tipNote: "Mím hai môi rồi xả luồng hơi bật mạnh (ph hai môi)." },
  "ब": { labelVi: "Hai môi · Hữu thanh", place: "labial", lips: "closed", aspirated: false, voiced: true, nasal: false, retroflex: false, tipNote: "Khép hai môi và rung dây thanh." },
  "भ": { labelVi: "Hai môi · Hữu thanh bật hơi", place: "labial", lips: "closed", aspirated: true, voiced: true, nasal: false, retroflex: false, tipNote: "Khép hai môi, rung thanh và xả luồng hơi sâu." },
  "म": { labelVi: "Hai môi · Âm mũi", place: "labial", lips: "closed", aspirated: false, voiced: true, nasal: true, retroflex: false, tipNote: "Khép kín hai môi, toàn bộ âm vang thoát qua mũi." },
  "व": { labelVi: "Môi – răng nhẹ /ʋ/", place: "labial", lips: "rounded", aspirated: false, voiced: true, nasal: false, retroflex: false, tipNote: "Răng trên tiến gần môi dưới nhưng không cắn chặt." },

  // Semivowels / Others
  "य": { labelVi: "Bán nguyên âm ngạc cứng /j/", place: "palatal", lips: "spread", aspirated: false, voiced: true, nasal: false, retroflex: false, tipNote: "Mặt lưỡi nâng gần ngạc cứng, lướt nhẹ." },
  "र": { labelVi: "Âm vỗ lợi /ɾ/", place: "dental", lips: "neutral", aspirated: false, voiced: true, nasal: false, retroflex: false, tipNote: "Đầu lưỡi vỗ nhanh 1 nhịp vào lợi trên." },
  "श": { labelVi: "Xát ngạc cứng /ʃ/", place: "palatal", lips: "rounded", aspirated: false, voiced: false, nasal: false, retroflex: false, tipNote: "Mặt lưỡi nâng gần ngạc cứng, môi hơi tròn tạo âm sh." },
  "ह": { labelVi: "Hơi thở thanh hầu /ɦ/", place: "velar", lips: "open_wide", aspirated: true, voiced: true, nasal: false, retroflex: false, tipNote: "Mở thông khoang họng, xả luồng hơi hữu thanh ấm sâu." },
};

const DEFAULT_TARGET: ArticulatoryTarget = {
  symbol: "अ",
  labelVi: "Khẩu hình trung hòa",
  place: "neutral",
  lips: "neutral",
  aspirated: false,
  voiced: true,
  nasal: false,
  retroflex: false,
  tipNote: "Cơ quan phát âm ở vị trí nghỉ trung hòa.",
};

export function getArticulationForChar(ch: string): ArticulatoryTarget {
  const base = ch.replace(/़/g, "").charAt(0);
  const found = CHAR_ARTICULATION[base];
  if (!found) return { ...DEFAULT_TARGET, symbol: ch || "अ" };
  return { symbol: ch, ...found };
}

/**
 * Extracts a playable sequence of articulatory targets from any Hindi sentence
 * so Remotion videos can animate tongue + lips dynamically as the sentence plays.
 */
export function extractArticulationTimeline(hindiText: string): ArticulatoryTarget[] {
  const chars = Array.from(hindiText);
  const seq: ArticulatoryTarget[] = [];

  for (let i = 0; i < chars.length; i++) {
    const ch = chars[i];
    if (CHAR_ARTICULATION[ch]) {
      const next = chars[i + 1];
      const base = CHAR_ARTICULATION[ch];
      const hasNasal = next === "ं" || next === "ँ";
      seq.push({
        symbol: hasNasal ? `${ch}${next}` : ch,
        ...base,
        nasal: base.nasal || hasNasal,
      });
    }
  }
  return seq.length > 0 ? seq : [DEFAULT_TARGET];
}

/**
 * Pick the most pedagogically notable phoneme in a Hindi phrase (prioritizing retroflex / aspirated)
 */
export function pickKeyArticulation(hindiText: string): ArticulatoryTarget {
  const seq = extractArticulationTimeline(hindiText);
  const retroAsp = seq.find((t) => t.retroflex && t.aspirated);
  if (retroAsp) return retroAsp;
  const retro = seq.find((t) => t.retroflex);
  if (retro) return retro;
  const asp = seq.find((t) => t.aspirated);
  if (asp) return asp;
  return seq[0];
}

