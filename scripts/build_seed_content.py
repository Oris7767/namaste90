"""
Generates content/curriculum_24.json (Phases 1-6, 24 complete academic lessons)
and content/vocab_core_1000.json (126 curated core Hindi words with gender & ergative markers).
Pedagogical framework synthesized from:
- Rupert Snell & Simon Weightman: Teach Yourself Hindi / Complete Hindi (SOAS)
- Usha R. Jain: Introduction to Hindi Grammar (UC Berkeley)
- Afroz Taj: A Door Into Hindi (NCSU)
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT_DIR = ROOT / "content"


def ex(lesson_id: str, idx: int, hi: str, ro: str, vi: str, gloss: str):
    eid = f"{lesson_id}_ex{idx}"
    return {
        "id": eid,
        "hi": hi,
        "ro": ro,
        "vi": vi,
        "gloss": gloss,
        "audioNormalUrl": f"/media/audio/examples/{eid}_normal.mp3",
        "audioSlowUrl": f"/media/audio/examples/{eid}_slow.mp3",
    }


def dlg(lesson_id: str, title: str, context: str, lines: list[tuple[str, str, str, str, str]]):
    out_lines = []
    for i, (speaker, voice, hi, ro, vi) in enumerate(lines, start=1):
        lid = f"{lesson_id}_d{i}"
        out_lines.append({
            "id": lid,
            "speaker": speaker,
            "voice": voice,
            "hi": hi,
            "ro": ro,
            "vi": vi,
            "audioUrl": f"/media/audio/dialogues/{lid}.mp3",
        })
    return {
        "title": title,
        "context": context,
        "fullAudioUrl": f"/media/audio/dialogues/{lesson_id}_full.mp3",
        "lines": out_lines,
    }


def make_lesson(
    num: int,
    phase: int,
    day_range: str,
    title: str,
    hindi_title: str,
    summary: str,
    formula: str,
    textbook_ref: str,
    concepts: list[tuple[str, str]],
    examples_data: list[tuple[str, str, str, str]],
    breakdown: list[tuple[str, str, str, str]],
    challenge: tuple[str, str, str, str],
    exercises: list[dict],
    dialogue_data: tuple[str, str, list[tuple[str, str, str, str, str]]] | None = None,
    youtube_id: str | None = None,
):
    lid = f"l{num}"
    built_examples = [
        ex(lid, i, hi, ro, vi, gloss)
        for i, (hi, ro, vi, gloss) in enumerate(examples_data, start=1)
    ]
    lesson = {
        "id": lid,
        "phase": phase,
        "number": num,
        "dayRange": day_range,
        "title": title,
        "hindiTitle": hindi_title,
        "summary": summary,
        "formula": formula,
        "textbookRef": textbook_ref,
        "video": {
            "url": f"/media/video/{lid}.mp4",
            "provider": "remotion",
            "durationSec": 62,
            "subtitles": {
                "devanagariVtt": f"/media/subtitles/{lid}_hi.vtt",
                "romanVtt": f"/media/subtitles/{lid}_ro.vtt",
                "vietnameseVtt": f"/media/subtitles/{lid}_vi.vtt",
            },
            "breakdown": [
                {"label": lbl, "devanagari": dev, "roman": rom, "note": note}
                for (lbl, dev, rom, note) in breakdown
            ],
            "challenge": {
                "prompt": challenge[0],
                "answerHi": challenge[1],
                "answerRo": challenge[2],
                "answerVi": challenge[3],
            },
        },
        "shadowingAudio": {
            "url": f"/media/audio/shadowing/{lid}_shadowing.mp3",
            "timestampsUrl": f"/media/audio/shadowing/{lid}_timestamps.json",
        },
        "concepts": [{"heading": h, "body": b} for (h, b) in concepts],
        "examples": built_examples,
        "exercises": exercises,
    }
    if youtube_id:
        lesson["video"]["youtubeId"] = youtube_id
    if dialogue_data:
        lesson["dialogue"] = dlg(lid, dialogue_data[0], dialogue_data[1], dialogue_data[2])
    return lesson


LESSONS = [
    # =========================================================================
    # PHASE 1: DEVANAGARI & PHONETICS (Days 1-14)
    # =========================================================================
    make_lesson(
        1, 1, "Ngày 1–3",
        "13 Nguyên âm (Swar) & Thanh ngang Shirorekha",
        "स्वर और शिरोरेखा",
        "Làm chủ hệ thống nguyên âm độc lập trong Devanagari, phân biệt trường độ ngắn/dài và quy tắc treo chữ dưới thanh ngang Shirorekha.",
        "अ / आ | इ / ई | उ / ऊ | ए / ऐ | ओ / औ | अं / अः",
        "Rupert Snell — Script & Sound System (tr. 5–8)",
        [
            ("Hệ chữ Abugida & Thanh ngang Shirorekha", "Devanagari viết từ trái sang phải, không phân biệt chữ hoa chữ thường. Các chữ cái không đứng trên dòng kẻ mà treo xuống từ thanh ngang đỉnh đầu (शिरोरेखा — Shirorekha), kéo sau cùng khi hoàn tất thân chữ."),
            ("Đối lập nguyên âm ngắn và nguyên âm dài", "Tiếng Hindi phân biệt chặt chẽ trường độ nguyên âm: अ (a ngắn) vs. आ (ā dài), इ (i ngắn) vs. ई (ī dài), उ (u ngắn) vs. ऊ (ū dài). Đọc sai trường độ sẽ đổi nghĩa hoàn toàn (ví dụ: कम 'ít' khác với काम 'công việc')."),
            ("Nguyên âm thuần ए và ओ (Không trượt âm)", "Khác với tiếng Anh hay trượt 'say' /seɪ/ hay 'go' /goʊ/, các nguyên âm ए /eː/ và ओ /oː/ trong tiếng Hindi luôn là đơn nguyên âm thuần, giữ nguyên khẩu hình từ đầu đến cuối âm tiết."),
        ],
        [
            ("अब आम आओ।", "ab ām āo.", "Bây giờ hãy đến lấy xoài.", "अब (bây giờ) + आम (xoài) + आओ (hãy đến)"),
            ("एक और आदमी आया।", "ek aur ādmī āyā.", "Một người đàn ông nữa đã đến.", "एक (một) + और (nữa) + आदमी (đàn ông) + आया (đã đến)"),
            ("ऊपर आसमान है।", "ūpar āsmān hai.", "Phía trên là bầu trời.", "ऊपर (phía trên) + आसमान (bầu trời) + है (là)"),
            ("इस ओर आइए।", "is or āie.", "Xin mời đi về phía này.", "इस (này) + ओर (hướng) + आइए (xin mời đến)"),
        ],
        [
            ("Ngắn vs. Dài (a / ā)", "अ → आ", "a → ā", "Thêm một nét sổ dọc bên phải để kéo dài gấp đôi trường độ nguyên âm."),
            ("Ngắn vs. Dài (i / ī)", "इ → ई", "i → ī", "Thêm nét móc cong trên thanh ngang để chuyển từ i ngắn sang ī dài."),
            ("Nguyên âm thuần", "ए / ओ", "e / o", "Giữ khẩu hình ổn định, không lướt thành nguyên âm đôi kiểu tiếng Anh."),
        ],
        ("Từ nào dưới đây có nghĩa là 'quả xoài' và bắt đầu bằng nguyên âm dài आ?", "आम", "ām", "Quả xoài (bắt đầu bằng nguyên âm dài आ)."),
        [
            {
                "id": "l1_q1", "type": "mcq", "pedagogySource": "Rupert Snell — Script Foundations",
                "prompt": "Trong hệ chữ Devanagari, thanh ngang Shirorekha (शिरोरेखा) được vẽ vào thời điểm nào?",
                "options": ["Vẽ đầu tiên trước khi viết nét thân chữ", "Vẽ sau cùng để liên kết các ký tự trong một từ", "Chỉ vẽ trên nguyên âm, không vẽ trên phụ âm", "Chỉ dùng ở đầu câu giống chữ viết hoa"],
                "correctAnswer": 1,
                "explanation": "Người viết luôn hoàn thành các nét thân chữ từ trái sang phải rồi mới kéo thanh ngang Shirorekha bên trên."
            },
            {
                "id": "l1_q2", "type": "minimal_pair", "pedagogySource": "Rupert Snell — Vowel Length Drill",
                "prompt": "Nghe âm thanh bản xứ và chọn đúng từ bạn nghe được (phân biệt nguyên âm ngắn अ và dài आ):",
                "audioUrl": "/media/audio/pairs/mp_kaam.mp3",
                "audioPairUrls": ["/media/audio/pairs/mp_kam.mp3", "/media/audio/pairs/mp_kaam.mp3"],
                "options": ["कम (kam — ít)", "काम (kām — công việc)"],
                "correctAnswer": 1,
                "explanation": "Âm आ trong काम (kām) được kéo dài rõ rệt gấp đôi âm ẩn अ trong कम (kam)."
            },
            {
                "id": "l1_q3", "type": "dictation", "pedagogySource": "A Door Into Hindi — Audio Recognition",
                "prompt": "Nghe câu mẫu chuẩn và chọn đúng dòng Devanagari tương ứng:",
                "audioUrl": "/media/audio/examples/l1_ex3_slow.mp3",
                "options": ["ऊपर आसमान है।", "इस ओर आइए।", "अब आम आओ।", "एक और आदमी आया।"],
                "correctAnswer": 0,
                "explanation": "ऊपर आसमान है (ūpar āsmān hai) nghĩa là 'Phía trên là bầu trời'."
            },
            {
                "id": "l1_q4", "type": "fill", "pedagogySource": "Usha Jain — Script Identification",
                "prompt": "Điền nguyên âm độc lập tương ứng với âm dài 'ā' (trong từ ___म = quả xoài):",
                "correctAnswer": "आ", "acceptedAnswers": ["आ"],
                "explanation": "आ là dạng độc lập của nguyên âm dài ā; ghép với म tạo thành आम (ām — xoài)."
            },
            {
                "id": "l1_q5", "type": "scramble", "pedagogySource": "Usha Jain — Word Order Introduction",
                "prompt": "Sắp xếp các từ sau thành câu hoàn chỉnh: 'Phía trên là bầu trời.'",
                "tokens": ["है", "आसमान", "ऊपर"],
                "correctAnswer": "ऊपर आसमान है",
                "explanation": "Động từ 'है' (là) luôn đứng ở vị trí cuối cùng trong câu tiếng Hindi."
            },
        ],
    ),

    make_lesson(
        2, 1, "Ngày 4–6",
        "Dấu phụ nguyên âm (Matras) & Ghép vần cơ bản",
        "मात्राएँ और बारहखड़ी",
        "Nắm vững 11 dấu phụ nguyên âm (Matra) gắn quanh phụ âm (trước, sau, trên, dưới) và giải mã quy luật ghép vần Barakhadi trên phụ âm क.",
        "क का कि की कु कू कृ के कै को कौ",
        "Rupert Snell — Script & Sound System (tr. 7–9)",
        [
            ("Nguyên âm ẩn (Inherent Vowel) trong phụ âm", "Mọi phụ âm Devanagari khi viết trơn như क đều tự động mang theo nguyên âm ngắn अ (đọc là ka, không phải k). Khi gắn một dấu Matra, dấu đó thay thế nguyên âm ẩn này."),
            ("Bẫy thị giác lớn nhất: ि (ngắn) đứng TRƯỚC, ी (dài) đứng SAU", "Dấu ि (i ngắn) luôn viết bên TRÁI phụ âm nhưng lại phát âm SAU phụ âm (कि = ki ngắn). Ngược lại, dấu ी (ī dài) viết bên PHẢI phụ âm (की = kī dài)."),
            ("Ngoại lệ đặc biệt của phụ âm र (ra)", "Khi ghép dấu u ngắn (ु) và ū dài (ू), phụ âm र KHÔNG gắn dấu ở chân mà gắn vào giữa bụng chữ: रु (ru ngắn, không khuyên) và रू (rū dài, có khuyên tròn)."),
        ],
        [
            ("किताब मेज़ पर है।", "kitāb mez par hai.", "Quyển sách ở trên bàn.", "किताब (sách) + मेज़ पर (trên bàn) + है (ở)"),
            ("मेरा कमरा साफ़ है।", "merā kamrā sāf hai.", "Phòng của tôi sạch sẽ.", "मेरा (của tôi) + कमरा (phòng) + साफ़ (sạch) + है (thì)"),
            ("यह पानी मीठा है।", "yah pānī mīṭhā hai.", "Nước này ngọt.", "यह (này) + पानी (nước) + मीठा (ngọt) + है (thì)"),
            ("रुपया यहाँ है।", "rupayā yahā̃ hai.", "Tiền rupee ở đây.", "रुपया (rupee) + यहाँ (ở đây) + है (ở)"),
        ],
        [
            ("Dấu ि (i) vs. ी (ī)", "कि ≠ की", "ki (ngắn) ≠ kī (dài)", "ि đứng trước phụ âm nhưng đọc sau; ी đứng sau và kéo dài."),
            ("Dấu dưới chân (u / ū)", "कु ≠ कू", "ku ≠ kū", "Móc sang trái là u ngắn (ु), móc sang phải là ū dài (ू)."),
            ("Ngoại lệ của र", "रु / रू", "ru / rū", "Dấu nguyên âm u/ū gắn vào bụng chữ र thay vì dưới chân."),
        ],
        ("Khi gắn dấu Matra của nguyên âm ई (ī dài) vào phụ âm क, ta thu được âm tiết nào?", "की", "kī", "Dấu ी đứng bên phải phụ âm क tạo thành की (kī)."),
        [
            {
                "id": "l2_q1", "type": "minimal_pair", "pedagogySource": "Rupert Snell — Matra Contrast",
                "prompt": "Nghe âm thanh và phân biệt dấu ि (ngắn) với dấu ी (dài):",
                "audioUrl": "/media/audio/pairs/mp_din.mp3",
                "audioPairUrls": ["/media/audio/pairs/mp_din.mp3", "/media/audio/pairs/mp_diin.mp3"],
                "options": ["दिन (din — ban ngày)", "दीन (dīn — khiêm nhường/nghèo)"],
                "correctAnswer": 0,
                "explanation": "दिन sử dụng dấu ि đứng trước द nên đọc gọn và ngắn /d̪ɪn/."
            },
            {
                "id": "l2_q2", "type": "mcq", "pedagogySource": "Rupert Snell — Script Watchpoints",
                "prompt": "Cách viết đúng của âm tiết 'ru' (ngắn) trong từ 'rupayā' (đồng rupee) là gì?",
                "options": ["र + ु ở chân chữ", "रु (dấu móc ngắn ở giữa bụng र)", "रू (dấu có khuyên ở giữa bụng र)", "रि"],
                "correctAnswer": 1,
                "explanation": "Phụ âm र gắn dấu u ngắn vào giữa thân thành रु (rupayā = रुपया), còn रू là âm dài (rūp = रूप)."
            },
            {
                "id": "l2_q3", "type": "fill", "pedagogySource": "Usha Jain — Matra Synthesis",
                "prompt": "Ghép phụ âm क với dấu nguyên âm ओ (ो) để tạo giới từ 'ko' (đến/cho):",
                "correctAnswer": "को", "acceptedAnswers": ["को"],
                "explanation": "क + ो = को (ko), một trong năm giới từ sau quan trọng nhất tiếng Hindi."
            },
            {
                "id": "l2_q4", "type": "dictation", "pedagogySource": "A Door Into Hindi — Listening",
                "prompt": "Nghe câu mẫu tốc độ chậm và chọn đúng câu tiếng Hindi:",
                "audioUrl": "/media/audio/examples/l2_ex1_slow.mp3",
                "options": ["किताब मेज़ पर है।", "मेरा कमरा साफ़ है।", "यह पानी मीठा है।", "रुपया यहाँ है।"],
                "correctAnswer": 0,
                "explanation": "किताब (kitāb — quyển sách) có dấu ि đứng trước क."
            },
            {
                "id": "l2_q5", "type": "scramble", "pedagogySource": "Rupert Snell — Clause Assembly",
                "prompt": "Sắp xếp thành câu: 'Nước này ngọt.'",
                "tokens": ["मीठा", "है", "यह", "पानी"],
                "correctAnswer": "यह पानी मीठा है",
                "explanation": "Trật tự chuẩn: Đại từ chỉ định (यह) + Danh từ (पानी) + Tính từ vị ngữ (मीठा) + Động từ (है)."
            },
        ],
    ),

    make_lesson(
        3, 1, "Ngày 7–10",
        "4 nhóm Âm bật hơi (ख, थ, फ, भ) & Âm uốn lưỡi (ट, ड)",
        "महाप्राण और मूर्धन्य व्यंजन",
        "Chinh phục hai trục đối lập ngữ âm sống còn của tiếng Hindi: Bật hơi (Mahaprana) và Uốn lưỡi (Retroflex) theo ma trận 5 hàng cổ điển của Pāṇini.",
        "Răng (त थ द ध न)  vs.  Uốn lưỡi (ट ठ ड ढ ण)",
        "Rupert Snell — Script & Sound System (tr. 6–10), Unit 8.6",
        [
            ("Ma trận 25 phụ âm tắc theo vị trí cấu âm", "Các nhà ngữ âm học Ấn Độ cổ đại sắp xếp 25 phụ âm chính vào 5 hàng từ sâu trong họng ra ngoài môi: Vòm mềm (क), Ngạc cứng (च), Uốn lưỡi (ट), Răng (त), Môi (प)."),
            ("Đối lập Không bật hơi (Alpaprana) vs. Bật hơi (Mahaprana)", "Mỗi hàng có cột 1 & 3 không bật hơi, cột 2 & 4 bật hơi mạnh. Bật hơi hữu thanh (घ, झ, ढ, ध, भ) là đặc trưng không có trong tiếng Việt: dây thanh rung đồng thời xả luồng hơi trầm."),
            ("Đối lập Răng (Dental) vs. Uốn lưỡi (Retroflex)", "Với hàng Răng (त, द), đầu lưỡi chạm sát mặt sau răng cửa trên giống tiếng Việt. Với hàng Uốn lưỡi (ट, ड), đầu lưỡi cong ngược ra sau chạm vòm cứng tạo âm sắc đanh và vang."),
        ],
        [
            ("इधर मत बैठ, उधर बैठ।", "idhar mat baiṭh, udhar baiṭh.", "Đừng ngồi đằng này, hãy ngồi đằng kia.", "Câu luyện kinh điển của Rupert Snell (Unit 5a) đối chiếu răng ध và uốn lưỡi ठ"),
            ("मुझे दाल और फल चाहिए।", "mujhe dāl aur phal cāhie.", "Tôi cần món đậu lăng và trái cây.", "दाल (răng d) + फल (môi bật hơi ph)"),
            ("सात बजे साथ चलें।", "sāt baje sāth calẽ.", "Bảy giờ hãy đi cùng nhau.", "सात (số 7, không hơi) vs. साथ (cùng nhau, bật hơi थ)"),
            ("पेड़ की डाल पर मोती है।", "peṛ kī ḍāl par motī hai.", "Trên cành cây có viên ngọc trai.", "डाल (uốn lưỡi ḍ) + मोती (răng t)"),
        ],
        [
            ("Cặp bật hơi môi", "पल ≠ फल", "pal (khoảnh khắc) ≠ phal (trái cây)", "प hoàn toàn không hơi; फ bật luồng hơi rõ giữa hai môi."),
            ("Cặp Răng vs. Uốn lưỡi", "दाल ≠ डाल", "dāl (đậu lăng) ≠ ḍāl (cành cây)", "द chạm răng trên (mềm); ड cong đầu lưỡi về vòm cứng (cứng)."),
            ("Bật hơi cuối từ", "सात ≠ साथ", "sāt (7) ≠ sāth (cùng với)", "Tiếng Hindi giữ rõ luồng hơi của थ ngay cả ở vị trí cuối từ."),
        ],
        ("Trong hai từ दाल và डाल, từ nào mang phụ âm uốn lưỡi (Retroflex) và có nghĩa là 'cành cây'?", "डाल", "ḍāl", "डाल (ḍāl — cành cây) dùng phụ âm uốn lưỡi ड."),
        [
            {
                "id": "l3_q1", "type": "minimal_pair", "pedagogySource": "Rupert Snell — Minimal Pair Listening",
                "prompt": "Nghe âm thanh và xác định từ chứa âm BẬT HƠI (Mahaprana):",
                "audioUrl": "/media/audio/pairs/mp_phal.mp3",
                "audioPairUrls": ["/media/audio/pairs/mp_pal.mp3", "/media/audio/pairs/mp_phal.mp3"],
                "options": ["पल (pal — khoảnh khắc)", "फल (phal — trái cây)"],
                "correctAnswer": 1,
                "explanation": "फल bắt đầu bằng फ (p hai môi bật hơi mạnh), đối lập với प không bật hơi trong पल."
            },
            {
                "id": "l3_q2", "type": "minimal_pair", "pedagogySource": "Rupert Snell — Dental vs. Retroflex",
                "prompt": "Nghe và phân biệt phụ âm Răng (द) với phụ âm Uốn lưỡi (ड):",
                "audioUrl": "/media/audio/pairs/mp_ddaal.mp3",
                "audioPairUrls": ["/media/audio/pairs/mp_daal.mp3", "/media/audio/pairs/mp_ddaal.mp3"],
                "options": ["दाल (dāl — đậu lăng)", "डाल (ḍāl — cành cây)"],
                "correctAnswer": 1,
                "explanation": "डाल có âm sắc cứng và sâu do đầu lưỡi uốn ngược chạm vòm cứng."
            },
            {
                "id": "l3_q3", "type": "mcq", "pedagogySource": "Usha Jain — Phonetic Matrix",
                "prompt": "Cặp chữ cái nào sau đây ĐỀU thuộc hàng Uốn lưỡi (Retroflex)?",
                "options": ["त, थ", "ट, ठ", "प, फ", "च, छ"],
                "correctAnswer": 1,
                "explanation": "Hàng Uốn lưỡi đầy đủ gồm 5 chữ: ट (ṭa), ठ (ṭha), ड (ḍa), ढ (ḍha), ण (ṇa)."
            },
            {
                "id": "l3_q4", "type": "dictation", "pedagogySource": "Rupert Snell — Unit 5a Phonetic Sentence",
                "prompt": "Nghe câu luyện phát âm răng/uốn lưỡi kinh điển và chọn đáp án đúng:",
                "audioUrl": "/media/audio/examples/l3_ex1_slow.mp3",
                "options": ["इधर मत बैठ, उधर बैठ।", "सात बजे साथ चलें।", "मुझे दाल और फल चाहिए।", "पेड़ की डाल पर मोती है।"],
                "correctAnswer": 0,
                "explanation": "इधर (răng ध) và बैठ (uốn lưỡi ठ) rèn phản xạ chuyển vị trí lưỡi liên tục."
            },
            {
                "id": "l3_q5", "type": "transform", "pedagogySource": "Phonetic Substitution Drill",
                "prompt": "Chuyển đổi âm không bật hơi thành âm bật hơi tương ứng để biến 'सात' (số 7) thành từ 'cùng với':",
                "sourceSentence": "सात (sāt — số bảy)",
                "sourceRoman": "Thay त bằng थ bật hơi",
                "correctAnswer": "साथ", "acceptedAnswers": ["साथ"],
                "explanation": "Thay त (không hơi) bằng थ (bật hơi) tạo thành साथ (sāth — cùng với)."
            },
        ],
    ),

    make_lesson(
        4, 1, "Ngày 11–14",
        "Quy tắc lược Schwa cuối từ & Dấu Nukta (क़, फ़, ज़)",
        "अकारांत लोप और नुक़्ता",
        "Đọc trôi chảy từ đa âm tiết như người bản xứ nhờ quy tắc lược nguyên âm ẩn Schwa và nhận diện 7 phụ âm có dấu chấm Nukta vay mượn Ba Tư – Ả Rập.",
        "कमरा → kamrā (KHÔNG đọc kamarā) | ज़ / फ़ / क़",
        "Rupert Snell — Script & Sound System (tr. 8, 16)",
        [
            ("Quy tắc lược Schwa (अ) cuối từ", "Trong tiếng Hindi hiện đại (khác với tiếng Sanskrit cổ), nguyên âm ẩn अ ở phụ âm cuối cùng của một từ bị lược bỏ hoàn toàn: राम đọc là rām (không phải rāma), किताब đọc là kitāb."),
            ("Quy tắc lược Schwa giữa từ (Từ 3–4 âm tiết)", "Nếu âm tiết thứ 2 mang nguyên âm ẩn अ và âm tiết thứ 3 có một dấu Matra dài (hoặc theo sau bởi âm tiết thứ 4), âm अ ở giữa thường bị lược: कमरा đọc kamrā, लड़की đọc laṛkī, जानवर đọc jānvar."),
            ("Dấu chấm Nukta (़) dưới chân phụ âm", "Dấu chấm nhỏ dưới chân 5 phụ âm (क़, ख़, ग़, ज़, फ़) dùng để ghi các âm vay mượn Ba Tư – Ả Rập – Anh (/q, x, ɣ, z, f/), còn ड़ và ढ़ ghi hai âm vỗ uốn lưỡi thuần Hindi."),
        ],
        [
            ("यह बाज़ार बहुत साफ़ है।", "yah bāzār bahut sāf hai.", "Khu chợ này rất sạch sẽ.", "बाज़ार (ज़ = z) + साफ़ (फ़ = f)"),
            ("ख़बर बिलकुल सही है।", "ḵẖabar bilkul sahī hai.", "Tin tức hoàn toàn chính xác.", "ख़बर (ख़ = kh xát) + सही (đúng)"),
            ("मेरा कमरा और किताब यहाँ हैं।", "merā kamrā aur kitāb yahā̃ haĩ.", "Phòng của tôi và sách ở đây.", "कमरा (lược schwa giữa: kam-rā) + किताब (lược schwa cuối)"),
            ("ज़रूर, मैं हिंदी पढ़ता हूँ।", "zarūr, maĩ hindī paṛhtā hū̃.", "Chắc chắn rồi, tôi học tiếng Hindi.", "ज़रूर (ज़ = z) + पढ़ता (ढ़ = ṛh vỗ uốn lưỡi)"),
        ],
        [
            ("Lược Schwa cuối từ", "किताब → kitāb", "ki-tā-b(a) → ki-tāb", "Bỏ hoàn toàn âm -a cuối sau phụ âm ब."),
            ("Lược Schwa giữa từ", "कमरा → kamrā", "ka-m(a)-rā → kam-rā", "Âm tiết 3 có Matra ा nên lược âm ẩn ở म."),
            ("Dấu Nukta (़)", "ज़ / फ़ / ड़", "z / f / ṛ", "बाज़ार (bāzār), साफ़ (sāf), बड़ा (baṛā)."),
        ],
        ("Từ कमरा (căn phòng) được người bản xứ Hindi phát âm chuẩn là gì?", "कमरा", "kamrā", "Lược nguyên âm ẩn ở âm tiết thứ hai म, đọc gọn thành 2 âm tiết: kam-rā."),
        [
            {
                "id": "l4_q1", "type": "mcq", "pedagogySource": "Rupert Snell — Pronunciation Watchpoint 4",
                "prompt": "Theo quy tắc lược Schwa tiếng Hindi, từ 'जानवर' (động vật) được phát âm thế nào?",
                "options": ["jā-na-va-ra", "jān-var", "ja-na-vār", "jā-na-vr"],
                "correctAnswer": 1,
                "explanation": "Lược âm ẩn ở âm tiết thứ 2 (न) và âm tiết cuối (र) tạo thành 2 âm tiết gọn: jān-var."
            },
            {
                "id": "l4_q2", "type": "minimal_pair", "pedagogySource": "Rupert Snell — Nukta Contrast",
                "prompt": "Nghe âm thanh và phân biệt ज (/dʒ/) với ज़ (/z/ có dấu Nukta):",
                "audioUrl": "/media/audio/pairs/mp_saza.mp3",
                "audioPairUrls": ["/media/audio/pairs/mp_saja.mp3", "/media/audio/pairs/mp_saza.mp3"],
                "options": ["सजा (sajā — được trang trí)", "सज़ा (sazā — hình phạt)"],
                "correctAnswer": 1,
                "explanation": "Dấu chấm Nukta biến ज thành ज़ (/z/), tạo thành từ सज़ा (hình phạt)."
            },
            {
                "id": "l4_q3", "type": "fill", "pedagogySource": "Script & Nukta Drill",
                "prompt": "Điền từ 'chắc chắn' (zarūr — chú ý dấu Nukta dưới ज) vào chỗ trống: ___ , मैं आऊँगा।",
                "correctAnswer": "ज़रूर", "acceptedAnswers": ["ज़रूर", "जरूर"],
                "explanation": "ज़रूर (zarūr) bắt đầu bằng ज़ (Nukta) và kết hợp र + ू = रू."
            },
            {
                "id": "l4_q4", "type": "dictation", "pedagogySource": "A Door Into Hindi — Street Sign Reading",
                "prompt": "Nghe câu có 2 từ mang dấu Nukta (ज़ và फ़) và chọn đáp án đúng:",
                "audioUrl": "/media/audio/examples/l4_ex1_slow.mp3",
                "options": ["यह बाज़ार बहुत साफ़ है।", "ख़बर बिलकुल सही है।", "मेरा कमरा और किताब यहाँ हैं।", "ज़रूर, मैं हिंदी पढ़ता हूँ।"],
                "correctAnswer": 0,
                "explanation": "बाज़ार (bāzār — khu chợ) và साफ़ (sāf — sạch sẽ) là hai từ Nukta cực kỳ thông dụng."
            },
            {
                "id": "l4_q5", "type": "scramble", "pedagogySource": "Usha Jain — SOV Practice",
                "prompt": "Sắp xếp thành câu: 'Khu chợ này rất sạch sẽ.'",
                "tokens": ["साफ़", "यह", "है", "बाज़ार", "बहुत"],
                "correctAnswer": "यह बाज़ार बहुत साफ़ है",
                "explanation": "यह बाज़ार (chủ ngữ) + बहुत साफ़ (vị ngữ tính từ) + है (động từ)."
            },
        ],
    ),

    # =========================================================================
    # PHASE 2: CONJUNCTS, SOV & NOMINAL SYSTEM (Days 15-30)
    # =========================================================================
    make_lesson(
        5, 2, "Ngày 15–18",
        "Phụ âm ghép (Samyuktakshar) & Dấu Halant (्)",
        "संयुक्ताक्षर और हलंत",
        "Giải mã cấu trúc phụ âm ghép khi không có nguyên âm xen giữa, nhận diện 4 hình thái của र (Reph, Rakar) và các tổ hợp đặc biệt क्ष, त्र, ज्ञ.",
        "प् + र = प्र | र् + म = र्म | स् + त = स्त | क् + ष = क्ष",
        "Rupert Snell — Script & Sound System (tr. 11–14)",
        [
            ("Dấu Halant (्) & Dạng nửa chữ (Half-form)", "Dấu chéo nhỏ Halant (्) dưới chân phụ âm xóa bỏ nguyên âm ẩn अ (क् = k). Khi ghép với phụ âm sau, phần lớn phụ âm có nét sổ dọc sẽ bỏ nét sổ dọc để tạo dạng nửa chữ: स् + त = स्त (trong नमस्ते)."),
            ("Phụ âm र (ra) biến hình trong tổ hợp", "Khi र đứng TRƯỚC phụ âm khác, nó bay lên đỉnh thành dấu móc Reph (र् + म = र्म trong धर्म — đọc r trước m!). Khi र đứng SAU phụ âm khác, nó biến thành gạch chéo dưới thân Rakar (प् + र = प्र trong प्रताप, hoặc dấu ^ dưới phụ âm tròn như ट्र trong ट्रेन)."),
            ("Bốn tổ hợp đặc biệt cần ghi nhớ riêng", "क्ष (क्+ष = kṣa), त्र (त्+र = tra), ज्ञ (ज्+ञ = gya), và श्र (श्+र = śra) có hình dạng riêng không giống hai chữ cấu thành."),
        ],
        [
            ("नमस्ते, मेरा नाम प्रताप है।", "namaste, merā nām pratāp hai.", "Xin chào, tên tôi là Pratap.", "स्त (s+t) trong नमस्ते + प्र (p+r) trong प्रताप"),
            ("वह मेरा अच्छा मित्र है।", "vah merā acchā mitr hai.", "Anh ấy là người bạn tốt của tôi.", "च्छ (c+ch) trong अच्छा + त्र (t+r) trong मित्र"),
            ("यह दिल्ली की ट्रेन है।", "yah dillī kī ṭren hai.", "Đây là chuyến tàu của Delhi.", "ल्ल (l+l kép) + ट्र (ṭ+r)"),
            ("हिन्दी भाषा का अभ्यास ज़रूरी है।", "hindī bhāṣā kā abhyās zarūrī hai.", "Việc thực hành tiếng Hindi là rất cần thiết.", "न्द (n+d) + भ्य (bh+y)"),
        ],
        [
            ("Nửa chữ (Bỏ sổ dọc)", "स् + त → स्त", "s + t → sta", "नमस्ते (namaste), दोस्त (dost — bạn bè)."),
            ("Reph (र đứng trước)", "र् + म → र्म", "r + m → rma", "Móc trên đầu đọc TRƯỚC phụ âm mang nó: धर्म (dharm), शर्मा (śarmā)."),
            ("Rakar (र đứng sau)", "प् + र → प्र", "p + r → pra", "Gạch chéo gắn chân đọc SAU phụ âm: प्रताप (pratāp), प्रश्न (praśn)."),
        ],
        ("Trong từ शर्मा (họ Sharma), dấu móc Reph (र्) trên đỉnh chữ मा được đọc vào vị trí nào?", "शर्मा", "śarmā", "Đọc TRƯỚC âm tiết मा → śar-mā (KHÔNG phải śam-rā)."),
        [
            {
                "id": "l5_q1", "type": "mcq", "pedagogySource": "Rupert Snell — Conjuncts (p. 11)",
                "prompt": "Trong từ 'धर्म' (dharm — đạo lý), dấu móc trên đỉnh chữ म biểu thị thứ tự phát âm nào?",
                "options": ["m trước rồi đến r (dhamr)", "r trước rồi đến m (dharm)", "âm mũi anunasika", "âm i dài"],
                "correctAnswer": 1,
                "explanation": "Dấu Reph (र्) luôn đứng trên đỉnh phụ âm mà nó phát âm TRƯỚC (र् + म = rm → dharm)."
            },
            {
                "id": "l5_q2", "type": "minimal_pair", "pedagogySource": "Rupert Snell — Geminate Consonants",
                "prompt": "Nghe âm thanh và phân biệt phụ âm đơn च với phụ âm kép च्च:",
                "audioUrl": "/media/audio/pairs/mp_bacca.mp3",
                "audioPairUrls": ["/media/audio/pairs/mp_baca.mp3", "/media/audio/pairs/mp_bacca.mp3"],
                "options": ["बचा (bacā — còn lại/được cứu)", "बच्चा (baccā — đứa trẻ)"],
                "correctAnswer": 1,
                "explanation": "Trong बच्चा, phụ âm kép च्च được giữ nén 1 nhịp ngắn trước khi bật ra."
            },
            {
                "id": "l5_q3", "type": "fill", "pedagogySource": "Conjunct Construction Drill",
                "prompt": "Ghép त् + र thành phụ âm ghép đặc biệt để hoàn thành từ 'bạn bè' (मि___ = mitr):",
                "correctAnswer": "त्र", "acceptedAnswers": ["त्र", "मित्र"],
                "explanation": "त् + र tạo thành ký tự ghép त्र (tra), cho ra từ मित्र (mitr — bạn)."
            },
            {
                "id": "l5_q4", "type": "dictation", "pedagogySource": "A Door Into Hindi — Conjunct Listening",
                "prompt": "Nghe câu giới thiệu và chọn đúng câu Devanagari:",
                "audioUrl": "/media/audio/examples/l5_ex1_slow.mp3",
                "options": ["नमस्ते, मेरा नाम प्रताप है।", "वह मेरा अच्छा मित्र है।", "यह दिल्ली की ट्रेन है।", "हिन्दी भाषा का अभ्यास ज़रूरी है।"],
                "correctAnswer": 0,
                "explanation": "Chú ý tổ hợp स्त trong नमस्ते và प्र trong प्रताप."
            },
            {
                "id": "l5_q5", "type": "scramble", "pedagogySource": "Usha Jain — Sentence Assembly",
                "prompt": "Sắp xếp thành câu: 'Anh ấy là người bạn tốt của tôi.'",
                "tokens": ["मित्र", "मेरा", "है", "वह", "अच्छा"],
                "correctAnswer": "वह मेरा अच्छा मित्र है",
                "explanation": "वह (chủ ngữ) + मेरा अच्छा मित्र (cụm danh từ vị ngữ) + है (động từ)."
            },
        ],
        (
            "Gặp gỡ lần đầu tại ga Delhi",
            "Pratap (nam) gặp thầy giáo Sharma (nữ trợ giảng) tại sân ga.",
            [
                ("Pratap", "male", "नमस्ते जी, मेरा नाम प्रताप है।", "namaste jī, merā nām pratāp hai.", "Xin chào, tên tôi là Pratap."),
                ("Kamala", "female", "नमस्ते प्रताप! क्या यह दिल्ली की ट्रेन है?", "namaste pratāp! kyā yah dillī kī ṭren hai?", "Chào Pratap! Đây có phải là chuyến tàu đi Delhi không?"),
                ("Pratap", "male", "जी हाँ, यह मेरी पहली यात्रा है।", "jī hā̃, yah merī pahlī yātrā hai.", "Vâng đúng vậy, đây là chuyến đi đầu tiên của tôi."),
                ("Kamala", "female", "बहुत अच्छा! आपका स्वागत है।", "bahut acchā! āpkā svāgat hai.", "Tuyệt lắm! Chào mừng anh đến đây."),
            ],
        ),
    ),

    make_lesson(
        6, 2, "Ngày 19–22",
        "Trật tự câu SOV & Động từ होना (हूँ, है, हो, हैं)",
        "वाक्य क्रम (SOV) और होना क्रिया",
        "Thiết lập tư duy cú pháp Chủ ngữ – Tân ngữ – Động từ (SOV) và chia chính xác động từ 'là/ở' होना ở thì hiện tại cho toàn bộ đại từ nhân xưng.",
        "मैं ... हूँ | तू / यह / वह ... है | तुम ... हो | हम / आप / ये / वे ... हैं",
        "Rupert Snell — Unit 1.1 & 1.5 (tr. 21, 25–26)",
        [
            ("Trục cú pháp SOV tuyệt đối", "Tiếng Việt dùng SVO ('Tôi học tiếng Hindi'), còn tiếng Hindi dùng SOV ('Tôi tiếng Hindi học' — मैं हिन्दी सीखता हूँ). Động từ chính và trợ động từ luôn chốt ở cuối câu."),
            ("4 dạng hiện tại của động từ होना (là / ở)", "मैं đi với हूँ (hū̃); ngôi số ít तू/यह/वह đi với है (hai); ngôi thân mật तुम đi với हो (ho); tất cả số nhiều và ngôi kính trọng हम/आप/ये/वे đi với हैं (haĩ — có chấm mũi ं)."),
            ("Phủ định với नहीं & Vị trí nhấn mạnh", "Từ phủ định नहीं (nahī̃) luôn đặt NGAY TRƯỚC động từ cuối câu (मैं अंग्रेज़ नहीं हूँ). Trong câu phủ định ở khẩu ngữ, động từ हूँ/है đôi khi có thể lược bỏ nếu ngữ cảnh đã rõ."),
        ],
        [
            ("मैं विद्यार्थी हूँ।", "maĩ vidyārthī hū̃.", "Tôi là sinh viên.", "मैं (tôi) + विद्यार्थी (sinh viên) + हूँ (là)"),
            ("क्या वह गाड़ी जापानी है?", "kyā vah gāṛī jāpānī hai?", "Chiếc xe kia có phải của Nhật không?", "क्या (nghi vấn) + वह गाड़ी (xe kia) + जापानी (Nhật) + है (là)"),
            ("हम लोग वियतनाम से हैं।", "ham log viyatnām se haĩ.", "Chúng tôi đến từ Việt Nam.", "हम लोग (chúng tôi) + वियतनाम से (từ Việt Nam) + हैं (là)"),
            ("वह आदमी अंग्रेज़ नहीं है।", "vah ādmī ãgrez nahī̃ hai.", "Người đàn ông kia không phải người Anh.", "वह आदमी (người đó) + अंग्रेज़ (người Anh) + नहीं है (không phải)"),
        ],
        [
            ("So sánh SVO vs. SOV", "मैं विद्यार्थी हूँ।", "maĩ vidyārthī hū̃", "Tôi [Chủ] + sinh viên [Bổ ngữ] + là [Động từ cuối]."),
            ("Chia होना", "हूँ / है / हो / हैं", "hū̃ / hai / ho / haĩ", "Phân biệt chặt chẽ है (số ít) và हैं (số nhiều / kính trọng)."),
            ("Vị trí नहीं", "अंग्रेज़ नहीं है", "ãgrez nahī̃ hai", "नहीं đứng ngay trước động từ होना."),
        ],
        ("Điền đúng dạng của động từ होना: 'हम लोग छात्र ___।' (Chúng tôi là sinh viên.)", "हम लोग छात्र हैं।", "ham log chātr haĩ.", "Chủ ngữ số nhiều हम लोग luôn đi với हैं (haĩ)."),
        [
            {
                "id": "l6_q1", "type": "fill", "pedagogySource": "Rupert Snell — Exercise 1a (Copula Drill)",
                "prompt": "Điền đúng dạng होना (हूँ, है, हो, हैं): 'क्या आप कमला जी ___ ?'",
                "correctAnswer": "हैं", "acceptedAnswers": ["हैं"],
                "explanation": "Đại từ kính trọng आप luôn chia theo ngôi số nhiều → हैं (haĩ)."
            },
            {
                "id": "l6_q2", "type": "fill", "pedagogySource": "Rupert Snell — Exercise 1a (Copula Drill)",
                "prompt": "Điền đúng dạng होना: 'मैं जर्मन नहीं ___ , वियतनामी हूँ।'",
                "correctAnswer": "हूँ", "acceptedAnswers": ["हूँ"],
                "explanation": "Đại từ ngôi thứ nhất số ít मैं luôn đi với हूँ (hū̃)."
            },
            {
                "id": "l6_q3", "type": "transform", "pedagogySource": "Usha Jain — Affirmative to Negative",
                "prompt": "Chuyển câu khẳng định sau sang câu phủ định (thêm नहीं vào đúng vị trí):",
                "sourceSentence": "यह कमरा बड़ा है।",
                "sourceRoman": "yah kamrā baṛā hai. (Căn phòng này to.)",
                "correctAnswer": "यह कमरा बड़ा नहीं है।", "acceptedAnswers": ["यह कमरा बड़ा नहीं है।", "यह कमरा बड़ा नहीं है"],
                "explanation": "Đặt नहीं ngay trước động từ cuối câu है: यह कमरा बड़ा नहीं है।"
            },
            {
                "id": "l6_q4", "type": "scramble", "pedagogySource": "Rupert Snell — Word Order 1.5",
                "prompt": "Sắp xếp thành câu chuẩn SOV: 'Chúng tôi đến từ Việt Nam.'",
                "tokens": ["हैं", "से", "वियतनाम", "हम लोग"],
                "correctAnswer": "हम लोग वियतनाम से हैं",
                "explanation": "Trong tiếng Hindi, giới từ से (từ) đứng SAU danh từ (वियतनाम से), động từ हैं đứng cuối."
            },
            {
                "id": "l6_q5", "type": "dictation", "pedagogySource": "Audio Comprehension",
                "prompt": "Nghe câu hỏi và chọn đúng câu Devanagari:",
                "audioUrl": "/media/audio/examples/l6_ex2_slow.mp3",
                "options": ["क्या वह गाड़ी जापानी है?", "मैं विद्यार्थी हूँ।", "हम लोग वियतनाम से हैं।", "वह आदमी अंग्रेज़ नहीं है।"],
                "correctAnswer": 0,
                "explanation": "क्या đứng đầu câu biến câu trần thuật thành câu hỏi Có/Không."
            },
        ],
        (
            "Chào hỏi tại nhà gia đình Kumar",
            "Phỏng theo Dialogue 1a (Rupert Snell): Pratap gặp bà Kamala ở Delhi.",
            [
                ("Pratap", "male", "नमस्ते। मैं प्रताप हूँ। क्या आप कमला जी हैं?", "namaste. maĩ pratāp hū̃. kyā āp kamalā jī haĩ?", "Xin chào. Tôi là Pratap. Cô có phải là cô Kamala không?"),
                ("Kamala", "female", "जी हाँ, मैं कमला हूँ। नमस्ते। यह लड़का राज है।", "jī hā̃, maĩ kamalā hū̃. namaste. yah laṛkā rāj hai.", "Vâng đúng rồi, tôi là Kamala. Xin chào. Cậu bé này là Raj."),
                ("Pratap", "male", "नमस्ते राज। क्या तुम ठीक हो?", "namaste rāj. kyā tum ṭhīk ho?", "Chào Raj. Em có khỏe không?"),
                ("Kamala", "female", "वह बिलकुल ठीक है। क्या आप अंग्रेज़ हैं?", "vah bilkul ṭhīk hai. kyā āp ãgrez haĩ?", "Nó hoàn toàn khỏe. Anh có phải người Anh không?"),
                ("Pratap", "male", "जी नहीं, मैं अंग्रेज़ नहीं हूँ, वियतनामी हूँ।", "jī nahī̃, maĩ ãgrez nahī̃ hū̃, viyatnāmī hū̃.", "Dạ không, tôi không phải người Anh, tôi là người Việt Nam."),
            ],
        ),
    ),

    make_lesson(
        7, 2, "Ngày 23–26",
        "3 cấp độ lịch sự (तू/तुम/आप) & Câu hỏi với क्या",
        "आदर सूचक सर्वनाम और प्रश्नवाचक वाक्य",
        "Ứng xử chuẩn mực theo hệ thống kính ngữ 3 tầng của xã hội Ấn Độ và đặt câu hỏi Có/Không lẫn câu hỏi có từ để hỏi (k-words: क्या, कौन, कहाँ, कैसा).",
        "तू + है (cực thân) | तुम + हो (thân mật) | आप + हैं (kính trọng)",
        "Rupert Snell — Unit 1.1, 1.2 & 2.1 (tr. 21–22, 31)",
        [
            ("3 tầng đại từ ngôi thứ hai (Honorifics)", "आप (āp + हैं): trang trọng, dùng với người lạ, người lớn tuổi, đồng nghiệp — quy tắc vàng là 'khi phân vân, luôn dùng आप'. तुम (tum + हो): thân mật với bạn bè cùng trang lứa hoặc trẻ em. तू (tū + है): cực kỳ thân thiết (mẹ con, cầu nguyện) — dùng sai ngữ cảnh sẽ bị coi là thất lễ."),
            ("Hai vai trò hoàn toàn khác nhau của từ क्या", "1) Đứng ĐẦU câu để tạo câu hỏi Có/Không (không dịch là 'cái gì'): क्या तुम ठीक हो? (Cậu ổn chứ?). 2) Đứng TRƯỚC ĐỘNG TỪ (vị trí bổ ngữ) mang nghĩa 'cái gì': यह क्या है? (Đây là cái gì?)."),
            ("Nhóm từ để hỏi bắt đầu bằng क (Interrogatives)", "Mọi từ nghi vấn trong tiếng Hindi đều bắt đầu bằng क: क्या (cái gì), कौन (ai), कहाँ (ở đâu), कब (khi nào), क्यों (tại sao), कैसा/कैसी/कैसे (như thế nào), कितना/कितनी/कितने (bao nhiêu)."),
        ],
        [
            ("आप कैसे हैं? — मैं ठीक हूँ, शुक्रिया।", "āp kaise haĩ? — maĩ ṭhīk hū̃, śukriyā.", "Ngài có khỏe không? — Tôi khỏe, cảm ơn.", "आप (ngài) + कैसे (như thế nào) + हैं (là)"),
            ("तुम कौन हो और कहाँ से हो?", "tum kaun ho aur kahā̃ se ho?", "Cậu là ai và đến từ đâu?", "कौन (ai) + कहाँ से (từ đâu) + हो (chia theo तुम)"),
            ("आज मौसम कैसा है?", "āj mausam kaisā hai?", "Thời tiết hôm nay thế nào?", "आज (hôm nay) + मौसम (thời tiết [m.]) + कैसा (thế nào)"),
            ("यहाँ कितने विद्यार्थी हैं?", "yahā̃ kitne vidyārthī haĩ?", "Ở đây có bao nhiêu sinh viên?", "कितने (bao nhiêu [số nhiều đực]) + विद्यार्थी (sinh viên)"),
        ],
        [
            ("Thang kính ngữ", "तू → तुम → आप", "tū hai → tum ho → āp haĩ", "Động từ và tính từ phải tương hợp đúng bậc lịch sự."),
            ("Vị trí của क्या", "क्या यह घर है? ≠ यह क्या है?", "Có/Không ≠ Cái gì?", "Đầu câu = câu hỏi Có/Không; trước động từ = 'cái gì'."),
            ("Bộ từ hỏi chữ क", "कौन / कहाँ / क्यों", "kaun / kahā̃ / kyõ", "Giữ nguyên vị trí từ bị hỏi ngay trước động từ (không đảo ngữ như tiếng Anh)."),
        ],
        ("Đặt câu hỏi bằng Hindi: 'Quyển sách này thế nào?' (biết किताब là danh từ giống cái).", "यह किताब कैसी है?", "yah kitāb kaisī hai?", "कैसा biến thành कैसी để hợp giống cái với किताब."),
        [
            {
                "id": "l7_q1", "type": "mcq", "pedagogySource": "Rupert Snell — Unit 2.1 (Two roles of kyā)",
                "prompt": "Câu nào sau đây có nghĩa là 'Đây là cái gì?' chứ KHÔNG phải 'Đây có phải là... không?'",
                "options": ["क्या यह किताब है?", "यह क्या है?", "क्या आप ठीक हैं?", "क्या मौसम अच्छा है?"],
                "correctAnswer": 1,
                "explanation": "Khi क्या nằm ngay trước động từ (यह क्या है?), nó là đại từ nghi vấn mang nghĩa 'cái gì'."
            },
            {
                "id": "l7_q2", "type": "transform", "pedagogySource": "Rupert Snell — Honorific Register Shift",
                "prompt": "Chuyển câu hỏi thân mật (तुम) sau sang cấp độ lịch sự kính trọng (आप):",
                "sourceSentence": "तुम कैसे हो?",
                "sourceRoman": "tum kaise ho? (Cậu khỏe không?)",
                "correctAnswer": "आप कैसे हैं?", "acceptedAnswers": ["आप कैसे हैं?", "आप कैसे हैं"],
                "explanation": "Thay तुम bằng आप và đổi động từ हो thành हैं (hợp số nhiều kính trọng)."
            },
            {
                "id": "l7_q3", "type": "fill", "pedagogySource": "Usha Jain — Interrogative Agreement",
                "prompt": "Điền từ để hỏi thích hợp (कहाँ / कौन / क्यों): 'शर्मा जी ___ हैं?' (Thầy Sharma là ai?)",
                "correctAnswer": "कौन", "acceptedAnswers": ["कौन"],
                "explanation": "कौन (kaun) có nghĩa là 'ai', đặt ngay trước động từ हैं."
            },
            {
                "id": "l7_q4", "type": "dictation", "pedagogySource": "Dialogue Listening",
                "prompt": "Nghe câu hỏi về thời tiết và chọn đáp án đúng:",
                "audioUrl": "/media/audio/examples/l7_ex3_slow.mp3",
                "options": ["आज मौसम कैसा है?", "आप कैसे हैं?", "तुम कौन हो?", "यहाँ कितने विद्यार्थी हैं?"],
                "correctAnswer": 0,
                "explanation": "मौसम (mausam — thời tiết) là nguồn gốc từ 'monsoon' trong tiếng Anh."
            },
            {
                "id": "l7_q5", "type": "scramble", "pedagogySource": "Rupert Snell — Interrogative Word Order",
                "prompt": "Sắp xếp thành câu hỏi: 'Ở đây có bao nhiêu sinh viên?'",
                "tokens": ["हैं", "विद्यार्थी", "कितने", "यहाँ"],
                "correctAnswer": "यहाँ कितने विद्यार्थी हैं",
                "explanation": "यहाँ (ở đây) + कितने विद्यार्थी (bao nhiêu sinh viên) + हैं."
            },
        ],
        (
            "Trong văn phòng thầy giáo Hindi",
            "Phỏng theo Dialogue 2a (Rupert Snell): Hỏi thăm lớp học và sách giáo trình.",
            [
                ("Pratap", "male", "अध्यापक जी, यहाँ कितने विद्यार्थी हैं?", "adhyāpak jī, yahā̃ kitne vidyārthī haĩ?", "Thưa thầy, ở đây có bao nhiêu sinh viên ạ?"),
                ("Meera", "female", "अभी चौदह हैं — नौ लड़कियाँ और पाँच लड़के।", "abhī caudah haĩ — nau laṛkiyā̃ aur pā̃c laṛke.", "Hiện có mười bốn người — chín nữ và năm nam."),
                ("Pratap", "male", "यह हिन्दी की किताब कैसी है? क्या यह अच्छी है?", "yah hindī kī kitāb kaisī hai? kyā yah acchī hai?", "Quyển sách tiếng Hindi này thế nào ạ? Nó có hay không?"),
                ("Meera", "female", "हाँ, बहुत अच्छी है और काफ़ी सस्ती भी है।", "hā̃, bahut acchī hai aur kāfī sastī bhī hai.", "Có chứ, rất hay và cũng khá rẻ nữa."),
            ],
        ),
    ),

    make_lesson(
        8, 2, "Ngày 27–30",
        "Giống đực/cái (Pulling/Striling), Số nhiều & Tính từ",
        "लिंग, वचन और विशेषण",
        "Nắm vững quy luật biến hình 4 kiểu danh từ (Đực loại 1/2, Cái loại 1/2) và quy tắc hòa hợp giống – số bắt buộc của tính từ đuôi -आ.",
        "बड़ा लड़का → बड़े लड़के | बड़ी लड़की → बड़ी लड़कियाँ",
        "Rupert Snell — Unit 1.3, 1.4 & 2.2 (tr. 23–25, 31–32)",
        [
            ("Hai giống ngữ pháp bắt buộc (Pulling [m.] & Striling [f.])", "Mọi danh từ Hindi (kể cả đồ vật) đều là Giống đực hoặc Giống cái. Mẹo đoán 80%: kết thúc bằng -आ thường là giống đực (लड़का, कमरा; trừ từ Sanskrit như भाषा, माता); kết thúc bằng -ई thường là giống cái (लड़की, कुर्सी; trừ nước पानी, đàn ông आदमी)."),
            ("4 quy tắc lập số nhiều (Direct Plural)", "Đực loại 1 (đuôi -आ): đổi thành -ए (कमरा → कमरे). Đực loại 2 (đuôi khác): GIỮ NGUYÊN (मकान → मकान). Cái loại 1 (đuôi -ई/-इ): đổi thành -इयाँ (लड़की → लड़कियाँ). Cái loại 2 (đuôi khác): thêm -एँ (मेज़ → मेज़ें)."),
            ("Tính từ biến hình (-आ/-ए/-ई) vs. bất biến", "Tính từ đuôi -आ (बड़ा, अच्छा, छोटा, नया) đổi theo danh từ: -आ (đực ít), -ए (đực nhiều), -ई (cái ít & nhiều). Các tính từ đuôi khác (साफ़, लाल, सुन्दर, ख़ाली) KHÔNG bao giờ biến đổi."),
        ],
        [
            ("यह कमरा बहुत बड़ा है, दूसरे कमरे छोटे हैं।", "yah kamrā bahut baṛā hai, dūsre kamre choṭe haĩ.", "Căn phòng này rất to, các phòng khác nhỏ.", "कमरा [m.sg] + बड़ा | कमरे [m.pl] + छोटे"),
            ("यहाँ एक मेज़ और दो कुर्सियाँ हैं।", "yahā̃ ek mez aur do kursiyā̃ haĩ.", "Ở đây có một cái bàn và hai cái ghế.", "मेज़ [f.sg] | कुर्सी → कुर्सियाँ [f.pl]"),
            ("वे किताबें सस्ती और अच्छी हैं।", "ve kitābẽ sastī aur acchī haĩ.", "Những quyển sách kia rẻ và hay.", "किताब [f.] → किताबें [f.pl] + सस्ती/अच्छी"),
            ("दोनों मकान साफ़ और हवादार हैं।", "donõ makān sāf aur havādār haĩ.", "Cả hai ngôi nhà đều sạch và thoáng mát.", "मकान [m. loại 2 bất biến] + साफ़ [tính từ bất biến]"),
        ],
        [
            ("Đực loại 1 (-ā → -e)", "बड़ा कमरा → बड़े कमरे", "baṛā kamrā → baṛe kamre", "Cả tính từ và danh từ đều đổi đuôi -आ sang -ए."),
            ("Cái loại 1 (-ī → -iyā̃)", "छोटी लड़की → छोटी लड़कियाँ", "choṭī laṛkī → choṭī laṛkiyā̃", "Lưu ý nguyên âm дли ी rút ngắn thành ि trước याँ."),
            ("Cái loại 2 (+ -ẽ)", "पुरानी मेज़ → पुरानी मेज़ें", "purānī mez → purānī mezẽ", "Danh từ cái không kết thúc bằng -ī thêm -एँ (े + ं)."),
        ],
        ("Chuyển cụm từ sau sang số nhiều: 'अच्छी किताब' (quyển sách hay).", "अच्छी किताबें", "acchī kitābẽ", "किताब (Cái loại 2) thêm -एँ thành किताबें; tính từ giống cái अच्छी giữ nguyên."),
        [
            {
                "id": "l8_q1", "type": "transform", "pedagogySource": "Rupert Snell — Exercise 2b.2 (Singular → Plural)",
                "prompt": "Chuyển toàn bộ câu sau từ số ít sang số nhiều:",
                "sourceSentence": "यह बच्चा अच्छा है।",
                "sourceRoman": "yah baccā acchā hai. (Đứa trẻ này ngoan.)",
                "correctAnswer": "ये बच्चे अच्छे हैं।", "acceptedAnswers": ["ये बच्चे अच्छे हैं।", "ये बच्चे अच्छे हैं"],
                "explanation": "यह → ये, बच्चा → बच्चे, अच्छा → अच्छे, है → हैं."
            },
            {
                "id": "l8_q2", "type": "transform", "pedagogySource": "Rupert Snell — Exercise 2b.2 (Singular → Plural)",
                "prompt": "Chuyển câu danh từ giống cái sau sang số nhiều:",
                "sourceSentence": "वह मेज़ गंदी है।",
                "sourceRoman": "vah mez gandī hai. (Cái bàn kia bẩn.)",
                "correctAnswer": "वे मेज़ें गंदी हैं।", "acceptedAnswers": ["वे मेज़ें गंदी हैं।", "वे मेज़ें गंदी हैं"],
                "explanation": "वह → वे, मेज़ → मेज़ें, गंदी giữ nguyên cho giống cái số nhiều, है → हैं."
            },
            {
                "id": "l8_q3", "type": "mcq", "pedagogySource": "Rupert Snell — Unit 1.3 (Gender Exceptions)",
                "prompt": "Danh từ nào sau đây kết thúc bằng -ई nhưng lại là GIỐNG ĐỰC (ngoại lệ kinh điển)?",
                "options": ["लड़की (cô gái)", "कुर्सी (cái ghế)", "पानी (nước)", "खिड़की (cửa sổ)"],
                "correctAnswer": 2,
                "explanation": "पानी (nước) và आदमी (đàn ông) kết thúc bằng -ई nhưng mang giống đực (ठंडा पानी — nước lạnh)."
            },
            {
                "id": "l8_q4", "type": "fill", "pedagogySource": "Usha Jain — Adjective Agreement",
                "prompt": "Chia tính từ 'नया' (mới) cho hợp với danh từ giống cái 'गाड़ी' (xe): 'यह ___ गाड़ी है।'",
                "correctAnswer": "नई", "acceptedAnswers": ["नई", "नयी"],
                "explanation": "नया (đực ít) → नए (đực nhiều) → नई (giống cái)."
            },
            {
                "id": "l8_q5", "type": "scramble", "pedagogySource": "Usha Jain — Nominal Agreement",
                "prompt": "Sắp xếp thành câu: 'Những quyển sách kia rẻ và hay.'",
                "tokens": ["हैं", "अच्छी", "किताबें", "और", "वे", "सस्ती"],
                "correctAnswer": "वे किताबें सस्ती और अच्छी हैं",
                "explanation": "वे किताबें (chủ ngữ cái số nhiều) + सस्ती और अच्छी (tính từ giống cái) + हैं."
            },
        ],
        (
            "Tham quan căn phòng mới",
            "Phỏng theo Dialogue 1b (Rupert Snell): Xem phòng và mô tả đồ đạc.",
            [
                ("Pratap", "male", "यह कमरा बहुत बड़ा है! क्या दूसरे कमरे छोटे हैं?", "yah kamrā bahut baṛā hai! kyā dūsre kamre choṭe haĩ?", "Căn phòng này lớn thật! Các phòng khác đều nhỏ sao?"),
                ("Kamala", "female", "जी नहीं, सिर्फ़ एक कमरा छोटा है, दूसरे बड़े हैं।", "jī nahī̃, sirf ek kamrā choṭā hai, dūsre baṛe haĩ.", "Không đâu, chỉ có một phòng nhỏ thôi, các phòng khác đều lớn."),
                ("Pratap", "male", "यहाँ एक मेज़ और दो कुर्सियाँ हैं। क्या पंखा नहीं है?", "yahā̃ ek mez aur do kursiyā̃ haĩ. kyā paṅkhā nahī̃ hai?", "Ở đây có một cái bàn và hai cái ghế. Không có quạt sao?"),
                ("Kamala", "female", "पंखा नहीं है, लेकिन खिड़की काफ़ी बड़ी है।", "paṅkhā nahī̃ hai, lekin khiṛkī kāfī baṛī hai.", "Không có quạt, nhưng cửa sổ khá lớn đấy."),
            ],
        ),
    ),

    # =========================================================================
    # PHASE 3: PRESENT TENSES, OBLIQUE CASE & IMPERATIVES (Days 31-45)
    # =========================================================================
    make_lesson(
        9, 3, "Ngày 31–34",
        "Thì Hiện tại đơn (Present Habitual: -ता/ती/ते)",
        "सामान्य वर्तमान काल",
        "Diễn tả thói quen, lịch trình hằng ngày và sự thật hiển nhiên bằng cách tách gốc động từ (bỏ -ना) và gắn đuôi phân từ chưa hoàn thành theo giống – số.",
        "Gốc động từ + ता (m.sg) / ते (m.pl) / ती (f.) + हूँ / है / हो / हैं",
        "Rupert Snell — Unit 6.1 (tr. 75–77); Usha Jain — Ch. 5",
        [
            ("Cấu tạo gốc động từ (Verb Stem)", "Mọi động từ nguyên mẫu trong từ điển đều kết thúc bằng -ना (बोलना 'nói', पढ़ना 'đọc', जाना 'đi'). Bỏ -ना ta thu được gốc động từ: बोल-, पढ़-, जा-."),
            ("Hòa hợp giới tính người nói", "Nam giới nói: मैं हिन्दी बोलता हूँ (maĩ hindī boltā hū̃). Nữ giới nói: मैं हिन्दी बोलती हूँ (maĩ hindī boltī hū̃). Số nhiều đực hoặc nhóm hỗn hợp nam nữ dùng -ते (हम बोलते हैं); số nhiều toàn nữ dùng -ती (वे बोलती हैं)."),
            ("Quy tắc phủ định rút gọn & Mũi hóa", "Trong câu phủ định (không làm gì), trợ động từ हूँ/है/हैं thường có thể lược bỏ: मैं सिगरेट नहीं पीता। Nếu lược हैं với chủ ngữ giống cái số nhiều, đuôi -ती mũi hóa thành -तीं: वे शराब नहीं पीतीं।"),
        ],
        [
            ("मैं रोज़ सात बजे उठता हूँ।", "maĩ roz sāt baje uṭhtā hū̃.", "Tôi dậy lúc bảy giờ mỗi ngày (nam nói).", "उठना → उठ- + ता + हूँ"),
            ("मेरी बहन स्कूल में हिन्दी पढ़ाती है।", "merī bahan skūl mẽ hindī paṛhātī hai.", "Chị gái tôi dạy tiếng Hindi ở trường.", "पढ़ाना → पढ़ा- + ती [f.] + है"),
            ("हम लोग शाम को चाय पीते हैं।", "ham log śām ko cāy pīte haĩ.", "Chúng tôi uống trà vào buổi tối.", "पीना → पी- + ते [m.pl] + हैं"),
            ("क्या आप शुद्ध हिन्दी बोलते हैं?", "kyā āp śuddh hindī bolte haĩ?", "Ngài có nói tiếng Hindi chuẩn không?", "आप luôn đi với -ते [m.] hoặc -ती [f.] + हैं"),
        ],
        [
            ("Tách gốc động từ", "बोलना → बोल-", "bolnā → bol-", "Bỏ đuôi nguyên mẫu -ना để lấy thân động từ."),
            ("Gắn đuôi phân từ", "बोलता / बोलती / बोलते", "boltā / boltī / bolte", "Chọn đuôi khớp với giống và số của chủ ngữ."),
            ("Chốt trợ động từ", "+ हूँ / है / हो / हैं", "+ hū̃ / hai / ho / haĩ", "Khớp ngôi với đại từ chủ ngữ."),
        ],
        ("Nếu người nói là NỮ GIỚI, hãy hoàn thiện câu: 'मैं रोज़ हिन्दी ___ हूँ।' (पढ़ना — học/đọc)", "मैं रोज़ हिन्दी पढ़ती हूँ।", "maĩ roz hindī paṛhtī hū̃.", "Chủ ngữ ngôi 1 nữ giới → पढ़- + ती + हूँ."),
        [
            {
                "id": "l9_q1", "type": "fill", "pedagogySource": "Usha Jain — Habitual Verb Conjugation",
                "prompt": "Chia động từ 'सीखना' (học) cho chủ ngữ nữ 'संगीता': 'संगीता हिन्दी ___ है।'",
                "correctAnswer": "सीखती", "acceptedAnswers": ["सीखती"],
                "explanation": "Gốc सीख- + ती (giống cái số ít) → सीखती है।"
            },
            {
                "id": "l9_q2", "type": "transform", "pedagogySource": "Rupert Snell — Gender Shift Drill",
                "prompt": "Chuyển câu của người nói nam sang lời của người nói NỮ:",
                "sourceSentence": "मैं सुबह कॉफ़ी पीता हूँ।",
                "sourceRoman": "maĩ subah kŏfī pītā hū̃. (Buổi sáng tôi uống cà phê.)",
                "correctAnswer": "मैं सुबह कॉफ़ी पीती हूँ।", "acceptedAnswers": ["मैं सुबह कॉफ़ी पीती हूँ।", "मैं सुबह कॉफ़ी पीती हूँ"],
                "explanation": "Chỉ cần đổi phân từ पीता (đực) thành पीती (cái); trợ động từ हूँ giữ nguyên."
            },
            {
                "id": "l9_q3", "type": "mcq", "pedagogySource": "Rupert Snell — Unit 6.1 (Idiomatic आना)",
                "prompt": "Trong tiếng Hindi, cách nói tự nhiên nhất cho 'Tôi biết tiếng Hindi' dùng động từ nào?",
                "options": ["मैं हिन्दी हूँ।", "मुझे हिन्दी आती है। (Nghĩa đen: Tiếng Hindi đến với tôi)", "मैं हिन्दी करता हूँ।", "मुझे हिन्दी जाता है।"],
                "correctAnswer": 1,
                "explanation": "Thành ngữ kinh điển: 'Chủ thể + को + Ngôn ngữ + आना' (मुझे हिन्दी आती है — आती hợp giống cái với हिन्दी)."
            },
            {
                "id": "l9_q4", "type": "dictation", "pedagogySource": "Daily Routine Listening",
                "prompt": "Nghe câu về lịch trình buổi sáng và chọn đúng đáp án:",
                "audioUrl": "/media/audio/examples/l9_ex1_slow.mp3",
                "options": ["मैं रोज़ सात बजे उठता हूँ।", "हम लोग शाम को चाय पीते हैं।", "मेरी बहन स्कूल में हिन्दी पढ़ाती है।", "क्या आप शुद्ध हिन्दी बोलते हैं?"],
                "correctAnswer": 0,
                "explanation": "रोज़ (hằng ngày), सात बजे (lúc 7 giờ), उठता हूँ (thức dậy)."
            },
            {
                "id": "l9_q5", "type": "scramble", "pedagogySource": "Usha Jain — SOV Habitual",
                "prompt": "Sắp xếp thành câu: 'Chúng tôi uống trà vào buổi tối.'",
                "tokens": ["हैं", "चाय", "पीते", "शाम को", "हम लोग"],
                "correctAnswer": "हम लोग शाम को चाय पीते हैं",
                "explanation": "Chủ ngữ (हम लोग) + Thời gian (शाम को) + Tân ngữ (चाय) + Động từ (पीते हैं)."
            },
        ],
        (
            "Hỏi thăm công việc hằng ngày",
            "Phỏng theo Dialogue 6a (Rupert Snell): Hỏi về lịch học tiếng Hindi của Pratap.",
            [
                ("Suresh", "male", "बताइए, आपका मेहमान प्रताप क्या करता है?", "batāie, āpkā mehmān pratāp kyā kartā hai?", "Cho hỏi, vị khách Pratap của nhà chị làm nghề gì vậy?"),
                ("Kamala", "female", "वह विद्यार्थी है। एक स्कूल में हिन्दी सीखता है।", "vah vidyārthī hai. ek skūl mẽ hindī sīkhtā hai.", "Cậu ấy là sinh viên. Cậu ấy học tiếng Hindi ở một trường tư."),
                ("Suresh", "male", "अच्छा! क्या वह अच्छी हिन्दी बोलता है?", "acchā! kyā vah acchī hindī boltā hai?", "Thế à! Cậu ấy có nói tiếng Hindi tốt không?"),
                ("Kamala", "female", "हाँ, वह रोज़ अभ्यास करता है और बहुत साफ़ बोलता है।", "hā̃, vah roz abhyās kartā hai aur bahut sāf boltā hai.", "Có chứ, cậu ấy luyện tập mỗi ngày và phát âm rất rõ."),
            ],
        ),
    ),

    make_lesson(
        10, 3, "Ngày 35–38",
        "Thì Hiện tại tiếp diễn (रहा/रही/रहे + होना)",
        "अपूर्ण वर्तमान काल",
        "Phân biệt rạch ròi giữa hành động lặp lại (-ता है) và hành động đang diễn ra ngay lúc nói (Gốc động từ + रहा/रही/रहे + होना).",
        "Gốc động từ + रहा (m.sg) / रहे (m.pl) / रही (f.) + हूँ / है / हो / हैं",
        "Rupert Snell — Unit 8.1 (tr. 99–100); Usha Jain — Ch. 7",
        [
            ("Cấu trúc 3 thành phần bất biến của gốc động từ", "Khác với thì hiện tại đơn, ở thì tiếp diễn, gốc động từ đứng ĐỘC LẬP không gắn đuôi (बोल, पढ़, जा), còn chỉ tố tiếp diễn रहा/रही/रहे chịu trách nhiệm chia giống và số."),
            ("Đối chiếu Hiện tại đơn vs. Hiện tại tiếp diễn", "मैं हिन्दी पढ़ता हूँ (Tôi học tiếng Hindi — thói quen). मैं अभी हिन्दी पढ़ रहा हूँ (Bây giờ tôi đang học tiếng Hindi — ngay lúc này)."),
            ("Dùng để xưng danh qua điện thoại", "Người Ấn Độ dùng thì tiếp diễn khi nghe điện thoại: आप कौन बोल रहे हैं? (Ai đang nói đầu dây bên kia vậy?) — मैं उषा बोल रही हूँ (Tôi là Usha đang nghe đây)."),
        ],
        [
            ("हम लोग अभी हिन्दी सीख रहे हैं।", "ham log abhī hindī sīkh rahe haĩ.", "Bây giờ chúng tôi đang học tiếng Hindi.", "सीख (gốc) + रहे [m.pl] + हैं"),
            ("तुम कौनसी किताब पढ़ रही हो?", "tum kaunsī kitāb paṛh rahī ho?", "Cậu (nữ) đang đọc quyển sách nào thế?", "पढ़ (gốc) + रही [f.] + हो"),
            ("बाहर तेज़ बारिश हो रही है।", "bāhar tez bāriś ho rahī hai.", "Bên ngoài trời đang mưa to.", "बारिश [f.] + हो रही है"),
            ("मैं सोमवार को दिल्ली जा रहा हूँ।", "maĩ somvār ko dillī jā rahā hū̃.", "Thứ Hai này tôi sẽ/đang đi Delhi.", "Dùng tiếp diễn cho kế hoạch chắc chắn sắp tới"),
        ],
        [
            ("Thói quen (Đơn)", "वह पढ़ता है", "vah paṛhtā hai", "Anh ấy đọc sách (thói quen hằng ngày)."),
            ("Ngay lúc nói (Tiếp diễn)", "वह पढ़ रहा है", "vah paṛh rahā hai", "Anh ấy ĐANG đọc sách ngay lúc này."),
            ("Giống cái Tiếp diễn", "वह पढ़ रही है", "vah paṛh rahī hai", "Cô ấy ĐANG đọc sách (rồi thêm हैं nếu số nhiều)."),
        ],
        ("Chuyển câu hiện tại đơn sau sang hiện tại tiếp diễn: 'प्रताप हिन्दी पढ़ता है।'", "प्रताप हिन्दी पढ़ रहा है।", "pratāp hindī paṛh rahā hai.", "Bỏ -ता, giữ gốc पढ़ rồi thêm रहा है (giống đực số ít)."),
        [
            {
                "id": "l10_q1", "type": "transform", "pedagogySource": "Rupert Snell — Exercise 8a.1 (Imperfective → Continuous)",
                "prompt": "Chuyển câu Hiện tại đơn sau sang Hiện tại tiếp diễn (theo mẫu Exercise 8a.1):",
                "sourceSentence": "क्या तुम गाड़ी चलाते हो?",
                "sourceRoman": "kyā tum gāṛī calāte ho? (Cậu có lái xe không?)",
                "correctAnswer": "क्या तुम गाड़ी चला रहे हो?", "acceptedAnswers": ["क्या तुम गाड़ी चला रहे हो?", "क्या तुम गाड़ी चला रहे हो"],
                "explanation": "चलाते → चला रहे (giữ gốc चला + रहे hợp với तुम giống đực)."
            },
            {
                "id": "l10_q2", "type": "transform", "pedagogySource": "Rupert Snell — Exercise 8a.1",
                "prompt": "Chuyển câu Hiện tại đơn sau sang Hiện tại tiếp diễn:",
                "sourceSentence": "वह चाय बनाती है।",
                "sourceRoman": "vah cāy banātī hai. (Cô ấy pha trà.)",
                "correctAnswer": "वह चाय बना रही है।", "acceptedAnswers": ["वह चाय बना रही है।", "वह चाय बना रही है"],
                "explanation": "बनाती → बना रही (giống cái số ít)."
            },
            {
                "id": "l10_q3", "type": "fill", "pedagogySource": "Usha Jain — Continuous Auxiliary",
                "prompt": "Điền phần còn thiếu: 'हम लोग खाना खा ___ हैं।' (Chúng tôi đang ăn cơm.)",
                "correctAnswer": "रहे", "acceptedAnswers": ["रहे"],
                "explanation": "Chủ ngữ हम लोग (số nhiều) đi với रहे।"
            },
            {
                "id": "l10_q4", "type": "dictation", "pedagogySource": "Listening Discrimination",
                "prompt": "Nghe câu về thời tiết đang diễn ra và chọn đúng đáp án:",
                "audioUrl": "/media/audio/examples/l10_ex3_slow.mp3",
                "options": ["बाहर तेज़ बारिश हो रही है।", "हम लोग अभी हिन्दी सीख रहे हैं।", "तुम कौनसी किताब पढ़ रही हो?", "मैं सोमवार को दिल्ली जा रहा हूँ।"],
                "correctAnswer": 0,
                "explanation": "बारिश (mưa) là danh từ giống cái nên động từ chia हो रही है।"
            },
            {
                "id": "l10_q5", "type": "scramble", "pedagogySource": "SOV Assembly",
                "prompt": "Sắp xếp thành câu: 'Bây giờ chúng tôi đang học tiếng Hindi.'",
                "tokens": ["हैं", "सीख रहे", "अभी", "हिन्दी", "हम लोग"],
                "correctAnswer": "हम लोग अभी हिन्दी सीख रहे हैं",
                "explanation": "हम लोग + अभी + हिन्दी + सीख रहे हैं।"
            },
        ],
        (
            "Cuộc gặp tình cờ tại Lucknow",
            "Phỏng theo Dialogue 8a (Rupert Snell): Hỏi thăm đang làm gì và sống ở đâu.",
            [
                ("Rafiq", "male", "अरे दोस्त! तुम यहाँ लखनऊ में क्या कर रहे हो?", "are dost! tum yahā̃ lakhnaū mẽ kyā kar rahe ho?", "Này bạn! Cậu đang làm gì ở Lucknow thế này?"),
                ("Meera", "female", "मैं एक मित्र के साथ काम कर रही हूँ। मेरी किताब छप रही है।", "maĩ ek mitr ke sāth kām kar rahī hū̃. merī kitāb chap rahī hai.", "Mình đang làm việc cùng một người bạn. Sách của mình đang in."),
                ("Rafiq", "male", "क्या तुम आजकल यहीं ठहर रही हो?", "kyā tum ājkal yahī̃ ṭhahar rahī ho?", "Dạo này cậu đang trọ ngay tại đây à?"),
                ("Meera", "female", "नहीं, मैं दिल्ली में रह रही हूँ। अभी बस चाय पी रही हूँ।", "nahī̃, maĩ dillī mẽ rah rahī hū̃. abhī bas cāy pī rahī hū̃.", "Không, mình đang ở Delhi. Bây giờ chỉ đang uống trà thôi."),
            ],
        ),
    ),

    make_lesson(
        11, 3, "Ngày 39–42",
        "Giới từ sau (में, पर, से, को, का/के/की) & Cách xiên",
        "परसर्ग और तिर्यक कारक (Oblique Case)",
        "Vượt qua trụ cột ngữ pháp quan trọng nhất bậc A1: mọi danh từ, tính từ và đại từ đứng TRƯỚC giới từ sau đều phải chuyển sang Cách xiên (Oblique Case).",
        "कमरा → कमरे में | कमरों में | बड़ा कमरा → बड़े कमरे में",
        "Rupert Snell — Unit 3.1–3.4 (tr. 40–46); Usha Jain — Ch. 4",
        [
            ("Giới từ đặt SAU danh từ (Postpositions)", "Tiếng Hindi không có 'preposition' mà có 'postposition' đứng sau danh từ: में (trong), पर (trên), से (từ/bằng/với), को (đến/cho), तक (cho tới), và का/के/की (của). Ví dụ: घर में (trong nhà), मेज़ पर (trên bàn)."),
            ("Quy luật Cách xiên (Oblique Case)", "Khi có giới từ đứng sau: (1) Danh từ Đực loại 1 số ít đổi -आ → -ए (कमरा → कमरे में); mọi danh từ số ít khác giữ nguyên. (2) TẤT CẢ danh từ số nhiều đều đổi đuôi thành -ओं (कमरे → कमरों में, मेज़ें → मेज़ों पर, लड़कियाँ → लड़कियों को)."),
            ("Tính từ & Đại từ đồng biến sang Cách xiên", "Tính từ đuôi -आ đổi thành -ए cho cả số ít và số nhiều đực (बड़े कमरे में, बड़े कमरों में). Đại từ biến đổi: यह → इस, वह → उस, ये → इन, वे → उन, मैं → मुझ, कौन → किस (इस घर में, उस लड़के से)."),
        ],
        [
            ("लड़के इस बड़े कमरे में हैं।", "laṛke is baṛe kamre mẽ haĩ.", "Các cậu bé ở trong căn phòng lớn này.", "यह बड़ा कमरा → इस बड़े कमरे + में"),
            ("किताबें इन पुरानी मेज़ों पर हैं।", "kitābẽ in purānī mezõ par haĩ.", "Những quyển sách ở trên những chiếc bàn cũ này.", "ये पुरानी मेज़ें → इन पुरानी मेज़ों + पर"),
            ("वे लड़कियाँ पुराने शहर से हैं।", "ve laṛkiyā̃ purāne śahar se haĩ.", "Các cô gái kia đến từ thành phố cổ.", "पुराना शहर → पुराने शहर + से"),
            ("मेज़ पर क़लम है। — क़लम मेज़ पर है।", "mez par qalam hai. — qalam mez par hai.", "Trên bàn có một cây bút. — Cây bút ở trên bàn.", "Đảo vị trí cụm địa điểm để phân biệt 'có một...' vs. 'ở trên...' (Rupert Snell 3.2)"),
        ],
        [
            ("Đực ít (-ā → -e)", "बड़ा कमरा → बड़े कमरे में", "baṛā kamrā → baṛe kamre mẽ", "Cả tính từ बड़ा và danh từ कमरा cùng đổi sang -ए."),
            ("Mọi số nhiều (→ -õ)", "कमरे → कमरों में | मेज़ें → मेज़ों पर", "kamrõ mẽ | mezõ par", "Đuôi -ओं là dấu hiệu vàng của Cách xiên số nhiều."),
            ("Đại từ Cách xiên", "यह → इस | वह → उस | ये → इन", "is / us / in / un", "इस घर में (trong nhà này), उन लड़कों से (từ các cậu bé kia)."),
        ],
        ("Chuyển cụm 'यह बड़ा बगीचा' (khu vườn lớn này) sang dạng đứng trước giới từ 'में' (ở trong).", "इस बड़े बगीचे में", "is baṛe bagīce mẽ", "यह → इस, बड़ा → बड़े, बगीचा → बगीचे + में."),
        [
            {
                "id": "l11_q1", "type": "transform", "pedagogySource": "Rupert Snell — Exercise 3b.1 (Direct → Oblique Phrase)",
                "prompt": "Chuyển cụm Cách trực tiếp sang Cách xiên kết hợp với giới từ 'पर' (trên):",
                "sourceSentence": "वे काली कुर्सियाँ (những chiếc ghế đen kia)",
                "sourceRoman": "ve kālī kursiyā̃ + par",
                "correctAnswer": "उन काली कुर्सियों पर", "acceptedAnswers": ["उन काली कुर्सियों पर"],
                "explanation": "वे → उन; काली (giống cái) giữ nguyên; कुर्सियाँ → कुर्सियों + पर."
            },
            {
                "id": "l11_q2", "type": "transform", "pedagogySource": "Rupert Snell — Exercise 3b.1",
                "prompt": "Chuyển cụm sau sang Cách xiên với giới từ 'से' (từ):",
                "sourceSentence": "यह छोटा गाँव (ngôi làng nhỏ này)",
                "sourceRoman": "yah choṭā gā̃v + se",
                "correctAnswer": "इस छोटे गाँव से", "acceptedAnswers": ["इस छोटे गाँव से"],
                "explanation": "यह → इस; छोटा → छोटे; गाँव (Đực loại 2) giữ nguyên → इस छोटे गाँव से."
            },
            {
                "id": "l11_q3", "type": "mcq", "pedagogySource": "Usha Jain — Oblique Plural Rule",
                "prompt": "Cụm từ nào viết ĐÚNG ngữ pháp Cách xiên cho 'trong các ngôi nhà' (मकान — Đực loại 2)?",
                "options": ["मकान में", "मकानों में", "मकाने में", "मकानें में"],
                "correctAnswer": 1,
                "explanation": "Mọi danh từ (dù thuộc loại 1 hay loại 2) đều nhận đuôi -ओं ở Cách xiên số nhiều → मकानों में."
            },
            {
                "id": "l11_q4", "type": "fill", "pedagogySource": "Rupert Snell — Pronoun Oblique 3.4",
                "prompt": "Điền dạng Cách xiên của 'वह' vào chỗ trống: '___ लड़के का नाम राज है।' (Tên của cậu bé kia là Raj.)",
                "correctAnswer": "उस", "acceptedAnswers": ["उस"],
                "explanation": "Перед giới từ का, đại từ वह phải chuyển sang dạng Cách xiên उस।"
            },
            {
                "id": "l11_q5", "type": "scramble", "pedagogySource": "Rupert Snell — Word Order 3.2",
                "prompt": "Sắp xếp thành câu: 'Các cậu bé ở trong căn phòng lớn này.'",
                "tokens": ["हैं", "में", "कमरे", "बड़े", "इस", "लड़के"],
                "correctAnswer": "लड़के इस बड़े कमरे में हैं",
                "explanation": "लड़के (chủ ngữ) + इस बड़े कमरे में (cụm địa điểm Cách xiên) + हैं."
            },
        ],
        (
            "Tìm kính mắt thất lạc trong nhà",
            "Phỏng theo Dialogue 3b (Rupert Snell): Hỏi đồ vật ở các phòng và ngăn kéo.",
            [
                ("Prakash", "male", "मेरा चश्मा कहाँ है? क्या बड़ी मेज़ पर है?", "merā caśmā kahā̃ hai? kyā baṛī mez par hai?", "Kính của anh đâu rồi? Có ở trên bàn lớn không?"),
                ("Kamala", "female", "नहीं, शायद आपके कमरे में, छोटी अलमारी में है।", "nahī̃, śāyad āpke kamre mẽ, choṭī almārī mẽ hai.", "Không có, có lẽ ở trong phòng anh, trong tủ nhỏ ấy."),
                ("Prakash", "male", "और उन किताबों के पास भी नहीं है?", "aur un kitābõ ke pās bhī nahī̃ hai?", "Và cạnh những quyển sách kia cũng không có sao?"),
                ("Kamala", "female", "देखिए, दराज़ में बहुत-सी चीज़ें हैं, लेकिन चश्मा मेज़ पर है!", "dekhie, darāz mẽ bahut-sī cīzẽ haĩ, lekin caśmā mez par hai!", "Xem kìa, trong ngăn kéo nhiều đồ lắm, nhưng kính ở trên bàn này!"),
            ],
        ),
    ),

    make_lesson(
        12, 3, "Ngày 43–45",
        "Câu mệnh lệnh lịch sự (-इए, कीजिए, दीजिए) & मत",
        "आज्ञार्थक वाक्य और विनम्र अनुरोध",
        "Giao tiếp lịch thiệp tại nhà hàng, phố xá và công sở với 3 cấp độ mệnh lệnh, 4 động từ bất quy tắc kinh điển và cách cấm đoán bằng मत / न.",
        "तू: Gốc | तुम: Gốc + ओ | आप: Gốc + इए | Cấm: मत + Động từ",
        "Rupert Snell — Unit 5.2 (tr. 63–64); Usha Jain — Ch. 6",
        [
            ("Hệ thống 3 bậc mệnh lệnh (Imperatives)", "1) Bậc आप (lịch sự chuẩn): Gốc + -इए (बैठिए 'mời ngồi', आइए 'mời đến', सुनिए 'xin lắng nghe'). Thêm -गा (आइएगा) để cực kỳ trang nhã. 2) Bậc तुम (thân mật): Gốc + -ओ (बैठो, आओ). 3) Bậc तू: chỉ dùng gốc trần (बैठ, जा)."),
            ("4 động từ mệnh lệnh bất quy tắc BẮT BUỘC thuộc", "करना (làm) → कीजिए (kījie); लेना (lấy) → लीजिए (lījie); देना (đưa/cho) → दीजिए (dījie); पीना (uống) → पीजिए (pījie). Ở bậc तुम: लेना → लो, देना → दो."),
            ("Phủ định mệnh lệnh với मत và न", "Dùng मत (mat — dứt khoát hơn) hoặc न (na — nhẹ nhàng lịch sự hơn) đặt ngay trước động từ: यहाँ मत बैठिए (Xin đừng ngồi đây), चिंता मत कीजिए (Xin đừng lo lắng). Không dùng नहीं cho câu mệnh lệnh!"),
        ],
        [
            ("अंदर आइए और यहाँ बैठिए।", "andar āie aur yahā̃ baiṭhie.", "Xin mời vào trong và ngồi ở đây.", "आना → आइए | बैठना → बैठिए"),
            ("कृपया मुझे एक कप गरम चाय दीजिए।", "kṛpayā mujhe ek kap garam cāy dījie.", "Làm ơn cho tôi một tách trà nóng.", "देना → दीजिए (bất quy tắc)"),
            ("यहाँ सिगरेट मत पीजिए, पानी पीजिए।", "yahā̃ sigreṭ mat pījie, pānī pījie.", "Xin đừng hút thuốc ở đây, hãy uống nước.", "मत (đừng) + पीना → पीजिए"),
            ("ध्यान से सुनिए और धीरे बोलिए।", "dhyān se sunie aur dhīre bolie.", "Xin hãy lắng nghe cẩn thận và nói chậm lại.", "सुनना → सुनिए | बोलना → बोलिए"),
        ],
        [
            ("Quy tắc chung आप", "बैठना → बैठिए", "baiṭhnā → baiṭhie", "Bỏ -ना, gắn -इए vào gốc động từ."),
            ("4 bất quy tắc vàng", "कीजिए / लीजिए / दीजिए / पीजिए", "kījie / lījie / dījie / pījie", "Tương ứng với करना, लेना, देना, पीना."),
            ("Cấm đoán (Đừng...)", "मत + Động từ", "mat + imperative", "Không dùng नहीं trong câu mệnh lệnh; luôn dùng मत hoặc न."),
        ],
        ("Chuyển mệnh lệnh thân mật 'मुझे किताब दो।' (Đưa sách cho tôi) sang cấp độ lịch sự आप.", "मुझे किताब दीजिए।", "mujhe kitāb dījie.", "Động từ देना ở bậc lịch sự आप có dạng bất quy tắc là दीजिए."),
        [
            {
                "id": "l12_q1", "type": "transform", "pedagogySource": "Rupert Snell — Exercise 5a.1 (तुम → आप Imperative)",
                "prompt": "Chuyển câu mệnh lệnh bậc तुम sau sang cấp độ lịch sự आप:",
                "sourceSentence": "इस कमरे में बैठो।",
                "sourceRoman": "is kamre mẽ baiṭho. (Ngồi trong phòng này đi.)",
                "correctAnswer": "इस कमरे में बैठिए।", "acceptedAnswers": ["इस कमरे में बैठिए।", "इस कमरे में बैठिए"],
                "explanation": "Đổi đuôi -ओ (बैठो) thành -इए (बैठिए)."
            },
            {
                "id": "l12_q2", "type": "transform", "pedagogySource": "Rupert Snell — Exercise 5a.1 (Irregular Imperatives)",
                "prompt": "Chuyển câu bậc तुम sau sang bậc lịch sự आप (chú ý động từ bất quy tắc करना):",
                "sourceSentence": "दरवाज़ा बंद करो।",
                "sourceRoman": "darvāzā band karo. (Đóng cửa lại đi.)",
                "correctAnswer": "दरवाज़ा बंद कीजिए।", "acceptedAnswers": ["दरवाज़ा बंद कीजिए।", "दरवाज़ा बंद कीजिए"],
                "explanation": "करना ở bậc आप là कीजिए (kījie) — không phải करिए trong văn phong chuẩn."
            },
            {
                "id": "l12_q3", "type": "mcq", "pedagogySource": "Usha Jain — Prohibitive Negation",
                "prompt": "Từ phủ định nào KHÔNG ĐƯỢC DÙNG trong câu mệnh lệnh ngăn cấm ('Đừng làm...')?",
                "options": ["मत", "न", "नहीं", "Cả मत và न"],
                "correctAnswer": 2,
                "explanation": "Câu mệnh lệnh chỉ dùng मत (mạnh, phổ biến nhất) hoặc न (nhẹ nhàng), không dùng नहीं."
            },
            {
                "id": "l12_q4", "type": "fill", "pedagogySource": "Irregular Polite Forms",
                "prompt": "Điền dạng mệnh lệnh lịch sự (आप) của động từ 'लेना' (lấy/dùng): 'कृपया यह चाय ___ ।'",
                "correctAnswer": "लीजिए", "acceptedAnswers": ["लीजिए"],
                "explanation": "लेना (lấy) → लीजिए (lījie — xin mời dùng/nhận)."
            },
            {
                "id": "l12_q5", "type": "dictation", "pedagogySource": "Cafe Ordering Listening",
                "prompt": "Nghe câu gọi đồ uống lịch sự và chọn đúng dòng Devanagari:",
                "audioUrl": "/media/audio/examples/l12_ex2_slow.mp3",
                "options": ["कृपया मुझे एक कप गरम चाय दीजिए।", "अंदर आइए और यहाँ बैठिए।", "ध्यान से सुनिए और धीरे बोलिए।", "यहाँ सिगरेट मत पीजिए।"],
                "correctAnswer": 0,
                "explanation": "कृपया (làm ơn) + मुझे (cho tôi) + एक कप गरम चाय (một tách trà nóng) + दीजिए (hãy đưa)."
            },
        ],
        (
            "Gọi món tại quán ăn Delhi",
            "Hội thoại thực hành mệnh lệnh lịch sự khi gọi đồ ăn và yêu cầu dịch vụ.",
            [
                ("Meera", "female", "सुनिए भैया, कृपया मेन्यू दीजिए।", "sunie bhaiyā, kṛpayā menyū dījie.", "Anh ơi cho hỏi, làm ơn đưa thực đơn cho tôi."),
                ("Waiter", "male", "जी मैडम, यह लीजिए। आप क्या लेंगी?", "jī maiḍam, yah lījie. āp kyā lẽgī?", "Dạ thưa cô, đây ạ. Cô dùng món gì ạ?"),
                ("Meera", "female", "मुझे दाल, रोटी और गरम चाय दीजिए। मिर्च ज़्यादा मत डालिए।", "mujhe dāl, roṭī aur garam cāy dījie. mirc zyādā mat ḍālie.", "Cho tôi đậu lăng, bánh roti và trà nóng. Đừng cho nhiều ớt nhé."),
                ("Waiter", "male", "जी अच्छा, पाँच मिनट इंतज़ार कीजिए।", "jī acchā, pā̃c minaṭ intazār kījie.", "Vâng được ạ, xin cô đợi năm phút."),
            ],
        ),
    ),

    # =========================================================================
    # PHASE 4: FUTURE, POSSESSION, EXPERIENCER KO & MODALS (Days 46-60)
    # =========================================================================
    make_lesson(
        13, 4, "Ngày 46–49",
        "Thì Tương lai đơn (-ऊँगा/ऊँगी, -एगा, -एँगे)",
        "सामान्य भविष्यत् काल",
        "Diễn đạt kế hoạch, dự định và suy đoán trong tương lai chỉ bằng MỘT từ động từ duy nhất (không cần trợ động từ như tiếng Anh), kèm 3 động từ bất quy tắc होना, लेना, देना.",
        "मैं: -ऊँगा/ऊँगी | वह: -एगा/एगी | तुम: -ओगे/ओगी | हम/आप/वे: -एँगे/एँगी",
        "Rupert Snell — Unit 9.1–9.3 (tr. 112–114); Usha Jain — Ch. 10",
        [
            ("Cấu tạo 1 từ gọn gàng (Subjunctive + गा/गी/गे)", "Thì tương lai Hindi gắn đuôi ngôi trực tiếp vào gốc động từ rồi nối hậu tố giống – số गा (m.sg), गे (m.pl), गी (f.): मैं बोलूँगा / बोलूँगी; वह बोलेगा / बोलेगी; तुम बोलोगे / बोलोगी; हम/आप/वे बोलेंगे / बोलेंगी."),
            ("3 động từ bất quy tắc ngắn gọn", "होना (là) → होऊँगा/हूँगा, होगा, होंगे; लेना (lấy) → लूँगा, लेगा, लेंगे; देना (cho) → दूँगा, देगा, देंगे. Ngoài ra gốc kết thúc bằng ऊ/ई rút ngắn lại: पीना → पिएगा (không phải पीएगा)."),
            ("Nghĩa suy đoán hiện tại (Presumptive Future)", "Giống như 'will/must be' trong tiếng Anh, होगा/होंगे còn dùng để đoán việc đang xảy ra: वह आदमी हमारा पड़ोसी होगा (Người đàn ông đó hẳn là hàng xóm của ta)."),
        ],
        [
            ("कल मैं वाराणसी जाऊँगा।", "kal maĩ vārāṇasī jāū̃gā.", "Ngày mai tôi sẽ đi Varanasi (nam nói).", "जाना → जा + ऊँगा"),
            ("शर्मा जी आज शाम को फ़ोन करेंगे।", "śarmā jī āj śām ko fon karẽge.", "Thầy Sharma sẽ gọi điện vào tối nay.", "करना → कर + एँगे (kính trọng số nhiều)"),
            ("क्या तुम मेरे साथ सिनेमा चलोगी?", "kyā tum mere sāth sinemā calogī?", "Cậu (nữ) sẽ đi xem phim cùng mình chứ?", "चलना → चल + ओगी (तुम giống cái)"),
            ("माँ कल मिठाई बनाएँगी।", "mā̃ kal miṭhāī banāẽgī.", "Mẹ sẽ làm bánh ngọt vào ngày mai.", "बनाना → बना + एँगी (kính trọng giống cái)"),
        ],
        [
            ("Ngôi 1 (मैं)", "बोलूँगा / बोलूँगी", "bolū̃gā / bolū̃gī", "Đuôi -ऊँ + गा (nam) hoặc गी (nữ)."),
            ("Ngôi 3 ít (वह)", "बोलेगा / बोलेगी", "bolegā / bolegī", "Đuôi -ए + गा (nam) hoặc गी (nữ)."),
            ("Ngôi số nhiều / आप", "बोलेंगे / बोलेंगी", "bolẽge / bolẽgī", "Đuôi -एँ + गे (nam/nhóm) hoặc गी (nữ)."),
        ],
        ("Chia động từ 'देना' (cho/đưa) ở thì tương lai cho chủ ngữ 'मैं' (nam nói): 'मैं कल किताब ___।'", "मैं कल किताब दूँगा।", "maĩ kal kitāb dū̃gā.", "देना là động từ bất quy tắc ở thì tương lai: मैं दूँगा / दूँगी."),
        [
            {
                "id": "l13_q1", "type": "fill", "pedagogySource": "Rupert Snell — Unit 9.1 Future Paradigm",
                "prompt": "Chia động từ 'आना' (đến) ở thì tương lai cho chủ ngữ 'हम लोग': 'हम लोग कल सुबह ___ ।'",
                "correctAnswer": "आएँगे", "acceptedAnswers": ["आएँगे", "आयेंगे"],
                "explanation": "Gốc आ + एँगे (số nhiều đực/nhóm) → आएँगे।"
            },
            {
                "id": "l13_q2", "type": "transform", "pedagogySource": "Usha Jain — Present to Future Drill",
                "prompt": "Chuyển câu Hiện tại đơn sau sang Thì Tương lai đơn (thay रोज़ bằng कल):",
                "sourceSentence": "वह रोज़ हिन्दी पढ़ती है।",
                "sourceRoman": "vah roz hindī paṛhtī hai. (Cô ấy đọc tiếng Hindi mỗi ngày.)",
                "correctAnswer": "वह कल हिन्दी पढ़ेगी।", "acceptedAnswers": ["वह कल हिन्दी पढ़ेगी।", "वह कल हिन्दी पढ़ेगी"],
                "explanation": "पढ़ती है → पढ़ेगी (ngôi 3 số ít giống cái tương lai)."
            },
            {
                "id": "l13_q3", "type": "mcq", "pedagogySource": "Rupert Snell — Irregular Future Verbs",
                "prompt": "Dạng tương lai ĐÚNG của động từ 'लेना' (lấy) với chủ ngữ 'वे' (họ — nam) là gì?",
                "options": ["लेएँगे", "लेंगे", "लोएँगे", "लाएँगे"],
                "correctAnswer": 1,
                "explanation": "लेना rút gọn thành लेंगे (lẽge) cho ngôi हम / आप / वे."
            },
            {
                "id": "l13_q4", "type": "dictation", "pedagogySource": "Future Plan Listening",
                "prompt": "Nghe câu kế hoạch chuyến đi và chọn đáp án đúng:",
                "audioUrl": "/media/audio/examples/l13_ex1_slow.mp3",
                "options": ["कल मैं वाराणसी जाऊँगा।", "माँ कल मिठाई बनाएँगी।", "शर्मा जी आज शाम को फ़ोन करेंगे।", "क्या तुम मेरे साथ सिनेमा चलोगी?"],
                "correctAnswer": 0,
                "explanation": "कल (ngày mai/hôm qua — tùy thì động từ) + जाऊँगा (tương lai → ngày mai tôi sẽ đi)."
            },
            {
                "id": "l13_q5", "type": "scramble", "pedagogySource": "SOV Future Assembly",
                "prompt": "Sắp xếp thành câu: 'Thầy Sharma sẽ gọi điện vào tối nay.'",
                "tokens": ["करेंगे", "फ़ोन", "आज शाम को", "शर्मा जी"],
                "correctAnswer": "शर्मा जी आज शाम को फ़ोन करेंगे",
                "explanation": "शर्मा जी + आज शाम को + फ़ोन करेंगे।"
            },
        ],
        (
            "Lên kế hoạch đi xem phim tối nay",
            "Phỏng theo Dialogue 9a (Rupert Snell): Hai người bạn bàn kế hoạch buổi tối.",
            [
                ("Pinkie", "female", "संगीता, आज रात को तुम मेरे साथ सिनेमा चलोगी?", "saṅgītā, āj rāt ko tum mere sāth sinemā calogī?", "Sangeeta, tối nay cậu đi xem phim với mình chứ?"),
                ("Pratap", "male", "आज शाम हम लोग बाहर खाना खाएँगे और फिर फिल्म देखेंगे।", "āj śām ham log bāhar khānā khāẽge aur phir film dekhẽge.", "Tối nay bọn mình sẽ đi ăn ngoài rồi xem phim."),
                ("Pinkie", "female", "ठीक है, मैं सात बजे आऊँगी। क्या राज भी आएगा?", "ṭhīk hai, maĩ sāt baje āū̃gī. kyā rāj bhī āegā?", "Được thôi, mình sẽ đến lúc 7 giờ. Raj cũng đi chứ?"),
                ("Pratap", "male", "हाँ, वह ज़रूर आएगा और टिकट भी लेगा।", "hā̃, vah zarūr āegā aur ṭikaṭ bhī legā.", "Có, nó chắc chắn sẽ đến và mua vé nữa."),
            ],
        ),
    ),

    make_lesson(
        14, 4, "Ngày 50–53",
        "Sở hữu: के पास (đồ vật) vs. का/के/की (gia đình) vs. को",
        "स्वामित्व के तीन रूप (के पास, का/के/की, को)",
        "Tiếng Hindi KHÔNG có động từ 'to have'; người bản xứ phân chia rành mạch 3 mẫu sở hữu tùy theo vật sở hữu là đồ vật cầm nắm, người thân/bộ phận cơ thể, hay trạng thái trừu tượng.",
        "Đồ vật: X के पास Y है | Người thân/Nhà: X का/के/की Y है | Cảm giác/Bệnh: X को Y है",
        "Rupert Snell — Unit 5.3 & 8.2 (tr. 66, 101); Usha Jain — Ch. 8",
        [
            ("Mẫu 1: के पास — Đồ vật di động, tiền bạc, thời gian", "Dùng với mọi đồ vật có thể mang theo/sở hữu tạm thời (sách, tiền, xe, thời gian): मेरे पास समय नहीं है (Tôi không có thời gian), राज के पास दो किताबें हैं (Raj có hai quyển sách)."),
            ("Mẫu 2: का / के / की (hoặc मेरा/मेरी/मेरे) — Người thân, nhà cửa, bộ phận cơ thể", "Dùng cho quan hệ gắn bó bền vững: राम के दो भाई हैं (Ram có hai anh em trai), मेरी एक बहन है (Tôi có một chị gái), मेरे पिता का एक मकान है (Cha tôi có một ngôi nhà)."),
            ("Mẫu 3: को — Bệnh tật, cảm giác, khái niệm trừu tượng", "Dùng khi cơ thể/tâm trí 'đón nhận' một trạng thái: मुझे बुख़ार है (Tôi bị sốt), उसको ज़ुकाम था (Anh ấy đã bị cảm lạnh), हमें आशा है (Chúng tôi có hy vọng)."),
        ],
        [
            ("मेरे पास अभी ज़्यादा पैसा नहीं है।", "mere pās abhī zyādā paisā nahī̃ hai.", "Bây giờ tôi không có nhiều tiền.", "मैं + के पास → मेरे पास (đồ vật/tiền)"),
            ("प्रकाश के तीन बच्चे हैं।", "prakāś ke tīn bacce haĩ.", "Prakash có ba người con.", "के (người thân/gia đình)"),
            ("क्या आपके पास नया शब्दकोश है?", "kyā āpke pās nayā śabdkoś hai?", "Ngài có cuốn từ điển mới không?", "आप + के पास → आपके पास"),
            ("मुझे थोड़ा ज़ुकाम है और काम बहुत है।", "mujhe thoṛā zukām hai aur kām bahut hai.", "Tôi hơi bị cảm lạnh và có rất nhiều việc.", "मुझे = मुझको (bệnh tật/trạng thái)"),
        ],
        [
            ("Đồ vật / Tiền / Thời gian", "मेरे पास किताब है", "mere pās kitāb hai", "Dùng के पास (với tôi: मेरे पास, với anh: आपके पास)."),
            ("Gia đình / Cơ thể", "मेरे दो भाई हैं", "mere do bhāī haĩ", "Dùng tính từ sở hữu hoặc का/के/की — KHÔNG dùng के पास!"),
            ("Bệnh tật / Trừu tượng", "मुझे बुख़ार है", "mujhe bukhār hai", "Dùng को (मुझे/आपको) — chủ ngữ ngữ pháp là बुख़ार."),
        ],
        ("Chọn mẫu sở hữu ĐÚNG cho câu 'Tôi có hai người chị gái': dùng 'मेरे पास' hay 'मेरी'?", "मेरी दो बहनें हैं।", "merī do bahanẽ haĩ.", "Quan hệ gia đình bắt buộc dùng mẫu sở hữu trực tiếp (मेरी/मेरे), không dùng के पास."),
        [
            {
                "id": "l14_q1", "type": "mcq", "pedagogySource": "Rupert Snell — Unit 8.2 (Three Expressions for 'to have')",
                "prompt": "Câu nào diễn đạt ĐÚNG 'Raj có một chiếc xe mới'?",
                "options": ["राज को नई गाड़ी है।", "राज के पास एक नई गाड़ी है।", "राज में नई गाड़ी है।", "राज नई गाड़ी रखता हूँ।"],
                "correctAnswer": 1,
                "explanation": "Đồ vật sở hữu (xe, sách, tiền, thời gian) sử dụng cấu trúc X के पास Y है।"
            },
            {
                "id": "l14_q2", "type": "fill", "pedagogySource": "Usha Jain — Possession Contrast",
                "prompt": "Điền giới từ thích hợp (के पास / को / के): 'पिंकी ___ आज बुख़ार है।' (Hôm nay Pinkie bị sốt.)",
                "correctAnswer": "को", "acceptedAnswers": ["को"],
                "explanation": "Bệnh tật (बुख़ार — sốt, ज़ुकाम — cảm) luôn dùng giới từ को।"
            },
            {
                "id": "l14_q3", "type": "transform", "pedagogySource": "Rupert Snell — Pronoun + के पास",
                "prompt": "Chuyển câu sở hữu từ ngôi 3 'उसके पास' sang ngôi 1 'Tôi có một căn phòng sạch (đồ vật: điện thoại/sách)':",
                "sourceSentence": "उसके पास समय नहीं है।",
                "sourceRoman": "uske pās samay nahī̃ hai. (Anh ấy không có thời gian.)",
                "correctAnswer": "मेरे पास समय नहीं है।", "acceptedAnswers": ["मेरे पास समय नहीं है।", "मेरे पास समय नहीं है"],
                "explanation": "मैं + के पास hợp nhất thành मेरे पास (KHÔNG viết मुझ के पास)."
            },
            {
                "id": "l14_q4", "type": "dictation", "pedagogySource": "Listening Check",
                "prompt": "Nghe câu hỏi về từ điển và chọn đáp án đúng:",
                "audioUrl": "/media/audio/examples/l14_ex3_slow.mp3",
                "options": ["क्या आपके पास नया शब्दकोश है?", "मेरे पास अभी ज़्यादा पैसा नहीं है।", "प्रकाश के तीन बच्चे हैं।", "मुझे थोड़ा ज़ुकाम है।"],
                "correctAnswer": 0,
                "explanation": "शब्दकोश (śabdkoś) nghĩa là 'từ điển' (danh từ giống đực)."
            },
            {
                "id": "l14_q5", "type": "scramble", "pedagogySource": "SOV Possession Assembly",
                "prompt": "Sắp xếp thành câu: 'Bây giờ tôi không có nhiều tiền.'",
                "tokens": ["है", "नहीं", "पैसा", "ज़्यादा", "अभी", "मेरे पास"],
                "correctAnswer": "मेरे पास अभी ज़्यादा पैसा नहीं है",
                "explanation": "मेरे पास + अभी + ज़्यादा पैसा + नहीं है।"
            },
        ],
        (
            "Hỏi thăm gia đình và sức khỏe",
            "Đối chiếu cả 3 cấu trúc sở hữu trong một đoạn hội thoại ngắn.",
            [
                ("Meera", "female", "क्या आपके पास आज थोड़ा समय है?", "kyā āpke pās āj thoṛā samay hai?", "Hôm nay anh có chút thời gian không?"),
                ("Pratap", "male", "जी हाँ, मेरे पास शाम को समय है। आपकी कितनी बहनें हैं?", "jī hā̃, mere pās śām ko samay hai. āpkī kitnī bahanẽ haĩ?", "Có chứ, tối nay tôi rảnh. Chị có mấy chị em gái vậy?"),
                ("Meera", "female", "मेरी दो बहनें और एक भाई है।", "merī do bahanẽ aur ek bhāī hai.", "Tôi có hai chị gái và một em trai."),
                ("Pratap", "male", "अच्छा! क्या आपकी छोटी बहन को आज ज़ुकाम है?", "acchā! kyā āpkī choṭī bahan ko āj zukām hai?", "Ồ! Hôm nay em gái chị có bị cảm không?"),
            ],
        ),
    ),

    make_lesson(
        15, 4, "Ngày 54–57",
        "Mong muốn, Sở thích & Cảm giác (को + चाहिए/पसंद/पता)",
        "अप्रत्यक्ष कर्ता: को + चाहिए, पसंद, मालूम/पता",
        "Làm chủ tư duy 'Chủ ngữ gián tiếp' (Dative Subject với को): vật được cần, được thích hay được biết mới là chủ ngữ ngữ pháp chi phối động từ.",
        "X को [मुझे / आपको] + Danh từ Y + चाहिए / पसंद है / पता है",
        "Rupert Snell — Unit 4.4, 7.3 & 13.6 (tr. 55–56, 91, 171)",
        [
            ("Cấu trúc चाहिए (cần / muốn có vật gì)", "मुझे चाय चाहिए (Tôi cần trà — nghĩa đen: 'đối với tôi, trà là thứ được cần'). Chú ý: KHÔNG thêm है sau चाहिए ở hiện tại! Ở quá khứ mới thêm था/थी/थे/थीं khớp với vật được cần (मुझे दो किताबें चाहिए थीं)."),
            ("Cấu trúc पसंद होना (thích) & मालूम / पता होना (biết)", "उसको समोसे पसंद हैं (Anh ấy thích bánh samosa — हैं chia số nhiều theo समोसे!). मुझे मालूम नहीं (Tôi không biết). Với đại từ nhân xưng + को, dạng rút gọn tự nhiên hơn: मुझको → मुझे, तुमको → तुम्हें, हमको → हमें, उसको → उसे."),
            ("Động từ लगना cho cảm giác (đói, khát, nóng, thích)", "मुझे भूख लगी है (Tôi đói — nghĩa đen: 'cơn đói [f.] đã chạm vào tôi'). यह शहर मुझे बहुत अच्छा लगता है (Tôi thấy thành phố này rất tuyệt)."),
        ],
        [
            ("आपको क्या चाहिए? — मुझे गरम चाय चाहिए।", "āpko kyā cāhie? — mujhe garam cāy cāhie.", "Ngài cần gì? — Tôi cần trà nóng.", "आपको (cho ngài) + चाहिए (không thêm है)"),
            ("हमें भारतीय खाना बहुत पसंद है।", "hamẽ bhārtīy khānā bahut pasand hai.", "Chúng tôi rất thích ẩm thực Ấn Độ.", "हमें = हमको + खाना [m.sg] + पसंद है"),
            ("क्या तुम्हें मालूम है कि राज कहाँ है?", "kyā tumhẽ mālūm hai ki rāj kahā̃ hai?", "Cậu có biết Raj đang ở đâu không?", "तुम्हें + मालूम है + कि (rằng)"),
            ("बच्चों को भूख और प्यास लगी है।", "baccõ ko bhūkh aur pyās lagī hai.", "Bọn trẻ đang cảm thấy đói và khát.", "बच्चों को + भूख/प्यास [f.] + लगी है"),
        ],
        [
            ("Cần vật gì (चाहिए)", "मुझे किताब चाहिए", "mujhe kitāb cāhie", "KHÔNG có है sau चाहिए ở thì hiện tại."),
            ("Thích gì (पसंद)", "उसे समोसे पसंद हैं", "use samose pasand haĩ", "Động từ हैं hợp số nhiều với समोसे, KHÔNG hợp với उसे!"),
            ("Rút gọn Đại từ + को", "मुझको → मुझे | हमको → हमें", "mujhe / tumhẽ / hamẽ / use", "Dạng rút gọn chuẩn mực trong khẩu ngữ và văn viết."),
        ],
        ("Sửa lỗi sai trong câu sau: 'मुझे दो किताबें पसंद है।' (Tôi thích hai quyển sách.)", "मुझे दो किताबें पसंद हैं।", "mujhe do kitābẽ pasand haĩ.", "Chủ ngữ ngữ pháp là 'दो किताबें' (số nhiều) nên phải dùng हैं chứ không phải है."),
        [
            {
                "id": "l15_q1", "type": "mcq", "pedagogySource": "Rupert Snell — Unit 4.4 (Dative Subject Agreement)",
                "prompt": "Chọn câu chia động từ CHÍNH XÁC cho 'Anh ấy thích những quả xoài này' (आम ở đây số nhiều):",
                "options": ["उसे ये आम पसंद है।", "उसे ये आम पसंद हैं।", "वह ये आम पसंद है।", "उसे ये आम पसंद हूँ।"],
                "correctAnswer": 1,
                "explanation": "Vì chủ ngữ ngữ pháp là 'ये आम' (số nhiều), động từ phải chia số nhiều हैं।"
            },
            {
                "id": "l15_q2", "type": "transform", "pedagogySource": "Rupert Snell — Exercise 7a.2 (Pronoun + को Reduction)",
                "prompt": "Viết lại câu sau bằng cách chuyển 'हमको' sang dạng rút gọn tự nhiên 'हमें':",
                "sourceSentence": "हमको ठंडा पानी चाहिए।",
                "sourceRoman": "hamko ṭhaṇḍā pānī cāhie. (Chúng tôi cần nước lạnh.)",
                "correctAnswer": "हमें ठंडा पानी चाहिए।", "acceptedAnswers": ["हमें ठंडा पानी चाहिए।", "हमें ठंडा पानी चाहिए"],
                "explanation": "हमको rút gọn tự nhiên thành हमें (hamẽ)."
            },
            {
                "id": "l15_q3", "type": "fill", "pedagogySource": "Usha Jain — Experiencer Construction",
                "prompt": "Điền từ thích hợp (चाहिए / पसंद / मालूम): 'मुझे ___ नहीं कि वह कब आएगा।' (Tôi không biết khi nào anh ấy đến.)",
                "correctAnswer": "मालूम", "acceptedAnswers": ["मालूम", "पता"],
                "explanation": "मुझे मालूम नहीं / मुझे पता नहीं đều là cách nói chuẩn cho 'Tôi không biết'."
            },
            {
                "id": "l15_q4", "type": "dictation", "pedagogySource": "Listening Check",
                "prompt": "Nghe câu về sở thích ẩm thực và chọn đúng đáp án:",
                "audioUrl": "/media/audio/examples/l15_ex2_slow.mp3",
                "options": ["हमें भारतीय खाना बहुत पसंद है।", "आपको क्या चाहिए?", "क्या तुम्हें मालूम है कि राज कहाँ है?", "बच्चों को भूख लगी है।"],
                "correctAnswer": 0,
                "explanation": "भारतीय खाना (ẩm thực Ấn Độ) là danh từ giống đực số ít → पसंद है."
            },
            {
                "id": "l15_q5", "type": "scramble", "pedagogySource": "Dative SOV Assembly",
                "prompt": "Sắp xếp thành câu: 'Tôi cần trà nóng.'",
                "tokens": ["चाहिए", "चाय", "मुझे", "गरम"],
                "correctAnswer": "मुझे गरम चाय चाहिए",
                "explanation": "Chủ thể (मुझे) + Vật cần (गरम चाय) + चाहिए."
            },
        ],
        (
            "Hỏi sở thích tại quán trà",
            "Luyện phản xạ मुझे चाहिए, मुझे पसंद है và मुझे पता है.",
            [
                ("Pratap", "male", "मीरा जी, आपको क्या चाहिए? चाय या कॉफ़ी?", "mīrā jī, āpko kyā cāhie? cāy yā kŏfī?", "Chị Meera, chị dùng gì ạ? Trà hay cà phê?"),
                ("Meera", "female", "मुझे मसाला चाय बहुत पसंद है। आपको भी चाय चाहिए?", "mujhe masālā cāy bahut pasand hai. āpko bhī cāy cāhie?", "Tôi rất thích trà masala. Anh cũng dùng trà chứ?"),
                ("Pratap", "male", "जी हाँ, और मुझे भूख भी लगी है। क्या आपको यहाँ के समोसे पसंद हैं?", "jī hā̃, aur mujhe bhūkh bhī lagī hai. kyā āpko yahā̃ ke samose pasand haĩ?", "Vâng, và tôi cũng thấy đói nữa. Chị có thích bánh samosa ở đây không?"),
                ("Meera", "female", "हाँ, बहुत स्वादिष्ट होते हैं!", "hā̃, bahut svādiṣṭ hote haĩ!", "Có chứ, chúng ngon lắm đấy!"),
            ],
        ),
    ),

    make_lesson(
        16, 4, "Ngày 58–60",
        "Động từ khuyết thiếu: सकना (có thể) & चाहना (muốn làm)",
        "सहायक क्रियाएँ: सकना और चाहना",
        "Phân biệt chuẩn xác 3 tầng khuyết thiếu dễ nhầm nhất của người học: Gốc + सकना (có thể), Nguyên mẫu + चाहना (muốn làm), và Nguyên mẫu + चाहिए (nên làm).",
        "Gốc + सकना (có thể) | Nguyên mẫu (-ना) + चाहना (muốn) | को + Nguyên mẫu + चाहिए (nên)",
        "Rupert Snell — Unit 10.3, 12.3 & 13.2 (tr. 127, 153, 165)",
        [
            ("सकना (có thể) gắn trực tiếp sau GỐC động từ", "Gốc động từ (bỏ -ना) + सकना (chia theo thì/giống/số): मैं हिन्दी बोल सकता हूँ (Tôi có thể nói tiếng Hindi), क्या तुम कल आ सकते हो? (Cậu có thể đến ngày mai không?). Lưu ý: सकना không bao giờ đứng một mình và KHÔNG lấy tiểu từ ने ở quá khứ."),
            ("चाहना (muốn làm) đi sau NGUYÊN MẪU (-ना)", "Chủ ngữ ở Cách trực tiếp (không có को) + Động từ nguyên mẫu (-ना) + चाहना: मैं भारत जाना चाहता हूँ (Tôi muốn đi Ấn Độ — nam), वह उर्दू सीखना चाहती है (Cô ấy muốn học tiếng Urdu — nữ)."),
            ("Bảng đối chiếu vàng của Rupert Snell (Unit 13.2)", "(a) मुझे चाय चाहिए = Tôi cần trà; (b) मुझे चाय पीनी चाहिए = Tôi NÊN uống trà; (c) मैं चाय पीना चाहता हूँ = Tôi MUỐN uống trà. Tuyệt đối không nhầm giữa चाहिए (nên/cần) và चाहना (muốn)."),
        ],
        [
            ("मैं अब धीरे-धीरे हिन्दी पढ़ सकता हूँ।", "maĩ ab dhīre-dhīre hindī paṛh saktā hū̃.", "Bây giờ tôi có thể đọc tiếng Hindi từ từ.", "पढ़ (gốc) + सकता हूँ"),
            ("हम अगले साल भारत जाना चाहते हैं।", "ham agle sāl bhārat jānā cāhte haĩ.", "Năm sau chúng tôi muốn đi Ấn Độ.", "जाना (nguyên mẫu) + चाहते हैं"),
            ("क्या आप मेरी मदद कर सकते हैं?", "kyā āp merī madad kar sakte haĩ?", "Ngài có thể giúp đỡ tôi không?", "कर (gốc) + सकते हैं"),
            ("तुम्हें रोज़ हिन्दी बोलनी चाहिए।", "tumhẽ roz hindī bolnī cāhie.", "Cậu nên nói tiếng Hindi mỗi ngày.", "तुम्हें (को) + बोलनी [f. theo हिन्दी] + चाहिए (nên)"),
        ],
        [
            ("Có thể (सकना)", "पढ़ + सकता हूँ", "paṛh + saktā hū̃", "Gốc động từ trần (bỏ -ना) + सकना chia thì."),
            ("Muốn làm (चाहना)", "पढ़ना + चाहता हूँ", "paṛhnā + cāhtā hū̃", "Giữ nguyên mẫu -ना + चाहना (chủ ngữ trực tiếp)."),
            ("Nên làm (चाहिए)", "तुम्हें + पढ़ना + चाहिए", "tumhẽ paṛhnā cāhie", "Chủ thể lấy को + nguyên mẫu + चाहिए."),
        ],
        ("Dịch sang tiếng Hindi (nam nói): 'Tôi muốn học tiếng Hindi.'", "मैं हिन्दी सीखना चाहता हूँ।", "maĩ hindī sīkhnā cāhtā hū̃.", "Dùng nguyên mẫu सीखना + चाहता हूँ (chủ ngữ trực tiếp मैं)."),
        [
            {
                "id": "l16_q1", "type": "mcq", "pedagogySource": "Rupert Snell — Unit 13.2 (चाहिए vs. चाहना)",
                "prompt": "Câu nào có nghĩa là 'Tôi NÊN uống trà' (lời khuyên/bổn phận) thay vì 'Tôi muốn uống trà'?",
                "options": ["मैं चाय पीना चाहता हूँ।", "मुझे चाय पीनी चाहिए।", "मैं चाय पी सकता हूँ।", "मुझे चाय चाहिए।"],
                "correctAnswer": 1,
                "explanation": "Chủ thể với को + nguyên mẫu + चाहिए diễn đạt nghĩa 'nên / ought to' (पीनी hợp giống cái với चाय)."
            },
            {
                "id": "l16_q2", "type": "fill", "pedagogySource": "Usha Jain — Modal Verb Stem Rule",
                "prompt": "Hoàn thiện câu 'Cô ấy có thể hát' (गाना — hát): 'वह अच्छा ___ सकती है।'",
                "correctAnswer": "गा", "acceptedAnswers": ["गा"],
                "explanation": "Trước सकना phải dùng GỐC động từ trần (bỏ -ना): गाना → गा सकती है।"
            },
            {
                "id": "l16_q3", "type": "transform", "pedagogySource": "Modal Transformation Drill",
                "prompt": "Chuyển câu 'có thể' (सकना) sang câu 'muốn làm' (चाहना):",
                "sourceSentence": "मैं हिन्दी बोल सकता हूँ।",
                "sourceRoman": "maĩ hindī bol saktā hū̃. (Tôi có thể nói tiếng Hindi.)",
                "correctAnswer": "मैं हिन्दी बोलना चाहता हूँ।", "acceptedAnswers": ["मैं हिन्दी बोलना चाहता हूँ।", "मैं हिन्दी बोलना चाहता हूँ"],
                "explanation": "Đổi gốc बोल thành nguyên mẫu बोलना, và thay सकता bằng चाहता।"
            },
            {
                "id": "l16_q4", "type": "dictation", "pedagogySource": "Polite Request Listening",
                "prompt": "Nghe câu nhờ giúp đỡ và chọn đáp án đúng:",
                "audioUrl": "/media/audio/examples/l16_ex3_slow.mp3",
                "options": ["क्या आप मेरी मदद कर सकते हैं?", "मैं अब धीरे-धीरे हिन्दी पढ़ सकता हूँ।", "हम अगले साल भारत जाना चाहते हैं।", "तुम्हें रोज़ हिन्दी बोलनी चाहिए।"],
                "correctAnswer": 0,
                "explanation": "मेरी मदद करना (giúp đỡ tôi — मदद là danh từ giống cái nên dùng मेरी)."
            },
            {
                "id": "l16_q5", "type": "scramble", "pedagogySource": "Modal SOV Assembly",
                "prompt": "Sắp xếp thành câu: 'Năm sau chúng tôi muốn đi Ấn Độ.'",
                "tokens": ["हैं", "चाहते", "जाना", "भारत", "अगले साल", "हम"],
                "correctAnswer": "हम अगले साल भारत जाना चाहते हैं",
                "explanation": "हम + अगले साल + भारत + जाना चाहते हैं।"
            },
        ],
        (
            "Xin lời khuyên học tiếng Hindi",
            "Đối thoại phân biệt सकना, चाहना và चाहिए trong thực tế.",
            [
                ("Pratap", "male", "मीरा जी, मैं जल्दी हिन्दी बोलना चाहता हूँ। मुझे क्या करना चाहिए?", "mīrā jī, maĩ jaldī hindī bolnā cāhtā hū̃. mujhe kyā karnā cāhie?", "Chị Meera, tôi muốn sớm nói được tiếng Hindi. Tôi nên làm gì ạ?"),
                ("Meera", "female", "आपको रोज़ कम से कम एक घंटा अभ्यास करना चाहिए।", "āpko roz kam se kam ek ghaṇṭā abhyās karnā cāhie.", "Anh nên luyện tập ít nhất một tiếng mỗi ngày."),
                ("Pratap", "male", "क्या आप मेरी थोड़ी मदद कर सकती हैं?", "kyā āp merī thoṛī madad kar saktī haĩ?", "Chị có thể giúp tôi một chút được không?"),
                ("Meera", "female", "ज़रूर, हम रोज़ शाम को हिन्दी में बात कर सकते हैं।", "zarūr, ham roz śām ko hindī mẽ bāt kar sakte haĩ.", "Chắc chắn rồi, mỗi tối chúng ta có thể trò chuyện bằng tiếng Hindi."),
            ],
        ),
    ),

    # =========================================================================
    # PHASE 5: PAST TENSES, ERGATIVE NE & COMPOUND VERBS (Days 61-75)
    # =========================================================================
    make_lesson(
        17, 5, "Ngày 61–64",
        "Quá khứ của होना (था/थी/थे/थीं) & Quá khứ tiếp diễn",
        "भूतकाल: था/थी/थे/थीं और अपूर्ण भूतकाल",
        "Kể chuyện quá khứ với 4 dạng biến hình theo giống – số của động từ होना và mở rộng mượt mà sang thì Quá khứ tiếp diễn & Quá khứ thường diễn.",
        "था (m.sg) | थे (m.pl) | थी (f.sg) | थीं (f.pl) — Gốc + रहा/रही/रहे + था/थी/थे/थीं",
        "Rupert Snell — Unit 4.1, 7.1 & 8.1 (tr. 51–52, 88, 100)",
        [
            ("Quá khứ của होना phân biệt rõ 4 giống – số", "Khác với hiện tại (हूँ/है/हो/हैं không phân biệt giống), quá khứ của होना phân biệt hoàn toàn theo giống và số: था (đực ít), थे (đực nhiều / kính trọng nam), थी (cái ít), थीं (cái nhiều / kính trọng nữ — có chấm mũi ं)."),
            ("Quá khứ tiếp diễn (Past Continuous)", "Chỉ cần thay trợ động từ hiện tại bằng था/थी/थे/थीं trong công thức tiếp diễn: मैं कल रात किताब पढ़ रहा था (Tối qua tôi đang đọc sách), वे लड़कियाँ गा रही थीं (Các cô gái ấy đang hát)."),
            ("Quá khứ thường diễn (Past Habitual — 'used to')", "Thay है bằng था trong hiện tại đơn để diễn tả thói quen trong quá khứ: दादी जी शाम को रामायण पढ़ती थीं (Bà nội trước đây thường đọc sử thi Ramayana vào buổi tối)."),
        ],
        [
            ("मैं कल दफ़्तर में था।", "maĩ kal daftar mẽ thā.", "Hôm qua tôi đã ở văn phòng (nam nói).", "कल (hôm qua) + था [m.sg]"),
            ("संगीता कल कॉलेज में नहीं थी।", "saṅgītā kal kŏlej mẽ nahī̃ thī.", "Hôm qua Sangeeta đã không ở trường đại học.", "संगीता [f.sg] + थी"),
            ("जब तुम आए, मैं चाय पी रहा था।", "jab tum āe, maĩ cāy pī rahā thā.", "Khi cậu đến, tôi đang uống trà.", "पी रहा था (Quá khứ tiếp diễn)"),
            ("पिताजी पहले कॉलेज में पढ़ाते थे।", "pitājī pahle kŏlej mẽ paṛhāte थे।".replace("थे।", "थे।"), "Trước đây cha tôi từng dạy ở trường đại học.", "पढ़ाते थे (Quá khứ thói quen kính trọng)"),
        ],
        [
            ("4 dạng Quá khứ होना", "था / थे / थी / थीं", "thā / the / thī / thī̃", "Phân biệt chặt chẽ थी (cái ít) và थीं (cái nhiều/kính trọng)."),
            ("Quá khứ tiếp diễn", "बोल रहा था / बोल रही थी", "bol rahā thā / bol rahī thī", "Hành động đang diễn ra tại một thời điểm quá khứ."),
            ("Quá khứ thói quen", "बोलता था / बोलती थी", "boltā thā / boltī thī", "Tương đương 'used to' trong tiếng Anh."),
        ],
        ("Điền đúng trợ động từ quá khứ của होना: 'माँ घर पर नहीं ___ ।' (Mẹ đã không ở nhà — lưu ý kính trọng nữ).", "माँ घर पर नहीं थीं।", "mā̃ ghar par nahī̃ thī̃.", "माँ (mẹ) được chia ở số nhiều kính trọng giống cái → थीं (thī̃)."),
        [
            {
                "id": "l17_q1", "type": "fill", "pedagogySource": "Rupert Snell — Unit 4.1 (Past Copula)",
                "prompt": "Điền dạng quá khứ của होना (था / थी / थे / थीं): 'दोनों बच्चे बीमार ___ ।'",
                "correctAnswer": "थे", "acceptedAnswers": ["थे"],
                "explanation": "दोनों बच्चे (cả hai đứa trẻ — giống đực số nhiều) đi với थे।"
            },
            {
                "id": "l17_q2", "type": "transform", "pedagogySource": "Rupert Snell — Exercise 7b.1 (Present → Past Tense)",
                "prompt": "Chuyển câu Hiện tại thói quen sau sang Quá khứ thói quen ('used to'):",
                "sourceSentence": "अरुण अपने भाई के साथ रहता है।",
                "sourceRoman": "aruṇ apne bhāī ke sāth rahtā hai. (Arun sống cùng anh trai.)",
                "correctAnswer": "अरुण अपने भाई के साथ रहता था।", "acceptedAnswers": ["अरुण अपने भाई के साथ रहता था।", "अरुण अपने भाई के साथ रहता था"],
                "explanation": "Đổi trợ động từ है thành था (hợp giống đực số ít với अरुण)."
            },
            {
                "id": "l17_q3", "type": "mcq", "pedagogySource": "Usha Jain — Feminine Plural Nasalization",
                "prompt": "Câu nào viết ĐÚNG cho 'Những quyển sách đã ở trên bàn' (किताबें — giống cái số nhiều)?",
                "options": ["किताबें मेज़ पर थी।", "किताबें मेज़ पर थीं।", "किताबें मेज़ पर थे।", "किताबें मेज़ पर था।"],
                "correctAnswer": 1,
                "explanation": "Giống cái số nhiều bắt buộc có dấu mũi hóa trên थीं (thī̃)."
            },
            {
                "id": "l17_q4", "type": "dictation", "pedagogySource": "Past Continuous Listening",
                "prompt": "Nghe câu quá khứ tiếp diễn và chọn đáp án đúng:",
                "audioUrl": "/media/audio/examples/l17_ex3_slow.mp3",
                "options": ["जब तुम आए, मैं चाय पी रहा था।", "मैं कल दफ़्तर में था।", "संगीता कल कॉलेज में नहीं थी।", "पिताजी पहले कॉलेज में पढ़ाते थे।"],
                "correctAnswer": 0,
                "explanation": "पी रहा था diễn tả hành động uống trà đang diễn ra tại mốc thời điểm quá khứ."
            },
            {
                "id": "l17_q5", "type": "scramble", "pedagogySource": "SOV Past Assembly",
                "prompt": "Sắp xếp thành câu: 'Hôm qua Sangeeta đã không ở trường đại học.'",
                "tokens": ["थी", "नहीं", "कॉलेज में", "कल", "संगीता"],
                "correctAnswer": "संगीता कल कॉलेज में नहीं थी",
                "explanation": "संगीता + कल + कॉलेज में + नहीं थी।"
            },
        ],
        (
            "Hỏi thăm chuyện ngày hôm qua",
            "Phỏng theo Dialogue 4a (Rupert Snell): Hỏi lý do vắng mặt hôm qua.",
            [
                ("Meera", "female", "प्रताप, कल तुम क्लास में क्यों नहीं थे? तुम कहाँ थे?", "pratāp, kal tum klās mẽ kyõ nahī̃ the? tum kahā̃ the?", "Pratap, hôm qua sao cậu không đến lớp? Cậu ở đâu thế?"),
                ("Pratap", "male", "मैं घर पर था। मेरे कुछ पुराने दोस्त आए हुए थे।", "maĩ ghar par thā. mere kuch purāne dost āe hue the.", "Mình ở nhà. Có vài người bạn cũ của mình ghé chơi."),
                ("Meera", "female", "अच्छा! तीन बजे तुम लोग क्या कर रहे थे?", "acchā! tīn baje tum log kyā kar rahe the?", "À thế à! Lúc ba giờ các cậu đang làm gì thế?"),
                ("Pratap", "male", "हम लोग चाय पी रहे थे और भारत की यात्रा के बारे में बात कर रहे थे।", "ham log cāy pī rahe the aur bhārat kī yātrā ke bāre mẽ bāt kar rahe the.", "Bọn mình đang uống trà và trò chuyện về chuyến đi Ấn Độ."),
            ],
        ),
    ),

    make_lesson(
        18, 5, "Ngày 65–68",
        "Quá khứ đơn Nội động từ (không ने) & जाना (गया/गई)",
        "अकर्मक क्रियाओं का भूतकाल",
        "Phân biệt rạch ròi Nội động từ (không cần tân ngữ trực tiếp) để chia Quá khứ đơn khớp trực tiếp với Chủ ngữ, cùng 2 động từ bất quy tắc siêu phổ biến जाना và होना.",
        "Gốc + आ (m.sg) / ए (m.pl) / ई (f.sg) / ईं (f.pl) | जाना → गया / गए / गई / गईं",
        "Rupert Snell — Unit 11.1 & 11.2 (tr. 136–138); Usha Jain — Ch. 11",
        [
            ("Nội động từ (Intransitive Verbs) KHÔNG lấy tiểu từ ने", "Các động từ chỉ di chuyển hoặc biến đổi trạng thái như जाना (đi), आना (đến), उठना (dậy), बैठना (ngồi), पहुँचना (tới nơi), लौटना (quay về), सोना (ngủ), रहना (sống) — cùng một ngoại lệ là लाना (mang đến) — luôn chia phân từ hoàn thành khớp trực tiếp với CHỦ NGỮ."),
            ("Quy tắc thêm य khi gốc kết thúc bằng nguyên âm", "Khi gốc động từ kết thúc bằng nguyên âm (आ- từ आना, सो- từ सोना), ta chèn âm đệm य trước đuôi -आ: आया (m.sg), आए (m.pl), आई (f.sg), आईं (f.pl)."),
            ("Bất quy tắc quan trọng nhất: जाना và होना", "जाना (đi) biến đổi hoàn toàn thành गया (m.sg), गए (m.pl), गई (f.sg), गईं (f.pl). होना (xảy ra) biến thành हुआ, हुए, हुई, हुईं (क्या हुआ? — Có chuyện gì xảy ra vậy?)."),
        ],
        [
            ("मैं कल रात दिल्ली लौटा।", "maĩ kal rāt dillī lauṭā.", "Tối qua tôi đã trở về Delhi (nam nói).", "लौटना → लौटा [m.sg]"),
            ("लड़कियाँ सुबह बनारस पहुँचीं।", "laṛkiyā̃ subah banāras pahũcī̃.", "Các cô gái đã đến Banaras vào buổi sáng.", "पहुँचना → पहुँचीं [f.pl]"),
            ("वह अपने दोस्तों के साथ नेपाल गया था।", "vah apne dostõ ke sāth nepāl gayā thā.", "Anh ấy đã đi Nepal cùng bạn bè (quá khứ xa).", "जाना → गया + था (quá khứ hoàn thành)"),
            ("क्या हुआ? कोई समस्या हुई है?", "kyā huā? koī samasyā huī hai?", "Có chuyện gì xảy ra thế? Có vấn đề gì à?", "होना → हुआ [m.] / हुई [f. theo समस्या]"),
        ],
        [
            ("Nội động từ chuẩn", "उठा / उठे / उठी / उठीं", "uṭhā / uṭhe / uṭhī / uṭhī̃", "Phân từ hoàn thành khớp trực tiếp với chủ ngữ."),
            ("Gốc nguyên âm (+ य)", "आया / आए / आई / आईं", "āyā / āe / āī / āī̃", "आना (đến), सोना (ngủ → सोया), रोना (khóc → रोया)."),
            ("Bất quy tắc जाना", "गया / गए / गई / गईं", "gayā / gae / gaī / gaī̃", "मैं गया (nam), मैं गई (nữ), हम गए (chúng tôi)."),
        ],
        ("Điền dạng quá khứ đơn của 'जाना' (đi) cho chủ ngữ nữ 'संगीता': 'संगीता बाज़ार ___ ।'", "संगीता बाज़ार गई।", "saṅgītā bāzār gaī.", "जाना bất quy tắc ở giống cái số ít là गई (gaī)."),
        [
            {
                "id": "l18_q1", "type": "fill", "pedagogySource": "Rupert Snell — Unit 11.2 (Irregular जाना)",
                "prompt": "Chia 'जाना' (đi) ở Quá khứ đơn cho chủ ngữ số nhiều 'मेरे लड़के' (các con trai tôi): 'मेरे लड़के भारत ___ ।'",
                "correctAnswer": "गए", "acceptedAnswers": ["गए", "गये"],
                "explanation": "मेरे लड़के (đực số nhiều) → गए (gae)."
            },
            {
                "id": "l18_q2", "type": "transform", "pedagogySource": "Rupert Snell — Exercise 11a.1 (Tense Aspect Expansion)",
                "prompt": "Chuyển câu Quá khứ đơn sau sang Quá khứ hoàn thành (thêm trợ động từ था/थी/थे/थीं thích hợp):",
                "sourceSentence": "वे तीन बार गंगा देखने गईं।",
                "sourceRoman": "ve tīn bār gaṅgā dekhne gaī̃. (Họ [nữ] đã đi ngắm sông Hằng 3 lần.)",
                "correctAnswer": "वे तीन बार गंगा देखने गई थीं।", "acceptedAnswers": ["वे तीन बार गंगा देखने गई थीं।", "वे तीन बार गंगा देखने गई थीं", "वे तीन बार गंगा देखने गईं थीं।"],
                "explanation": "Khi thêm trợ động từ थीं (đã mang dấu mũi hóa), गई bỏ dấu mũi hóa: गई थीं।"
            },
            {
                "id": "l18_q3", "type": "mcq", "pedagogySource": "Rupert Snell — Unit 11.2 Exception",
                "prompt": "Động từ nào sau đây tuy có tân ngữ ('mang đến') nhưng KHÔNG BAO GIỜ lấy tiểu từ ने ở thì quá khứ?",
                "options": ["लिखना (viết)", "लाना (mang đến)", "ख़रीदना (mua)", "खाना (ăn)"],
                "correctAnswer": 1,
                "explanation": "लाना (lānā — mang đến) là ngoại lệ nổi tiếng: luôn chia như nội động từ (वह दवा लाया है — không dùng उसने)."
            },
            {
                "id": "l18_q4", "type": "dictation", "pedagogySource": "Listening Check",
                "prompt": "Nghe câu hỏi về sự việc vừa xảy ra và chọn đáp án đúng:",
                "audioUrl": "/media/audio/examples/l18_ex4_slow.mp3",
                "options": ["क्या हुआ? कोई समस्या हुई है?", "मैं कल रात दिल्ली लौटा।", "लड़कियाँ सुबह बनारस पहुँचीं।", "वह नेपाल गया था।"],
                "correctAnswer": 0,
                "explanation": "हुआ (đực mặc định với क्या) và हुई (cái theo समस्या)."
            },
            {
                "id": "l18_q5", "type": "scramble", "pedagogySource": "SOV Past Intransitive",
                "prompt": "Sắp xếp thành câu: 'Tối qua tôi đã trở về Delhi.'",
                "tokens": ["लौटा", "दिल्ली", "कल रात", "मैं"],
                "correctAnswer": "मैं कल रात दिल्ली लौटा",
                "explanation": "मैं + कल रात + दिल्ली + लौटा।"
            },
        ],
        (
            "Trở về lớp học sau chuyến đi Nepal",
            "Phỏng theo Dialogue 11a (Rupert Snell): Kể lại hành trình bằng các nội động từ.",
            [
                ("Meera", "female", "अरे प्रताप! तुम बहुत दिनों बाद आए हो। क्या बाहर गए थे?", "are pratāp! tum bahut dinõ bād āe ho. kyā bāhar gae the?", "Ồ Pratap! Lâu lắm rồi cậu mới đến lớp. Cậu đi xa về à?"),
                ("Pratap", "male", "जी हाँ, मैं काठमांडू गया था। अभी कल रात ही दिल्ली लौटा।", "jī hā̃, maĩ kāṭhmāṇḍū gayā thā. abhī kal rāt hī dillī lauṭā.", "Vâng, em đi Kathmandu ạ. Mới tối qua em mới về tới Delhi."),
                ("Meera", "female", "वहाँ सब ठीक रहा? कोई परेशानी तो नहीं हुई?", "vahā̃ sab ṭhīk rahā? koī pareśānī to nahī̃ huī?", "Ở đó mọi chuyện ổn chứ? Không có rắc rối gì xảy ra chứ?"),
                ("Pratap", "male", "जी नहीं, बहुत मज़ा आया और हम समय पर लौट आए।", "jī nahī̃, bahut mazā āyā aur ham samay par lauṭ āe.", "Dạ không, rất vui và bọn em đã về đúng giờ."),
            ],
        ),
    ),

    make_lesson(
        19, 5, "Ngày 69–72",
        "Cửa ải tiểu từ ने (Ergative) — Chia động từ theo Tân ngữ",
        "ने कारक (सकर्मक क्रियाओं का भूतकाल)",
        "Chinh phục điểm ngữ pháp đặc sắc nhất của tiếng Hindi: với ngoại động từ ở thì hoàn thành, chủ ngữ nhận tiểu từ ने (Cách xiên) còn động từ quay sang hòa hợp giống – số với TÂN NGỮ TRỰC TIẾP.",
        "[Chủ ngữ + ने] + [Tân ngữ Y] + [Động từ chia theo Y]  |  Nếu Y có को → Động từ khóa cứng m.sg (-आ)",
        "Rupert Snell — Unit 11.3 & 11.4 (tr. 140–146); Usha Jain — Ch. 12",
        [
            ("Cơ chế Tác cách (Ergative Alignment với ने)", "Trong quá khứ đơn / hiện tại hoàn thành / quá khứ hoàn thành của ngoại động từ (खाना, पढ़ना, लिखना, ख़रीदना, देखना, करना), chủ thể hành động PHẢI mang giới từ ने. Vì ने 'chặn' chủ ngữ lại, động từ bỏ qua chủ ngữ mà chia theo GIỐNG & SỐ của TÂN NGỮ: लड़के ने किताब पढ़ी (Cậu bé đã đọc quyển sách — पढ़ी chia giống cái theo किताब!)."),
            ("Quy tắc khóa cứng khi Tân ngữ có को (hoặc không có tân ngữ)", "Nếu tân ngữ trực tiếp được đánh dấu bằng को (ví dụ chỉ người hoặc vật xác định), động từ bị chặn cả hai đầu nên KHÓA CỨNG ở giống đực số ít (-आ): उसने किताबें पढ़ीं → उसने किताबों को पढ़ा।"),
            ("Đại từ đặc biệt trước ने & 4 động từ bất quy tắc", "मैं → मैंने, तू → तूने, यह → इसने, वह → उसने, ये → इन्होंने, वे → उन्होंने। 4 ngoại động từ bất quy tắc: करना → किया/किए/की/कीं; लेना → लिया/लिए/ली/लीं; देना → दिया/दिए/दी/दीं; पीना → पिया/पिए/पी/पीं."),
        ],
        [
            ("लड़के ने एक चिट्ठी लिखी।", "laṛke ne ek ciṭṭhī likhī.", "Cậu bé đã viết một lá thư.", "लड़के ने [Cách xiên] + चिट्ठी [f.sg] + लिखी [f.sg]"),
            ("राम ने दस प्याले ख़रीदे हैं।", "rām ne das pyāle ḵẖarīde haĩ.", "Ram đã mua mười chiếc cốc.", "प्याले [m.pl] + ख़रीदे हैं [m.pl]"),
            ("मैंने चाय पी और रोटी खाई।", "maĩne cāy pī aur roṭī khāī.", "Tôi đã uống trà và ăn bánh roti.", "चाय [f.] → पी | रोटी [f.] → खाई (dù người nói là nam!)"),
            ("उसने दोनों किताबों को पढ़ा।", "usne donõ kitābõ ko paṛhā.", "Anh ấy/Cô ấy đã đọc cả hai quyển sách đó.", "Có को sau tân ngữ → động từ khóa cứng m.sg पढ़ा"),
        ],
        [
            ("Hòa hợp theo Tân ngữ", "लड़के ने चिट्ठी लिखी", "laṛke ne ciṭṭhī likhī", "Động từ लिखी khớp giống cái với चिट्ठी, không khớp लड़का!"),
            ("Khóa cứng khi có को", "उसने खिड़की खोली → खिड़की को खोला", "kholī → kholā", "Thêm को sau tân ngữ trực tiếp đẩy động từ về mặc định -आ."),
            ("4 bất quy tắc ने", "किया / लिया / दिया / पिया", "kiyā / liyā / diyā / piyā", "Tương ứng với करना, लेना, देना, पीना (cái: की, ली, दी, पी)."),
        ],
        ("Điền đúng dạng quá khứ của 'ख़रीदना' (mua): 'प्रताप ने दो मूर्तियाँ ___ ।' (biết मूर्तियाँ là giống cái số nhiều).", "प्रताप ने दो मूर्तियाँ ख़रीदीं।", "pratāp ne do mūrtiyā̃ ḵẖarīdī̃.", "Tân ngữ मूर्तियाँ giống cái số nhiều không có को → ख़रीदीं."),
        [
            {
                "id": "l19_q1", "type": "transform", "pedagogySource": "Rupert Snell — Exercise 11c.1 (Adding को to Direct Object)",
                "prompt": "Thêm को vào sau tân ngữ trực tiếp (chú ý Cách xiên và quy tắc khóa cứng động từ về -आ):",
                "sourceSentence": "उसने खिड़की खोली।",
                "sourceRoman": "usne khiṛkī kholī. (Anh ấy đã mở cửa sổ.)",
                "correctAnswer": "उसने खिड़की को खोला।", "acceptedAnswers": ["उसने खिड़की को खोला।", "उसने खिड़की को खोला"],
                "explanation": "Khi thêm को vào खिड़की, động từ खोली (cái) lập tức chuyển về mặc định giống đực số ít खोला।"
            },
            {
                "id": "l19_q2", "type": "transform", "pedagogySource": "Rupert Snell — Exercise 11c.2 (Removing को from Direct Object)",
                "prompt": "Bỏ को khỏi tân ngữ trực tiếp để động từ quay lại hòa hợp với tân ngữ:",
                "sourceSentence": "उसने दोनों किताबों को पढ़ा।",
                "sourceRoman": "usne donõ kitābõ ko paṛhā. (Anh ấy đã đọc cả hai quyển sách.)",
                "correctAnswer": "उसने दोनों किताबें पढ़ीं।", "acceptedAnswers": ["उसने दोनों किताबें पढ़ीं।", "उसने दोनों किताबें पढ़ीं"],
                "explanation": "Bỏ को: किताबों (xiên) quay về किताबें (trực tiếp, f.pl), động từ पढ़ा đổi thành पढ़ीं (f.pl)."
            },
            {
                "id": "l19_q3", "type": "fill", "pedagogySource": "Usha Jain — Ergative Irregulars",
                "prompt": "Điền dạng hoàn thành của 'करना' (làm) hợp với tân ngữ giống cái 'कोशिश' (nỗ lực): 'मैंने बहुत कोशिश ___ ।'",
                "correctAnswer": "की", "acceptedAnswers": ["की"],
                "explanation": "करना bất quy tắc: किया (m.sg), किए (m.pl), की (f.sg — hợp với कोशिश)."
            },
            {
                "id": "l19_q4", "type": "mcq", "pedagogySource": "Rupert Snell — Special Pronouns + ने",
                "prompt": "Khi đại từ số nhiều 'वे' (họ / ngài ấy) kết hợp với tiểu từ ने, dạng đúng là gì?",
                "options": ["वेने", "उनने", "उन्होंने", "उसने"],
                "correctAnswer": 2,
                "explanation": "ये + ने = इन्होंने; वे + ने = उन्होंने (unhõne) — dạng hợp nhất đặc biệt."
            },
            {
                "id": "l19_q5", "type": "dictation", "pedagogySource": "Ergative Listening Drill",
                "prompt": "Nghe câu có tiểu từ ने và chọn đúng đáp án:",
                "audioUrl": "/media/audio/examples/l19_ex3_slow.mp3",
                "options": ["मैंने चाय पी और रोटी खाई।", "लड़के ने एक चिट्ठी लिखी।", "राम ने दस प्याले ख़रीदे हैं।", "उसने दोनों किताबों को पढ़ा।"],
                "correctAnswer": 0,
                "explanation": "Dù giọng nam đọc nhưng động từ vẫn là पी và खाई vì hòa hợp với चाय [f.] và रोटी [f.]."
            },
        ],
        (
            "Kể về những món đồ đã mua ở Nepal",
            "Phỏng theo Dialogue 11b (Rupert Snell): Thực hành chuẩn cấu trúc tiểu từ ने.",
            [
                ("Meera", "female", "प्रताप, नेपाल में तुमने क्या-क्या ख़रीदा?", "pratāp, nepāl mẽ tumne kyā-kyā ḵẖarīdā?", "Pratap, ở Nepal cậu đã mua những gì thế?"),
                ("Pratap", "male", "मैंने दो चाँदी की मूर्तियाँ ख़रीदीं और कुछ नेपाली शब्द सीखे।", "maĩne do cā̃dī kī mūrtiyā̃ ḵẖarīdī̃ aur kuch nepālī śabd sīkhe.", "Em đã mua hai bức tượng bạc và học được vài từ tiếng Nepal."),
                ("Meera", "female", "क्या तुमने वहाँ बहुत-से फ़ोटो खींचे?", "kyā tumne vahā̃ bahut-se foṭo khī̃ce?", "Cậu có chụp nhiều ảnh ở đó không?"),
                ("Pratap", "male", "जी हाँ, मैंने पचास से ज़्यादा फ़ोटो खींचे और माँ को भी भेजे।", "jī hā̃, maĩne pacās se zyādā foṭo khī̃ce aur mā̃ ko bhī bheje.", "Vâng, em chụp hơn năm mươi tấm và cũng đã gửi cho mẹ nữa."),
            ],
        ),
    ),

    make_lesson(
        20, 5, "Ngày 73–75",
        "Động từ ghép bản xứ (लेना, देना, जाना)",
        "संयुक्त क्रियाएँ (Compound Verbs)",
        "Nâng tầm tiếng Hindi từ 'đúng ngữ pháp' sang 'tự nhiên như người bản xứ' bằng cách phối hợp gốc động từ chính với 3 trợ động từ sắc thái: जाना (hoàn tất), लेना (hướng về mình), देना (hướng ra ngoài).",
        "Gốc động từ chính + जाना (trọn vẹn) / लेना (cho mình) / देना (cho người khác)",
        "Rupert Snell — Unit 12.4 (tr. 155–157); Usha Jain — Ch. 16",
        [
            ("Trợ động từ जाना — Trọn vẹn, dứt khoát, chuyển trạng thái", "Trong động từ ghép, trợ động từ mất nghĩa đen để tô màu sắc thái cho động từ chính: बैठना (ngồi) → बैठ जाना (ngồi xuống); खाना (ăn) → खा जाना (ăn sạch hết); समझना (hiểu) → समझ जाना (chợt hiểu ra); सोना (ngủ) → सो जाना (ngủ thiếp đi)."),
            ("Đối lập kinh điển của Rupert Snell: लेना vs. देना", "लेना gợi ý lợi ích hướng VỀ PHÍA người làm (कविता पढ़ लो 'đọc bài thơ cho riêng mình', पता लिख लो 'ghi chép lại địa chỉ cho mình'). Ngược lại, देना gợi ý hành động hướng RA NGOÀI vì người khác (कविता पढ़ दो 'đọc to bài thơ cho người khác nghe', पता लिख दो 'viết ra địa chỉ đưa cho họ')."),
            ("Quy tắc ने cực kỳ gọn với động từ ghép", "Động từ ghép CHỈ lấy tiểu từ ने ở quá khứ khi CẢ động từ chính LẪN trợ động từ đều lấy ने! Do đó: खा लेना / लिख देना LẤY ने (मैंने सारा काम कर लिया है), nhưng खा जाना / पी जाना KHÔNG LẤY ने (छोटू आधी बोतल पी गया — vì जाना không lấy ने)."),
        ],
        [
            ("मैंने सारा काम ख़त्म कर लिया है।", "maĩne sārā kām ḵẖatm kar liyā hai.", "Tôi đã hoàn thành xong hết mọi việc rồi (nhẹ nhõm).", "कर + लेना (lợi ích/thành quả cho bản thân, lấy ने)"),
            ("माँ ने हमें सारी कहानी सुना दी।", "mā̃ ne hamẽ sārī kahānī sunā dī.", "Mẹ đã kể hết cả câu chuyện cho chúng tôi nghe.", "सुना + देना (hướng tới người nghe, दी hợp với कहानी [f.])"),
            ("तुम मेरी बात समझ गए होगे।", "tum merī bāt samajh gae hoge.", "Chắc cậu đã hiểu ra ý của mình rồi.", "समझ + जाना (chuyển trạng thái nhận thức, không lấy ने)"),
            ("बच्चे नौ बजे सो जाते हैं।", "bacce nau baje so jāte haĩ.", "Bọn trẻ thường ngủ thiếp đi lúc chín giờ.", "सो + जाना (chuyển sang trạng thái ngủ)"),
        ],
        [
            ("जाना (Hoàn tất / Đổi trạng thái)", "बैठना → बैठ जाना | समझना → समझ जाना", "baiṭh jānā / samajh jānā", "KHÔNG lấy ने ở quá khứ dù động từ chính là ngoại động từ."),
            ("लेना (Hướng vào mình)", "पता लिख लो", "patā likh lo", "Ghi lại địa chỉ cho chính mình (lấy ने ở quá khứ)."),
            ("देना (Hướng ra ngoài)", "पता लिख दो", "patā likh do", "Viết địa chỉ ra đưa cho người khác (lấy ने ở quá khứ)."),
        ],
        ("Điền trợ động từ ghép thích hợp (लेना hay देना): 'मेहमान को पानी पिला ___ ।' (Hãy mời khách uống nước — hướng tới người khác).", "मेहमान को पानी पिला दो।", "mehmān ko pānī pilā do.", "Hành động phục vụ hướng tới người khác dùng trợ động từ देना (दो / दीजिए)."),
        [
            {
                "id": "l20_q1", "type": "mcq", "pedagogySource": "Rupert Snell — Unit 12.4 (लेना vs. देना Contrast)",
                "prompt": "Sự khác biệt sắc thái giữa 'यह पता लिख लो' và 'यह पता लिख दो' là gì?",
                "options": ["Không có khác biệt nào", "लिख लो = ghi lại cho chính mình; लिख दो = viết ra đưa cho người khác", "लिख लो ở quá khứ; लिख दो ở tương lai", "लिख लो lịch sự hơn लिख दो"],
                "correctAnswer": 1,
                "explanation": "लेना hướng lợi ích về chủ thể; देना hướng hành động ra ngoài phục vụ người khác."
            },
            {
                "id": "l20_q2", "type": "transform", "pedagogySource": "Rupert Snell — Exercise 12b.2 (Compound Verb Drill)",
                "prompt": "Hoàn thiện câu bằng động từ ghép với 'लेना' ở hiện tại đơn (hàm ý 'cũng nói được chút ít'):",
                "sourceSentence": "मैं थोड़ी हिन्दी बोलता हूँ।",
                "sourceRoman": "maĩ thoṛī hindī boltā hū̃. (+ लेना)",
                "correctAnswer": "मैं थोड़ी हिन्दी बोल लेता हूँ।", "acceptedAnswers": ["मैं थोड़ी हिन्दी बोल लेता हूँ।", "मैं थोड़ी हिन्दी बोल लेता हूँ"],
                "explanation": "बोल लेना diễn tả khả năng tự xoay xở được chút ít một cách khiêm tốn, rất bản xứ."
            },
            {
                "id": "l20_q3", "type": "mcq", "pedagogySource": "Rupert Snell — Ergative Rule in Compound Verbs",
                "prompt": "Câu nào viết ĐÚNG ngữ pháp khi ghép ngoại động từ पीना (uống) với trợ động từ जाना (uống cạn)?",
                "options": ["उसने सारा दूध पी गया।", "वह सारा दूध पी गया।", "उसने सारा दूध पी गई।", "वह सारा दूध पी लिया।"],
                "correctAnswer": 1,
                "explanation": "Vì trợ động từ जाना không lấy ने, toàn bộ tổ hợp पी जाना KHÔNG dùng ने → वह सारा दूध पी गया।"
            },
            {
                "id": "l20_q4", "type": "fill", "pedagogySource": "Usha Jain — Compound Auxiliaries",
                "prompt": "Điền dạng quá khứ của 'देना' (हợp giống đực số ít với सामान): 'मैंने सामान कमरे में रख ___ ।'",
                "correctAnswer": "दिया", "acceptedAnswers": ["दिया"],
                "explanation": "रख देना (đặt xuống/để lại) → मैंने सामान कमरे में रख दिया।"
            },
            {
                "id": "l20_q5", "type": "scramble", "pedagogySource": "Compound SOV Assembly",
                "prompt": "Sắp xếp thành câu: 'Tôi đã hoàn thành xong hết mọi việc rồi.'",
                "tokens": ["है", "कर लिया", "ख़त्म", "काम", "सारा", "मैंने"],
                "correctAnswer": "मैंने सारा काम ख़त्म कर लिया है",
                "explanation": "मैंने + सारा काम + ख़त्म कर लिया है।"
            },
        ],
        (
            "Chuẩn bị cho bữa tối đón khách",
            "Phỏng theo Dialogue 12b (Rupert Snell): Dùng dày đặc động từ ghép tự nhiên.",
            [
                ("Kamala", "female", "अरुण, ज़रा उस कमरे से एक कुर्सी ले आना और यहाँ रख देना।", "aruṇ, zarā us kamre se ek kursī le ānā aur yahā̃ rakh denā.", "Arun, qua phòng kia lấy giúp chị một cái ghế rồi đặt ở đây nhé."),
                ("Pratap", "male", "जी भाभी, मैं अभी ले आता हूँ। क्या खाना बन गया है?", "jī bhābhī, maĩ abhī le ātā hū̃. kyā khānā ban gayā hai?", "Vâng chị dâu, em đi lấy ngay. Cơm nấu xong rồi chứ ạ?"),
                ("Kamala", "female", "हाँ, मैंने सारी सब्ज़ी बना ली है। अब चाय भी बना देती हूँ।", "hā̃, maĩne sārī sabzī banā lī hai. ab cāy bhī banā detī hū̃.", "Rồi, chị đã nấu xong hết món rau rồi. Giờ chị pha trà luôn cho mọi người."),
                ("Pratap", "male", "बहुत बढ़िया! मैं सब मेहमानों को बुला लेता हूँ।", "bahut baṛhiyā! maĩ sab mehmānõ ko bulā letā hū̃.", "Tuyệt quá! Để em gọi tất cả khách vào."),
            ],
        ),
    ),

    # =========================================================================
    # PHASE 6: COMPLEX CLAUSES, COLLOQUIAL FLUENCY & CAPSTONE (Days 76-90)
    # =========================================================================
    make_lesson(
        21, 6, "Ngày 76–79",
        "Liên từ nguyên nhân & tương phản (क्योंकि, लेकिन, इसलिए, कि)",
        "संयोजक अव्यय और मिश्र वाक्य",
        "Nối các mệnh đề đơn thành đoạn văn mạch lạc có lập luận nguyên nhân – kết quả, nhượng bộ tương phản và lời nói gián tiếp với liên từ कि.",
        "क्योंकि (vì) | इसलिए (vì vậy) | लेकिन / मगर (nhưng) | कि (rằng)",
        "Rupert Snell — Unit 4.4, 17.2 (tr. 56, 219); Usha Jain — Ch. 18",
        [
            ("Liên từ कि (rằng) giữ nguyên trật tự câu gốc", "Trong lời nói gián tiếp tiếng Hindi, mệnh đề sau कि thường giữ NGUYÊN đại từ và thì của người nói gốc (khác tiếng Anh không lùi thì): उसने कहा कि मैं कल आऊँगा (Anh ấy nói rằng 'tôi sẽ đến ngày mai' = anh ấy sẽ đến hôm sau)."),
            ("Nguyên nhân – Kết quả (क्योंकि vs. इसलिए)", "क्योंकि (kyõki — bởi vì) mở đầu mệnh đề nguyên nhân; इसलिए (islie — vì vậy) mở đầu mệnh đề kết quả; còn इसी लिए nhấn mạnh 'chính vì lý do đó'."),
            ("Tương phản & Nhượng bộ (लेकिन / पर / हालाँकि... फिर भी...)", "Khẩu ngữ thường dùng लेकिन, पर hoặc मगर ('nhưng'). Để diễn tả 'Mặc dù... nhưng vẫn...', dùng cặp liên từ học thuật हालाँकि... फिर भी... (हालाँकि बारिश हो रही थी, फिर भी हम गए)."),
        ],
        [
            ("मैं आज बाहर नहीं गया क्योंकि बहुत बारिश हो रही थी।", "maĩ āj bāhar nahī̃ gayā kyõki bahut bāriś ho rahī thī.", "Hôm nay tôi không ra ngoài vì trời mưa rất to.", "क्योंकि (bởi vì) nối hai mệnh đề quá khứ"),
            ("दिल्ली सुंदर है, लेकिन हवा थोड़ी गर्म है।", "dillī sundar hai, lekin havā thoṛī garm hai.", "Delhi rất đẹp, nhưng không khí hơi nóng.", "लेकिन (nhưng) tạo tương phản"),
            ("मुझे काम था, इसलिए मैं समय पर नहीं आ सका।", "mujhe kām thā, islie maĩ samay par nahī̃ ā sakā.", "Tôi có việc bận nên không thể đến đúng giờ.", "इसलिए (vì thế) + आ सका (có thể đến)"),
            ("हालाँकि हिन्दी थोड़ी कठिन है, फिर भी बहुत रोचक है।", "hālā̃ki hindī thoṛī kaṭhin hai, phir bhī bahut rocak hai.", "Mặc dù tiếng Hindi hơi khó, nhưng vẫn rất thú vị.", "हालाँकि... फिर भी... (Mặc dù... nhưng vẫn...)"),
        ],
        [
            ("Nguyên nhân & Kết quả", "क्योंकि ... / इसलिए ...", "kyõki ... / islie ...", "Đưa lý do (क्योंकि) hoặc rút ra hệ quả (इसलिए)."),
            ("Lời nói gián tiếp", "उसने कहा कि ...", "usne kahā ki ...", "Sau कि giữ nguyên thì tự nhiên của lời nói trực tiếp."),
            ("Nhượng bộ học thuật", "हालाँकि ..., फिर भी ...", "hālā̃ki ..., phir bhī ...", "Cặp liên từ bắt buộc đi đôi trong văn phong chuẩn (Snell 17.2)."),
        ],
        ("Điền liên từ thích hợp (क्योंकि / इसलिए / लेकिन): 'वह बीमार था, ___ आज दफ़्तर नहीं आया।'", "इसलिए", "islie", "Mệnh đề sau nêu kết quả của việc bị ốm → इसलिए (vì vậy)."),
        [
            {
                "id": "l21_q1", "type": "fill", "pedagogySource": "Usha Jain — Conjunction Logic",
                "prompt": "Điền liên từ (क्योंकि / इसलिए / लेकिन): 'मैं सिनेमा नहीं गया ___ मेरे पास समय नहीं था।'",
                "correctAnswer": "क्योंकि", "acceptedAnswers": ["क्योंकि"],
                "explanation": "Mệnh đề sau giải thích nguyên nhân ('không có thời gian') → क्योंकि."
            },
            {
                "id": "l21_q2", "type": "transform", "pedagogySource": "Rupert Snell — Exercise 17a.2 (हालाँकि... फिर भी...)",
                "prompt": "Nối lại câu sau bằng cặp liên từ nhượng bộ 'हालाँकि... फिर भी...' (thay nhưng bằng cặp nhượng bộ):",
                "sourceSentence": "वह गरीब है, लेकिन बहुत खुश है।",
                "sourceRoman": "vah garīb hai, lekin bahut ḵẖuś hai. (Ông ấy nghèo nhưng rất hạnh phúc.)",
                "correctAnswer": "हालाँकि वह गरीब है, फिर भी बहुत खुश है।", "acceptedAnswers": ["हालाँकि वह गरीब है, फिर भी बहुत खुश है।", "हालाँकि वह गरीब है, फिर भी वह बहुत खुश है।", "हालाँकि वह गरीब है, फिर भी बहुत खुश है"],
                "explanation": "Đặt हालाँकि đầu vế 1 và फिर भी đầu vế 2 (Rupert Snell Unit 17.2)."
            },
            {
                "id": "l21_q3", "type": "mcq", "pedagogySource": "Rupert Snell — Unit 4.4 (Reported Speech with कि)",
                "prompt": "Trong câu 'उसने बताया कि वह कल आएगा', từ 'कि' có chức năng gì?",
                "options": ["Giới từ sở hữu giống cái (की)", "Liên từ 'rằng' dẫn mệnh đề phụ", "Trạng từ thời gian", "Tiểu từ nhấn mạnh"],
                "correctAnswer": 1,
                "explanation": "Chú ý chính tả: कि (dấu ि ngắn) là liên từ 'rằng', khác hoàn toàn với की (dấu ी dài — 'của')."
            },
            {
                "id": "l21_q4", "type": "dictation", "pedagogySource": "Complex Sentence Listening",
                "prompt": "Nghe câu có cặp liên từ nhượng bộ và chọn đáp án đúng:",
                "audioUrl": "/media/audio/examples/l21_ex4_slow.mp3",
                "options": ["हालाँकि हिन्दी थोड़ी कठिन है, फिर भी बहुत रोचक है।", "दिल्ली सुंदर है, लेकिन हवा थोड़ी गर्म है।", "मुझे काम था, इसलिए मैं नहीं आ सका।", "मैं बाहर नहीं गया क्योंकि बारिश हो रही थी।"],
                "correctAnswer": 0,
                "explanation": "रोचक (rocak) nghĩa là 'thú vị, lôi cuốn'."
            },
            {
                "id": "l21_q5", "type": "scramble", "pedagogySource": "Clause Linking Assembly",
                "prompt": "Sắp xếp thành câu: 'Delhi rất đẹp, nhưng không khí hơi nóng.'",
                "tokens": ["है", "गर्म", "थोड़ी", "हवा", "लेकिन", "दिल्ली सुंदर है,"],
                "correctAnswer": "दिल्ली सुंदर है, लेकिन हवा थोड़ी गर्म है",
                "explanation": "Mệnh đề 1 + लेकिन + Mệnh đề 2 chuẩn SOV."
            },
        ],
        (
            "Trao đổi về lý do học tiếng Hindi",
            "Đoạn hội thoại liên kết nhiều mệnh đề phức tạp với क्योंकि, इसलिए, हालाँकि.",
            [
                ("Meera", "female", "आप हिन्दी क्यों सीख रहे हैं? क्या यह आपके काम के लिए ज़रूरी है?", "āp hindī kyõ sīkh rahe haĩ? kyā yah āpke kām ke lie zarūrī hai?", "Vì sao anh học tiếng Hindi thế? Nó cần cho công việc của anh à?"),
                ("Pratap", "male", "हालाँकि शुरू में यह कठिन लगी, फिर भी मुझे भारतीय संस्कृति बहुत पसंद है।", "hālā̃ki śurū mẽ yah kaṭhin lagī, phir bhī mujhe bhārtīy saṃskṛti bahut pasand hai.", "Mặc dù ban đầu thấy hơi khó, nhưng tôi rất yêu thích văn hóa Ấn Độ."),
                ("Meera", "female", "इसलिए आप रोज़ एक घंटा अभ्यास करते हैं!", "islie āp roz ek ghaṇṭā abhyās karte haĩ!", "Thảo nào anh luyện tập một giờ mỗi ngày!"),
                ("Pratap", "male", "जी हाँ, क्योंकि मैं अगली यात्रा में लोगों से सीधे बात करना चाहता हूँ।", "jī hā̃, kyõki maĩ aglī yātrā mẽ logõ se sīdhe bāt karnā cāhtā hū̃.", "Đúng vậy, vì tôi muốn trò chuyện trực tiếp với mọi người trong chuyến đi tới."),
            ],
        ),
    ),

    make_lesson(
        22, 6, "Ngày 80–83",
        "Cặp liên từ đối xứng (अगर... तो..., जब... तब..., जो... वह...)",
        "संबद्ध उपवाक्य (Relative-Correlative Clauses)",
        "Tư duy mệnh đề quan hệ độc đáo của tiếng Hindi: luôn xây dựng theo cặp đôi đối xứng chữ ज (mệnh đề quan hệ) đi kèm chữ त/व (mệnh đề đối ứng).",
        "अगर... तो... (Nếu... thì...) | जब... तब... (Khi... thì...) | जो... वह... (Người/vật mà... thì...)",
        "Rupert Snell — Unit 10.4, 13.1, 13.4 & 14.5–14.7 (tr. 129, 162–169, 183–185)",
        [
            ("Câu điều kiện अगर / यदि ... तो ...", "Trong tiếng Anh từ 'then' có thể bỏ, nhưng trong tiếng Hindi thì ngược lại: अगर (nếu) có thể lược bỏ trong khẩu ngữ, còn तो (thì) là BẮT BUỘC: अगर बारिश होगी, तो हम घर पर रहेंगे (Nếu trời mưa thì chúng ta sẽ ở nhà)."),
            ("Cặp thời gian जब... तब... & nơi chốn जहाँ... वहाँ...", "Tiếng Hindi ghép cặp cân đối: जब गाड़ी आएगी, तब मैं जाऊँगा (Khi tàu đến, khi ấy tôi sẽ đi). Tương tự: जहाँ मैं रहता हूँ, वहाँ बहुत शांति है (Nơi tôi sống, ở đó rất yên bình)."),
            ("Mệnh đề quan hệ जो... वह... (và dạng Cách xiên जिस / जिन)", "Thay vì nhét mệnh đề quan hệ vào giữa như tiếng Anh, tiếng Hindi đặt mệnh đề जो lên trước: जो आदमी बाहर खड़ा है, वह मेरा दोस्त है (Người đàn ông đứng ngoài kia, ông ấy là bạn tôi). Cách xiên của जो là जिस (ít) / जिन (nhiều): जिस किताब को मैंने पढ़ा, वह अच्छी थी."),
        ],
        [
            ("अगर आपके पास समय हो, तो हमसे ज़रूर मिलिए।", "agar āpke pās samay ho, to hamse zarūr milie.", "Nếu ngài có thời gian, nhất định hãy gặp chúng tôi.", "अगर... तो... + mệnh lệnh lịch sự"),
            ("जब ट्रेन आएगी, तब हम दिल्ली जाएँगे।", "jab ṭren āegī, tab ham dillī jāẽge.", "Khi nào tàu đến thì chúng tôi sẽ đi Delhi.", "जब... तब... (Cặp thời gian tương lai)"),
            ("जो लड़का कोने में बैठा है, वह मेरा भाई है।", "jo laṛkā kone mẽ baiṭhā hai, vah merā bhāī hai.", "Cậu bé đang ngồi ở góc phòng là em trai tôi.", "जो... वह... (Mệnh đề quan hệ đối xứng)"),
            ("जहाँ भारत में चाय मिलती है, वहाँ लोग बातें करते हैं।", "jahā̃ bhārat mẽ cāy miltī hai, vahā̃ log bātẽ karte haĩ.", "Ở đâu tại Ấn Độ có bán trà, ở đó mọi người trò chuyện.", "जहाँ... वहाँ... (Cặp địa điểm)"),
        ],
        [
            ("Điều kiện (Nếu... thì...)", "अगर ..., तो ...", "agar ..., to ...", "तो là chốt bắt buộc của câu điều kiện tiếng Hindi."),
            ("Thời gian & Nơi chốn", "जब... तब... | जहाँ... वहाँ...", "jab... tab... | jahā̃... vahā̃...", "Vế đầu mở bằng ज-, vế sau đối ứng bằng त-/व-."),
            ("Quan hệ (Người/Vật mà...)", "जो ... वह ... (Cách xiên: जिस/जिन)", "jo... vah... (jis/jin)", "जो किताब मेज़ पर है, वह मेरी है।"),
        ],
        ("Hoàn thiện cặp đối xứng: 'जब घंटी बजती है, ___ छात्र कक्षा में जाते हैं।' (Khi chuông reo thì học sinh vào lớp.)", "तब", "tab", "Cặp liên từ thời gian chuẩn là जब... तब... (hoặc तो)."),
        [
            {
                "id": "l22_q1", "type": "fill", "pedagogySource": "Rupert Snell — Exercise 10a.3 (Conditional Pair)",
                "prompt": "Điền từ đối ứng BẮT BUỘC vào câu điều kiện: 'अगर मौसम अच्छा होगा, ___ हम सैर करने जाएँगे।'",
                "correctAnswer": "तो", "acceptedAnswers": ["तो"],
                "explanation": "Cặp điều kiện tiếng Hindi luôn chốt vế kết quả bằng तो।"
            },
            {
                "id": "l22_q2", "type": "mcq", "pedagogySource": "Rupert Snell — Unit 13.4 (Oblique of जो)",
                "prompt": "Chọn dạng Cách xiên ĐÚNG của đại từ quan hệ 'जो' trước giới từ 'ने': '___ यह किताब लिखी, वह प्रसिद्ध लेखक है।'",
                "options": ["जोने", "जिसने", "उसने", "किसने"],
                "correctAnswer": 1,
                "explanation": "जो + ने (số ít) = जिसने (jisne); số nhiều = जिन्होंने (jinhõne)."
            },
            {
                "id": "l22_q3", "type": "transform", "pedagogySource": "Rupert Snell — Exercise 13b.1 (Relative-Correlative Assembly)",
                "prompt": "Chuyển câu đơn thành câu quan hệ đối xứng bắt đầu bằng 'जो किताब मेज़ पर है':",
                "sourceSentence": "मेज़ पर एक किताब है। वह मेरी है।",
                "sourceRoman": "mez par ek kitāb hai. vah merī hai.",
                "correctAnswer": "जो किताब मेज़ पर है, वह मेरी है।", "acceptedAnswers": ["जो किताब मेज़ पर है, वह मेरी है।", "जो किताब मेज़ पर है, वह मेरी है", "जो किताब मेज़ पर है वह मेरी है।"],
                "explanation": "Ghép vế quan hệ जो... rồi đối ứng trực tiếp bằng वह मेरी है।"
            },
            {
                "id": "l22_q4", "type": "dictation", "pedagogySource": "Relative Clause Listening",
                "prompt": "Nghe câu có mệnh đề quan hệ 'जो... वह...' và chọn đúng đáp án:",
                "audioUrl": "/media/audio/examples/l22_ex3_slow.mp3",
                "options": ["जो लड़का कोने में बैठा है, वह मेरा भाई है।", "जब ट्रेन आएगी, तब हम दिल्ली जाएँगे।", "अगर आपके पास समय हो, तो हमसे मिलिए।", "जहाँ चाय मिलती है, वहाँ लोग बातें करते हैं।"],
                "correctAnswer": 0,
                "explanation": "कोने में (ở trong góc — कोना ở Cách xiên)."
            },
            {
                "id": "l22_q5", "type": "scramble", "pedagogySource": "Correlative SOV Assembly",
                "prompt": "Sắp xếp thành câu: 'Khi nào tàu đến thì chúng tôi sẽ đi Delhi.'",
                "tokens": ["जाएँगे", "दिल्ली", "हम", "तब", "आएगी,", "जब ट्रेन"],
                "correctAnswer": "जब ट्रेन आएगी, तब हम दिल्ली जाएँगे",
                "explanation": "Mệnh đề phụ जब... đứng trước, mệnh đề chính तब... đứng sau."
            },
        ],
        (
            "Hẹn gặp khi trở lại Delhi",
            "Phỏng theo Dialogue 13a (Rupert Snell): Thực hành liên hoàn जब... तब..., अगर... तो..., जो... वह....",
            [
                ("Pratap", "male", "जब तक मैं भारत में रहूँगा, तब तक सिर्फ़ हिन्दी बोलूँगा।", "jab tak maĩ bhārat mẽ rahū̃gā, tab tak sirf hindī bolū̃gā.", "Chừng nào còn ở Ấn Độ, tôi sẽ chỉ nói tiếng Hindi thôi."),
                ("Meera", "female", "अगर तुम ऐसा करोगे, तो तुम्हारी हिन्दी बहुत तेज़ सुधरेगी।", "agar tum aisā karoge, to tumhārī hindī bahut tez sudhregī.", "Nếu cậu làm thế, tiếng Hindi của cậu sẽ tiến bộ rất nhanh đấy."),
                ("Pratap", "male", "जो किताब आपने मुझे दी थी, वह मेरे बहुत काम आई।", "jo kitāb āpne mujhe dī thī, vah mere bahut kām āī.", "Quyển sách mà chị đã đưa cho tôi thực sự rất hữu ích."),
                ("Meera", "female", "जब भी कोई सवाल हो, तो मुझे बेझिझक फ़ोन करना।", "jab bhī koī savāl ho, to mujhe bejhijhak fon karnā.", "Bất cứ khi nào có câu hỏi, cứ gọi cho mình đừng ngại nhé."),
            ],
        ),
    ),

    make_lesson(
        23, 6, "Ngày 84–87",
        "Hội thoại thực chiến tại quán trà & Từ đệm khẩu ngữ",
        "चाय की दुकान पर बातचीत और बोलचाल के शब्द",
        "Hòa nhập nhịp giao tiếp đời thường của người Bắc Ấn với các tiểu từ nhấn mạnh (तो, ही, भी), từ lặp ngữ nghĩa (चाय-वाय, ठीक-ठाक) và các từ đệm khẩu ngữ giàu sắc thái.",
        "चाय-वाय (trà nước) | अच्छा! (thế à!) | तो / ही / भी (nhấn mạnh) | यार / भैया",
        "Rupert Snell — Unit 2.3, 4.2, 9.4 & 16.4–16.5 (tr. 33–34, 52, 116, 210–211)",
        [
            ("Tiểu từ khẩu ngữ đắt giá: अच्छा, ख़ैर, अरे, बस, न", "अच्छा (acchā) đổi nghĩa theo ngữ điệu ('Tốt!', 'Thật sao?', 'À hiểu rồi!'). ख़ैर (khair) = 'thôi thì / dù sao đi nữa'. बस (bas) = 'đủ rồi / chỉ thế thôi'. Từ न (na) cuối câu = 'phải không nào?' (तुम ठीक हो, न?)."),
            ("3 tiểu từ nhấn mạnh: ही (chính/chỉ), भी (cũng), तो (còn về/thì)", "Đặt NGAY SAU từ cần nhấn mạnh: मैं ही जाऊँगा (Chính TÔI sẽ đi) khác với मैं कल ही जाऊँगा (Tôi sẽ đi NGAY ngày mai). चाय गरम तो है, पर मीठी कम है (Trà nóng thì có nóng, nhưng hơi ít ngọt)."),
            ("Từ láy vang (Echo Words) & Lặp từ tiếng Hindi", "Thay phụ âm đầu bằng व- tạo nghĩa 'và những thứ tương tự': चाय-वाय (trà nước các thứ), खाना-वाना (cơm nước), ठीक-ठाक (ổn thỏa cả). Lặp tính từ để nhấn mạnh hoặc phân phối: गरम-गरम चाय (trà nóng hổi), दो-दो रुपये (mỗi người hai rupee)."),
        ],
        [
            ("भैया, दो कप गरम-गरम मसाला चाय देना!", "bhaiyā, do kap garam-garam masālā cāy denā!", "Anh ơi, cho hai tách trà masala nóng hổi nhé!", "गरम-गरम (lặp tính từ = nóng hổi) + देना (mệnh lệnh thân thiện)"),
            ("अच्छा! और कुछ चाय-वाय लोगे या बस इतना ही?", "acchā! aur kuch cāy-vāy loge yā bas itnā hī?", "Thế à! Có dùng thêm trà nước gì không hay chỉ thế thôi?", "चाय-वाय (echo word) + बस इतना ही (chỉ bấy nhiêu thôi)"),
            ("ख़ैर, यह दुकान छोटी तो है, पर चाय लाजवाब है।", "ḵẖair, yah dukān choṭī to hai, par cāy lājavāb hai.", "Thôi thì, quán này nhỏ thì có nhỏ, nhưng trà tuyệt đỉnh.", "छोटी तो है (nhấn tương phản bằng तो)"),
            ("तुम रोज़ यहीं आते हो, न? — जी हाँ, बिलकुल ठीक!", "tum roz yahī̃ āte ho, na? — jī hā̃, bilkul ṭhīk!", "Cậu ngày nào cũng đến ngay đây phải không? — Đúng thế!", "यहाँ + ही = यहीं (ngay tại đây) + न (xác nhận)"),
        ],
        [
            ("Từ láy vang (Echo)", "चाय → चाय-वाय | खाना → खाना-वाना", "cāy-vāy / khānā-vānā", "Thêm vế láy bắt đầu bằng व- để mang nghĩa 'và các thứ tương tự'."),
            ("Lặp tính từ (Nhấn mạnh)", "गरम-गरम चाय | बड़ी-बड़ी आँखें", "garam-garam cāy", "Lặp lại tính từ để tăng sắc thái sống động ('nóng hổi', 'to tròn')."),
            ("Vị trí tiểu từ ही", "मैं ही ≠ कल ही", "chính tôi ≠ ngay ngày mai", "ही luôn bổ nghĩa cho từ đứng NGAY TRƯỚC nó."),
        ],
        ("Cụm từ 'खाना-वाना' trong khẩu ngữ Hindi mang sắc thái nghĩa gì?", "खाना-वाना", "khānā-vānā", "'Cơm nước / đồ ăn thức uống nói chung' (Echo word bắt đầu bằng व-)."),
        [
            {
                "id": "l23_q1", "type": "mcq", "pedagogySource": "Rupert Snell — Unit 16.5 (Echo Words)",
                "prompt": "Trong câu 'कहो राजू, ठीक-ठाक हो? कुछ चाय-वाय लोगे?', cụm 'चाय-वाय' nghĩa là gì?",
                "options": ["Trà rất đắt tiền", "Trà hoặc đồ uống/đồ ăn nhẹ gì đó tương tự", "Trà đá lạnh", "Hai loại trà khác nhau"],
                "correctAnswer": 1,
                "explanation": "Echo word thay phụ âm đầu bằng व- để khái quát hóa ('trà nước hay gì đó tương tự')."
            },
            {
                "id": "l23_q2", "type": "mcq", "pedagogySource": "Rupert Snell — Unit 9.4 (Position of ही)",
                "prompt": "Câu nào có nghĩa là 'Tôi CHỈ nói tiếng Hindi thôi' (nhấn vào 'tiếng Hindi')?",
                "options": ["मैं ही हिन्दी बोलूँगा।", "मैं हिन्दी ही बोलूँगा।", "मैं हिन्दी बोलूँगा ही।", "मैं भी हिन्दी बोलूँगा।"],
                "correctAnswer": 1,
                "explanation": "Tiểu từ ही bổ nghĩa cho từ đứng ngay trước nó: हिन्दी ही = chỉ tiếng Hindi."
            },
            {
                "id": "l23_q3", "type": "fill", "pedagogySource": "Rupert Snell — Colloquial Discourse Markers",
                "prompt": "Điền tiểu từ xác nhận cuối câu ('phải không nào?'): 'यह चाय बहुत बढ़िया है, ___ ?'",
                "correctAnswer": "न", "acceptedAnswers": ["न", "ना"],
                "explanation": "Đặt न cuối câu trần thuật tương đương 'nhỉ / phải không?' trong tiếng Việt."
            },
            {
                "id": "l23_q4", "type": "dictation", "pedagogySource": "Natural Street Hindi Listening",
                "prompt": "Nghe câu gọi trà tại quán vỉa hè Ấn Độ và chọn đúng đáp án:",
                "audioUrl": "/media/audio/examples/l23_ex1_slow.mp3",
                "options": ["भैया, दो कप गरम-गरम मसाला चाय देना!", "ख़ैर, यह दुकान छोटी तो है, पर चाय लाजवाब है।", "तुम रोज़ यहीं आते हो, न?", "और कुछ चाय-वाय लोगे?"],
                "correctAnswer": 0,
                "explanation": "भैया (anh ơi) và गरम-गरम (nóng hổi) là cách gọi đồ cực kỳ tự nhiên trên phố Ấn Độ."
            },
            {
                "id": "l23_q5", "type": "transform", "pedagogySource": "Rupert Snell — Coalescence with ही (9.4)",
                "prompt": "Hợp nhất từ 'यहाँ' (ở đây) + 'ही' (ngay) thành một từ duy nhất ('ngay tại đây'):",
                "sourceSentence": "हम यहाँ + ही रहते हैं।",
                "sourceRoman": "ham yahā̃ + hī rahte haĩ.",
                "correctAnswer": "हम यहीं रहते हैं।", "acceptedAnswers": ["हम यहीं रहते हैं।", "हम यहीं रहते हैं", "यहीं"],
                "explanation": "यहाँ + ही → यहीं (yahī̃ — ngay tại đây); tương tự वहाँ + ही → वहीं, अब + ही → अभी."
            },
        ],
        (
            "Trò chuyện tự nhiên tại quán trà góc phố",
            "Hội thoại tốc độ tự nhiên tích hợp từ đệm, echo words và tiểu từ nhấn mạnh.",
            [
                ("Pratap", "male", "अरे भैया, दो गरम-गरम चाय देना, चीनी थोड़ी कम।", "are bhaiyā, do garam-garam cāy denā, cīnī thoṛī kam.", "Anh ơi, cho hai ly trà nóng hổi nhé, ít đường chút ạ."),
                ("Meera", "female", "ख़ैर, यहाँ भीड़ तो बहुत है, पर इनकी चाय सचमुच कमाल की है, न?", "ḵẖair, yahā̃ bhīṛ to bahut hai, par inkī cāy sacmuc kamāl kī hai, na?", "Công nhận ở đây đông thì đông thật, nhưng trà quán này ngon tuyệt, nhỉ?"),
                ("Pratap", "male", "बिलकुल! और कुछ नाश्ता-वाश्ता लेंगी? समोसे अभी बने हैं।", "bilkul! aur kuch nāśtā-vāśtā lẽgī? samose abhī bane haĩ.", "Chuẩn luôn! Chị dùng thêm đồ ăn sáng gì không? Samosa mới chiên xong đấy."),
                ("Meera", "female", "नहीं, बस चाय ही काफ़ी है। अच्छा, कल फिर यहीं मिलते हैं!", "nahī̃, bas cāy hī kāfī hai. acchā, kal phir yahī̃ milte haĩ!", "Thôi, chỉ trà là đủ rồi. Được rồi, mai lại gặp ngay ở đây nhé!"),
            ],
        ),
        youtube_id="1lWJXsg2i0Q",
    ),

    make_lesson(
        24, 6, "Ngày 88–90",
        "Tổng ôn 3 thì & Thử thách bài nói tốt nghiệp 5 phút",
        "तीन कालों की पुनरावृत्ति और अंतिम भाषण",
        "Tổng hợp toàn bộ hệ thống 3 thì (Quá khứ – Hiện tại – Tương lai), cấu trúc ने, mệnh đề phức và trình bày bài độc thoại tốt nghiệp 5 phút hoàn toàn không cần phiên âm Latinh.",
        "Quá khứ (था / गया / ने)  ↔  Hiện tại (-ता है / रहा है)  ↔  Tương lai (-ऊँगा / एगा)",
        "Rupert Snell — Appendix 7: Summary of Verb Tenses (tr. 258–259) & Ex. 18b.3",
        [
            ("Bản đồ tổng thể 3 trục thời gian (Appendix 7)", "Từ một gốc động từ duy nhất (बोल-), bạn đã làm chủ trọn vẹn 6 dạng cốt lõi: Hiện tại đơn (बोलता हूँ), Hiện tại tiếp diễn (बोल रहा हूँ), Quá khứ thói quen (बोलता था), Quá khứ hoàn thành (बोला / मैंने बोला), Quá khứ tiếp diễn (बोल रहा था), và Tương lai đơn (बोलूँगा)."),
            ("Khung bài nói tốt nghiệp 5 phút (A1+ / đầu A2)", "Cấu trúc 4 phần chuẩn học thuật: (1) Tự giới thiệu & quê hương (Hiện tại đơn), (2) Hành trình 90 ngày học tiếng Hindi vừa qua (Quá khứ đơn + ने), (3) Những gì bạn đang làm & yêu thích hiện tại (Tiếp diễn + पसंद/चाहिए), (4) Kế hoạch tương lai tại Ấn Độ (Tương lai đơn + अगर... तो...)."),
            ("Chiến lược duy trì sau Ngày 90 (Rupert Snell, Taking It Further)", "Sau khi hoàn tất 90 ngày, hãy duy trì thói quen đọc tin tức Devanagari không phiên âm, tra cứu từ điển học thuật (R.S. McGregor *Oxford Hindi–English Dictionary*), và nghe hội thoại tự nhiên 15 phút mỗi ngày."),
        ],
        [
            ("तीन महीने पहले मैं देवनागरी का एक अक्षर भी नहीं जानता था।", "tīn mahīne pahle maĩ devanāgarī kā ek akṣar bhī nahī̃ jāntā thā.", "Ba tháng trước tôi thậm chí không biết một chữ cái Devanagari nào.", "Quá khứ thói quen + भी नहीं (thậm chí không)"),
            ("इन नब्बे दिनों में मैंने चौबीस पाठ पूरे कर लिए हैं।", "in nabbe dinõ mẽ maĩne caubīs pāṭh pūre kar lie haĩ.", "Trong 90 ngày này tôi đã hoàn thành trọn vẹn 24 bài học.", "Cách xiên (इन नब्बे दिनों में) + ने + động từ ghép कर लिए हैं"),
            ("अब मैं बिना रोमन लिपि के हिन्दी पढ़ और समझ सकता हूँ।", "ab maĩ binā roman lipi ke hindī paṛh aur samajh saktā hū̃.", "Bây giờ tôi có thể đọc và hiểu tiếng Hindi mà không cần chữ Latinh.", "बिना ... के (không có) + khuyết thiếu सकता हूँ"),
            ("अगले साल जब मैं भारत जाऊँगा, तो स्थानीय लोगों से हिन्दी में बात करूँगा।", "agle sāl jab maĩ bhārat jāū̃gā, to sthānīy logõ se hindī mẽ bāt karū̃gā.", "Năm tới khi tôi sang Ấn Độ, tôi sẽ trò chuyện bằng tiếng Hindi với người bản địa.", "Cặp đối xứng जब... तो... + Tương lai đơn"),
        ],
        [
            ("Quá khứ (90 ngày trước)", "मैं नहीं जानता था → मैंने सीखा", "jāntā thā → maĩne sīkhā", "Kết hợp Quá khứ thói quen và Quá khứ hoàn thành với ने."),
            ("Hiện tại (Ngày 90)", "मैं पढ़ सकता हूँ और बोल रहा हूँ", "paṛh saktā hū̃ / bol rahā hū̃", "Khuyết thiếu सकना + Hiện tại tiếp diễn."),
            ("Tương lai (Chặng kế tiếp)", "जब मैं भारत जाऊँगा, तो बात करूँगा", "jab jāū̃gā, to bāt karū̃gā", "Mệnh đề phức kết hợp thì tương lai."),
        ],
        ("Tổng hợp 3 thì: Viết câu 'Tôi đã học (ने), tôi đang học, và tôi sẽ tiếp tục học tiếng Hindi.'", "मैंने हिन्दी सीखी, मैं सीख रहा हूँ, और मैं सीखूँगा।", "maĩne hindī sīkhī, maĩ sīkh rahā hū̃, aur maĩ sīkhū̃gā.", "सीखी (hợp giống cái हिन्दी), सीख रहा हूँ (tiếp diễn), सीखूँगा (tương lai)."),
        [
            {
                "id": "l24_q1", "type": "mcq", "pedagogySource": "Rupert Snell — Appendix 7 Synthesis",
                "prompt": "Cặp câu nào phối hợp ĐÚNG cả tiểu từ ने lẫn giống của danh từ 'हिन्दी' (giống cái) và 'अभ्यास' (giống đực)?",
                "options": ["मैंने हिन्दी सीखा और अभ्यास की।", "मैंने हिन्दी सीखी और अभ्यास किया।", "मैं हिन्दी सीखी और अभ्यास किया।", "मैंने हिन्दी सीखे और अभ्यास किए।"],
                "correctAnswer": 1,
                "explanation": "हिन्दी [f.] → सीखी; अभ्यास [m.] → किया; cả hai đều dùng chủ ngữ tác cách मैंने।"
            },
            {
                "id": "l24_q2", "type": "transform", "pedagogySource": "Usha Jain — Three-Tense Mastery Drill",
                "prompt": "Chuyển câu Quá khứ sau sang Thì Tương lai đơn (thay पिछले साल bằng अगले साल):",
                "sourceSentence": "पिछले साल हम भारत गए थे।",
                "sourceRoman": "pichle sāl ham bhārat gae the. (Năm ngoái chúng tôi đã đi Ấn Độ.)",
                "correctAnswer": "अगले साल हम भारत जाएँगे।", "acceptedAnswers": ["अगले साल हम भारत जाएँगे।", "अगले साल हम भारत जाएँगे", "अगले साल हम भारत जायेंगे।"],
                "explanation": "गए थे (quá khứ hoàn thành) → जाएँगे (tương lai đơn số nhiều)."
            },
            {
                "id": "l24_q3", "type": "fill", "pedagogySource": "Capstone Integration",
                "prompt": "Điền trợ động từ ghép thích hợp (लिए / गया / दिया) để hợp với 'चौबीस पाठ' [m.pl]: 'मैंने चौबीस पाठ पूरे कर ___ हैं।'",
                "correctAnswer": "लिए", "acceptedAnswers": ["लिए", "लिये"],
                "explanation": "चौबीस पाठ (24 bài học — giống đực số nhiều) nên लेना chia ở hoàn thành số nhiều là लिए।"
            },
            {
                "id": "l24_q4", "type": "dictation", "pedagogySource": "Graduation Speech Listening",
                "prompt": "Nghe câu tuyên ngôn tốt nghiệp không cần phiên âm Latinh và chọn đáp án đúng:",
                "audioUrl": "/media/audio/examples/l24_ex3_slow.mp3",
                "options": ["अब मैं बिना रोमन लिपि के हिन्दी पढ़ और समझ सकता हूँ।", "इन नब्बे दिनों में मैंने चौबीस पाठ पूरे कर लिए हैं।", "तीन महीने पहले मैं एक अक्षर भी नहीं जानता था।", "अगले साल जब मैं भारत जाऊँगा, तो बात करूँगा।"],
                "correctAnswer": 0,
                "explanation": "बिना रोमन लिपि के = 'mà không cần chữ viết Latinh' — mục tiêu tối thượng sau Ngày 21."
            },
            {
                "id": "l24_q5", "type": "scramble", "pedagogySource": "Capstone SOV Complex Sentence",
                "prompt": "Sắp xếp thành câu hoàn chỉnh: 'Trong 90 ngày này tôi đã hoàn thành 24 bài học.'",
                "tokens": ["हैं", "कर लिए", "पूरे", "चौबीस पाठ", "मैंने", "इन नब्बे दिनों में"],
                "correctAnswer": "इन नब्बे दिनों में मैंने चौबीस पाठ पूरे कर लिए हैं",
                "explanation": "Trạng ngữ thời gian Cách xiên + Chủ ngữ ने + Tân ngữ + Động từ ghép hoàn thành."
            },
        ],
        (
            "Bài nói tốt nghiệp & Chúc mừng ngày 90",
            "Đối thoại tổng kết 90 ngày luyện tập và chúc mừng hoàn thành chương trình A1+/A2.",
            [
                ("Meera", "female", "बधाई हो! आज आपका नब्बेवाँ दिन है। अब आपको कैसा लग रहा है?", "badhāī ho! āj āpkā nabbevā̃ din hai. ab āpko kaisā lag rahā hai?", "Xin chúc mừng! Hôm nay là ngày thứ 90 của anh rồi. Bây giờ anh cảm thấy thế nào?"),
                ("Pratap", "male", "बहुत अच्छा लग रहा है! तीन महीने पहले मैं देवनागरी नहीं पढ़ सकता था, पर अब पढ़ लेता हूँ।", "bahut acchā lag rahā hai! tīn mahīne pahle maĩ devanāgarī nahī̃ paṛh saktā thā, par ab paṛh letā hū̃.", "Cảm thấy tuyệt vời lắm! Ba tháng trước tôi chưa đọc được Devanagari, nhưng giờ tôi đọc được rồi."),
                ("Meera", "female", "और आगे की क्या योजना है? क्या आप हिन्दी का अभ्यास जारी रखेंगे?", "aur āge kī kyā yojnā hai? kyā āp hindī kā abhyās jārī rakhẽge?", "Còn kế hoạch sắp tới thế nào? Anh sẽ tiếp tục duy trì luyện tiếng Hindi chứ?"),
                ("Pratap", "male", "बिलकुल! अगले साल मैं भारत जाऊँगा और वहाँ के लोगों से हिन्दी में ही बात करूँगा।", "bilkul! agle sāl maĩ bhārat jāū̃gā aur vahā̃ ke logõ se hindī mẽ hī bāt karū̃gā.", "Chắc chắn rồi! Năm tới tôi sẽ sang Ấn Độ và chỉ nói chuyện bằng tiếng Hindi với mọi người ở đó."),
            ],
        ),
        youtube_id="1lWJXsg2i0Q",
    ),
]


# =============================================================================
# CORE VOCABULARY (120 curated high-frequency Hindi words across 6 Phases)
# Gender & Ergative [N] conventions follow Rupert Snell / R.S. McGregor Oxford Dictionary
# =============================================================================
RAW_VOCAB = [
    # Phase 1: Greetings, Basics, Phonetic Anchors (20)
    (1, "Chào hỏi & Cơ bản", "नमस्ते", "namaste", "xin chào / tạm biệt", "thán từ", None, False, "नमस्ते, आप कैसे हैं?", "namaste, āp kaise haĩ?", "Xin chào, ngài có khỏe không?"),
    (1, "Chào hỏi & Cơ bản", "धन्यवाद", "dhanyavād", "cảm ơn (trang trọng)", "danh từ", "m", False, "आपकी मदद के लिए धन्यवाद।", "āpkī madad ke lie dhanyavād.", "Cảm ơn vì sự giúp đỡ của ngài."),
    (1, "Chào hỏi & Cơ bản", "शुक्रिया", "śukriyā", "cảm ơn (thân mật)", "danh từ", "m", False, "बहुत शुक्रिया, दोस्त!", "bahut śukriyā, dost!", "Cảm ơn rất nhiều nhé bạn!"),
    (1, "Chào hỏi & Cơ bản", "कृपया", "kṛpayā", "làm ơn, xin vui lòng", "trạng từ", None, False, "कृपया यहाँ बैठिए।", "kṛpayā yahā̃ baiṭhie.", "Xin vui lòng ngồi ở đây."),
    (1, "Chào hỏi & Cơ bản", "जी हाँ", "jī hā̃", "vâng, dạ đúng", "trợ từ", None, False, "जी हाँ, मैं तैयार हूँ।", "jī hā̃, maĩ taiyār hū̃.", "Vâng, tôi đã sẵn sàng."),
    (1, "Chào hỏi & Cơ bản", "जी नहीं", "jī nahī̃", "dạ không", "trợ từ", None, False, "जी नहीं, यह मेरा नहीं है।", "jī nahī̃, yah merā nahī̃ hai.", "Dạ không, cái này không phải của tôi."),
    (1, "Chào hỏi & Cơ bản", "नाम", "nām", "tên gọi", "danh từ", "m", False, "आपका नाम क्या है?", "āpkā nām kyā hai?", "Tên của ngài là gì?"),
    (1, "Chào hỏi & Cơ bản", "पानी", "pānī", "nước uống", "danh từ", "m", False, "मुझे ठंडा पानी चाहिए।", "mujhe ṭhaṇḍā pānī cāhie.", "Tôi cần nước mát."),
    (1, "Chào hỏi & Cơ bản", "चाय", "cāy", "trà", "danh từ", "f", False, "चाय बहुत गरम है।", "cāy bahut garam hai.", "Trà rất nóng."),
    (1, "Chào hỏi & Cơ bản", "फल", "phal", "trái cây", "danh từ", "m", False, "ये फल ताज़े और मीठे हैं।", "ye phal tāze aur mīṭhe haĩ.", "Những trái cây này tươi và ngọt."),
    (1, "Chào hỏi & Cơ bản", "आम", "ām", "quả xoài", "danh từ", "m", False, "यह आम बहुत मीठा है।", "yah ām bahut mīṭhā hai.", "Quả xoài này rất ngọt."),
    (1, "Chào hỏi & Cơ bản", "घर", "ghar", "ngôi nhà", "danh từ", "m", False, "मेरा घर पास में है।", "merā ghar pās mẽ hai.", "Nhà tôi ở ngay gần đây."),
    (1, "Chào hỏi & Cơ bản", "किताब", "kitāb", "quyển sách", "danh từ", "f", False, "यह किताब बहुत अच्छी है।", "yah kitāb bahut acchī hai.", "Quyển sách này rất hay."),
    (1, "Chào hỏi & Cơ bản", "क़लम", "qalam", "cây bút", "danh từ", "m", False, "मेज़ पर एक क़लम है।", "mez par ek qalam hai.", "Trên bàn có một cây bút."),
    (1, "Chào hỏi & Cơ bản", "भाषा", "bhāṣā", "ngôn ngữ", "danh từ", "f", False, "हिन्दी एक सुंदर भाषा है।", "hindī ek sundar bhāṣā hai.", "Tiếng Hindi là một ngôn ngữ đẹp."),
    (1, "Chào hỏi & Cơ bản", "बाज़ार", "bāzār", "khu chợ", "danh từ", "m", False, "बाज़ार आज खुला है।", "bāzār āj khulā hai.", "Hôm nay chợ mở cửa."),
    (1, "Chào hỏi & Cơ bản", "साफ़", "sāf", "sạch sẽ, rõ ràng", "tính từ", None, False, "कमरा बिलकुल साफ़ है।", "kamrā bilkul sāf hai.", "Căn phòng hoàn toàn sạch sẽ."),
    (1, "Chào hỏi & Cơ bản", "ठीक", "ṭhīk", "ổn, đúng, tốt", "tính từ", None, False, "सब कुछ ठीक है।", "sab kuch ṭhīk hai.", "Mọi thứ đều ổn cả."),
    (1, "Chào hỏi & Cơ bản", "ज़रूर", "zarūr", "chắc chắn, tất nhiên", "trạng từ", None, False, "मैं कल ज़रूर आऊँगा।", "maĩ kal zarūr āū̃gā.", "Ngày mai tôi chắc chắn sẽ đến."),
    (1, "Chào hỏi & Cơ bản", "शब्द", "śabd", "từ ngữ", "danh từ", "m", False, "यह नया शब्द आसान है।", "yah nayā śabd āsān hai.", "Từ mới này rất dễ."),

    # Phase 2: People, Room, Adjectives, Pronouns (20)
    (2, "Con người & Gia đình", "आदमी", "ādmī", "người đàn ông", "danh từ", "m", False, "वह आदमी अध्यापक है।", "vah ādmī adhyāpak hai.", "Người đàn ông kia là giáo viên."),
    (2, "Con người & Gia đình", "औरत", "aurat", "người phụ nữ", "danh từ", "f", False, "वह औरत मेरी चाची है।", "vah aurat merī cācī hai.", "Người phụ nữ kia là thím tôi."),
    (2, "Con người & Gia đình", "लड़का", "laṛkā", "cậu bé, chàng trai", "danh từ", "m", False, "यह लड़का होशियार है।", "yah laṛkā hośiyār hai.", "Cậu bé này rất thông minh."),
    (2, "Con người & Gia đình", "लड़की", "laṛkī", "cô bé, cô gái", "danh từ", "f", False, "ये लड़कियाँ छात्र हैं।", "ye laṛkiyā̃ chātr haĩ.", "Những cô gái này là sinh viên."),
    (2, "Con người & Gia đình", "मित्र", "mitr", "người bạn (trang trọng)", "danh từ", "m", False, "वह मेरा पुराना मित्र है।", "vah merā purānā mitr hai.", "Anh ấy là người bạn cũ của tôi."),
    (2, "Con người & Gia đình", "दोस्त", "dost", "bạn bè (thông dụng)", "danh từ", "m", False, "मेरे दोस्त दिल्ली में रहते हैं।", "mere dost dillī mẽ rahte haĩ.", "Bạn bè tôi sống ở Delhi."),
    (2, "Con người & Gia đình", "विद्यार्थी", "vidyārthī", "học sinh, sinh viên", "danh từ", "m", False, "यहाँ बीस विद्यार्थी हैं।", "yahā̃ bīs vidyārthī haĩ.", "Ở đây có hai mươi sinh viên."),
    (2, "Con người & Gia đình", "अध्यापक", "adhyāpak", "giáo viên, giảng viên", "danh từ", "m", False, "हमारे अध्यापक बहुत अच्छे हैं।", "hamāre adhyāpak bahut acche haĩ.", "Thầy giáo của chúng tôi rất tốt."),
    (2, "Con người & Gia đình", "माता", "mātā", "mẹ", "danh từ", "f", False, "मेरी माता जी घर पर हैं।", "merī mātā jī ghar par haĩ.", "Mẹ tôi đang ở nhà."),
    (2, "Con người & Gia đình", "पिता", "pitā", "cha", "danh từ", "m", False, "पिता जी दफ़्तर में हैं।", "pitā jī daftar mẽ haĩ.", "Cha tôi đang ở văn phòng."),
    (2, "Nhà cửa & Đồ vật", "कमरा", "kamrā", "căn phòng", "danh từ", "m", False, "मेरा कमरा हवादार है।", "merā kamrā havādār hai.", "Phòng tôi rất thoáng khí."),
    (2, "Nhà cửa & Đồ vật", "मेज़", "mez", "cái bàn", "danh từ", "f", False, "दोनों मेज़ें पुरानी हैं।", "donõ mezẽ purānī haĩ.", "Cả hai cái bàn đều cũ rồi."),
    (2, "Nhà cửa & Đồ vật", "कुर्सी", "kursī", "cái ghế", "danh từ", "f", False, "यहाँ चार कुर्सियाँ हैं।", "yahā̃ cār kursiyā̃ haĩ.", "Ở đây có bốn cái ghế."),
    (2, "Nhà cửa & Đồ vật", "खिड़की", "khiṛkī", "cửa sổ", "danh từ", "f", False, "खिड़की खुली हुई है।", "khiṛkī khulī huī hai.", "Cửa sổ đang mở."),
    (2, "Nhà cửa & Đồ vật", "दरवाज़ा", "darvāzā", "cánh cửa", "danh từ", "m", False, "दरवाज़ा बंद कीजिए।", "darvāzā band kījie.", "Xin hãy đóng cửa lại."),
    (2, "Tính từ cốt lõi", "बड़ा", "baṛā", "to, lớn, trưởng thành", "tính từ", None, False, "दिल्ली एक बड़ा शहर है।", "dillī ek baṛā śahar hai.", "Delhi là một thành phố lớn."),
    (2, "Tính từ cốt lõi", "छोटा", "choṭā", "nhỏ, bé", "tính từ", None, False, "यह गाँव बहुत छोटा है।", "yah gā̃v bahut choṭā hai.", "Ngôi làng này rất nhỏ."),
    (2, "Tính từ cốt lõi", "अच्छा", "acchā", "tốt, hay, đẹp", "tính từ", None, False, "आज मौसम अच्छा है।", "āj mausam acchā hai.", "Hôm nay thời tiết đẹp."),
    (2, "Tính từ cốt lõi", "नया", "nayā", "mới", "tính từ", None, False, "यह मेरी नई किताब है।", "yah merī naī kitāb hai.", "Đây là quyển sách mới của tôi."),
    (2, "Tính từ cốt lõi", "पुराना", "purānā", "cũ, cổ kính", "tính từ", None, False, "वाराणसी बहुत पुराना शहर है।", "vārāṇasī bahut purānā śahar hai.", "Varanasi là một thành phố rất cổ kính."),

    # Phase 3: Daily Verbs, Places, Time, Postpositions (20)
    (3, "Động từ cốt lõi", "बोलना", "bolnā", "nói, phát biểu", "động từ", None, False, "वह धीरे बोलता है।", "vah dhīre boltā hai.", "Anh ấy nói chậm rãi."),
    (3, "Động từ cốt lõi", "पढ़ना", "paṛhnā", "đọc, học tập", "động từ", None, True, "मैं रोज़ अख़बार पढ़ता हूँ।", "maĩ roz aḵẖbār paṛhtā hū̃.", "Tôi đọc báo mỗi ngày."),
    (3, "Động từ cốt lõi", "लिखना", "likhnā", "viết", "động từ", None, True, "वह एक पत्र लिख रही है।", "vah ek patr likh rahī hai.", "Cô ấy đang viết một lá thư."),
    (3, "Động từ cốt lõi", "सीखना", "sīkhnā", "học (kỹ năng/ngôn ngữ)", "động từ", None, True, "हम हिन्दी सीख रहे हैं।", "ham hindī sīkh rahe haĩ.", "Chúng tôi đang học tiếng Hindi."),
    (3, "Động từ cốt lõi", "खाना", "khānā", "ăn; bữa ăn", "động từ", None, True, "हम आठ बजे खाना खाते हैं।", "ham āṭh baje khānā khāte haĩ.", "Chúng tôi ăn cơm lúc tám giờ."),
    (3, "Động từ cốt lõi", "पीना", "pīnā", "uống", "động từ", None, True, "आप चाय पीजिए।", "āp cāy pījie.", "Xin mời ngài uống trà."),
    (3, "Động từ cốt lõi", "आना", "ānā", "đến, tới", "động từ", None, False, "मेहमान अभी आ रहे हैं।", "mehmān abhī ā rahe haĩ.", "Khách đang tới ngay bây giờ."),
    (3, "Động từ cốt lõi", "जाना", "jānā", "đi", "động từ", None, False, "मैं बाज़ार जा रहा हूँ।", "maĩ bāzār jā rahā hū̃.", "Tôi đang đi chợ."),
    (3, "Động từ cốt lõi", "बैठना", "baiṭhnā", "ngồi", "động từ", None, False, "अंदर आइए और बैठिए।", "andar āie aur baiṭhie.", "Mời vào trong và ngồi xuống."),
    (3, "Động từ cốt lõi", "सुनना", "sunnā", "nghe, lắng nghe", "động từ", None, True, "कृपया ध्यान से सुनिए।", "kṛpayā dhyān se sunie.", "Xin hãy lắng nghe cẩn thận."),
    (3, "Động từ cốt lõi", "देखना", "dekhnā", "nhìn, xem", "động từ", None, True, "हम भारतीय फ़िल्म देखते हैं।", "ham bhārtīy film dekhte haĩ.", "Chúng tôi xem phim Ấn Độ."),
    (3, "Động từ cốt lõi", "करना", "karnā", "làm, thực hiện", "động từ", None, True, "आप क्या काम करते हैं?", "āp kyā kām karte haĩ?", "Ngài làm công việc gì?"),
    (3, "Động từ cốt lõi", "देना", "denā", "đưa, cho, tặng", "động từ", None, True, "मुझे यह किताब दीजिए।", "mujhe yah kitāb dījie.", "Xin hãy đưa cho tôi quyển sách này."),
    (3, "Động từ cốt lõi", "लेना", "lenā", "lấy, nhận", "động từ", None, True, "आप यह मिठाई लीजिए।", "āp yah miṭhāī lījie.", "Xin mời ngài nhận bánh ngọt này."),
    (3, "Thời gian & Địa điểm", "आज", "āj", "hôm nay", "trạng từ", None, False, "आज बहुत अच्छा दिन है।", "āj bahut acchā din hai.", "Hôm nay là một ngày rất đẹp."),
    (3, "Thời gian & Địa điểm", "कल", "kal", "hôm qua / ngày mai", "trạng từ", None, False, "कल मैं दफ़्तर में था।", "kal maĩ daftar mẽ thā.", "Hôm qua tôi ở văn phòng."),
    (3, "Thời gian & Địa điểm", "सुबह", "subah", "buổi sáng", "danh từ", "f", False, "मैं सुबह जल्दी उठता हूँ।", "maĩ subah jaldī uṭhtā hū̃.", "Tôi thức dậy sớm vào buổi sáng."),
    (3, "Thời gian & Địa điểm", "शाम", "śām", "buổi chiều tối", "danh từ", "f", False, "शाम को हवा ठंडी होती है।", "śām ko havā ṭhaṇḍī hotī hai.", "Buổi tối gió mát mẻ."),
    (3, "Thời gian & Địa điểm", "शहर", "śahar", "thành phố", "danh từ", "m", False, "यह शहर बहुत व्यस्त है।", "yah śahar bahut vyast hai.", "Thành phố này rất nhộn nhịp."),
    (3, "Thời gian & Địa điểm", "सड़क", "saṛak", "con đường", "danh từ", "f", False, "सड़क पर बहुत गाड़ियाँ हैं।", "saṛak par bahut gāṛiyā̃ haĩ.", "Trên đường có rất nhiều xe cộ."),

    # Phase 4: Possession, Feelings, Food, Travel, Modals (20)
    (4, "Cảm giác & Sức khỏe", "समय", "samay", "thời gian", "danh từ", "m", False, "मेरे पास बहुत कम समय है।", "mere pās bahut kam samay hai.", "Tôi có rất ít thời gian."),
    (4, "Cảm giác & Sức khỏe", "पैसा", "paisā", "tiền bạc", "danh từ", "m", False, "इस किताब का दाम कम पैसा है।", "is kitāb kā dām kam paisā hai.", "Giá quyển sách này ít tiền."),
    (4, "Cảm giác & Sức khỏe", "बुख़ार", "bukhār", "cơn sốt", "danh từ", "m", False, "कल राज को बुख़ार था।", "kal rāj ko bukhār thā.", "Hôm qua Raj bị sốt."),
    (4, "Cảm giác & Sức khỏe", "ज़ुकाम", "zukām", "cảm lạnh, sổ mũi", "danh từ", "m", False, "मुझे थोड़ा ज़ुकाम है।", "mujhe thoṛā zukām hai.", "Tôi hơi bị cảm lạnh."),
    (4, "Cảm giác & Sức khỏe", "भूख", "bhūkh", "cơn đói", "danh từ", "f", False, "मुझे बहुत भूख लगी है।", "mujhe bahut bhūkh lagī hai.", "Tôi đang rất đói."),
    (4, "Cảm giác & Sức khỏe", "प्यास", "pyās", "cơn khát", "danh từ", "f", False, "यात्रियों को प्यास लगी है।", "yātriyõ ko pyās lagī hai.", "Các hành khách đang khát nước."),
    (4, "Cảm giác & Sức khỏe", "खुशी", "ḵẖuśī", "niềm vui, hạnh phúc", "danh từ", "f", False, "आपसे मिलकर बड़ी खुशी हुई।", "āpse milkar baṛī ḵẖuśī huī.", "Rất vui được gặp ngài."),
    (4, "Cảm giác & Sức khỏe", "आशा", "āśā", "niềm hy vọng", "danh từ", "f", False, "मुझे आशा है कि आप ठीक हैं।", "mujhe āśā hai ki āp ṭhīk haĩ.", "Tôi hy vọng ngài vẫn khỏe."),
    (4, "Cảm giác & Sức khỏe", "पसंद", "pasand", "sự yêu thích", "danh từ", "f", False, "मुझे भारतीय संगीत पसंद है।", "mujhe bhārtīy saṅgīt pasand hai.", "Tôi thích âm nhạc Ấn Độ."),
    (4, "Cảm giác & Sức khỏe", "मालूम", "mālūm", "được biết rõ", "tính từ", None, False, "क्या आपको उनका पता मालूम है?", "kyā āpko unkā patā mālūm hai?", "Ngài có biết địa chỉ của họ không?"),
    (4, "Ẩm thực & Đời sống", "दाल", "dāl", "đậu lăng (món daal)", "danh từ", "f", False, "यह दाल बहुत स्वादिष्ट है।", "yah dāl bahut svādiṣṭ hai.", "Món đậu lăng này rất ngon."),
    (4, "Ẩm thực & Đời sống", "रोटी", "roṭī", "bánh mì dẹt roti", "danh từ", "f", False, "मुझे दो गरम रोटियाँ चाहिए।", "mujhe do garam roṭiyā̃ cāhie.", "Tôi cần hai chiếc bánh roti nóng."),
    (4, "Ẩm thực & Đời sống", "चावल", "cāval", "gạo, cơm", "danh từ", "m", False, "दाल और चावल भारत में लोकप्रिय हैं।", "dāl aur cāval bhārat mẽ lokpriy haĩ.", "Đậu lăng và cơm rất phổ biến ở Ấn Độ."),
    (4, "Ẩm thực & Đời sống", "दूध", "dūdh", "sữa", "danh từ", "m", False, "बच्चे रोज़ दूध पीते हैं।", "bacce roz dūdh pīte haĩ.", "Trẻ em uống sữa mỗi ngày."),
    (4, "Ẩm thực & Đời sống", "मिठाई", "miṭhāī", "bánh kẹo ngọt", "danh từ", "f", False, "दिवाली पर सब मिठाई खाते हैं।", "divālī par sab miṭhāī khāte haĩ.", "Dịp Diwali mọi người đều ăn bánh ngọt."),
    (4, "Khuyết thiếu & Hành động", "सकना", "saknā", "có thể (khuyết thiếu)", "động từ", None, False, "मैं हिन्दी पढ़ सकता हूँ।", "maĩ hindī paṛh saktā hū̃.", "Tôi có thể đọc tiếng Hindi."),
    (4, "Khuyết thiếu & Hành động", "चाहना", "cāhnā", "muốn, mong muốn", "động từ", None, True, "हम भारत घूमना चाहते हैं।", "ham bhārat ghūmnā cāhte haĩ.", "Chúng tôi muốn du lịch Ấn Độ."),
    (4, "Khuyết thiếu & Hành động", "मदद", "madad", "sự giúp đỡ", "danh từ", "f", False, "क्या आप मेरी मदद करेंगे?", "kyā āp merī madad karẽge?", "Anh sẽ giúp tôi chứ?"),
    (4, "Khuyết thiếu & Hành động", "शब्दकोश", "śabdkoś", "từ điển", "danh từ", "m", False, "यह शब्दकोश बहुत उपयोगी है।", "yah śabdkoś bahut upyogī hai.", "Cuốn từ điển này rất hữu ích."),
    (4, "Khuyết thiếu & Hành động", "दुकान", "dukān", "cửa hàng", "danh từ", "f", False, "यह दुकान नौ बजे खुलती है।", "yah dukān nau baje khultī hai.", "Cửa hàng này mở lúc chín giờ."),

    # Phase 5: Past, Ergative Transitives, Travel & Work (20)
    (5, "Di chuyển & Quá khứ", "पहुँचना", "pahũcnā", "tới nơi, đến đích", "động từ", None, False, "ट्रेन समय पर स्टेशन पहुँची।", "ṭren samay par sṭeśan pahũcī.", "Chuyến tàu đã đến ga đúng giờ."),
    (5, "Di chuyển & Quá khứ", "लौटना", "lauṭnā", "quay trở về", "động từ", None, False, "हम कल रात घर लौटे।", "ham kal rāt ghar lauṭe.", "Tối qua chúng tôi đã trở về nhà."),
    (5, "Di chuyển & Quá khứ", "घूमना", "ghūmnā", "đi dạo, du ngoạn", "động từ", None, False, "वे एक हफ़्ते तक राजस्थान घूमे।", "ve ek hafte tak rājasthān ghūme.", "Họ đã du ngoạn Rajasthan trong một tuần."),
    (5, "Di chuyển & Quá khứ", "लाना", "lānā", "mang đến (KHÔNG lấy ने)", "động từ", None, False, "प्रताप हमारे लिए उपहार लाया है।", "pratāp hamāre lie uphār lāyā hai.", "Pratap đã mang quà đến cho chúng tôi."),
    (5, "Di chuyển & Quá khứ", "यात्रा", "yātrā", "chuyến đi, hành trình", "danh từ", "f", False, "आपकी यात्रा शुभ हो।", "āpkī yātrā śubh ho.", "Chúc chuyến đi của ngài bình an."),
    (5, "Di chuyển & Quá khứ", "रेलगाड़ी", "relgāṛī", "tàu hỏa", "danh từ", "f", False, "रेलगाड़ी सुबह छह बजे छूटेगी।", "relgāṛī subah chah baje chūṭegī.", "Tàu hỏa sẽ khởi hành lúc sáu giờ sáng."),
    (5, "Ngoại động từ [N]", "ख़रीदना", "ḵẖarīdnā", "mua sắm [N]", "động từ", None, True, "मैंने दो नई किताबें ख़रीदीं।", "maĩne do naī kitābẽ ḵẖarīdī̃.", "Tôi đã mua hai quyển sách mới."),
    (5, "Ngoại động từ [N]", "बेचना", "becnā", "bán [N]", "động từ", None, True, "उसने पुरानी गाड़ी बेच दी।", "usne purānī gāṛī bec dī.", "Anh ấy đã bán chiếc xe cũ rồi."),
    (5, "Ngoại động từ [N]", "खोलना", "kholnā", "mở ra [N]", "động từ", None, True, "कृपया अपनी किताब खोलिए।", "kṛpayā apnī kitāb kholie.", "Xin mời mở sách của bạn ra."),
    (5, "Ngoại động từ [N]", "रखना", "rakhnā", "đặt, giữ [N]", "động từ", None, True, "मैंने चाबी मेज़ पर रख दी।", "maĩne cābī mez par rakh dī.", "Tôi đã đặt chìa khóa lên bàn rồi."),
    (5, "Ngoại động từ [N]", "भेजना", "bhejnā", "gửi đi [N]", "động từ", None, True, "उन्होंने मुझे एक ई-मेल भेजा।", "unhõne mujhe ek ī-mel bhejā.", "Họ đã gửi cho tôi một thư điện tử."),
    (5, "Ngoại động từ [N]", "बनाना", "banānā", "làm ra, nấu, chế tạo [N]", "động từ", None, True, "माँ ने बहुत अच्छा खाना बनाया।", "mā̃ ne bahut acchā khānā banāyā.", "Mẹ đã nấu bữa ăn rất ngon."),
    (5, "Ngoại động từ [N]", "बताना", "batānā", "kể lại, chỉ bảo [N]", "động từ", None, True, "उसने मुझे सही रास्ता बताया।", "usne mujhe sahī rāstā batāyā.", "Anh ấy đã chỉ cho tôi đúng đường."),
    (5, "Ngoại động từ [N]", "पूछना", "pūchnā", "hỏi (dùng với से) [N]", "động từ", None, True, "छात्र ने अध्यापक से सवाल पूछा।", "chātr ne adhyāpak se savāl pūchā.", "Sinh viên đã hỏi thầy giáo một câu hỏi."),
    (5, "Ngoại động từ [N]", "समझना", "samajhnā", "hiểu, nhận thức", "động từ", None, False, "मैं आपकी बात समझ गया।", "maĩ āpkī bāt samajh gayā.", "Tôi đã hiểu ý của ngài rồi."),
    (5, "Danh từ học thuật", "चिट्ठी", "ciṭṭhī", "lá thư", "danh từ", "f", False, "लड़के ने लंबी चिट्ठी लिखी।", "laṛke ne lambī ciṭṭhī likhī.", "Cậu bé đã viết một lá thư dài."),
    (5, "Danh từ học thuật", "कहानी", "kahānī", "câu chuyện", "danh từ", "f", False, "दादी जी ने एक कहानी सुनाई।", "dādī jī ne ek kahānī sunāī.", "Bà nội đã kể một câu chuyện."),
    (5, "Danh từ học thuật", "दफ़्तर", "daftar", "văn phòng, cơ quan", "danh từ", "m", False, "मेरा दफ़्तर शहर के बीच में है।", "merā daftar śahar ke bīc mẽ hai.", "Văn phòng tôi nằm ở trung tâm thành phố."),
    (5, "Danh từ học thuật", "सवाल", "savāl", "câu hỏi", "danh từ", "m", False, "यह बहुत महत्वपूर्ण सवाल है।", "yah bahut mahatvapūrṇ savāl hai.", "Đây là một câu hỏi rất quan trọng."),
    (5, "Danh từ học thuật", "जवाब", "javāb", "câu trả lời", "danh từ", "m", False, "मुझे आपका जवाब मिल गया।", "mujhe āpkā javāb mil gayā.", "Tôi đã nhận được câu trả lời của ngài."),

    # Phase 6: Discourse, Culture, Abstract & Capstone (20)
    (6, "Liên từ & Lập luận", "क्योंकि", "kyõki", "bởi vì", "liên từ", None, False, "मैं खुश हूँ क्योंकि परीक्षा पास हो गई।", "maĩ ḵẖuś hū̃ kyõki parīkṣā pās ho gaī.", "Tôi rất vui vì đã vượt qua kỳ thi."),
    (6, "Liên từ & Lập luận", "इसलिए", "islie", "vì vậy, do đó", "liên từ", None, False, "देर हो रही थी, इसलिए हम टैक्सी से आए।", "der ho rahī thī, islie ham ṭaiksī se āe.", "Trời đã muộn nên chúng tôi đi taxi."),
    (6, "Liên từ & Lập luận", "लेकिन", "lekin", "nhưng, tuy nhiên", "liên từ", None, False, "रास्ता लंबा है, लेकिन सुंदर है।", "rāstā lambā hai, lekin sundar hai.", "Con đường dài nhưng rất đẹp."),
    (6, "Liên từ & Lập luận", "हालाँकि", "hālā̃ki", "mặc dù", "liên từ", None, False, "हालाँकि काम कठिन था, फिर भी पूरा हुआ।", "hālā̃ki kām kaṭhin thā, phir bhī pūrā huā.", "Mặc dù việc khó nhưng cuối cùng đã xong."),
    (6, "Liên từ & Lập luận", "अगर", "agar", "nếu như", "liên từ", None, False, "अगर आप चाहें, तो यहाँ रुक सकते हैं।", "agar āp cāhẽ, to yahā̃ ruk sakte haĩ.", "Nếu ngài muốn, ngài có thể nghỉ lại đây."),
    (6, "Liên từ & Lập luận", "शायद", "śāyad", "có lẽ, có thể", "trạng từ", None, False, "शायद आज शाम बारिश होगी।", "śāyad āj śām bāriś hogī.", "Có lẽ chiều tối nay trời sẽ mưa."),
    (6, "Liên từ & Lập luận", "अक्सर", "aksar", "thường xuyên", "trạng từ", None, False, "मैं अक्सर लाइब्रेरी जाता हूँ।", "maĩ aksar lāibrerī jātā hū̃.", "Tôi thường xuyên đến thư viện."),
    (6, "Liên từ & Lập luận", "बिलकुल", "bilkul", "hoàn toàn, tuyệt đối", "trạng từ", None, False, "आपकी बात बिलकुल सही है।", "āpkī bāt bilkul sahī hai.", "Lời của ngài hoàn toàn chính xác."),
    (6, "Khẩu ngữ & Văn hóa", "अभ्यास", "abhyās", "sự luyện tập, thực hành", "danh từ", "m", False, "नियमित अभ्यास से सफलता मिलती है।", "niyamit abhyās se saphaltā miltī hai.", "Luyện tập đều đặn sẽ mang lại thành công."),
    (6, "Khẩu ngữ & Văn hóa", "उच्चारण", "uccāraṇ", "cách phát âm", "danh từ", "m", False, "आपका उच्चारण बहुत स्पष्ट है।", "āpkā uccāraṇ bahut spaṣṭ hai.", "Phát âm của anh rất rõ ràng."),
    (6, "Khẩu ngữ & Văn hóa", "संस्कृति", "saṃskṛti", "văn hóa", "danh từ", "f", False, "भारतीय संस्कृति बहुत प्राचीन है।", "bhārtīy saṃskṛti bahut prācīn hai.", "Văn hóa Ấn Độ rất cổ xưa."),
    (6, "Khẩu ngữ & Văn hóa", "इतिहास", "itihās", "lịch sử", "danh từ", "m", False, "मुझे इतिहास पढ़ना अच्छा लगता है।", "mujhe itihās paṛhnā acchā lagtā hai.", "Tôi thích đọc sách lịch sử."),
    (6, "Khẩu ngữ & Văn hóa", "विश्वविद्यालय", "viśvavidyālay", "trường đại học", "danh từ", "m", False, "वह दिल्ली विश्वविद्यालय में पढ़ती है।", "vah dillī viśvavidyālay mẽ paṛhtī hai.", "Cô ấy học tại Đại học Delhi."),
    (6, "Khẩu ngữ & Văn hóa", "समाचार", "samācār", "tin tức, thời sự", "danh từ", "m", False, "क्या आपने आज के समाचार सुने?", "kyā āpne āj ke samācār sune?", "Anh đã nghe tin tức hôm nay chưa?"),
    (6, "Khẩu ngữ & Văn hóa", "योजना", "yojnā", "kế hoạch, dự án", "danh từ", "f", False, "अगले महीने की आपकी क्या योजना है?", "agle mahīne kī āpkī kyā yojnā hai?", "Kế hoạch tháng tới của anh là gì?"),
    (6, "Khẩu ngữ & Văn hóa", "सफलता", "saphaltā", "thành công", "danh từ", "f", False, "कड़ी मेहनत से सफलता मिलती है।", "kaṛī mehnat se saphaltā miltī hai.", "Nỗ lực bền bỉ mang lại thành công."),
    (6, "Khẩu ngữ & Văn hóa", "अनुभव", "anubhav", "trải nghiệm, kinh nghiệm", "danh từ", "m", False, "यह मेरे लिए नया अनुभव था।", "yah mere lie nayā anubhav thā.", "Đó là một trải nghiệm mới mẻ với tôi."),
    (6, "Khẩu ngữ & Văn hóa", "समस्या", "samasyā", "vấn đề, nan đề", "danh từ", "f", False, "हर समस्या का हल होता है।", "har samasyā kā hal hotā hai.", "Mọi vấn đề đều có cách giải quyết."),
    (6, "Khẩu ngữ & Văn hóa", "स्वागत", "svāgat", "sự chào đón", "danh từ", "m", False, "हमारे शहर में आपका स्वागत है।", "hamāre śahar mẽ āpkā svāgat hai.", "Chào mừng ngài đến với thành phố của chúng tôi."),
    (6, "Khẩu ngữ & Văn hóa", "बधाई", "badhāī", "lời chúc mừng", "danh từ", "f", False, "आपकी सफलता पर बहुत-बहुत बधाई!", "āpkī saphaltā par bahut-bahut badhāī!", "Nhiệt liệt chúc mừng thành công của bạn!"),
]

VOCAB = []
for idx, (phase, cat, hi, ro, vi, pos, gender, takes_ne, ex_hi, ex_ro, ex_vi) in enumerate(RAW_VOCAB, start=1):
    vid = f"v{idx:03d}"
    VOCAB.append({
        "id": vid,
        "phase": phase,
        "category": cat,
        "hi": hi,
        "ro": ro,
        "vi": vi,
        "partOfSpeech": pos,
        "gender": gender,
        "takesNe": takes_ne,
        "audioUrl": f"/media/audio/vocab/{vid}.mp3",
        "exampleHi": ex_hi,
        "exampleRo": ex_ro,
        "exampleVi": ex_vi,
        "exampleAudioUrl": f"/media/audio/vocab/{vid}_ex.mp3",
    })


def main():
    CONTENT_DIR.mkdir(parents=True, exist_ok=True)
    curr_path = CONTENT_DIR / "curriculum_24.json"
    vocab_path = CONTENT_DIR / "vocab_core_1000.json"

    curr_path.write_text(json.dumps(LESSONS, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    vocab_path.write_text(json.dumps(VOCAB, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    total_ex = sum(len(l["examples"]) for l in LESSONS)
    total_q = sum(len(l["exercises"]) for l in LESSONS)
    total_dlg = sum(1 for l in LESSONS if "dialogue" in l)
    print(f"Generated {len(LESSONS)} lessons, {total_ex} examples, {total_q} exercises, {total_dlg} dialogues.")
    print(f"Generated {len(VOCAB)} curated vocabulary cards.")


if __name__ == "__main__":
    main()

