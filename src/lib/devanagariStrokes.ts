export interface StrokeStep {
  /** SVG path in a normalized 200x200 calligraphic box (Shirorekha at y=56, baseline at y=152) */
  d: string;
  /** Concise Vietnamese description of this stroke */
  label: string;
  /** Render as an ink dot (bindu / visarga / nukta) rather than a drawn line */
  isDot?: boolean;
}

export interface CharacterStrokeGuide {
  char: string;
  strokes: StrokeStep[];
  tip?: string;
}

const STROKE_GUIDES: Record<string, CharacterStrokeGuide> = {
  // ===== 13 VOWELS (स्वर) =====
  अ: {
    char: "अ",
    tip: "Thanh ngang Shirorekha chỉ gạch trên nét sổ dọc bên phải, để hở phần vòng cung số 3.",
    strokes: [
      {
        d: "M 54 74 C 72 58, 96 66, 94 84 C 92 98, 76 102, 68 102 C 86 102, 98 114, 96 132 C 94 150, 66 154, 48 136",
        label: "Hai vòng cung giống số 3",
      },
      { d: "M 92 104 L 136 104", label: "Nét nối ngang sang phải" },
      { d: "M 136 56 L 136 152", label: "Nét sổ dọc từ trên xuống" },
      { d: "M 114 56 L 154 56", label: "Thanh ngang Shirorekha" },
    ],
  },
  आ: {
    char: "आ",
    tip: "Giống chữ अ nhưng có thêm nét sổ dọc thứ hai biểu thị nguyên âm dài ā.",
    strokes: [
      {
        d: "M 44 74 C 60 58, 84 66, 82 84 C 80 98, 66 102, 58 102 C 74 102, 86 114, 84 132 C 82 150, 56 154, 40 136",
        label: "Hai vòng cung giống số 3",
      },
      { d: "M 80 104 L 122 104", label: "Nét nối ngang" },
      { d: "M 122 56 L 122 152", label: "Nét sổ dọc thứ nhất" },
      { d: "M 148 56 L 148 152", label: "Nét sổ dọc thứ hai" },
      { d: "M 104 56 L 164 56", label: "Thanh ngang Shirorekha" },
    ],
  },
  इ: {
    char: "इ",
    strokes: [
      { d: "M 106 56 L 106 72", label: "Nét cổ ngắn đi xuống" },
      {
        d: "M 106 72 C 72 72, 68 96, 98 104 C 132 112, 130 144, 96 146 C 72 146, 68 128, 84 128 C 96 128, 108 148, 126 168",
        label: "Uốn chữ S mềm & đá đuôi chéo",
      },
      { d: "M 58 56 L 144 56", label: "Thanh ngang Shirorekha" },
    ],
  },
  ई: {
    char: "ई",
    tip: "Viết trọn vẹn chữ इ rồi mới thêm nét móc cong phía trên thanh ngang.",
    strokes: [
      { d: "M 106 56 L 106 72", label: "Nét cổ ngắn đi xuống" },
      {
        d: "M 106 72 C 72 72, 68 96, 98 104 C 132 112, 130 144, 96 146 C 72 146, 68 128, 84 128 C 96 128, 108 148, 126 168",
        label: "Uốn chữ S mềm & đá đuôi chéo",
      },
      { d: "M 58 56 L 144 56", label: "Thanh ngang Shirorekha" },
      { d: "M 106 56 C 102 30, 124 18, 140 28", label: "Nét móc cong trên đầu" },
    ],
  },
  उ: {
    char: "उ",
    strokes: [
      {
        d: "M 68 74 C 86 58, 122 64, 118 86 C 114 100, 96 104, 86 104 C 110 104, 132 116, 126 138 C 120 156, 80 156, 62 134",
        label: "Hai vòng cung liền mạch giống số 3",
      },
      { d: "M 56 56 L 146 56", label: "Thanh ngang Shirorekha" },
    ],
  },
  ऊ: {
    char: "ऊ",
    strokes: [
      {
        d: "M 54 74 C 72 58, 106 64, 102 86 C 98 100, 82 104, 72 104 C 94 104, 114 116, 108 138 C 102 156, 66 156, 48 134",
        label: "Hai vòng cung giống उ",
      },
      { d: "M 102 102 C 136 94, 152 118, 138 148", label: "Nét đuôi rủ sang phải" },
      { d: "M 48 56 L 154 56", label: "Thanh ngang Shirorekha" },
    ],
  },
  ऋ: {
    char: "ऋ",
    strokes: [
      { d: "M 100 56 L 100 152", label: "Nét sổ dọc ở giữa" },
      { d: "M 54 74 L 100 102", label: "Nét chéo trên bên trái" },
      { d: "M 100 102 L 56 138", label: "Nét chéo dưới bên trái" },
      {
        d: "M 100 100 C 128 96, 146 82, 132 74 C 120 68, 114 86, 134 106 C 114 114, 114 148, 144 148",
        label: "Nét móc cong bên phải",
      },
      { d: "M 48 56 L 154 56", label: "Thanh ngang Shirorekha" },
    ],
  },
  ए: {
    char: "ए",
    strokes: [
      { d: "M 76 56 L 76 112 L 116 152", label: "Nét sổ trái bẻ góc chéo xuống" },
      { d: "M 126 56 L 126 100 C 126 114, 108 122, 92 114", label: "Nét móc khép bên phải" },
      { d: "M 56 56 L 148 56", label: "Thanh ngang Shirorekha" },
    ],
  },
  ऐ: {
    char: "ऐ",
    strokes: [
      { d: "M 76 56 L 76 112 L 116 152", label: "Nét sổ trái bẻ góc chéo xuống" },
      { d: "M 126 56 L 126 100 C 126 114, 108 122, 92 114", label: "Nét móc khép bên phải" },
      { d: "M 56 56 L 148 56", label: "Thanh ngang Shirorekha" },
      { d: "M 124 56 C 114 38, 98 22, 86 24", label: "Nét cờ chéo trên thanh ngang" },
    ],
  },
  ओ: {
    char: "ओ",
    strokes: [
      {
        d: "M 44 74 C 60 58, 84 66, 82 84 C 80 98, 66 102, 58 102 C 74 102, 86 114, 84 132 C 82 150, 56 154, 40 136",
        label: "Hai vòng cung giống số 3",
      },
      { d: "M 80 104 L 122 104", label: "Nét nối ngang" },
      { d: "M 122 56 L 122 152", label: "Nét sổ dọc thứ nhất" },
      { d: "M 148 56 L 148 152", label: "Nét sổ dọc thứ hai" },
      { d: "M 104 56 L 164 56", label: "Thanh ngang Shirorekha" },
      { d: "M 148 56 C 138 36, 122 22, 108 24", label: "Nét cờ chéo trên đỉnh sổ ngoài" },
    ],
  },
  औ: {
    char: "औ",
    strokes: [
      {
        d: "M 44 74 C 60 58, 84 66, 82 84 C 80 98, 66 102, 58 102 C 74 102, 86 114, 84 132 C 82 150, 56 154, 40 136",
        label: "Hai vòng cung giống số 3",
      },
      { d: "M 80 104 L 122 104", label: "Nét nối ngang" },
      { d: "M 122 56 L 122 152", label: "Nét sổ dọc thứ nhất" },
      { d: "M 148 56 L 148 152", label: "Nét sổ dọc thứ hai" },
      { d: "M 104 56 L 164 56", label: "Thanh ngang Shirorekha" },
      { d: "M 148 56 C 134 38, 114 26, 98 28", label: "Nét cờ chéo thứ nhất" },
      { d: "M 148 56 C 142 36, 134 22, 124 18", label: "Nét cờ chéo thứ hai" },
    ],
  },
  "अं": {
    char: "अं",
    strokes: [
      {
        d: "M 54 74 C 72 58, 96 66, 94 84 C 92 98, 76 102, 68 102 C 86 102, 98 114, 96 132 C 94 150, 66 154, 48 136",
        label: "Hai vòng cung giống số 3",
      },
      { d: "M 92 104 L 136 104", label: "Nét nối ngang" },
      { d: "M 136 56 L 136 152", label: "Nét sổ dọc" },
      { d: "M 114 56 L 154 56", label: "Thanh ngang Shirorekha" },
      { d: "M 134 34 L 134.1 34", label: "Chấm tròn Anusvara trên đầu", isDot: true },
    ],
  },
  "अः": {
    char: "अः",
    strokes: [
      {
        d: "M 42 74 C 58 58, 82 66, 80 84 C 78 98, 64 102, 56 102 C 74 102, 84 114, 82 132 C 80 150, 54 154, 38 136",
        label: "Hai vòng cung giống số 3",
      },
      { d: "M 78 104 L 122 104", label: "Nét nối ngang" },
      { d: "M 122 56 L 122 152", label: "Nét sổ dọc" },
      { d: "M 102 56 L 140 56", label: "Thanh ngang Shirorekha" },
      { d: "M 156 88 L 156.1 88", label: "Chấm trên dấu Visarga", isDot: true },
      { d: "M 156 128 L 156.1 128", label: "Chấm dưới dấu Visarga", isDot: true },
    ],
  },

  // ===== 33 CONSONANTS (व्यंजन) =====
  // 1. Velar (क-वर्ग)
  क: {
    char: "क",
    strokes: [
      { d: "M 102 56 L 102 152", label: "Nét sổ dọc ở giữa" },
      {
        d: "M 102 82 C 66 72, 54 102, 74 122 C 92 134, 112 102, 132 90 C 152 80, 160 112, 138 134",
        label: "Vòng tròn trái nối móc mở sang phải",
      },
      { d: "M 50 56 L 154 56", label: "Thanh ngang Shirorekha" },
    ],
  },
  ख: {
    char: "ख",
    tip: "Nét cong trái cần nối liền mạch xuống đáy sang nét sổ dọc phải để tránh nhầm với cặp chữ र + व.",
    strokes: [
      {
        d: "M 64 56 C 74 78, 72 96, 54 104 C 68 124, 92 146, 140 124",
        label: "Nét cong trái lượn đáy nối sang phải",
      },
      { d: "M 140 56 L 140 152", label: "Nét sổ dọc bên phải" },
      {
        d: "M 140 88 C 110 82, 102 114, 122 120 C 132 122, 140 114, 140 106",
        label: "Bụng tròn nhỏ dính vào sổ dọc",
      },
      { d: "M 48 56 L 156 56", label: "Thanh ngang Shirorekha" },
    ],
  },
  ग: {
    char: "ग",
    strokes: [
      {
        d: "M 82 56 L 82 118 C 82 132, 62 132, 60 116 C 58 104, 72 104, 82 112",
        label: "Nét sổ trái có móc tam giác nhỏ",
      },
      { d: "M 134 56 L 134 152", label: "Nét sổ dọc dài bên phải" },
      { d: "M 52 56 L 152 56", label: "Thanh ngang Shirorekha" },
    ],
  },
  घ: {
    char: "घ",
    tip: "Khác với ध, chữ घ KHÔNG có khuyên tròn ở đầu nét trái và thanh ngang gạch kín.",
    strokes: [
      {
        d: "M 94 74 C 64 74, 56 102, 86 106 C 58 112, 62 144, 102 138 C 118 134, 128 122, 136 112",
        label: "Hai vòng cung trái nối vào sổ dọc",
      },
      { d: "M 136 56 L 136 152", label: "Nét sổ dọc bên phải" },
      { d: "M 52 56 L 154 56", label: "Thanh ngang Shirorekha kín" },
    ],
  },
  ङ: {
    char: "ङ",
    strokes: [
      { d: "M 100 56 L 100 72", label: "Nét cổ ngắn đi xuống" },
      {
        d: "M 100 72 C 66 72, 64 98, 96 106 C 128 114, 128 148, 90 150 C 70 150, 62 138, 62 132",
        label: "Thân chữ S mềm giống ड",
      },
      { d: "M 142 106 L 142.1 106", label: "Dấu chấm tròn bên phải", isDot: true },
      { d: "M 56 56 L 146 56", label: "Thanh ngang Shirorekha" },
    ],
  },

  // 2. Palatal (च-वर्ग)
  च: {
    char: "च",
    strokes: [
      {
        d: "M 56 94 L 94 94 C 78 108, 80 138, 108 136 C 122 134, 130 124, 136 112",
        label: "Gạch ngang giữa & vòng cung sâu",
      },
      { d: "M 136 56 L 136 152", label: "Nét sổ dọc bên phải" },
      { d: "M 50 56 L 154 56", label: "Thanh ngang Shirorekha" },
    ],
  },
  छ: {
    char: "छ",
    strokes: [
      {
        d: "M 94 70 C 60 72, 54 102, 84 106 C 54 112, 58 148, 104 148 C 134 148, 146 122, 128 108 C 112 96, 98 114, 110 126 C 118 134, 128 126, 126 116",
        label: "Hai vòng cung trái & khuyên tròn đáy",
      },
      { d: "M 118 56 L 118 104", label: "Nét cổ ngắn nối lên thanh ngang" },
      { d: "M 52 56 L 150 56", label: "Thanh ngang Shirorekha" },
    ],
  },
  ज: {
    char: "ज",
    strokes: [
      {
        d: "M 56 96 C 56 134, 106 144, 110 108 C 110 96, 98 94, 88 94",
        label: "Vòng cung chữ U mở lên trên",
      },
      { d: "M 88 94 L 138 94", label: "Nét ngang nối sang sổ dọc" },
      { d: "M 138 56 L 138 152", label: "Nét sổ dọc bên phải" },
      { d: "M 50 56 L 156 56", label: "Thanh ngang Shirorekha" },
    ],
  },
  झ: {
    char: "झ",
    strokes: [
      { d: "M 82 56 L 82 70", label: "Nét cổ ngắn bên trái" },
      {
        d: "M 82 70 C 54 70, 52 94, 78 102 C 104 110, 102 140, 74 142 C 56 142, 54 126, 66 126 C 76 126, 86 144, 98 164",
        label: "Thân chữ इ bên trái",
      },
      { d: "M 94 104 L 140 104", label: "Gạch ngang nối sang phải" },
      { d: "M 140 56 L 140 152", label: "Nét sổ dọc bên phải" },
      { d: "M 48 56 L 156 56", label: "Thanh ngang Shirorekha" },
    ],
  },
  ञ: {
    char: "ञ",
    strokes: [
      {
        d: "M 64 82 C 102 72, 110 124, 72 132 C 62 134, 56 128, 54 122",
        label: "Nét cong mở sang trái",
      },
      { d: "M 100 104 L 138 104", label: "Nét ngang nối sang phải" },
      { d: "M 138 56 L 138 152", label: "Nét sổ dọc bên phải" },
      { d: "M 52 56 L 154 56", label: "Thanh ngang Shirorekha" },
    ],
  },

  // 3. Retroflex (ट-वर्ग)
  ट: {
    char: "ट",
    strokes: [
      { d: "M 104 56 L 104 80", label: "Nét cổ ngắn đi xuống" },
      {
        d: "M 104 80 C 60 80, 56 148, 108 150 C 128 150, 140 140, 142 132",
        label: "Vòng cung rộng chữ C mở sang phải",
      },
      { d: "M 56 56 L 148 56", label: "Thanh ngang Shirorekha" },
    ],
  },
  ठ: {
    char: "ठ",
    strokes: [
      { d: "M 100 56 L 100 80", label: "Nét cổ ngắn đi xuống" },
      {
        d: "M 100 80 C 60 80, 60 150, 100 150 C 140 150, 140 80, 100 80",
        label: "Vòng tròn khép kín phía dưới",
      },
      { d: "M 56 56 L 146 56", label: "Thanh ngang Shirorekha" },
    ],
  },
  ड: {
    char: "ड",
    strokes: [
      { d: "M 102 56 L 102 72", label: "Nét cổ ngắn đi xuống" },
      {
        d: "M 102 72 C 66 72, 64 98, 98 106 C 132 114, 130 148, 92 150 C 70 150, 62 138, 62 132",
        label: "Uốn chữ S mềm (không móc đuôi)",
      },
      { d: "M 56 56 L 146 56", label: "Thanh ngang Shirorekha" },
    ],
  },
  ढ: {
    char: "ढ",
    strokes: [
      { d: "M 104 56 L 104 80", label: "Nét cổ ngắn đi xuống" },
      {
        d: "M 104 80 C 60 80, 56 148, 106 150 C 134 150, 142 126, 124 120 C 110 116, 106 134, 120 140",
        label: "Vòng cung giống ट & cuộn khuyên nhỏ",
      },
      { d: "M 56 56 L 148 56", label: "Thanh ngang Shirorekha" },
    ],
  },
  ण: {
    char: "ण",
    strokes: [
      {
        d: "M 64 56 L 64 106 C 64 136, 106 136, 106 106 L 106 56",
        label: "Nét chữ U lớn bên trái",
      },
      { d: "M 138 56 L 138 152", label: "Nét sổ dọc độc lập bên phải" },
      { d: "M 50 56 L 154 56", label: "Thanh ngang Shirorekha" },
    ],
  },

  // 4. Dental (त-वर्ग)
  त: {
    char: "त",
    strokes: [
      {
        d: "M 68 148 C 60 114, 72 92, 104 94 L 134 94",
        label: "Nét cong mềm từ trái nối sang sổ dọc",
      },
      { d: "M 134 56 L 134 152", label: "Nét sổ dọc bên phải" },
      { d: "M 52 56 L 152 56", label: "Thanh ngang Shirorekha" },
    ],
  },
  थ: {
    char: "थ",
    tip: "Quy tắc quan trọng: Thanh ngang Shirorekha CHỈ gạch trên nét sổ dọc bên phải, chừa hở đầu khuyên tròn để phân biệt với य.",
    strokes: [
      {
        d: "M 68 84 C 62 72, 84 68, 86 84 C 88 98, 66 108, 72 126 C 78 144, 114 142, 136 114",
        label: "Khuyên tròn nhỏ trái lượn bụng nối sổ dọc",
      },
      { d: "M 136 56 L 136 152", label: "Nét sổ dọc bên phải" },
      { d: "M 116 56 L 156 56", label: "Thanh ngang (chỉ trên sổ dọc)" },
    ],
  },
  द: {
    char: "द",
    strokes: [
      { d: "M 104 56 L 104 76", label: "Nét cổ ngắn đi xuống" },
      {
        d: "M 104 76 C 62 76, 58 134, 98 136 C 122 136, 126 118, 110 118 C 98 118, 104 142, 122 166",
        label: "Vòng cung trái, nút xoắn & đuôi chéo",
      },
      { d: "M 56 56 L 146 56", label: "Thanh ngang Shirorekha" },
    ],
  },
  ध: {
    char: "ध",
    tip: "Thanh ngang CHỈ gạch trên sổ dọc bên phải, chừa hở đầu khuyên tròn để phân biệt rõ với घ.",
    strokes: [
      {
        d: "M 82 72 C 66 64, 60 84, 78 88 C 60 94, 58 118, 86 118 C 64 126, 74 146, 108 138 C 122 134, 130 124, 136 114",
        label: "Khuyên mở trên trái & hai bụng cong",
      },
      { d: "M 136 56 L 136 152", label: "Nét sổ dọc bên phải" },
      { d: "M 116 56 L 156 56", label: "Thanh ngang (chỉ trên sổ dọc)" },
    ],
  },
  न: {
    char: "न",
    strokes: [
      {
        d: "M 74 102 C 62 102, 56 118, 70 124 C 80 128, 84 112, 74 102 L 136 102",
        label: "Khuyên nhỏ trái & gạch ngang nối sổ dọc",
      },
      { d: "M 136 56 L 136 152", label: "Nét sổ dọc bên phải" },
      { d: "M 52 56 L 154 56", label: "Thanh ngang Shirorekha" },
    ],
  },

  // 5. Labial (प-वर्ग)
  प: {
    char: "प",
    strokes: [
      {
        d: "M 72 56 L 72 104 C 72 128, 110 130, 134 114",
        label: "Nét chữ U trái dính vào sổ dọc",
      },
      { d: "M 134 56 L 134 152", label: "Nét sổ dọc bên phải" },
      { d: "M 52 56 L 152 56", label: "Thanh ngang Shirorekha" },
    ],
  },
  फ: {
    char: "फ",
    strokes: [
      {
        d: "M 60 56 L 60 104 C 60 124, 90 126, 104 112",
        label: "Nét chữ U trái giống प",
      },
      { d: "M 104 56 L 104 152", label: "Nét sổ dọc ở giữa" },
      {
        d: "M 104 94 C 134 78, 156 100, 140 134",
        label: "Nét móc cong sang phải",
      },
      { d: "M 46 56 L 156 56", label: "Thanh ngang Shirorekha" },
    ],
  },
  ब: {
    char: "ब",
    strokes: [
      {
        d: "M 134 86 C 84 68, 56 104, 78 130 C 96 146, 124 134, 134 118",
        label: "Vòng bụng tròn bên trái",
      },
      { d: "M 78 90 L 122 124", label: "Nét gạch chéo cắt ngang bụng" },
      { d: "M 134 56 L 134 152", label: "Nét sổ dọc bên phải" },
      { d: "M 52 56 L 152 56", label: "Thanh ngang Shirorekha" },
    ],
  },
  भ: {
    char: "भ",
    tip: "Thanh ngang CHỈ gạch trên sổ dọc bên phải, chừa hở đầu khuyên tròn để phân biệt với म.",
    strokes: [
      {
        d: "M 74 74 C 60 66, 56 86, 72 86 C 84 86, 84 74, 80 86 L 80 122 C 80 134, 60 134, 60 120 C 60 110, 74 110, 88 110 L 136 110",
        label: "Khuyên trên trái, hạ xuống nút & nối ngang",
      },
      { d: "M 136 56 L 136 152", label: "Nét sổ dọc bên phải" },
      { d: "M 116 56 L 156 56", label: "Thanh ngang (chỉ trên sổ dọc)" },
    ],
  },
  म: {
    char: "म",
    tip: "Khác với भ, chữ म kéo thẳng từ thanh ngang xuống (không có khuyên trên) và thanh ngang gạch kín.",
    strokes: [
      {
        d: "M 78 56 L 78 122 C 78 134, 58 134, 58 120 C 58 110, 72 110, 86 110 L 136 110",
        label: "Sổ trái xuống thắt nút & nối ngang",
      },
      { d: "M 136 56 L 136 152", label: "Nét sổ dọc bên phải" },
      { d: "M 52 56 L 154 56", label: "Thanh ngang Shirorekha kín" },
    ],
  },

  // 6. Semivowels (अन्तस्थ)
  य: {
    char: "य",
    strokes: [
      {
        d: "M 74 56 C 90 76, 84 100, 62 106 C 64 136, 108 144, 136 116",
        label: "Nét cong trái lượn đáy nối lên sổ dọc",
      },
      { d: "M 136 56 L 136 152", label: "Nét sổ dọc bên phải" },
      { d: "M 52 56 L 154 56", label: "Thanh ngang Shirorekha kín" },
    ],
  },
  र: {
    char: "र",
    strokes: [
      {
        d: "M 88 56 C 110 78, 104 106, 76 110 L 128 152",
        label: "Nét cong xuống giữa rồi đá chéo phải",
      },
      { d: "M 58 56 L 146 56", label: "Thanh ngang Shirorekha" },
    ],
  },
  ल: {
    char: "ल",
    strokes: [
      {
        d: "M 72 142 C 52 118, 62 84, 88 90 C 98 92, 102 104, 100 112 C 104 94, 122 86, 136 96",
        label: "Hai vòm cong mềm giống chữ m",
      },
      { d: "M 136 56 L 136 152", label: "Nét sổ dọc bên phải" },
      { d: "M 50 56 L 154 56", label: "Thanh ngang Shirorekha" },
    ],
  },
  व: {
    char: "व",
    strokes: [
      {
        d: "M 134 86 C 84 68, 56 104, 78 130 C 96 146, 124 134, 134 118",
        label: "Vòng bụng tròn dính vào sổ dọc",
      },
      { d: "M 134 56 L 134 152", label: "Nét sổ dọc bên phải" },
      { d: "M 52 56 L 152 56", label: "Thanh ngang Shirorekha" },
    ],
  },

  // 7. Sibilants & Aspirate (ऊष्मन्)
  श: {
    char: "श",
    tip: "Thanh ngang chỉ gạch trên nét sổ dọc bên phải, chừa hở phần đầu cong giống số 2.",
    strokes: [
      {
        d: "M 74 78 C 60 70, 62 58, 78 62 C 98 66, 98 106, 62 114 L 106 148",
        label: "Nét cong giống số 2 bên trái",
      },
      { d: "M 138 56 L 138 152", label: "Nét sổ dọc độc lập bên phải" },
      { d: "M 118 56 L 156 56", label: "Thanh ngang (chỉ trên sổ dọc)" },
    ],
  },
  ष: {
    char: "ष",
    strokes: [
      {
        d: "M 72 56 L 72 104 C 72 128, 110 130, 134 114",
        label: "Nét chữ U trái giống प",
      },
      { d: "M 76 74 L 132 116", label: "Nét gạch chéo bên trong bụng" },
      { d: "M 134 56 L 134 152", label: "Nét sổ dọc bên phải" },
      { d: "M 52 56 L 152 56", label: "Thanh ngang Shirorekha" },
    ],
  },
  स: {
    char: "स",
    strokes: [
      {
        d: "M 76 56 C 92 78, 86 102, 62 106 L 100 148",
        label: "Nét chữ र bên trái",
      },
      { d: "M 86 104 L 136 104", label: "Gạch ngang nối sang sổ dọc" },
      { d: "M 136 56 L 136 152", label: "Nét sổ dọc bên phải" },
      { d: "M 50 56 L 154 56", label: "Thanh ngang Shirorekha" },
    ],
  },
  ह: {
    char: "ह",
    strokes: [
      { d: "M 102 56 L 102 74", label: "Nét cổ ngắn đi xuống" },
      {
        d: "M 102 74 C 68 74, 68 106, 108 106 C 122 106, 130 112, 132 120",
        label: "Vòng cung nhỏ uốn sang trái",
      },
      {
        d: "M 102 106 C 68 108, 66 152, 118 156",
        label: "Vòng cung lớn rủ xuống phía dưới",
      },
      { d: "M 56 56 L 146 56", label: "Thanh ngang Shirorekha" },
    ],
  },
};

export function getDevanagariStrokes(char: string): CharacterStrokeGuide | null {
  return STROKE_GUIDES[char] ?? null;
}

