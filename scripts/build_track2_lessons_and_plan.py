#!/usr/bin/env python3
"""
Build Namaste 90 Track II (Days 91-180 · A2 -> B1):
  1. content/curriculum_track2.json (24 lessons: l25..l48, Phases 7..12)
  2. content/daily_plan_180.json    (Days 1..180: merges daily_plan_90.json + Days 91..180)

Grounded directly in:
  - UT Austin First Year Hindi Course Part 2 (§40-§65, Lessons 9-14, Appendix)
  - FSI Hindi Basic Course (Lessons 41, 47-51)
  - Rupert Snell & Usha Jain reference conventions

Zero emojis. Classic academic Vietnamese tone.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"


def ex(lid: str, idx: int, hi: str, ro: str, vi: str, gloss: str) -> dict:
    eid = f"{lid}_ex{idx}"
    return {
        "id": eid,
        "hi": hi,
        "ro": ro,
        "vi": vi,
        "gloss": gloss,
        "audioNormalUrl": f"/media/audio/examples/{eid}_normal.mp3",
        "audioSlowUrl": f"/media/audio/examples/{eid}_slow.mp3",
    }


def pd_slot(lid: str, idx: int, hi: str, ro: str, vi: str) -> dict:
    sid = f"{lid}_pd{idx}"
    return {
        "id": sid,
        "hi": hi,
        "ro": ro,
        "vi": vi,
        "audioUrl": f"/media/audio/drills/{sid}.mp3",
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
    breakdown: list,
    challenge: dict,
    concepts: list,
    cultural_note: str,
    vietnamese_contrast: str,
    pattern_drill: dict,
    examples_raw: list,
    extra_exercises: list,
) -> dict:
    lid = f"l{num}"
    examples = [ex(lid, i + 1, *row) for i, row in enumerate(examples_raw)]

    # Build 8 varied exercises per lesson:
    # 1..4 from extra_exercises (mcq, fill, transform, mcq)
    # 5: dictation (MCQ audio recognition on ex1_slow)
    # 6: scramble (word order from ex2)
    # 7: dictation (typed listening on ex3_slow)
    # 8: mcq (syntactic contrast from extra_exercises[4])
    ex1, ex2, ex3, ex4 = examples[0], examples[1], examples[2], examples[3]

    # Tokenize ex2 cleanly without danda for scramble
    clean_ex2 = ex2["hi"].replace("।", "").replace("?", "").strip()
    tokens_ex2 = clean_ex2.split()
    # Deterministic non-trivial shuffle: rotate by 2 and reverse middle
    if len(tokens_ex2) >= 4:
        scrambled = tokens_ex2[2:] + tokens_ex2[:2]
    else:
        scrambled = list(reversed(tokens_ex2))

    clean_ex3 = ex3["hi"].rstrip("।?").strip()

    exercises = [
        extra_exercises[0],
        {
            "id": f"{lid}_q2",
            "type": "dictation",
            "pedagogySource": "UT Austin Part 2 — Audio Comprehension",
            "prompt": "Nghe câu mẫu đọc chậm và chọn đúng dòng chữ Devanagari tương ứng:",
            "audioUrl": ex1["audioSlowUrl"],
            "options": [ex1["hi"], ex2["hi"], ex3["hi"], ex4["hi"]],
            "correctAnswer": 0,
            "explanation": f"Câu đúng là '{ex1['hi']}' ({ex1['ro']}) — nghĩa: '{ex1['vi']}'.",
        },
        extra_exercises[1],
        extra_exercises[2],
        {
            "id": f"{lid}_q5",
            "type": "scramble",
            "pedagogySource": "UT Austin Part 2 — Syntax Ordering",
            "prompt": f"Sắp xếp các từ sau thành câu Hindi chuẩn cho nghĩa: \"{ex2['vi']}\"",
            "tokens": scrambled,
            "correctAnswer": clean_ex2,
            "explanation": f"Trật tự chuẩn SOV: '{ex2['hi']}' ({ex2['ro']}).",
        },
        extra_exercises[3],
        {
            "id": f"{lid}_q7",
            "type": "dictation",
            "pedagogySource": "FSI Active Listening — Transcription",
            "prompt": "Nghe câu mẫu tốc độ chậm và gõ chính xác câu tiếng Hindi (có thể bỏ dấu । cuối câu):",
            "audioUrl": ex3["audioSlowUrl"],
            "correctAnswer": ex3["hi"],
            "acceptedAnswers": [ex3["hi"], clean_ex3],
            "explanation": f"Đáp án chuẩn: '{ex3['hi']}' ({ex3['ro']}) — '{ex3['vi']}'.",
        },
        extra_exercises[4],
    ]

    return {
        "id": lid,
        "phase": phase,
        "track": 2,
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
            "durationSec": 64,
            "subtitles": {
                "devanagariVtt": f"/media/subtitles/{lid}_hi.vtt",
                "romanVtt": f"/media/subtitles/{lid}_ro.vtt",
                "vietnameseVtt": f"/media/subtitles/{lid}_vi.vtt",
            },
            "breakdown": breakdown,
            "challenge": challenge,
        },
        "shadowingAudio": {
            "url": f"/media/audio/shadowing/{lid}_shadowing.mp3",
            "timestampsUrl": f"/media/audio/shadowing/{lid}_timestamps.json",
        },
        "concepts": concepts,
        "culturalNote": cultural_note,
        "vietnameseContrast": vietnamese_contrast,
        "patternDrill": {
            "title": pattern_drill["title"],
            "patternHi": pattern_drill["patternHi"],
            "patternVi": pattern_drill["patternVi"],
            "source": pattern_drill["source"],
            "slots": [pd_slot(lid, i + 1, *s) for i, s in enumerate(pattern_drill["slots"])],
        },
        "examples": examples,
        "exercises": exercises,
    }


def build_track2_lessons() -> list:
    lessons = []

    # =========================================================================
    # PHASE VII (Days 91-105): Indefinites, Subjunctive, Polite Imperative & Lagna
    # =========================================================================
    lessons.append(make_lesson(
        num=25, phase=7, day_range="Ngày 91–93",
        title="Đại từ & Tính từ Bất định (कुछ / कोई / किसी)",
        hindi_title="अनिश्चयवाचक सर्वनाम: कुछ और कोई",
        summary="Phân biệt chuẩn xác कोई (người / danh từ đếm được số ít) và कुछ (vật / danh từ số nhiều hoặc không đếm được), cách xiên किसी cùng hệ tổ hợp कोई न कोई, कुछ न कुछ.",
        formula="कोई / किसी (+ PP) [hữu sinh / số ít] | कुछ [vô sinh / số nhiều] | कोई नहीं / कुछ नहीं",
        textbook_ref="UT Austin Part 2 §41 (tr. 34–43) · Rupert Snell Unit 10",
        breakdown=[
            {"label": "Đại từ Hữu sinh", "devanagari": "कोई → किसी ने / किसी को", "roman": "koī → kisī ne / kisī ko", "note": "कोई đổi sang dạng xiên किसी trước mọi giới từ (ने, को, से, के पास)."},
            {"label": "Tính từ Số ít vs. Số nhiều", "devanagari": "कोई किताब ≠ कुछ किताबें", "roman": "koī kitāb ≠ kuch kitābẽ", "note": "कोई đi với danh từ đếm được số ít; कुछ đi với số nhiều hoặc chất liệu."},
            {"label": "Tổ hợp nhấn mạnh", "devanagari": "कोई न कोई / कुछ न कुछ", "roman": "koī na koī / kuch na kuch", "note": "Biểu thị 'kiểu gì cũng có ai đó / thứ gì đó'; 'कोई आठ बजे' = khoảng 8 giờ."},
        ],
        challenge={
            "prompt": "Nói 'Chẳng có ai nhìn thấy cả' (dùng dạng xiên của कोई với ने):",
            "answerHi": "किसी ने नहीं देखा।",
            "answerRo": "kisī ne nahī̃ dekhā.",
            "answerVi": "Chẳng có ai nhìn thấy cả.",
        },
        concepts=[
            {"heading": "Phân đôi Đại từ: कोई (ai đó) vs. कुछ (cái gì đó)", "body": "Khi đứng một mình làm đại từ, कोई chỉ người (trực cách कोई, cách xiên किसी), còn कुछ chỉ vật và không biến cách (dù đứng trước giới từ vẫn giữ nguyên कुछ). Khi phủ định với नहीं, ta thu được 'किसी ने ... नहीं' (không ai) và 'कुछ नहीं' (không có gì)."},
            {"heading": "Khi làm Tính từ trước danh từ", "body": "Trước danh từ đếm được số ít, tiếng Hindi dùng कोई (कोई लड़का 'một cậu bé nào đó', किसी दुकान में 'ở một cửa hàng nào đó'). Trước danh từ số nhiều hoặc danh từ không đếm được, phải dùng कुछ (कुछ लोग 'vài người', कुछ पानी 'một ít nước')."},
            {"heading": "Tổ hợp bất định và sắc thái trạng từ", "body": "Ghép lặp với न tạo thành कोई न कोई (ai đó nhất định), कुछ न कुछ (thứ gì đó nhất định), कभी न कभी (lúc nào đó), कहीं न कहीं (nơi nào đó). Ngoài ra, कुछ trước tính từ nghĩa là 'hơi/khá' (कुछ मुश्किल), còn कोई trước con số nghĩa là 'khoảng chừng' (कोई आठ बजे)."},
        ],
        cultural_note="Trong giao tiếp Ấn Độ, câu 'कुछ नहीं' (không có gì đâu) hoặc 'कोई बात नहीं' (không sao đâu) là phản xạ lịch sự cốt lõi để hạ nhẹ sự ngại ngùng của đối phương.",
        vietnamese_contrast="Tiếng Việt chỉ dùng 'không ai' và 'một vài' bất biến; tiếng Hindi bắt buộc đổi कोई → किसी ngay khi phía sau xuất hiện giới từ hoặc tiểu từ tác cách ने.",
        pattern_drill={
            "title": "Biến cách कोई → किसी & Tổ hợp Bất định (UT Austin §41)",
            "patternHi": "कोई / किसी + परसर्ग | कुछ + संज्ञा",
            "patternVi": "Luyện bật nhanh dạng trực cách, cách xiên và tổ hợp lặp",
            "source": "UT Austin First Year Hindi Part 2, §41 Drills",
            "slots": [
                ("बाहर कोई खड़ा है।", "bāhar koī khaṛā hai.", "Bên ngoài có ai đó đang đứng."),
                ("किसी ने दरवाज़ा खटखटाया।", "kisī ne darvāzā khaṭkhaṭāyā.", "Có ai đó đã gõ cửa."),
                ("कुछ न कुछ तो करना होगा।", "kuch na kuch to karnā hogā.", "Kiểu gì cũng phải làm một điều gì đó."),
                ("कमरे में कोई आठ लोग थे।", "kamre mẽ koī āṭh log the.", "Trong phòng có khoảng tám người."),
            ],
        },
        examples_raw=[
            ("दरवाज़े पर कोई इंतज़ार कर रहा है।", "darvāze par koī intazār kar rahā hai.", "Ở ngoài cửa có ai đó đang đợi.", "दरवाज़े पर (ở cửa) + कोई (ai đó) + इंतज़ार कर रहा है (đang đợi)"),
            ("किसी ने मेरी किताब नहीं देखी।", "kisī ne merī kitāb nahī̃ dekhī.", "Không có ai nhìn thấy quyển sách của tôi.", "किसी ने (ai đó [xiên+ने]) + मेरी किताब (sách tôi) + नहीं देखी (không thấy)"),
            ("क्या आपके पास कुछ और चाय है?", "kyā āpke pās kuch aur cāy hai?", "Ngài có thêm một chút trà nữa không?", "आपके पास (ngài có) + कुछ और (thêm chút) + चाय (trà) + है"),
            ("मैं किसी सस्ते होटल में ठहरूँगा।", "maĩ kisī saste hoṭal mẽ ṭhahrū̃gā.", "Tôi sẽ nghỉ lại ở một khách sạn giá rẻ nào đó.", "मैं (tôi) + किसी सस्ते होटल में (ở khách sạn rẻ nào đó) + ठहरूँगा (sẽ nghỉ)"),
            ("उसे कोई न कोई रास्ता मिल जाएगा।", "use koī na koī rāstā mil jāegā.", "Anh ấy nhất định sẽ tìm thấy một con đường nào đó.", "उसे (anh ấy [को]) + कोई न कोई (kiểu gì cũng một) + रास्ता (lối đi) + मिल जाएगा"),
            ("यह पाठ कुछ कठिन है लेकिन रोचक है।", "yah pāṭh kuch kaṭhin hai lekin rocak hai.", "Bài học này hơi khó nhưng thú vị.", "यह पाठ (bài này) + कुछ कठिन (hơi khó) + लेकिन (nhưng) + रोचक (thú vị)"),
        ],
        extra_exercises=[
            {"id": "l25_q1", "type": "mcq", "pedagogySource": "UT Austin §41 — Oblique Indefinite", "prompt": "Chọn dạng đúng để dịch 'Ở một thành phố nào đó':", "options": ["कोई शहर में", "किसी शहर में", "कुछ शहर में", "किन्हीं शहर में"], "correctAnswer": 1, "explanation": "Vì có giới từ में đứng sau, tính từ bất định số ít कोई phải chuyển sang cách xiên किसी → किसी शहर में."},
            {"id": "l25_q3", "type": "fill", "pedagogySource": "UT Austin §41 — Negative Indefinite", "prompt": "Điền đại từ thích hợp vào chỗ trống: '___ ने यह पत्र नहीं पढ़ा।' (Không ai đã đọc bức thư này):", "correctAnswer": "किसी", "acceptedAnswers": ["किसी"], "explanation": "Trước tiểu từ tác cách ने, कोई bắt buộc biến thành किसी."},
            {"id": "l25_q4", "type": "transform", "pedagogySource": "UT Austin §41 — Adverbial Indefinite", "prompt": "Đổi cụm 'लगभग दस बजे' (khoảng 10 giờ) sang cách nói tự nhiên dùng कोई:", "sourceSentence": "लगभग दस बजे", "sourceRoman": "lagbhag das baje", "correctAnswer": "कोई दस बजे", "acceptedAnswers": ["कोई दस बजे"], "explanation": "कोई đặt trước số lượng/giờ giấc mang nghĩa ước lượng 'khoảng chừng'."},
            {"id": "l25_q6", "type": "mcq", "pedagogySource": "UT Austin §41 — Count vs. Mass", "prompt": "Câu nào dùng đúng cặp कोई / कुछ?", "options": ["मुझे कोई पानी दीजिए।", "यहाँ कुछ किताबें रखी हैं।", "कुछ आदमी दरवाज़े पर है।", "किसी लोग बाहर गए।"], "correctAnswer": 1, "explanation": "किताबें là danh từ số nhiều nên đi với कुछ; पानी (không đếm được) cũng phải dùng कुछ, còn आदमी số ít dùng कोई."},
            {"id": "l25_q8", "type": "mcq", "pedagogySource": "UT Austin §41 — Compound Indefinites", "prompt": "Cụm từ 'कभी न कभी' mang ý nghĩa nào?", "options": ["Không bao giờ", "Lúc nào đó / Sớm muộn gì cũng", "Ngay lúc này", "Hiếm khi"], "correctAnswer": 1, "explanation": "Cấu trúc X + न + X diễn tả sự chắc chắn bất định: कभी न कभी = sớm muộn gì cũng có lúc."},
        ],
    ))

    lessons.append(make_lesson(
        num=26, phase=7, day_range="Ngày 94–96",
        title="Thức Giả định (संभावनार्थ) — Cấu tạo, Phủ định न & Đề nghị",
        hindi_title="संभावनार्थ क्रिया — भाग १",
        summary="Nắm trọn bảng chia Thức Giả định (bỏ -गा/-गे của thì tương lai), 4 động từ bất quy tắc (होना, देना, लेना, पीना), luật phủ định bằng न và 3 chức năng đề nghị cốt lõi.",
        formula="Gốc V + -ऊँ (मैं) / -ओ (तुम) / -ए (वह/यह) / -एँ (हम/आप/वे) | Phủ định: न",
        textbook_ref="UT Austin Part 2 §47.1–47.4 (tr. 86–95) · FSI Lesson 41",
        breakdown=[
            {"label": "Công thức chia", "devanagari": "जाऊँ / जाओ / जाए / जाएँ", "roman": "jāū̃ / jāo / jāe / jāẽ", "note": "Chính là thì tương lai bỏ đuôi -गा/-गी/-गे; không phân biệt giống đực/cái!"},
            {"label": "Động từ bất quy tắc", "devanagari": "दूँ–दे–दें | लूँ–ले–लें | हूँ–हो–हों", "roman": "dū̃-de-dẽ | lū̃-le-lẽ | hū̃-ho-hõ", "note": "Chỉ có लेना, देना, होना (và पीना → पिएँ/पियें) có biến âm nhẹ."},
            {"label": "Phủ định đặc trưng", "devanagari": "न भूलें / न जाएँ", "roman": "na bhūlẽ / na jāẽ", "note": "Thức giả định dùng tiểu từ न (KHÔNG dùng नहीं) đặt ngay trước động từ."},
        ],
        challenge={
            "prompt": "Nói 'Nào, chúng ta cùng ăn cơm thôi!' (dùng चलो + खाना ở thức giả định):",
            "answerHi": "चलो, खाना खाएँ।",
            "answerRo": "calo, khānā khāẽ.",
            "answerVi": "Nào, chúng ta cùng ăn cơm thôi!",
        },
        concepts=[
            {"heading": "Cấu tạo siêu gọn & Không phân biệt giống", "body": "Thức Giả định (Subjunctive) diễn đạt hành động chưa chắc chắn, lời mời, ước muốn hoặc giả thuyết. Chỉ cần lấy gốc động từ ghép đuôi -ऊँ (मैं), -ए (तू/यह/वह), -ओ (तुम), -एँ (हम/आप/वे). Khác với tương lai, thức giả định hoàn toàn không biến theo giống đực/cái."},
            {"heading": "Ba chức năng giao tiếp tức thì (UT Austin §47.1–47.3)", "body": "(1) Lời rủ rê 'Let's...' với आओ/चलो + V-एँ (आओ रुपये गिन लें); (2) Câu hỏi xin phép ngôi 1 'Tôi làm ... nhé?' (क्या मैं खिड़की खोल दूँ?); (3) Lời khuyên hoặc đề nghị lịch sự ở ngôi आप (आप थोड़ा आराम करें, दवा लेना न भूलें)."},
            {"heading": "Quy tắc bất di bất dịch: Phủ định bằng न", "body": "Trong khi câu trần thuật dùng नहीं, thức giả định trong tiếng Hindi chuẩn luôn phủ định bằng tiểu từ न (ví dụ: आप चिंता न करें — Xin ngài đừng lo lắng). Đây là dấu hiệu nhận diện ngay lập tức thức giả định trong văn nói lẫn báo chí."},
        ],
        cultural_note="Ở nhà ga hay nhà hàng Ấn Độ, nhân viên thường xuyên hỏi khách bằng thức giả định ngôi 1 như 'क्या मैं चाय ले आऊँ?' (Tôi mang trà ra nhé?) hoặc 'किस क्लास में ले चलूँ?' (Tôi mang hành lý vào toa nào ạ?) — lịch sự và mềm mại hơn nhiều so với thì tương lai.",
        vietnamese_contrast="Tiếng Việt thêm từ 'nhé / đi / nào / đừng' ở đầu hoặc cuối câu; tiếng Hindi mã hóa trực tiếp thái độ đề nghị/xin phép đó ngay trong đuôi động từ giả định (-ऊँ / -एँ) kết hợp tiểu từ phủ định न.",
        pattern_drill={
            "title": "Luyện phản xạ Đề nghị & Xin phép (FSI Lesson 41)",
            "patternHi": "क्या मैं V-ऊँ? / आओ हम V-एँ / आप न V-एँ",
            "patternVi": "Chuyển đổi nhanh 3 ngôi thức giả định không cần đổi giống",
            "source": "FSI Hindi Lesson 41 & UT Austin Part 2 §47",
            "slots": [
                ("क्या मैं आपको फ़ोन कर लूँ?", "kyā maĩ āpko fon kar lū̃?", "Tôi gọi điện cho ngài nhé?"),
                ("आओ, बाज़ार से सब्ज़ी ले आएँ।", "āo, bāzār se sabzī le āẽ.", "Nào, chúng ta đi chợ mua rau nhé."),
                ("कृपया यह बात किसी से न कहें।", "kṛpayā yah bāt kisī se na kahẽ.", "Xin đừng nói chuyện này với ai."),
                ("आप पहले कुछ ठंडा पानी पिएँ।", "āp pahle kuch ṭhaṇḍā pānī piẽ.", "Trước tiên ngài hãy uống chút nước mát đi."),
            ],
        },
        examples_raw=[
            ("आओ, पहले रुपये गिन लें।", "āo, pahle rupaye gin lẽ.", "Nào, trước tiên chúng ta hãy đếm tiền đi.", "आओ (nào) + पहले (trước) + रुपये (tiền) + गिन लें (hãy đếm [giả định])"),
            ("मैं यह सामान किस डिब्बे में रख दूँ?", "maĩ yah sāmān kis ḍibbe mẽ rakh dū̃?", "Tôi nên đặt hành lý này vào toa nào ạ?", "मैं (tôi) + यह सामान (hành lý này) + किस डिब्बे में (toa nào) + रख दूँ (đặt nhé)"),
            ("आप कल सुबह दफ़्तर में न आएँ।", "āp kal subah daftar mẽ na āẽ.", "Sáng mai ngài đừng đến văn phòng nhé.", "आप (ngài) + कल सुबह (sáng mai) + दफ़्तर में (văn phòng) + न आएँ (đừng đến)"),
            ("अब बहुत देर हो गई, चलो घर चलें।", "ab bahut der ho gaī, calo ghar calẽ.", "Bây giờ muộn lắm rồi, chúng ta về nhà thôi.", "अब (giờ) + बहुत देर हो गई (muộn rồi) + चलो (nào) + घर चलें (về nhà thôi)"),
            ("तुम थोड़ी देर यहीं बैठो और चाय लो।", "tum thoṛī der yahī̃ baiṭho aur cāy lo.", "Bạn cứ ngồi ngay đây một lát và dùng trà đi.", "तुम (bạn) + थोड़ी देर (một lát) + यहीं (ngay đây) + बैठो... लो (ngồi... dùng)"),
            ("दवा समय पर लेना न भूलें।", "davā samay par lenā na bhūlẽ.", "Xin đừng quên uống thuốc đúng giờ.", "दवा (thuốc) + समय पर (đúng giờ) + लेना (uống) + न भूलें (đừng quên)"),
        ],
        extra_exercises=[
            {"id": "l26_q1", "type": "mcq", "pedagogySource": "UT Austin §47 — Negative Particle", "prompt": "Tiểu từ phủ định chuẩn dùng trong Thức Giả định (Subjunctive) là gì?", "options": ["नहीं", "न", "मत", "बिना"], "correctAnswer": 1, "explanation": "Thức giả định chuẩn luôn phủ định bằng न (ví dụ: आप चिंता न करें)."},
            {"id": "l26_q3", "type": "fill", "pedagogySource": "UT Austin §47 — Irregular Subjunctive", "prompt": "Chia động từ देना ở thức giả định cho ngôi मैं ('मैं आपको रसीद ___?' — Tôi đưa biên lai cho ngài nhé?):", "correctAnswer": "दूँ", "acceptedAnswers": ["दूँ", "दे दूँ"], "explanation": "देना ở ngôi मैं giả định bất quy tắc thành दूँ (hoặc dạng ghép दे दूँ)."},
            {"id": "l26_q4", "type": "transform", "pedagogySource": "FSI Lesson 41 — Future to Subjunctive", "prompt": "Chuyển câu tương lai sang câu đề nghị thức giả định (ngôi हम):", "sourceSentence": "हम आज ताज महल देखेंगे।", "sourceRoman": "ham āj tāj mahal dekhẽge.", "correctAnswer": "हम आज ताज महल देखें।", "acceptedAnswers": ["हम आज ताज महल देखें।", "हम आज ताज महल देखें", "चलो हम आज ताज महल देखें"], "explanation": "Bỏ đuôi -गे ở देखेंगे sẽ thu ngay dạng giả định देखें."},
            {"id": "l26_q6", "type": "mcq", "pedagogySource": "UT Austin §47 — Gender Invariance", "prompt": "Một người phụ nữ hỏi 'Tôi ngồi ở đây nhé?' sẽ nói câu nào đúng nhất?", "options": ["क्या मैं यहाँ बैठूँ?", "क्या मैं यहाँ बैठूँगी?", "क्या मैं यहाँ बैठी?", "क्या मैं यहाँ बैठती?"], "correctAnswer": 0, "explanation": "Thức giả định बैठूँ dùng chung cho cả nam và nữ khi xin phép lịch sự."},
            {"id": "l26_q8", "type": "mcq", "pedagogySource": "UT Austin §47 — Irregular ہونا", "prompt": "Dạng giả định ngôi आप / वे của động từ होना là:", "options": ["होएँ", "हों", "होंगे", "हुए"], "correctAnswer": 1, "explanation": "होना chia giả định rút gọn thành हूँ / हो / हो / हों."},
        ],
    ))

    lessons.append(make_lesson(
        num=27, phase=7, day_range="Ngày 97–99",
        title="Giả định trong Ước muốn (कि), Điều kiện (अगर...तो) & Nghi ngờ (शायद)",
        hindi_title="इच्छा, शर्त और संदेह में संभावनार्थ",
        summary="Vận dụng Thức Giả định trong mệnh đề phụ sau कि (मैं चाहता हूँ कि...), mệnh đề điều kiện अगर/यदि...तो, từ chỉ sự bất định जो भी / जब चाहें và trạng từ phỏng đoán शायद.",
        formula="मैं चाहता हूँ कि X + V(giả định) | अगर/यदि + V(giả định), तो + V(tương lai/mệnh lệnh) | शायद + V(giả định)",
        textbook_ref="UT Austin Part 2 §47.5–47.9 (tr. 96–108) · FSI Lesson 41",
        breakdown=[
            {"label": "Ước muốn & Yêu cầu", "devanagari": "मैं चाहता हूँ कि आप हिंदी बोलें", "roman": "maĩ cāhtā hū̃ ki āp hindī bolẽ", "note": "Khi hai mệnh đề khác chủ ngữ, sau चाहना + कि bắt buộc dùng Giả định."},
            {"label": "Điều kiện khả dĩ", "devanagari": "अगर ज़रूरत हो, तो खोल दूँ", "roman": "agar zarūrat ho, to khol dū̃", "note": "Điều kiện tương lai có thể xảy ra dùng Giả định ở mệnh đề अगर/यदि."},
            {"label": "Nghi ngờ & Ghép thì", "devanagari": "शायद वह सो रहा हो", "roman": "śāyad vah so rahā ho", "note": "Kết hợp शायद với giả định tiếp diễn (रहा हो) hoặc hoàn thành (आया हो)."},
        ],
        challenge={
            "prompt": "Nói 'Có lẽ hôm nay trời sẽ mưa' (dùng शायद + बारिश होना ở giả định):",
            "answerHi": "शायद आज बारिश हो।",
            "answerRo": "śāyad āj bāriś ho.",
            "answerVi": "Có lẽ hôm nay trời sẽ mưa.",
        },
        concepts=[
            {"heading": "Khác chủ ngữ sau चाहना / कहना / भगवान करे कि", "body": "Khi cùng chủ ngữ, ta dùng nguyên mẫu (मैं हिंदी बोलना चाहता हूँ). Nhưng ngay khi muốn NGƯỜI KHÁC làm gì, bắt buộc tách mệnh đề bằng कि và chia động từ sau ở Thức Giả định: मैं चाहता हूँ कि आप मेरे साथ चलें (Tôi muốn ngài đi cùng tôi)."},
            {"heading": "Điều kiện có thật & Bất định (अगर/यदि, जो भी, जब चाहें)", "body": "Trong câu điều kiện अगर/यदि... तो..., nếu sự việc chưa chắc chắn ở hiện tại hoặc tương lai, mệnh đề điều kiện dùng Thức Giả định: अगर आपको समय मिले, तो ज़रूर आइएगा. Tương tự với cụm 'bất cứ... nào': जो भी आपकी मर्ज़ी हो (Tùy ý ngài)."},
            {"heading": "Thức Giả định ghép với शायद / कदाचित्", "body": "Để diễn tả phỏng đoán dè dặt (có lẽ đang làm / có lẽ đã làm), tiếng Hindi dùng 3 dạng giả định ghép: Thường xuyên (वह पढ़ता हो), Tiếp diễn (वह पढ़ रहा हो) và Hoàn thành (उसने पढ़ा हो) — luôn đặt phụ trợ हो ở cuối."},
        ],
        cultural_note="Câu chúc phổ biến khắp miền Bắc Ấn Độ là 'भगवान करे कि आप हमेशा खुश रहें' (Cầu Chúa cho bạn luôn hạnh phúc) — một mẫu câu chuẩn mực của Thức Giả định sau भगवान करे कि.",
        vietnamese_contrast="Tiếng Việt dùng cùng một động từ nguyên mẫu sau 'muốn anh đi' và 'tôi muốn đi'. Tiếng Hindi tách rạch ròi: cùng chủ ngữ dùng nguyên mẫu (-ना चाहना), khác chủ ngữ bắt buộc dùng कि + Thức Giả định.",
        pattern_drill={
            "title": "Chuyển đổi Mệnh đề Ước muốn & Điều kiện (UT Austin §47)",
            "patternHi": "चाहता हूँ कि... / अगर... तो... / शायद... हो",
            "patternVi": "Luyện 4 khung câu phức bậc B1 thường gặp nhất",
            "source": "UT Austin First Year Hindi Part 2, §47.5–47.9",
            "slots": [
                ("अच्छा यही है कि हम अभी निकलें।", "acchā yahī hai ki ham abhī niklẽ.", "Tốt nhất là chúng ta xuất phát ngay bây giờ."),
                ("जो भी आपकी मर्ज़ी हो, साहब।", "jo bhī āpkī marzī ho, sāhab.", "Tùy theo ý muốn của ngài thôi, thưa ông."),
                ("शायद मेहमान अभी सो रहे हों।", "śāyad mehmān abhī so rahe hõ.", "Có lẽ các vị khách hiện vẫn đang ngủ."),
                ("अगर ट्रेन देर से आए, तो फ़ोन करना।", "agar ṭren der se āe, to fon karnā.", "Nếu tàu đến muộn thì hãy gọi điện nhé."),
            ],
        },
        examples_raw=[
            ("मैं चाहता हूँ कि आप मेरी मदद करें।", "maĩ cāhtā hū̃ ki āp merī madad karẽ.", "Tôi muốn ngài giúp đỡ tôi.", "मैं चाहता हूँ (tôi muốn) + कि (rằng) + आप (ngài) + मेरी मदद करें (giúp tôi [giả định])"),
            ("अगर आपको ज़रूरत हो, तो मैं खिड़की खोल दूँ।", "agar āpko zarūrat ho, to maĩ khiṛkī khol dū̃.", "Nếu ngài cần thì tôi mở cửa sổ nhé.", "अगर आपको ज़रूरत हो (nếu ngài cần) + तो (thì) + मैं खिड़की खोल दूँ (tôi mở cửa sổ nhé)"),
            ("शायद वह आज कक्षा में न आए।", "śāyad vah āj kakṣā mẽ na āe.", "Có lẽ hôm nay anh ấy sẽ không đến lớp.", "शायद (có lẽ) + वह (anh ấy) + आज कक्षा में (hôm nay ở lớp) + न आए (không đến)"),
            ("भाषा कोई भी हो, अभ्यास ज़रूरी है।", "bhāṣā koī bhī ho, abhyās zarūrī hai.", "Dù là ngôn ngữ nào đi nữa, thực hành đều cần thiết.", "भाषा कोई भी हो (ngôn ngữ nào đi nữa) + अभ्यास ज़रूरी है (luyện tập cần thiết)"),
            ("भगवान करे कि आपकी यात्रा मंगलमय हो।", "bhagvān kare ki āpkī yātrā maṅgalmay ho.", "Cầu chúc chuyến đi của ngài bình an tốt đẹp.", "भगवान करे कि (cầu trời cho) + आपकी यात्रा (chuyến đi ngài) + मंगलमय हो (tốt lành)"),
            ("शायद उन्होंने यह ख़बर पढ़ ली हो।", "śāyad unhõne yah khabar paṛh lī ho.", "Có lẽ họ đã đọc tin tức này rồi.", "शायद (có lẽ) + उन्होंने (họ [ने]) + यह ख़बर (tin này) + पढ़ ली हो (đã đọc rồi [giả định])"),
        ],
        extra_exercises=[
            {"id": "l27_q1", "type": "mcq", "pedagogySource": "UT Austin §47.5 — Different Subjects", "prompt": "Chọn câu dịch đúng: 'Mẹ tôi muốn tôi học tiếng Hindi.'", "options": ["मेरी माँ मुझे हिंदी सीखना चाहती हैं।", "मेरी माँ चाहती हैं कि मैं हिंदी सीखूँ।", "मेरी माँ चाहती हैं कि मैं हिंदी सीखता हूँ।", "मेरी माँ मैं हिंदी सीखने चाहती हैं।"], "correctAnswer": 1, "explanation": "Hai chủ ngữ khác nhau (मेरी माँ vs. मैं) bắt buộc tách bằng कि và chia động từ सीखना ở thức giả định सीखूँ."},
            {"id": "l27_q3", "type": "fill", "pedagogySource": "UT Austin §47.9 — Doubt with शायद", "prompt": "Điền động từ đúng (होना ở thức giả định số ít): 'शायद आज दुकान बंद ___।' (Có lẽ hôm nay cửa hàng đóng cửa):", "correctAnswer": "हो", "acceptedAnswers": ["हो"], "explanation": "शायद đi với dạng giả định của होना (ngôi 3 số ít là हो)."},
            {"id": "l27_q4", "type": "transform", "pedagogySource": "UT Austin §47.7 — Conditional Clause", "prompt": "Chuyển câu khẳng định sau thành câu phỏng đoán có शायद (dùng giả định tiếp diễn):", "sourceSentence": "बच्चे बाहर खेल रहे हैं।", "sourceRoman": "bacce bāhar khel rahe haĩ.", "correctAnswer": "शायद बच्चे बाहर खेल रहे हों।", "acceptedAnswers": ["शायद बच्चे बाहर खेल रहे हों।", "शायद बच्चे बाहर खेल रहे हों"], "explanation": "Đổi trợ động từ हैं sang dạng giả định số nhiều हों sau शायद."},
            {"id": "l27_q6", "type": "mcq", "pedagogySource": "UT Austin §47.6 — Indefinite Concessive", "prompt": "Cụm 'जब चाहें तब आइए' có nghĩa là gì?", "options": ["Khi nào đến thì muốn", "Ngài muốn đến lúc nào cũng được", "Đừng đến khi muốn", "Chỉ đến một lần thôi"], "correctAnswer": 1, "explanation": "जब + Giả định + तब diễn tả sự tự do không giới hạn thời điểm: bất cứ khi nào muốn."},
            {"id": "l27_q8", "type": "mcq", "pedagogySource": "UT Austin §47.9 — Perfect Subjunctive", "prompt": "Cấu trúc 'शायद वह चला गया हो' diễn tả sắc thái nào?", "options": ["Chắc chắn anh ấy sẽ đi", "Có lẽ anh ấy đã đi mất rồi", "Anh ấy đang đi", "Anh ấy không bao giờ đi"], "correctAnswer": 1, "explanation": "Phân từ quá khứ चला गया + trợ giả định हो biểu thị sự phỏng đoán về hành động đã hoàn tất."},
        ],
    ))

    lessons.append(make_lesson(
        num=28, phase=7, day_range="Ngày 100–102",
        title="Mệnh lệnh Siêu lịch sự (-इयेगा), 3 cách dùng कहना & Cảm giác với लगना",
        hindi_title="विनम्र आज्ञार्थ (-इयेगा), कहना और लगना",
        summary="Phân biệt sắc thái mệnh lệnh tương lai siêu lịch sự (-इयेगा / दीजियेगा / कीजियेगा), 3 cấu trúc cốt lõi của कहना và nhóm danh từ cảm giác (भूख, प्यास, ठंड, गर्मी, डर) với लगना.",
        formula="Gốc V + -इएगा / -इयेगा | X को Y कहना / X से V-ने को कहना | [Chủ thể + को] + भूख/प्यास/ठंड/डर + लगना",
        textbook_ref="UT Austin Part 2 §43–§45 (tr. 52–74)",
        breakdown=[
            {"label": "Mệnh lệnh Siêu lịch sự", "devanagari": "आइएगा / कीजिएगा / दीजिएगा", "roman": "āiegā / kījiegā / dījiegā", "note": "Nhẹ nhàng hơn -इए; dùng cho lời mời tương lai hoặc xin lỗi trang trọng (क्षमा कीजिएगा)."},
            {"label": "3 cấu trúc của कहना", "devanagari": "X को Y कहना / X से कहना", "roman": "X ko Y kahnā / X se kahnā", "note": "1) Gọi X là Y; 2) Bảo X làm gì (V-ने को कहना); 3) Nói với X (X से कहना)."},
            {"label": "Cảm giác với लगना", "devanagari": "मुझे प्यास लगी है / डर लगता है", "roman": "mujhe pyās lagī hai / ḍar lagtā hai", "note": "भूख, प्यास, ठंड, गर्मी, धूप giống cái; riêng डर (nỗi sợ) giống đực!"},
        ],
        challenge={
            "prompt": "Nói 'Chủ nhân đã bảo người hầu mang giày ra' (dùng V-ने को कहना):",
            "answerHi": "सेठ जी ने नौकर से जूते लाने को कहा।",
            "answerRo": "seṭh jī ne naukar se jūte lāne ko kahā.",
            "answerVi": "Ông chủ đã bảo người hầu mang giày ra.",
        },
        concepts=[
            {"heading": "Mệnh lệnh Tương lai Siêu lịch sự (-इएगा / -इयेगा)", "body": "Gắn thêm -गा vào sau dạng mệnh lệnh lịch sự -इए/-इये (và 4 động từ bất quy tắc कीजिएगा, दीजिएगा, लीजिएगा, पीजिएगा). Dạng này dùng cho hành động xảy ra sau thời điểm nói (कल ज़रूर आइएगा — Ngày mai nhất định ghé chơi nhé) hoặc để tăng tối đa độ trang trọng (क्षमा कीजिएगा — Xin thứ lỗi cho tôi)."},
            {"heading": "Ba chức năng phân biệt của động từ कहना (UT Austin §43)", "body": "(1) Gọi tên/Định danh: इसको हवा महल कहते हैं (Người ta gọi đây là Hawa Mahal); (2) Sai bảo/Nhờ vả: सेठ ने नौकर से जूते लाने को कहा (dùng nguyên mẫu xiên + को); (3) Nói chuyện với ai: मैंने उनसे कहा कि... (luôn dùng giới từ से với người nghe, KHÔNG dùng को!)."},
            {"heading": "Cấu trúc Cảm giác Sinh lý với KO + लगना (UT Austin §44)", "body": "Nóng (गर्मी [f.]), lạnh (ठंड [f.]), đói (भूख [f.]), khát (प्यास [f.]), nắng (धूप [f.]) và sợ (डर [m.]) đều đi với chủ thể mang को và động từ लगना chia theo danh từ cảm giác: रिक्शेवाले को प्यास लगी थी (Bác xe kéo đã thấy khát), बच्चे को अँधेरे से डर लगता है (Đứa bé sợ bóng tối)."},
        ],
        cultural_note="Lời chào tiễn khách chuẩn mực nhất trong gia đình Ấn Độ luôn là 'फिर आइएगा!' (Lần sau nhất định lại ghé nhé!) — dùng -इएगा để bày tỏ tấm lòng hiếu khách mà không tạo áp lực tức thời.",
        vietnamese_contrast="Người Việt hay dịch 'nói với anh ấy' thành '*उसको कहा' theo thói quen tiếng Anh/Việt; trong tiếng Hindi chuẩn, nói VỚI ai phải là 'उससे कहा', còn 'उसको X कहा' lại có nghĩa 'gọi anh ấy là X'!",
        pattern_drill={
            "title": "Luyện phân biệt कहना (से vs. को) & Cảm giác लगना (UT Austin §43–45)",
            "patternHi": "X से कहना | X को प्यास/भूख/डर लगना | V-इएगा",
            "patternVi": "Bật nhanh phản xạ giới từ đúng và độ lịch sự cao",
            "source": "UT Austin First Year Hindi Part 2, §43–§45",
            "slots": [
                ("माफ़ कीजिएगा, मुझे थोड़ी देर हो गई।", "māf kījiegā, mujhe thoṛī der ho gaī.", "Xin thứ lỗi cho tôi, tôi đến hơi muộn một chút."),
                ("आगरा को ताज की नगरी कहते हैं।", "āgrā ko tāj kī nagrī kahte haĩ.", "Người ta gọi Agra là thành phố của Taj."),
                ("हमें बहुत तेज़ भूख लग रही है।", "hamẽ bahut tez bhūkh lag rahī hai.", "Chúng tôi đang cảm thấy rất đói bụng."),
                ("अगली बार सपरिवार ज़रूर पधारिएगा।", "aglī bār saparivār zarūr padhāriegā.", "Lần tới xin nhất định đưa cả gia đình ghé thăm nhé."),
            ],
        },
        examples_raw=[
            ("कल शाम को हमारे घर ज़रूर आइएगा।", "kal śām ko hamāre ghar zarūr āiegā.", "Chiều mai nhất định ghé nhà chúng tôi chơi nhé.", "कल शाम को (chiều mai) + हमारे घर (nhà tôi) + ज़रूर आइएगा (nhất định ghé nhé)"),
            ("क्षमा कीजिएगा, क्या आप यह दोहराएँगे?", "kṣamā kījiegā, kyā āp yah dohrāẽge?", "Xin thứ lỗi, ngài có thể nhắc lại điều này không?", "क्षमा कीजिएगा (xin thứ lỗi) + क्या आप (ngài có) + यह दोहराएँगे (nhắc lại không)"),
            ("इसे हिंदी में क्या कहते हैं?", "ise hindī mẽ kyā kahte haĩ?", "Cái này trong tiếng Hindi gọi là gì?", "इसे (cái này [को]) + हिंदी में (trong tiếng Hindi) + क्या कहते हैं (gọi là gì)"),
            ("अध्यापक ने छात्रों से चुप रहने को कहा।", "adhyāpak ne chātrõ se cup rahne ko kahā.", "Thầy giáo đã bảo các sinh viên giữ im lặng.", "अध्यापक ने (thầy giáo) + छात्रों से (với SV) + चुप रहने को कहा (bảo giữ im lặng)"),
            ("धूप में चलने से हमें प्यास लगी है।", "dhūp mẽ calne se hamẽ pyās lagī hai.", "Vì đi dưới nắng nên chúng tôi thấy khát nước.", "धूप में चलने से (vì đi nắng) + हमें (chúng tôi [को]) + प्यास लगी है (thấy khát [f.])"),
            ("उसे अकेले सफ़र करने से डर लगता है।", "use akele safar karne se ḍar lagtā hai.", "Anh ấy cảm thấy sợ khi đi du lịch một mình.", "उसे (anh ấy [को]) + अकेले सफ़र करने से (đi một mình) + डर लगता है (sợ [m.])"),
        ],
        extra_exercises=[
            {"id": "l28_q1", "type": "mcq", "pedagogySource": "UT Austin §43 — Preposition with कहना", "prompt": "Giới từ nào đi với người nghe khi dịch 'Tôi đã nói với bác tài xế'?", "options": ["ड्राइवर को कहा", "ड्राइवर से कहा", "ड्राइवर पर कहा", "ड्राइवर ने कहा"], "correctAnswer": 1, "explanation": "Động từ कहना (nói với ai) luôn đòi hỏi giới từ से trước người nghe: मैंने ड्राइवर से कहा."},
            {"id": "l28_q3", "type": "fill", "pedagogySource": "UT Austin §44 — Gender of डर", "prompt": "Chia động từ लगना ở hiện tại đơn (giống đực) cho câu: 'मुझे कुत्ते से बहुत डर ___ है।'", "correctAnswer": "लगता", "acceptedAnswers": ["लगता"], "explanation": "Khác với भूख/प्यास/ठंड/गर्मी (giống cái), danh từ डर (nỗi sợ) là giống đực nên dùng लगता है."},
            {"id": "l28_q4", "type": "transform", "pedagogySource": "UT Austin §45 — Extra-polite Imperative", "prompt": "Chuyển mệnh lệnh 'चिट्ठी भेज दीजिए' sang mức siêu lịch sự cho tương lai:", "sourceSentence": "चिट्ठी भेज दीजिए।", "sourceRoman": "ciṭṭhī bhej dījie.", "correctAnswer": "चिट्ठी भेज दीजिएगा।", "acceptedAnswers": ["चिट्ठी भेज दीजिएगा।", "चिट्ठी भेज दीजिएगा", "चिट्ठी भेज दीजियेगा।", "चिट्ठी भेज दीजियेगा"], "explanation": "Thêm -गा vào sau दीजिए thu được दीजिएगा (xin hãy gửi giúp nhé)."},
            {"id": "l28_q6", "type": "mcq", "pedagogySource": "UT Austin §44 — Sensation Agreement", "prompt": "Câu nào chia đúng giống động từ với danh từ cảm giác?", "options": ["मुझे ठंड लगा है।", "उसे बहुत भूख लगी थी।", "हमें गर्मी लगता है।", "बच्चे को डर लगी।"], "correctAnswer": 1, "explanation": "भूख là danh từ giống cái nên लगी थी hoàn toàn chính xác."},
            {"id": "l28_q8", "type": "mcq", "pedagogySource": "UT Austin §43 — Telling Someone to Do", "prompt": "Trong câu 'सेठ ने रहीम से पान लाने को कहा', cụm 'लाने को' là dạng ngữ pháp gì?", "options": ["Phân từ quá khứ", "Nguyên mẫu cách xiên + को", "Thức giả định", "Động từ sai khiến"], "correctAnswer": 1, "explanation": "Mẫu 'X से [V-ने] को कहना' dùng nguyên mẫu cách xiên (-ने) + को để tường thuật lời yêu cầu."},
        ],
    ))

    # =========================================================================
    # PHASE VIII (Days 106-120): Presumptive, 4 Perfects, Compound Postpositions & बिना/कर
    # =========================================================================
    lessons.append(make_lesson(
        num=29, phase=8, day_range="Ngày 106–108",
        title="Thì Phỏng đoán (Presumptive: होगा / -ता होगा / -रहा होगा)",
        hindi_title="संदिग्ध वर्तमान और संभाव्य रूप",
        summary="Sử dụng trợ động từ होगा/होगी/होंगे/होंगी để diễn đạt sự suy đoán logic ('chắc hẳn là...', 'chắc đang...', 'chắc thường...') ở 3 dạng đơn, thường xuyên và tiếp diễn.",
        formula="X + होगा/होगी/होंगे | V-ता/ती/ते + होगा | V + रहा/रही/रहे + होगा",
        textbook_ref="UT Austin Part 2 §48.1–48.3 (tr. 124–130) · FSI Lesson 47",
        breakdown=[
            {"label": "Phỏng đoán Hiện tại", "devanagari": "वह घर पर होगा", "roman": "vah ghar par hogā", "note": "Không nhất thiết chỉ tương lai; theo ngữ cảnh nghĩa là 'Bây giờ chắc anh ấy đang ở nhà'."},
            {"label": "Phỏng đoán Thường xuyên", "devanagari": "लड़का रोज़ पढ़ता होगा", "roman": "laṛkā roz paṛhtā hogā", "note": "Phân từ hiện tại + होगा: 'Chắc hẳn cậu bé thường đọc sách mỗi ngày'."},
            {"label": "Phỏng đoán Tiếp diễn", "devanagari": "वे अभी सो रहे होंगे", "roman": "ve abhī so rahe hõge", "note": "Gốc V + रहा/रही/रहे + होगा: 'Lúc này chắc hẳn họ đang ngủ'."},
        ],
        challenge={
            "prompt": "Nói 'Chắc hẳn bây giờ chị ấy đang nấu ăn' (dùng खाना बनाना ở phỏng đoán tiếp diễn):",
            "answerHi": "वह अभी खाना बना रही होगी।",
            "answerRo": "vah abhī khānā banā rahī hogī.",
            "answerVi": "Chắc hẳn bây giờ chị ấy đang nấu ăn.",
        },
        concepts=[
            {"heading": "Tương lai của होना = Suy đoán Logic ở Hiện tại", "body": "Khi đứng làm trợ động từ thay cho है/हैं hoặc đứng một mình với ngữ cảnh hiện tại, होगा/होगी/होंगे/होंगी mang sắc thái 'chắc hẳn là / ắt hẳn là' (must be / probably) — mức độ chắc chắn cao hơn hẳn शायद + Giả định."},
            {"heading": "Phỏng đoán Thường xuyên (Habitual Presumptive)", "body": "Cấu trúc V-ता/ती/ते + होगा/होगी/होंगे/होंगी diễn tả suy đoán về thói quen hoặc sự thật lặp lại: भारत में लोग बहुत चाय पीते होंगे (Ở Ấn Độ chắc hẳn mọi người uống rất nhiều trà)."},
            {"heading": "Phỏng đoán Tiếp diễn (Progressive Presumptive)", "body": "Cấu trúc Gốc V + रहा/रही/रहे + होगा/होगी/होंगे diễn tả hành động chắc đang diễn ra ngay tại khoảnh khắc nói: इतनी रात को वे सो रहे होंगे (Khuya thế này chắc họ đang ngủ rồi)."},
        ],
        cultural_note="Trong đối thoại thực tế ở Bắc Ấn, người bản xứ cực kỳ chuộng thì phỏng đoán thay vì khẳng định cứng nhắc, ví dụ: 'दुकान अभी खुली होगी' (Chắc giờ cửa hàng vẫn mở đấy) hoặc 'आपको थकान हो रही होगी' (Chắc ngài đang thấy mệt rồi).",
        vietnamese_contrast="Tiếng Việt chỉ cần thêm từ 'chắc là / chắc hẳn' trước động từ bình thường; tiếng Hindi thay hẳn trợ động từ है/था bằng होगा/होगी/होंगे hợp giống và số với chủ ngữ.",
        pattern_drill={
            "title": "Chuyển Hiện tại sang Phỏng đoán (FSI Lesson 47)",
            "patternHi": "है → होगा | -ता है → -ता होगा | रहा है → रहा होगा",
            "patternVi": "Rèn phản xạ nâng cấp câu trần thuật thành suy đoán tự nhiên",
            "source": "FSI Hindi Lesson 47 & UT Austin Part 2 §48",
            "slots": [
                ("अध्यापक अभी कक्षा में होंगे।", "adhyāpak abhī kakṣā mẽ hõge.", "Bây giờ chắc hẳn thầy giáo đang ở trong lớp."),
                ("वहाँ जनवरी में बहुत ठंड पड़ती होगी।", "vahā̃ janvarī mẽ bahut ṭhaṇḍ paṛtī hogī.", "Ở đó tháng Một chắc hẳn trời lạnh lắm."),
                ("मेरी बहन इस समय संगीत सुन रही होगी।", "merī bahan is samay saṅgīt sun rahī hogī.", "Giờ này chắc em gái tôi đang nghe nhạc."),
                ("आपको इस शहर के बारे में पता होगा।", "āpko is śahar ke bāre mẽ patā hogā.", "Chắc hẳn ngài biết rõ về thành phố này."),
            ],
        },
        examples_raw=[
            ("इस समय बैंक खुला होगा।", "is samay baiṅk khulā hogā.", "Giờ này chắc hẳn ngân hàng đang mở cửa.", "इस समय (giờ này) + बैंक (ngân hàng) + खुला होगा (chắc đang mở)"),
            ("लड़का रोज़ सुबह अख़बार पढ़ता होगा।", "laṛkā roz subah akhbār paṛhtā hogā.", "Chắc hẳn cậu bé đọc báo mỗi sáng.", "लड़का (cậu bé) + रोज़ सुबह (mỗi sáng) + अख़बार पढ़ता होगा (chắc thường đọc báo)"),
            ("बच्चे बगीचे में क्रिकेट खेल रहे होंगे।", "bacce bagīce mẽ krikeṭ khel rahe hõge.", "Chắc hẳn lũ trẻ đang chơi cricket trong vườn.", "बच्चे (lũ trẻ) + बगीचे में (trong vườn) + खेल रहे होंगे (chắc đang chơi)"),
            ("लंबे सफ़र के बाद आपको नींद आ रही होगी।", "lambe safar ke bād āpko nī̃d ā rahī hogī.", "Sau chuyến đi dài chắc hẳn ngài đang buồn ngủ.", "लंबे सफ़र के बाद (sau chuyến đi dài) + आपको (ngài [को]) + नींद आ रही होगी (chắc đang buồn ngủ)"),
            ("जयपुर में भी लोग हिंदी बोलते होंगे।", "jaypur mẽ bhī log hindī bolte hõge.", "Ở Jaipur chắc hẳn mọi người cũng nói tiếng Hindi.", "जयपुर में भी (ở Jaipur cũng) + लोग (mọi người) + हिंदी बोलते होंगे (chắc nói Hindi)"),
            ("उसकी उम्र कोई पच्चीस साल होगी।", "uskī umr koī paccīs sāl hogī.", "Tuổi của cô ấy chắc khoảng hai mươi lăm.", "उसकी उम्र (tuổi cô ấy [f.]) + कोई पच्चीस साल (khoảng 25 năm) + होगी (chắc là)"),
        ],
        extra_exercises=[
            {"id": "l29_q1", "type": "mcq", "pedagogySource": "UT Austin §48 — Degree of Certainty", "prompt": "So sánh 'शायद वह घर पर हो' và 'वह घर पर होगा', câu nào thể hiện mức độ suy đoán chắc chắn hơn?", "options": ["शायद वह घर पर हो", "वह घर पर होगा", "Cả hai đều là thì quá khứ", "Cả hai đều là câu mệnh lệnh"], "correctAnswer": 1, "explanation": "Thì phỏng đoán với होगा biểu thị suy luận logic khá chắc chắn ('chắc hẳn là'), cao hơn शायद + Giả định ('có lẽ')."},
            {"id": "l29_q3", "type": "fill", "pedagogySource": "UT Austin §48.3 — Progressive Presumptive", "prompt": "Điền trợ động từ phỏng đoán đúng cho chủ ngữ giống cái số ít: 'सीता अभी पत्र लिख रही ___।'", "correctAnswer": "होगी", "acceptedAnswers": ["होगी"], "explanation": "Chủ ngữ सीता là giống cái ngôi 3 số ít nên dùng होगी."},
            {"id": "l29_q4", "type": "transform", "pedagogySource": "FSI Lesson 47 — Presumptive Transformation", "prompt": "Đổi câu hiện tại thường xuyên sang thì phỏng đoán thường xuyên:", "sourceSentence": "वे लोग दिल्ली में रहते हैं।", "sourceRoman": "ve log dillī mẽ rahte haĩ.", "correctAnswer": "वे लोग दिल्ली में रहते होंगे।", "acceptedAnswers": ["वे लोग दिल्ली में रहते होंगे।", "वे लोग दिल्ली में रहते होंगे"], "explanation": "Thay हैं bằng होंगे ở cuối câu: रहते होंगे (chắc hẳn sống ở Delhi)."},
            {"id": "l29_q6", "type": "mcq", "pedagogySource": "UT Austin §48.2 — Habitual Presumptive", "prompt": "Câu 'माँ अभी खाना पकाती होंगी' khác gì với 'माँ अभी खाना पका रही होंगी'?", "options": ["Câu 1 chỉ thói quen lặp lại, câu 2 chỉ hành động chắc đang diễn ra ngay lúc này", "Câu 1 là quá khứ, câu 2 là tương lai", "Hai câu hoàn toàn giống nhau", "Câu 2 sai ngữ pháp"], "correctAnswer": 0, "explanation": "-ती होंगी là phỏng đoán thói quen; रही होंगी là phỏng đoán tiếp diễn tại thời điểm nói."},
            {"id": "l29_q8", "type": "mcq", "pedagogySource": "UT Austin §48 — Agreement with KO Subject", "prompt": "Trong câu 'उसे ठंड लग रही होगी', vì sao dùng होगी thay vì होगा dù chủ thể là nam?", "options": ["Vì động từ chia theo danh từ giống cái ठंड", "Vì उसे là số nhiều", "Vì लगना luôn dùng होगी", "Vì là câu hỏi"], "correctAnswer": 0, "explanation": "Với chủ ngữ mang को (उसे), động từ hợp giống–số với danh từ chủ đạo ठंड (giống cái số ít)."},
        ],
    ))

    lessons.append(make_lesson(
        num=30, phase=8, day_range="Ngày 109–111",
        title="Hệ thống 4 thì Hoàn thành (पूर्णकाल) & Phân loại Động từ KO / I / NE",
        hindi_title="चार पूर्णकाल और क्रिया-वर्गीकरण",
        summary="Hệ thống hóa trọn bộ 4 thì Hoàn thành (Đơn, Hiện tại, Quá khứ, Phỏng đoán), các ngoại lệ không dùng ने (बोलना, लाना, भूलना) và quy tắc động từ phức (कोशिश की vs. साफ़ किया).",
        formula="V(quá khứ) + [∅ | है/हैं | था/थे | होगा/होंगे] | Ngoại lệ 0-ने: बोलना, लाना, भूलना, ले जाना",
        textbook_ref="UT Austin Part 2 §40 (tr. 3–33) & §48.4 (tr. 131–137)",
        breakdown=[
            {"label": "Ma trận 4 thì Hoàn thành", "devanagari": "पढ़ीं / पढ़ी हैं / पढ़ी थीं / पढ़ी होंगी", "roman": "paṛhī̃ / paṛhī haĩ / paṛhī thī̃ / paṛhī hõgī", "note": "Đơn (đã đọc) · Hiện tại (vừa/đã đọc) · Quá khứ (đã đọc trước đó) · Phỏng đoán (chắc đã đọc)."},
            {"label": "Ngoại lệ KHÔNG dùng ने", "devanagari": "वह बोला / वह चाय लाई / मैं भूल गया", "roman": "vah bolā / vah cāy lāī / maĩ bhūl gayā", "note": "बोलना, लाना, ले जाना, ले चलना, चिल्लाना, भूलना KHÔNG bao giờ nhận tiểu từ ने!"},
            {"label": "Động từ phức chức năng", "devanagari": "की कोशिश की / से बात की / का इंतज़ार किया", "roman": "kī kośiś kī / se bāt kī / kā intazār kiyā", "note": "करना chia theo giống danh từ đi kèm: कोशिश [f.] → की; इंतज़ार [m.] → किया."},
        ],
        challenge={
            "prompt": "Nói 'Chắc hẳn cậu bé đã đọc những quyển sách đó rồi' (dùng लड़का + ने + किताबें + पढ़ना ở Hoàn thành Phỏng đoán):",
            "answerHi": "लड़के ने वे किताबें पढ़ी होंगी।",
            "answerRo": "laṛke ne ve kitābẽ paṛhī hõgī.",
            "answerVi": "Chắc hẳn cậu bé đã đọc những quyển sách đó rồi.",
        },
        concepts=[
            {"heading": "4 Tầng thời gian của Thể Hoàn thành (UT Austin §48.4)", "body": "Từ cùng một phân từ quá khứ (ví dụ लड़के ने किताबें पढ़ीं), thêm trợ động từ tương ứng ta kiểm soát đủ 4 sắc thái: Quá khứ đơn (पढ़ीं — thuật sự kiện), Hiện tại hoàn thành (पढ़ी हैं — còn liên hệ hiện tại), Quá khứ hoàn thành (पढ़ी थीं — xảy ra từ xa xưa/trước mốc khác), và Hoàn thành phỏng đoán (पढ़ी होंगी — chắc hẳn đã đọc rồi)."},
            {"heading": "Danh sách Ngoại lệ Vàng không nhận ने (UT Austin §40)", "body": "Dù có vẻ mang tân ngữ, 6 động từ cực phổ biến sau thuộc nhóm I (không dùng ने, chia theo chủ ngữ): बोलना (nói), लाना (mang đến), ले जाना (mang đi), ले चलना (dẫn đi), चिल्लाना (hét lên), भूलना (quên). Tương tự, khi có trợ động từ सकना/पाना/चुकना thì ने cũng biến mất hoàn toàn (मैं यह काम कर सका)."},
            {"heading": "Động từ phức Hữu chức năng vs. Phi chức năng (UT Austin §40)", "body": "Với động từ phức [Danh từ + करना] có giới từ đi kèm (की मदद करना, की कोशिश करना, से बात करना, का इंतज़ार करना), करना chia theo giống của danh từ đó (उसने मेरी मदद की — मदद giống cái). Ngược lại, nếu dùng [Tính từ + करना] như साफ़ करना hay बंद करना thì करना chia theo tân ngữ bên ngoài (उसने खिड़कियाँ बंद कीं)."},
        ],
        cultural_note="Trên các tiêu đề báo chí Hindi (समाचार-पत्र) và bản tin đài Akashvani Delhi, thì Quá khứ đơn không trợ động từ xuất hiện dày đặc để tiết kiệm chữ: 'भारतीय टीम स्वदेश लौटी' (Đội tuyển Ấn Độ đã trở về nước), 'दिल्ली ने उ.प्र. को हराया' (Delhi đánh bại Uttar Pradesh).",
        vietnamese_contrast="Người Việt hay mặc định mọi động từ có tân ngữ đều thêm ने dẫn đến lỗi '*मैंने किताब लाया' hay '*मैंने हिंदी बोला'. Ghi nhớ nhóm ngoại lệ लाना/बोलना/भूलना và luật सकना sẽ loại bỏ 80% lỗi ngữ pháp bậc trung cấp.",
        pattern_drill={
            "title": "Xoay trục 4 thì Hoàn thành & Ngoại lệ 0-ने (UT Austin §40 & §48)",
            "patternHi": "किया / किया है / किया था / किया होगा | वह लाया (0-ने)",
            "patternVi": "Kiểm soát chính xác trợ động từ và hợp giống danh từ phức",
            "source": "UT Austin First Year Hindi Part 2, §40 & §48.4",
            "slots": [
                ("उसने पूरी कोशिश की लेकिन सफल न हुआ।", "usne pūrī kośiś kī lekin saphal na huā.", "Anh ấy đã hết sức cố gắng nhưng không thành công."),
                ("शाहजहाँ ने ताज महल बनवाया था।", "śāhjahā̃ ne tāj mahal banvāyā thā.", "Hoàng đế Shah Jahan đã cho xây Taj Mahal."),
                ("आपने शायद यह फ़िल्म देखी होगी।", "āpne śāyad yah film dekhī hogī.", "Chắc hẳn ngài đã từng xem bộ phim này rồi."),
                ("नौकर बाज़ार से ताज़ी सब्ज़ियाँ लाया।", "naukar bāzār se tāzī sabziyā̃ lāyā.", "Người hầu đã mang rau tươi từ chợ về (không dùng ने!)."),
            ],
        },
        examples_raw=[
            ("मैंने कल रात एक बहुत अच्छी किताब पढ़ी।", "maĩne kal rāt ek bahut acchī kitāb paṛhī.", "Tối qua tôi đã đọc một quyển sách rất hay.", "मैंने (tôi [ने]) + कल रात (tối qua) + एक बहुत अच्छी किताब (1 sách hay [f.]) + पढ़ी"),
            ("मैं पहले भी आगरा जा चुका हूँ।", "maĩ pahle bhī āgrā jā cukā hū̃.", "Trước đây tôi cũng đã từng đến Agra rồi.", "मैं (tôi [0-ने vì चुकना]) + पहले भी (trước đây cũng) + आगरा जा चुका हूँ"),
            ("रहीम ने अपने मालिक की बहुत मदद की थी।", "rahīm ne apne mālik kī bahut madad kī thī.", "Rahim đã giúp đỡ chủ nhân của mình rất nhiều.", "रहीम ने (Rahim) + अपने मालिक की (của chủ mình) + मदद की थी (đã giúp [f.])"),
            ("ट्रेन शायद अभी तक स्टेशन पहुँच गई होगी।", "ṭren śāyad abhī tak sṭeśan pahũc gaī hogī.", "Chắc hẳn đến giờ tàu đã tới ga rồi.", "ट्रेन (tàu [f.]) + अभी तक (đến giờ) + पहुँच गई होगी (chắc đã tới)"),
            ("माफ़ कीजिए, मैं आपका नाम भूल गया।", "māf kījie, maĩ āpkā nām bhūl gayā.", "Xin lỗi, tôi đã quên mất tên của ngài.", "मैं (tôi [0-ने vì भूलना]) + आपका नाम (tên ngài) + भूल गया (đã quên)"),
            ("क्या साहब कॉफ़ी पी सके?", "kyā sāhab kŏfī pī sake?", "Ông chủ có uống được cà phê không?", "साहब (ông chủ [0-ने vì सकना]) + कॉफ़ी (cà phê) + पी सके (đã có thể uống)"),
        ],
        extra_exercises=[
            {"id": "l30_q1", "type": "mcq", "pedagogySource": "UT Austin §40 — No-NE Exceptions", "prompt": "Câu nào sau đây ĐÚNG ngữ pháp (không dùng ने sai chỗ)?", "options": ["उसने बाज़ार से फल लाया।", "वह बाज़ार से फल लाया।", "मैंने उससे सच बोला।", "उसने यह काम कर सका।"], "correctAnswer": 1, "explanation": "लाना, बोलना và cụm có सकना đều KHÔNG nhận tiểu từ ने; do đó 'वह बाज़ार से फल लाया' là câu đúng duy nhất."},
            {"id": "l30_q3", "type": "fill", "pedagogySource": "UT Austin §40 — Complex Verb Agreement", "prompt": "Điền dạng quá khứ đúng của करना: 'हमने स्टेशन पर दो घंटे आपका इंतज़ार ___।' (इंतज़ार [m.]):", "correctAnswer": "किया", "acceptedAnswers": ["किया"], "explanation": "इंतज़ार là danh từ giống đực số ít nên động từ phức इंतज़ार करना chia quá khứ thành किया."},
            {"id": "l30_q4", "type": "transform", "pedagogySource": "UT Austin §48.4 — Perfect Presumptive", "prompt": "Đổi câu quá khứ đơn sau sang Hoàn thành Phỏng đoán ('Chắc hẳn anh ấy đã viết thư rồi'):", "sourceSentence": "उसने चिट्ठी लिखी।", "sourceRoman": "usne ciṭṭhī likhī.", "correctAnswer": "उसने चिट्ठी लिखी होगी।", "acceptedAnswers": ["उसने चिट्ठी लिखी होगी।", "उसने चिट्ठी लिखी होगी"], "explanation": "Thêm trợ động từ phỏng đoán होगी hợp giống cái số ít với tân ngữ चिट्ठी."},
            {"id": "l30_q6", "type": "mcq", "pedagogySource": "UT Austin §40 — Complex Verb (Female Preverb)", "prompt": "Vì sao câu 'लड़के ने अपनी बहन से बात की' dùng की thay vì किया?", "options": ["Vì बात là danh từ giống cái", "Vì बहन là giống cái", "Vì लड़के là số nhiều", "Vì là thì tương lai"], "correctAnswer": 0, "explanation": "Trong động từ phức से बात करना, chủ ngữ mang ने và tân ngữ bị khóa sau से, nên करना chia theo danh từ tiền tố बात (giống cái)."},
            {"id": "l30_q8", "type": "mcq", "pedagogySource": "UT Austin §48.4 — Past Perfect Nuance", "prompt": "Khi kể 'Hoàng đế Akbar đã xây dựng Fatehpur Sikri vào thế kỷ 16', thì nào chính xác nhất?", "options": ["अकबर ने फ़तहपुर सीकरी बसाया है।", "अकबर ने फ़तहपुर सीकरी बसाया था।", "अकबर ने फ़तहपुर सीकरी बसाया होगा।", "अकबर फ़तहपुर सीकरी बसाता था।"], "correctAnswer": 1, "explanation": "Sự kiện lịch sử xa xưa đã khép lại hoàn toàn luôn dùng Quá khứ hoàn thành (बसाया था)."},
        ],
    ))

    lessons.append(make_lesson(
        num=31, phase=8, day_range="Ngày 112–114",
        title="Giới từ Phức (संयुक्त परसर्ग) & Đối lập Trạng từ – Giới từ",
        hindi_title="संयुक्त परसर्ग और क्रिया-विशेषण",
        summary="Làm chủ hơn 20 giới từ phức học thuật và báo chí: के अनुसार, के बावजूद, के ख़िलाफ़, की वजह से, के अलावा, के दौरान, की तुलना में và quy tắc lược के/की khi làm trạng từ.",
        formula="[Danh từ cách xiên] + के/की + [Từ định vị/quan hệ] | Trạng từ độc lập: अन्दर, पहले, बाद में (không के)",
        textbook_ref="UT Austin Part 2 §49.1–49.5 (tr. 138–152)",
        breakdown=[
            {"label": "Trạng từ vs. Giới từ", "devanagari": "पहले आओ ≠ खाने से पहले", "roman": "pahle āo ≠ khāne se pahle", "note": "Đứng một mình không có के/से; gắn sau danh từ thì bắt buộc có के/की/से."},
            {"label": "Nhóm की (Giống cái)", "devanagari": "की ओर / की तरफ़ / की वजह से / की तरह / की जगह", "roman": "kī or / kī taraf / kī vajah se / kī tarah / kī jagah", "note": "Các giới từ xuất phát từ danh từ giống cái luôn mang liên từ की (và मेरे/तुम्हारे → मेरी)."},
            {"label": "Nhóm के (Học thuật B1)", "devanagari": "के अनुसार / के बावजूद / के दौरान / के ख़िलाफ़ / के अलावा", "roman": "ke anusār / ke bāvjūd / ke daurān / ke khilāf / ke alāvā", "note": "Cốt lõi của văn phong tin tức, lập luận và nghị luận tiếng Hindi B1."},
        ],
        challenge={
            "prompt": "Nói 'Bất chấp trời mưa, chúng tôi vẫn đã đi dạo' (dùng बारिश + के बावजूद):",
            "answerHi": "बारिश के बावजूद हम घूमने गए।",
            "answerRo": "bāriś ke bāvjūd ham ghūmne gae.",
            "answerVi": "Bất chấp trời mưa, chúng tôi vẫn đã đi dạo.",
        },
        concepts=[
            {"heading": "Phân biệt Trạng từ Độc lập và Giới từ Phức (UT Austin §49.1)", "body": "Nhiều từ vị trí/thời gian trong tiếng Hindi dùng được ở hai vai trò: làm trạng từ độc lập (अन्दर आइए — Mời vào trong; बाद में मिलिए — Gặp sau nhé) hoặc làm giới từ phức đi kèm danh từ ở cách xiên (कमरे के अन्दर — bên trong phòng; खाने के बाद — sau bữa ăn)."},
            {"heading": "Quy tắc nhóm के vs. nhóm की (với đại từ sở hữu)", "body": "Đa số giới từ phức nối bằng के (मेरे पास, आपके बारे में, हमारे अलावा). Tuy nhiên một nhóm nhỏ xuất phát từ danh từ giống cái bắt buộc nối bằng की: की ओर / की तरफ़ (về phía), की वजह से (vì lý do), की तरह / की भाँति (giống như), की जगह (thay cho), की तुलना में / की अपेक्षा (so với) → đi với đại từ sẽ là मेरी तरफ़, आपकी तरह!"},
            {"heading": "Kho Giới từ B1 cho Lập luận & Thời sự", "body": "Để đạt B1, cần nằm lòng 5 cặp đối xứng: Nguyên nhân (के कारण / की वजह से / के मारे), Tương phản (के बावजूद — bất chấp / के ख़िलाफ़ / के विरुद्ध — chống lại), Ngoại trừ & Bổ sung (के सिवा / के अलावा / के अतिरिक्त), Phạm vi (के अनुसार / के मुताबिक़ — theo như / के दौरान — trong suốt)."},
        ],
        cultural_note="Nhiều giới từ phức trong tiếng Hindi tồn tại song song theo cặp Hindi (Sanskrit) – Urdu (Ba Tư–Ả Rập): के विरुद्ध = के ख़िलाफ़ (chống lại), के अनुसार = के मुताबिक़ (theo như), के अतिरिक्त = के अलावा (ngoài ra), की ओर = की तरफ़ (về phía). Người học B1 nghe hiểu cả hai nhưng có thể chọn một để nói.",
        vietnamese_contrast="Trong tiếng Việt, giới từ đứng TRƯỚC danh từ ('mặc dù trời mưa', 'theo quy định'); tiếng Hindi đảo ngược hoàn toàn: đặt danh từ ở cách xiên trước rồi mới gắn giới từ phức phía sau ('नियम के अनुसार').",
        pattern_drill={
            "title": "Luyện 4 nhóm Giới từ Phức B1 (UT Austin §49)",
            "patternHi": "के अनुसार · के बावजूद · की वजह से · के अलावा",
            "patternVi": "Đọc trọn cụm danh từ xiên + giới từ phức không ngắt quãng",
            "source": "UT Austin First Year Hindi Part 2, §49.1–49.5",
            "slots": [
                ("मौसम विभाग के अनुसार कल बारिश होगी।", "mausam vibhāg ke anusār kal bāriś hogī.", "Theo cơ quan khí tượng, ngày mai trời sẽ mưa."),
                ("थकान के बावजूद उसने पूरा काम किया।", "thakān ke bāvjūd usne pūrā kām kiyā.", "Bất chấp mệt mỏi, anh ấy đã làm xong toàn bộ việc."),
                ("ट्रैफ़िक की वजह से बस देर से पहुँची।", "ṭraifik kī vajah se bas der se pahũcī.", "Vì kẹt xe nên xe buýt đã đến muộn."),
                ("चाय की जगह मुझे एक कप कॉफ़ी दीजिए।", "cāy kī jagah mujhe ek kap kŏfī dījie.", "Thay vì trà, xin cho tôi một tách cà phê."),
            ],
        },
        examples_raw=[
            ("कार्यक्रम के अनुसार बैठक दस बजे शुरू होगी।", "kāryakram ke anusār baiṭhak das baje śurū hogī.", "Theo lịch trình, cuộc họp sẽ bắt đầu lúc 10 giờ.", "कार्यक्रम के अनुसार (theo chương trình) + बैठक (cuộc họp) + दस बजे शुरू होगी"),
            ("गर्मी के मारे किसी का बाहर निकलने का मन नहीं है।", "garmī ke māre kisī kā bāhar nikalne kā man nahī̃ hai.", "Vì nóng quá mức nên chẳng ai muốn ra ngoài.", "गर्मी के मारे (vì quá nóng) + किसी का... मन नहीं है (chẳng ai có hứng)"),
            ("आगरा की तुलना में जयपुर अधिक व्यवस्थित है।", "āgrā kī tulnā mẽ jaypur adhik vyavasthit hai.", "So với Agra, Jaipur được quy hoạch gọn gàng hơn.", "आगरा की तुलना में (so với Agra) + जयपुर (Jaipur) + अधिक व्यवस्थित (gọn gàng hơn)"),
            ("यात्रा के दौरान हमने कई ऐतिहासिक किले देखे।", "yātrā ke daurān hamne kaī aitihāsik kile dekhe.", "Trong suốt chuyến đi, chúng tôi đã thăm nhiều pháo đài lịch sử.", "यात्रा के दौरान (trong suốt chuyến đi) + हमने (chúng tôi) + कई किले देखे"),
            ("हिंदी के अलावा वह उर्दू और अंग्रेज़ी भी जानती है।", "hindī ke alāvā vah urdū aur aṅgrezī bhī jāntī hai.", "Ngoài tiếng Hindi, cô ấy còn biết cả tiếng Urdu và tiếng Anh.", "हिंदी के अलावा (ngoài tiếng Hindi) + वह... जानती है (cô ấy biết)"),
            ("गाड़ी स्टेशन की ओर तेज़ी से बढ़ रही थी।", "gāṛī sṭeśan kī or tezī se baṛh rahī thī.", "Chiếc xe đang lao nhanh về phía nhà ga.", "गाड़ी (xe) + स्टेशन की ओर (về phía ga) + तेज़ी से बढ़ रही थी (đang tiến nhanh)"),
        ],
        extra_exercises=[
            {"id": "l31_q1", "type": "mcq", "pedagogySource": "UT Austin §49.2 — Feminine Compound Postpositions", "prompt": "Cụm từ nào sử dụng đúng giới từ nối की với đại từ sở hữu 'của tôi'?", "options": ["मेरे तरफ़", "मेरी तरफ़", "मेरा ओर", "मेरे वजह से"], "correctAnswer": 1, "explanation": "तरफ़, ओर, वजह, तरह, जगह đều thuộc nhóm giống cái nên đi với đại từ sở hữu phải dùng मेरी (मेरी तरफ़, मेरी वजह से)."},
            {"id": "l31_q3", "type": "fill", "pedagogySource": "UT Austin §49.4 — Concession Postposition", "prompt": "Điền giới từ phức nghĩa là 'bất chấp / mặc dù': 'मुश्किलों के ___ वह आगे बढ़ता रहा।'", "correctAnswer": "बावजूद", "acceptedAnswers": ["बावजूद"], "explanation": "के बावजूद mang nghĩa 'bất chấp / mặc dù'."},
            {"id": "l31_q4", "type": "transform", "pedagogySource": "UT Austin §49.3 — Hindi-Urdu Synonym Swap", "prompt": "Đổi giới từ gốc Urdu 'के ख़िलाफ़' sang từ đồng nghĩa gốc Sanskrit chuẩn báo chí:", "sourceSentence": "इस प्रस्ताव के ख़िलाफ़", "sourceRoman": "is prastāv ke khilāf", "correctAnswer": "इस प्रस्ताव के विरुद्ध", "acceptedAnswers": ["इस प्रस्ताव के विरुद्ध"], "explanation": "के विरुद्ध (Sanskrit) tương đương hoàn toàn với के ख़िलाफ़ (Urdu) — nghĩa là 'chống lại / phản đối'."},
            {"id": "l31_q6", "type": "mcq", "pedagogySource": "UT Austin §49.1 — Adverb vs. Postposition", "prompt": "Câu nào dùng đúng từ 'पहले' theo đúng vai trò trạng từ độc lập?", "options": ["के पहले आप आइए।", "पहले आप चाय पीजिए।", "आप के पहले बैठिए।", "से पहले वह आया।"], "correctAnswer": 1, "explanation": "Khi đứng độc lập làm trạng từ ('trước tiên'), पहले không đi kèm के hay से."},
            {"id": "l31_q8", "type": "mcq", "pedagogySource": "UT Austin §49.4 — Cause Expressive", "prompt": "Giới từ 'के मारे' thường mang sắc thái nguyên nhân đặc thù nào?", "options": ["Nguyên nhân vì cảm xúc/cảm giác quá mức (sợ, đói, nóng, vui)", "Nguyên nhân pháp lý chính thức", "Mục đích tương lai", "So sánh hơn nhất"], "correctAnswer": 0, "explanation": "के मारे (डर के मारे, भूख के मारे, गर्मी के मारे) nhấn mạnh tác động mạnh của cảm giác hoặc xúc cảm."},
        ],
    ))

    lessons.append(make_lesson(
        num=32, phase=8, day_range="Ngày 115–117",
        title="Cấu trúc बिना/बग़ैर + Phân từ Quá khứ & Liên kết Hành động -कर / -के",
        hindi_title="बिना + कृदंत और पूर्वकालिक क्रिया (-कर)",
        summary="Nối hai hành động bằng phân từ liên kết Gốc V + कर/के (và नियम đặc biệt करके) cũng như diễn đạt 'mà không làm gì' bằng बिना/बग़ैर + Phân từ quá khứ dạng -ए.",
        formula="Gốc V + कर / के (करना → करके) | बिना + [Phân từ quá khứ đuôi -ए] (बिना पढ़े / बिना रुके)",
        textbook_ref="UT Austin Part 2 §49.6–49.7 & §50 (tr. 153–170)",
        breakdown=[
            {"label": "Mà không làm V", "devanagari": "बिना पूछे / बिना हाथ धोए", "roman": "binā pūche / binā hāth dhoe", "note": "बिना + phân từ quá khứ bất biến đuôi -ए (hoặc đặt बिना ra sau: पूछे बिना)."},
            {"label": "Liên kết hành động -कर", "devanagari": "उठ कर / पढ़ कर / जाकर", "roman": "uṭh kar / paṛh kar / jākar", "note": "Hành động 1 xong rồi đến hành động 2 (cùng chủ ngữ); văn nói hay dùng के."},
            {"label": "Ngoại lệ của करना", "devanagari": "करके (KHÔNG *कर कर)", "roman": "karke", "note": "Riêng động từ करना bắt buộc nối thành करके (ví dụ: काम करके, बात करके)."},
        ],
        challenge={
            "prompt": "Nói 'Không cần nói chuyện với tôi, anh ấy đã đi mất' (dùng बिना + बात किये):",
            "answerHi": "वह बिना मुझसे बात किए चला गया।",
            "answerRo": "vah binā mujhse bāt kie calā gayā.",
            "answerVi": "Anh ấy đã bỏ đi mà không nói chuyện với tôi.",
        },
        concepts=[
            {"heading": "Cấu trúc 'Mà không làm gì': बिना / बग़ैर + V-ए (UT Austin §49.7)", "body": "Để nói 'không làm X mà vẫn làm Y', tiếng Hindi không dùng nguyên mẫu mà dùng बिना (hoặc बग़ैर) kết hợp với PHÂN TỪ QUÁ KHỨ ở dạng cách xiên -ए (bất biến với mọi giống và số): बिना रुके (không dừng lại), बिना सोचे-समझे (không suy nghĩ kỹ), बिना खाए-पिए (chưa ăn uống gì). Có thể đặt बिना phía sau: काम पर लौटे बिना."},
            {"heading": "Phân từ Liên kết -कर / -के (Conjunctive Participle — §50)", "body": "Gắn कर (văn viết/chuẩn) hoặc के (văn nói thân mật) vào ngay sau gốc động từ (riêng करना luôn là करके). Nó thay thế cho cả một mệnh đề nối và biểu thị hành động xảy ra trước hoặc làm phương tiện/nguyên nhân cho động từ chính: मैं थोड़ा पानी पी कर आता हूँ (Tôi uống chút nước rồi quay lại ngay)."},
            {"heading": "Cụm thành ngữ bất biến với -कर", "body": "Một loạt cụm giới từ/trạng từ tần suất cao hình thành trực tiếp từ -कर: को छोड़ कर (ngoại trừ), को ले कर (xoay quanh/về việc), से हो कर (đi qua ngả...), जान-बूझ कर (cố tình), हँस कर (cười mà nói), बज कर (giờ hơn trên đồng hồ)."},
        ],
        cultural_note="Người Ấn Độ rất hay dùng cặp lặp âm với बिना hoặc कर trong lời khuyên hằng ngày, tiêu biểu là 'बिना सोचे-समझे कुछ मत बोलो' (Đừng nói gì khi chưa suy nghĩ kỹ) hay 'झाड़-पोंछ कर' (phủi lau sạch sẽ rồi — xuất hiện ngay trong truyện *Seth ji ka Naukar*).",
        vietnamese_contrast="Tiếng Việt nối liên tiếp động từ bằng 'rồi / xong' hoặc nói 'mà không + V' giữ nguyên dạng động từ. Tiếng Hindi buộc phải chia động từ sau बिना về phân từ quá khứ đuôi -ए (पढ़े, देखे, किए — kể cả với động từ bất quy tắc như करना → किए, जाना → गए).",
        pattern_drill={
            "title": "Luyện nhanh बिना + V-ए & Chuỗi hành động -कर (UT Austin §49–50)",
            "patternHi": "बिना + V-ए | Gốc V + कर + Động từ chính",
            "patternVi": "Rút gọn hai mệnh đề rời thành một câu Hindi bản xứ mượt mà",
            "source": "UT Austin First Year Hindi Part 2, §49.7 & §50",
            "slots": [
                ("वह बिना कुछ कहे कमरे से निकल गया।", "vah binā kuch kahe kamre se nikal gayā.", "Anh ấy bước ra khỏi phòng mà chẳng nói lời nào."),
                ("हाथ-मुँह धो कर नाश्ता कर लीजिए।", "hāth-mũh dho kar nāśtā kar lījie.", "Hãy rửa mặt rửa tay rồi ăn sáng đi nhé."),
                ("यह गाड़ी आगरा हो कर दिल्ली जाती है।", "yah gāṛī āgrā ho kar dillī jātī hai.", "Chuyến tàu này đi qua Agra rồi tới Delhi."),
                ("रविवार को छोड़ कर दुकान रोज़ खुलती है।", "ravivār ko choṛ kar dukān roz khultī hai.", "Trừ Chủ nhật ra, cửa hàng mở cửa mỗi ngày."),
            ],
        },
        examples_raw=[
            ("बिना पूछे किसी की चीज़ नहीं लेनी चाहिए।", "binā pūche kisī kī cīz nahī̃ lenī cāhie.", "Không nên lấy đồ của ai mà chưa hỏi.", "बिना पूछे (không hỏi) + किसी की चीज़ (đồ ai đó) + नहीं लेनी चाहिए (không nên lấy)"),
            ("मैं अभी थोड़ा पानी पी कर आता हूँ।", "maĩ abhī thoṛā pānī pī kar ātā hū̃.", "Tôi uống chút nước rồi quay lại ngay.", "मैं अभी (tôi ngay) + थोड़ा पानी पी कर (uống chút nước xong) + आता हूँ (đến/lại)"),
            ("रहीम ने जूते झाड़-पोंछ कर रकाबी में रखे।", "rahīm ne jūte jhāṛ-põch kar rakābī mẽ rakhe.", "Rahim phủi lau đôi giày rồi đặt lên đĩa.", "रहीम ने (Rahim) + जूते झाड़-पोंछ कर (phủi lau giày xong) + रकाबी में रखे (đặt lên đĩa)"),
            ("अपना काम पूरा करके वह घर लौट आई।", "apnā kām pūrā karke vah ghar lauṭ āī.", "Làm xong việc của mình, cô ấy trở về nhà.", "अपना काम पूरा करके (làm xong việc [करके!]) + वह घर लौट आई (cô ấy về nhà)"),
            ("ख़राब पानी पी कर बहुत लोग बीमार हो गए।", "kharāb pānī pī kar bahut log bīmār ho gae.", "Vì uống nước bẩn nên nhiều người đã bị ốm.", "ख़राब पानी पी कर (vì uống nước bẩn) + बहुत लोग बीमार हो गए (nhiều người ốm)"),
            ("यह बस बिना रुके सीधे जयपुर जाती है।", "yah bas binā ruke sīdhe jaypur jātī hai.", "Chuyến xe buýt này chạy thẳng đến Jaipur không dừng nghỉ.", "यह बस (xe buýt này) + बिना रुके (không dừng) + सीधे जयपुर जाती है (đi thẳng Jaipur)"),
        ],
        extra_exercises=[
            {"id": "l32_q1", "type": "mcq", "pedagogySource": "UT Austin §50 — Exception for करना", "prompt": "Dạng phân từ liên kết (-कर) đúng của động từ 'काम करना' là gì?", "options": ["काम कर कर", "काम करके", "काम किए कर", "काम करने कर"], "correctAnswer": 1, "explanation": "Riêng động từ करना không bao giờ viết '*कर कर' mà luôn viết thành करके."},
            {"id": "l32_q3", "type": "fill", "pedagogySource": "UT Austin §49.7 — बिना + Perfect Participle", "prompt": "Điền dạng đúng của động từ पढ़ना sau बिना: 'बिना ___ परीक्षा पास नहीं होती।' (Không học bài thì không đỗ kỳ thi):", "correctAnswer": "पढ़े", "acceptedAnswers": ["पढ़े"], "explanation": "Sau बिना, động từ luôn ở dạng phân từ quá khứ đuôi -ए bất biến: पढ़े."},
            {"id": "l32_q4", "type": "transform", "pedagogySource": "UT Austin §50 — Clause Combining", "prompt": "Gộp hai câu sau bằng -कर: 'वह उठा। उसने चाय पी।'", "sourceSentence": "वह उठा और उसने चाय पी।", "sourceRoman": "vah uṭhā aur usne cāy pī.", "correctAnswer": "उसने उठ कर चाय पी।", "acceptedAnswers": ["उसने उठ कर चाय पी।", "उसने उठ कर चाय पी", "उसने उठकर चाय पी।", "उसने उठकर चाय पी", "वह उठ कर चाय पी"], "explanation": "Chủ ngữ phụ thuộc vào động từ chính पी (dùng ने): उसने उठ कर चाय पी."},
            {"id": "l32_q6", "type": "mcq", "pedagogySource": "UT Austin §49.7 — Irregular Verb with बिना", "prompt": "Dịch đúng cụm 'không cần làm việc gì cả':", "options": ["बिना कोई काम करना", "बिना कोई काम किए", "बिना कोई काम कर", "बिना कोई काम किया"], "correctAnswer": 1, "explanation": "Phân từ quá khứ của करना ở dạng đuôi -ए là किए (hoặc किये): बिना कोई काम किए."},
            {"id": "l32_q8", "type": "mcq", "pedagogySource": "UT Austin §50 — Idiomatic -कर", "prompt": "Cụm từ 'जान-बूझ कर' mang nghĩa là gì?", "options": ["Vô tình", "Cố tình / Cố ý", "Biết rồi quên", "Nhanh chóng"], "correctAnswer": 1, "explanation": "जान-बूझ कर (biết và hiểu rõ rồi vẫn làm) là thành ngữ phổ biến nghĩa là 'cố tình'."},
        ],
    ))

    # =========================================================================
    # PHASE IX (Days 121-135): Participles, Explicators & Intransitive/Transitive Pairs
    # =========================================================================
    lessons.append(make_lesson(
        num=33, phase=9, day_range="Ngày 121–123",
        title="Phân từ Hiện tại (-ता हुआ) & Cấu trúc Trạng ngữ Đồng thời (-ते हुए / -ते-ते)",
        hindi_title="वर्तमान कृदंत (-ता हुआ / -ते हुए)",
        summary="Dùng Phân từ Hiện tại làm định ngữ mô tả trạng thái đang diễn ra (गाती हुई लड़की), trạng ngữ hành động đồng thời (बात करते हुए) và dạng láy chỉ sự kéo dài (चलते-चलते).",
        formula="Định ngữ: V-ता/ती/ते + हुआ/हुई/हुए + [Danh từ] | Trạng ngữ: V-ते हुए / V-ते-V-ते",
        textbook_ref="UT Austin Part 2 §51.1–51.3 (tr. 182–188) · FSI Lesson 51",
        breakdown=[
            {"label": "Làm Tính từ định ngữ", "devanagari": "चलती हुई गाड़ी / रोता हुआ बच्चा", "roman": "caltī huī gāṛī / rotā huā baccā", "note": "Cả phân từ (-ता/ती/ते) lẫn हुआ/हुई/हुए đều hợp giống–số–cách với danh từ sau."},
            {"label": "Trạng ngữ đồng thời", "devanagari": "मुस्कराते हुए बोला", "roman": "muskarāte hue bolā", "note": "Đuôi bất biến -ते हुए diễn tả hành động diễn ra SONG SONG ('vừa cười vừa nói')."},
            {"label": "Phân từ láy đôi", "devanagari": "चलते-चलते / नाचते-नाचते थक गया", "roman": "calte-calte / nācte-nācte thak gayā", "note": "Láy -ते-ते nhấn mạnh sự liên tục kéo dài đến một kết quả hoặc khoảnh khắc bất ngờ."},
        ],
        challenge={
            "prompt": "Nói 'Cô ấy vừa nghe nhạc vừa nấu cơm' (dùng सुनते हुए):",
            "answerHi": "वह संगीत सुनते हुए खाना बना रही है।",
            "answerRo": "vah saṅgīt sunte hue khānā banā rahī hai.",
            "answerVi": "Cô ấy vừa nghe nhạc vừa nấu cơm.",
        },
        concepts=[
            {"heading": "Phân từ Hiện tại làm Tính từ (-ता हुआ)", "body": "Gắn -ता/ती/ते + हुआ/हुई/हुए vào gốc động từ để tạo tính từ mô tả hành động đang tiếp diễn của danh từ: उगता हुआ सूरज (mặt trời đang mọc), बहती हुई गंगा नदी (dòng sông Hằng đang chảy), खेलते हुए बच्चों को (cho lũ trẻ đang chơi — biến cách xiên theo बच्चों)."},
            {"heading": "Phân từ Trạng ngữ Bất biến (-ते हुए)", "body": "Khi bổ nghĩa cho ĐỘNG TỪ (không phải danh từ), phân từ hiện tại cố định ở dạng cách xiên nam số nhiều -ते हुए cho mọi chủ ngữ nam/nữ/số ít/nhiều: उसने हँसते हुए जवाब दिया (Cô ấy vừa cười vừa trả lời). Nó diễn tả hai hành động xảy ra đồng thời."},
            {"heading": "Láy Phân từ (-ते-ते) & Phân từ Hiện tại với ही (-ते ही)", "body": "Láy hai lần -ते-ते nhấn mạnh quá trình kéo dài ('mãi đến mức... / đang giữa chừng thì...'): पैदल चलते-चलते हम थक गए (Đi bộ mãi chúng tôi mệt lử). Còn gắn ही ngay sau -ते (-ते ही) nghĩa là 'ngay khi vừa mới...': घर पहुँचते ही फ़ोन करना (Về đến nhà là gọi điện ngay nhé)."},
        ],
        cultural_note="Trong truyện dân gian *भूत और महाभूत* (UT Austin Lesson 11), ta gặp ngay cấu trúc láy kinh điển: 'नाचते-नाचते बन्दर ने अहीर का मन जीत लिया' (Vừa nhảy múa không ngừng, chú khỉ đã chiếm được cảm tình của anh chăn bò).",
        vietnamese_contrast="Tiếng Việt phân biệt 'đang chạy' (định ngữ) và 'vừa... vừa...' (đồng thời) bằng phó từ riêng; tiếng Hindi dùng chung một hình thái phân từ -ता हुआ (biến giống-số) cho định ngữ và cố định -ते हुए cho trạng ngữ.",
        pattern_drill={
            "title": "Luyện Phân từ Hiện tại: Định ngữ, Đồng thời & -ते ही (FSI Lesson 51)",
            "patternHi": "V-ता हुआ + N | V-ते हुए + V | V-ते ही + V",
            "patternVi": "Phân biệt rõ biến cách khi làm tính từ và bất biến khi làm trạng ngữ",
            "source": "FSI Hindi Lesson 51 & UT Austin Part 2 §51",
            "slots": [
                ("चलती हुई ट्रेन से मत उतरिए।", "caltī huī ṭren se mat utarie.", "Đừng bước xuống khi tàu đang chạy."),
                ("वे चाय पीते हुए समाचार पढ़ रहे थे।", "ve cāy pīte hue samācār paṛh rahe the.", "Họ vừa uống trà vừa đọc tin tức."),
                ("पढ़ते-पढ़ते रात के बारह बज गए।", "paṛhte-paṛhte rāt ke bārah baj gae.", "Học bài mải miết mà đã 12 giờ đêm rồi."),
                ("स्टेशन पहुँचते ही मुझे संदेश भेजना।", "sṭeśan pahũcte hī mujhe sandeś bhejnā.", "Vừa đặt chân đến ga là nhắn tin cho tôi ngay nhé."),
            ],
        },
        examples_raw=[
            ("मैंने दौड़ते हुए लड़के को रोका।", "maĩne dauṛte hue laṛke ko rokā.", "Tôi đã chặn cậu bé đang chạy lại.", "मैंने (tôi) + दौड़ते हुए लड़के को (cậu bé đang chạy [xiên]) + रोका (chặn lại)"),
            ("बहते हुए पानी की आवाज़ बहुत मधुर है।", "bahte hue pānī kī āvāz bahut madhur hai.", "Tiếng nước đang chảy nghe thật êm dịu.", "बहते हुए पानी की (của nước đang chảy) + आवाज़ (âm thanh) + बहुत मधुर है"),
            ("लड़की गाना गाते हुए कमरे में आई।", "laṛkī gānā gāte hue kamre mẽ āī.", "Cô gái vừa hát vừa bước vào phòng.", "लड़की (cô gái) + गाना गाते हुए (vừa hát [bất biến]) + कमरे में आई"),
            ("सड़क पर चलते-चलते उसे एक पुराना मित्र मिला।", "saṛak par calte-calte use ek purānā mitra milā.", "Đang đi dạo trên phố thì anh ấy gặp một người bạn cũ.", "सड़क पर चलते-चलते (đang đi trên phố) + उसे (anh ấy) + पुराना मित्र मिला"),
            ("धूप निकलते ही मौसम सुहावना हो गया।", "dhūp nikalte hī mausam suhāvnā ho gayā.", "Vừa hửng nắng lên là thời tiết trở nên dễ chịu ngay.", "धूप निकलते ही (vừa ra nắng) + मौसम सुहावना हो गया (thời tiết dễ chịu)"),
            ("आगरा में आजकल चल रही योजना बहुत बड़ी है।", "āgrā mẽ ājkal cal rahī yojnā bahut baṛī hai.", "Dự án hiện đang triển khai ở Agra có quy mô rất lớn.", "आजकल चल रही (hiện đang chạy — phân từ tiếp diễn) + योजना (dự án [f.])"),
        ],
        extra_exercises=[
            {"id": "l33_q1", "type": "mcq", "pedagogySource": "UT Austin §51.1 — Adjectival Agreement", "prompt": "Chọn phân từ hiện tại đúng bổ nghĩa cho danh từ giống cái 'लड़की': '___ लड़की मेरी बहन है।'", "options": ["गाता हुआ", "गाती हुई", "गाते हुए", "गाकर"], "correctAnswer": 1, "explanation": "Định ngữ đứng trước danh từ giống cái số ít लड़की phải chia cả hai phần: गाती हुई."},
            {"id": "l33_q3", "type": "fill", "pedagogySource": "UT Austin §51.2 — Adverbial Invariance", "prompt": "Điền cụm phân từ trạng ngữ cho động từ बोलना ('vừa nói vừa...'): 'वह हिंदी ___ हुए मुस्कराई।'", "correctAnswer": "बोलते", "acceptedAnswers": ["बोलते"], "explanation": "Phân từ trạng ngữ luôn cố định ở dạng -ते हुए (बोलते हुए) kể cả khi chủ ngữ là nữ."},
            {"id": "l33_q4", "type": "transform", "pedagogySource": "FSI Lesson 51 — Immediate Sequence (-ते ही)", "prompt": "Chuyển 'जैसे ही घंटी बजी' (ngay khi chuông reo) sang cấu trúc rút gọn -ते ही:", "sourceSentence": "जैसे ही घंटी बजी", "sourceRoman": "jaise hī ghaṇṭī bajī", "correctAnswer": "घंटी बजते ही", "acceptedAnswers": ["घंटी बजते ही"], "explanation": "Gốc động từ बज + ते ही tạo cụm gọn 'घंटी बजते ही' (vừa lúc chuông reo)."},
            {"id": "l33_q6", "type": "mcq", "pedagogySource": "UT Austin §51.3 — Reduplicated Participle", "prompt": "Cấu trúc 'लिखते-लिखते मेरा हाथ दुखने लगा' diễn tả điều gì?", "options": ["Viết mãi đến mức tay tôi bắt đầu đau", "Chưa kịp viết đã đau tay", "Không bao giờ viết nữa", "Viết xong từ hôm qua"], "correctAnswer": 0, "explanation": "Láy phân từ लिखते-लिखते nhấn mạnh sự liên tục kéo dài dẫn đến kết quả đau tay."},
            {"id": "l33_q8", "type": "mcq", "pedagogySource": "UT Austin §51.1 — Oblique Participle", "prompt": "Vì sao trong câu 'मैंने रोते हुए बच्चे को मिठाई दी' dùng रोते हुए thay vì रोता हुआ?", "options": ["Vì có giới từ को biến cụm danh từ बच्चे sang cách xiên", "Vì बच्चा là giống cái", "Vì có nhiều em bé", "Vì động từ là देना"], "correctAnswer": 0, "explanation": "Khi danh từ nam số ít ở cách xiên (बच्चे को), tính từ phân từ trước nó cũng biến sang cách xiên रोते हुए."},
        ],
    ))

    lessons.append(make_lesson(
        num=34, phase=9, day_range="Ngày 124–126",
        title="Phân từ Quá khứ (बैठा हुआ, पढ़ा-लिखा) & 6 Sắc thái của -कर",
        hindi_title="भूतकालिक कृदंत और पूर्वकालिक अर्थ-भेद",
        summary="Phân biệt rạch ròi phân từ quá khứ chỉ trạng thái tĩnh (बैठा हुआ 'đang ngồi', पहने हुए 'đang mặc', लिखा हुआ 'được viết') với phân từ hiện tại, kèm 6 sắc thái ngữ nghĩa của -कर.",
        formula="Động từ tư thế/trạng thái + हुआ (बैठा हुआ, खड़ा हुआ, सोया हुआ) | [N] पहने हुए / लिए हुए",
        textbook_ref="UT Austin Part 2 §50 & §51.4 (tr. 160–170, 189–192) · FSI Lesson 51",
        breakdown=[
            {"label": "Trạng thái đã đạt", "devanagari": "बैठा हुआ / सोया हुआ / रुकी हुई बस", "roman": "baiṭhā huā / soyā huā / rukī huī bas", "note": "Với động từ tư thế (बैठना, लेटना, सोना, पहनना), 'đang ở trạng thái' dùng PHÂN TỪ QUÁ KHỨ!"},
            {"label": "Ngoại động từ bị động", "devanagari": "लिखी हुई किताब / पका हुआ खाना", "roman": "likhī huī kitāb / pakā huā khānā", "note": "Phân từ quá khứ của ngoại động từ mang nghĩa bị động ('được viết', 'đã nấu chín')."},
            {"label": "Cặp thành ngữ súc tích", "devanagari": "पढ़ा-लिखा / आँखों देखा / बीता हुआ कल", "roman": "paṛhā-likhā / ā̃khõ dekhā / bītā huā kal", "note": "Cấu trúc ghép gọn cực phổ biến trong báo chí và đời sống: 'có học thức', 'mắt thấy'."},
        ],
        challenge={
            "prompt": "Nói 'Cô gái đang mặc chiếc sari đỏ là bạn tôi' (dùng लाल साड़ी पहने हुए):",
            "answerHi": "लाल साड़ी पहने हुए लड़की मेरी दोस्त है।",
            "answerRo": "lāl sāṛī pahne hue laṛkī merī dost hai.",
            "answerVi": "Cô gái đang mặc chiếc sari đỏ là bạn tôi.",
        },
        concepts=[
            {"heading": "Bẫy kinh điển: 'Đang ngồi / Đang mặc / Đang ngủ' dùng Quá khứ!", "body": "Trong tiếng Hindi, बैठ रहा है nghĩa là 'đang từ từ hạ người xuống ghế', còn 'đang ngồi yên trên ghế' phải dùng phân từ quá khứ: कुर्सी पर बैठा हुआ है. Tương tự: वह सोया हुआ है (anh ấy đang ngủ say), लाल साड़ी पहने हुए (đang mặc sari đỏ), हाथ में थैला लिए हुए (tay đang cầm túi)."},
            {"heading": "Phân từ Quá khứ của Ngoại động từ mang nghĩa Bị động", "body": "Khi lấy phân từ quá khứ của ngoại động từ đặt trước danh từ, nó mang nghĩa bị động hoàn tất: प्रेमचंद की लिखी हुई कहानी (câu chuyện do Premchand viết), टूटी हुई खिड़की (cửa sổ bị vỡ), खोया हुआ सामान (hành lý bị thất lạc)."},
            {"heading": "6 Sắc thái ngữ nghĩa sâu của -कर (UT Austin §50)", "body": "Ngoài thứ tự thời gian (Sequence), -कर còn đảm nhận 5 sắc thái học thuật: (1) Nguyên nhân (ख़राब पानी पी कर बीमार हुआ), (2) Phương tiện (किताबें पढ़ कर संस्कृत सीखी), (3) Cách thức (मुस्करा कर बोला), (4) Tương phản bất ngờ (दिल्ली में रह कर भी हिंदी नहीं बोलता — sống ở Delhi mà vẫn không nói Hindi!), (5) Nhấn mạnh (लौट कर वापस आना)."},
        ],
        cultural_note="Trên đài phát thanh và truyền hình Ấn Độ, câu 'आँखों देखा हाल' (tường thuật trực tiếp tận mắt chứng kiến) là cụm phân từ quá khứ trứ danh dùng trong mọi bản tin thể thao cricket và thời sự hiện trường.",
        vietnamese_contrast="Người Việt hay dịch 'người đàn ông đang mặc áo trắng' thành '*सफ़ेद कमीज़ पहनता हुआ आदमी' (nghĩa là đang xỏ tay vào áo!). Để chỉ trạng thái đang mặc trên người, phải dùng phân từ quá khứ: 'सफ़ेद कमीज़ पहने हुए आदमी'.",
        pattern_drill={
            "title": "Luyện Phân từ Quá khứ Trạng thái & Bị động (UT Austin §51.4)",
            "patternHi": "बैठा हुआ · पहने हुए · लिखा हुआ · पढ़ा-लिखा",
            "patternVi": "Tránh bẫy dịch từng chữ từ tiếng Việt sang thì tiếp diễn",
            "source": "UT Austin First Year Hindi Part 2, §51.4",
            "slots": [
                ("मेज़ पर एक खुली हुई किताब रखी है।", "mez par ek khulī huī kitāb rakhī hai.", "Trên bàn có một quyển sách đang mở sẵn."),
                ("पेड़ के नीचे बैठा हुआ यात्री आराम कर रहा है।", "peṛ ke nīce baiṭhā huā yātrī ārām kar rahā hai.", "Người lữ khách đang ngồi dưới gốc cây nghỉ ngơi."),
                ("यह मस्जिद मुग़ल काल में बनी हुई है।", "yah masjid mugal kāl mẽ banī huī hai.", "Ngôi thánh đường này được xây dựng từ thời Mughal."),
                ("बचपन के बीते हुए दिन बहुत याद आते हैं।", "bacpan ke bīte hue din bahut yād āte haĩ.", "Những ngày tháng tuổi thơ đã qua gợi nhớ biết bao."),
            ],
        },
        examples_raw=[
            ("दीवार पर लगी हुई तस्वीर बहुत पुरानी है।", "dīvār par lagī huī tasvīr bahut purānī hai.", "Bức tranh treo trên tường đã rất cổ rồi.", "दीवार पर लगी हुई (được treo trên tường) + तस्वीर (tranh [f.]) + बहुत पुरानी है"),
            ("सफ़ेद कुर्ता पहने हुए सज्जन हमारे प्रोफ़ेसर हैं।", "safed kurtā pahne hue sajjan hamāre profesar haĩ.", "Vị quý ông đang mặc áo kurta trắng là giáo sư của chúng tôi.", "सफ़ेद कुर्ता पहने हुए (đang mặc kurta trắng) + सज्जन (quý ông) + हमारे प्रोफ़ेसर हैं"),
            ("वह हाथ में लालटेन लिए हुए अँधेरे में चला।", "vah hāth mẽ lālṭen lie hue ãdhere mẽ calā.", "Tay cầm chiếc đèn lồng, anh ấy bước vào bóng tối.", "हाथ में लालटेन लिए हुए (tay đang cầm đèn lồng) + अँधेरे में चला (đi trong bóng tối)"),
            ("आजकल हर गाँव में पढ़े-लिखे युवा हैं।", "ājkal har gā̃v mẽ paṛhe-likhe yuvā haĩ.", "Ngày nay ở mỗi ngôi làng đều có thanh niên có học thức.", "हर गाँव में (mỗi làng) + पढ़े-लिखे युवा (thanh niên có học thức)"),
            ("दिल्ली में रह कर भी वह ताज महल नहीं देख सका।", "dillī mẽ rah kar bhī vah tāj mahal nahī̃ dekh sakā.", "Dù sống ở Delhi, anh ấy vẫn chưa thể đi thăm Taj Mahal.", "दिल्ली में रह कर भी (dù sống ở Delhi [tương phản -कर]) + ताज महल नहीं देख सका"),
            ("मैंने रेडियो पर मैच का आँखों देखा हाल सुना।", "maĩne reḍiyo par maic kā ā̃khõ dekhā hāl sunā.", "Tôi đã nghe tường thuật trực tiếp trận đấu trên đài phát thanh.", "मैच का (của trận đấu) + आँखों देखा हाल (tường thuật tận mắt chứng kiến)"),
        ],
        extra_exercises=[
            {"id": "l34_q1", "type": "mcq", "pedagogySource": "UT Austin §51.4 — Posture State", "prompt": "Cách nói chuẩn xác cho 'Con mèo đang nằm ngủ trên ghế sofa' là:", "options": ["बिल्ली सोफ़े पर सो रही है / सोई हुई है।", "बिल्ली सोफ़े पर सोती हुई है।", "बिल्ली सोफ़े पर सो कर है।", "बिल्ली सोफ़े पर सोने वाली है।"], "correctAnswer": 0, "explanation": "Trạng thái đã ngủ yên dùng phân từ quá khứ सोई हुई है (hoặc tiếp diễn सो रही है), không dùng *सोती हुई है."},
            {"id": "l34_q3", "type": "fill", "pedagogySource": "UT Austin §51.4 — Wearing State", "prompt": "Điền phân từ quá khứ (dạng -ए) của पहनना: 'चश्मा ___ हुए आदमी ने मुझसे रास्ता पूछा।' (Người đàn ông đang đeo kính):", "correctAnswer": "पहने", "acceptedAnswers": ["पहने"], "explanation": "Cụm '[đồ vật] पहने हुए' luôn dùng dạng bất biến पहने हुए."},
            {"id": "l34_q4", "type": "transform", "pedagogySource": "UT Austin §51.4 — Passive Modifier", "prompt": "Đổi cụm 'जो दरवाज़ा टूट गया है' thành cụm danh từ gọn dùng phân từ quá khứ (टूटना):", "sourceSentence": "जो दरवाज़ा टूट गया है", "sourceRoman": "jo darvāzā ṭūṭ gayā hai", "correctAnswer": "टूटा हुआ दरवाज़ा", "acceptedAnswers": ["टूटा हुआ दरवाज़ा"], "explanation": "Phân từ quá khứ của टूटना + हुआ đứng trước दरवाज़ा [m.sg.] → टूटा हुआ दरवाज़ा."},
            {"id": "l34_q6", "type": "mcq", "pedagogySource": "UT Austin §50 — Oppositional -कर", "prompt": "Trong câu 'इतने बड़े शहर में रह कर वह अकेला महसूस करता है', cụm 'रह कर' mang sắc thái gì?", "options": ["Sự đối lập / tương phản (Dù sống ở... nhưng vẫn...)", "Mục đích tương lai", "Mệnh lệnh lịch sự", "Phỏng đoán quá khứ"], "correctAnswer": 0, "explanation": "Sống ở thành phố lớn mà vẫn thấy cô đơn — đây là sắc thái tương phản (opposition) của -कर."},
            {"id": "l34_q8", "type": "mcq", "pedagogySource": "UT Austin §51.4 — Compound Adjective", "prompt": "Cụm tính từ phân từ 'पढ़ा-लिखा' có nghĩa là gì?", "options": ["Đã đọc xong sách", "Có học thức / được giáo dục", "Đang viết bài", "Không biết chữ"], "correctAnswer": 1, "explanation": "पढ़ा-लिखा (đã đọc - đã viết) là tính từ ghép kinh điển nghĩa là 'có học thức'."},
        ],
    ))

    lessons.append(make_lesson(
        num=35, phase=9, day_range="Ngày 127–129",
        title="Hệ thống Động từ Sắc thái Nâng cao (Explicators: उठना, पड़ना, बैठना, डालना, रखना)",
        hindi_title="रंजक क्रियाएँ (विस्तृत अध्ययन)",
        summary="Giải mã toàn bộ hệ thống động từ sắc thái (Vector Verbs / Explicators) bậc B1: sự đột ngột (उठना, पड़ना), hành động lỡ dại/hối tiếc (बैठना), dứt khoát mạnh mẽ (डालना), và sự lưu giữ (रखना).",
        formula="Gốc V + जाना (hoàn tất) | लेना/देना (hướng nội/ngoại) | उठना/पड़ना (đột ngột) | बैठना (lỡ dại) | डालना (mạnh mẽ)",
        textbook_ref="UT Austin Part 2 §53 (tr. 215–227)",
        breakdown=[
            {"label": "Đột ngột (उठना / पड़ना)", "devanagari": "चिल्ला उठा / हँस पड़ा / रो पड़ा", "roman": "cillā uṭhā / hãs paṛā / ro paṛā", "note": "उठना (bật lên từ chủ ý/cảm xúc), पड़ना (bật ra đột ngột khó kìm như cười/khóc/rơi)."},
            {"label": "Lỡ dại / Mất kiểm soát", "devanagari": "वह यह क्या कर बैठा! / बोल बैठा", "roman": "vah yah kyā kar baiṭhā! / bol baiṭhā", "note": "बैठना thêm sắc thái tiếc nuối, làm một việc nông nổi không rút lại được."},
            {"label": "Dứt khoát / Mạnh bạo", "devanagari": "तोड़ डालना / पढ़ डालना / मार डालना", "roman": "toṛ ḍālnā / paṛh ḍālnā / mār ḍālnā", "note": "डालना nhấn mạnh lực tác động mạnh hoặc hoàn tất triệt để; lưu ý: BỎ sắc thái trong câu phủ định!"},
        ],
        challenge={
            "prompt": "Nói 'Nghe câu chuyện hài, mọi người đều bật cười òa lên' (dùng हँस पड़ना):",
            "answerHi": "मज़ेदार बात सुन कर सब लोग हँस पड़े।",
            "answerRo": "mazedār bāt sun kar sab log hãs paṛe.",
            "answerVi": "Nghe chuyện thú vị, mọi người đều bật cười òa lên.",
        },
        concepts=[
            {"heading": "Đảo chiều Hướng nội लेना vs. Hướng ngoại देना (UT Austin §53)", "body": "Cùng một động từ gốc nhưng đổi trợ sắc thái sẽ đổi hướng lợi ích: रोक लेना (giữ lại cho mình) ≠ रोक देना (chặn người khác lại); पढ़ लेना (đọc thầm cho mình) ≠ पढ़ देना (đọc to cho người khác nghe); रख लेना (giữ lấy) ≠ रख देना (đặt xuống chỗ nào đó)."},
            {"heading": "5 Động từ Sắc thái B1: उठना, पड़ना, बैठना, डालना, रखना", "body": "• उठना / पड़ना: hành động bùng phát đột ngột (बोल उठा — buột miệng kêu lên; चल पड़ा — lên đường ngay; हँस पड़ा — bật cười).\n• बैठना: hành động lỡ lầm, hấp tấp (वह गुस्से में नौकरी छोड़ बैठा — Trong cơn giận anh ta lỡ bỏ việc mất rồi).\n• डालना: mạnh mẽ, triệt để (उसने एक ही रात में पूरा उपन्यास पढ़ डाला — Đọc ngấu nghiến hết cuốn tiểu thuyết trong một đêm).\n• रखना: làm sẵn để lưu giữ về sau (मैंने टिकट पहले से ख़रीद रखे हैं — Tôi đã mua sẵn vé để đó rồi)."},
            {"heading": "Quy luật Tác cách ने & Luật lược bỏ trong Phủ định", "body": "Động từ ghép chỉ lấy ने khi CẢ động từ chính LẪN động từ sắc thái đều thuộc nhóm NE! Vì उठना, पड़ना, बैठना, जाना là nội động từ (I), nên 'वह सब कुछ कह बैठा' hay 'वह मिठाई खा गया' KHÔNG dùng ने; ngược lại 'उसने किताब पढ़ डाली' DÙNG ने vì cả पढ़ना lẫn डालना đều là NE. Đặc biệt, trong câu phủ định (नहीं), tiếng Hindi thường bỏ động từ sắc thái, quay về động từ đơn: उसने दरवाज़ा नहीं खोला."},
        ],
        cultural_note="Khả năng dùng tự nhiên các động từ sắc thái (रंजक क्रियाएँ) là ranh giới rõ rệt nhất phân biệt người nói tiếng Hindi trình độ A2 sách vở với người đạt chuẩn B1 tự nhiên như người bản xứ.",
        vietnamese_contrast="Tiếng Việt diễn tả các sắc thái này bằng phó từ/động từ phụ như 'bật (cười)', 'lỡ (làm)', 'đọc ngấu nghiến', 'mua sẵn để đó'. Tiếng Hindi gói gọn tất cả vào đúng 7 động từ sắc thái đứng ngay sau gốc động từ chính.",
        pattern_drill={
            "title": "Đối chiếu 4 Sắc thái Nâng cao (UT Austin §53)",
            "patternHi": "हँस पड़ा (đột ngột) · कर बैठा (lỡ dại) · पढ़ डाला (triệt để) · रख छोड़ा/रखा (sẵn)",
            "patternVi": "Kiểm tra luật ने dựa vào động từ sắc thái cuối cụm",
            "source": "UT Austin First Year Hindi Part 2, §53",
            "slots": [
                ("भूत की आवाज़ सुन कर ब्राह्मण काँप उठा।", "bhūt kī āvāz sun kar brāhmaṇ kā̃p uṭhā.", "Nghe tiếng ma, vị Bà-la-môn rùng mình run rẩy."),
                ("जल्दी में वह ग़लत फ़ैसला कर बैठा।", "jaldī mẽ vah galat faislā kar baiṭhā.", "Vì vội vàng, anh ấy đã lỡ đưa ra quyết định sai lầm."),
                ("बच्चे ने गुस्से में खिलौना तोड़ डाला।", "bacce ne gusse mẽ khilaunā toṛ ḍālā.", "Trong cơn giận, đứa trẻ đã đập vỡ tan món đồ chơi."),
                ("मैंने आपके लिए कमरा पहले से बुक कर रखा है।", "maĩne āpke lie kamrā pahle se buk kar rakhā hai.", "Tôi đã đặt sẵn phòng trước cho ngài rồi."),
            ],
        },
        examples_raw=[
            ("अचानक खबर सुन कर वह ज़ोर से रो पड़ी।", "acānak khabar sun kar vah zor se ro paṛī.", "Bất ngờ nghe tin, cô ấy bật khóc nức nở.", "अचानक खबर सुन कर (nghe tin bất ngờ) + वह (cô ấy) + ज़ोर से रो पड़ी (bật khóc to)"),
            ("रहीम की बात सुन कर सेठ जी चौंक उठे।", "rahīm kī bāt sun kar seṭh jī caũk uṭhe.", "Nghe lời Rahim nói, ông chủ giật bắn mình.", "रहीम की बात सुन कर (nghe lời Rahim) + सेठ जी चौंक उठे (ông chủ giật mình)"),
            ("उफ़! मैं अपना बटुआ ट्रेन में ही भूल बैठा।", "uf! maĩ apnā baṭuā ṭren mẽ hī bhūl baiṭhā.", "Trời ơi! Tôi lỡ để quên ví tiền ngay trên tàu mất rồi.", "मैं (tôi [0-ने vì बैठना]) + अपना बटुआ (ví mình) + भूल बैठा (lỡ quên mất)"),
            ("उसने एक सप्ताह में सारी किताबें पढ़ डालीं।", "usne ek saptāh mẽ sārī kitābẽ paṛh ḍālī̃.", "Anh ấy đã đọc ngấu nghiến hết sạch đống sách trong một tuần.", "उसने (anh ấy [ने]) + सारी किताबें (tất cả sách [f.pl.]) + पढ़ डालीं"),
            ("कृपया यह पत्र ज़ोर से पढ़ दीजिए।", "kṛpayā yah patra zor se paṛh dījie.", "Xin hãy đọc to bức thư này lên giúp (hướng ra người nghe).", "यह पत्र (bức thư này) + ज़ोर से (to) + पढ़ दीजिए (đọc giúp cho người khác)"),
            ("मैंने यह ख़बर किसी को नहीं बताई।", "maĩne yah khabar kisī ko nahī̃ batāī.", "Tôi đã không kể tin này cho ai cả (lược bỏ sắc thái trong phủ định).", "मैंने (tôi) + यह ख़बर (tin này) + नहीं बताई (động từ đơn vì có नहीं)"),
        ],
        extra_exercises=[
            {"id": "l35_q1", "type": "mcq", "pedagogySource": "UT Austin §53 — NE Rule with Compound Verbs", "prompt": "Vì sao câu 'वह ग़लत काम कर बैठा' KHÔNG có tiểu từ ने dù करना là ngoại động từ?", "options": ["Vì động từ sắc thái बैठना thuộc nhóm nội động từ (I)", "Vì काम là danh từ số nhiều", "Vì là thì tương lai", "Vì đó là câu bị động"], "correctAnswer": 0, "explanation": "Trong động từ ghép, chỉ cần động từ sắc thái là nội động từ (như बैठना, जाना, उठना, पड़ना) thì cả cụm KHÔNG dùng ने."},
            {"id": "l35_q3", "type": "fill", "pedagogySource": "UT Austin §53 — Forceful Explicator", "prompt": "Điền quá khứ giống đực số ít của डालना để diễn tả hành động triệt để: 'उसने पुराना काग़ज़ फाड़ ___।'", "correctAnswer": "डाला", "acceptedAnswers": ["डाला"], "explanation": "फाड़ डालना (xé toạc/xé nát) dùng डाला hợp giống đực với काग़ज़."},
            {"id": "l35_q4", "type": "transform", "pedagogySource": "UT Austin §53 — Negation Drops Explicator", "prompt": "Chuyển câu khẳng định sau sang phủ định (lược bỏ động từ sắc thái दिया theo chuẩn Hindi):", "sourceSentence": "उसने दरवाज़ा खोल दिया।", "sourceRoman": "usne darvāzā khol diyā.", "correctAnswer": "उसने दरवाज़ा नहीं खोला।", "acceptedAnswers": ["उसने दरवाज़ा नहीं खोला।", "उसने दरवाज़ा नहीं खोला"], "explanation": "Khi phủ định thông thường, tiếng Hindi lược दिया và chia trực tiếp động từ chính खोला."},
            {"id": "l35_q6", "type": "mcq", "pedagogySource": "UT Austin §53 — लेना vs. देना Contrast", "prompt": "Sự khác biệt giữa 'यह किताब पढ़ लीजिए' và 'यह किताब पढ़ दीजिए' là gì?", "options": ["पढ़ लीजिए: đọc cho bản thân; पढ़ दीजिए: đọc hộ/đọc to cho người khác nghe", "पढ़ लीजिए là quá khứ, पढ़ दीजिए là tương lai", "पढ़ लीजिए ít lịch sự hơn", "Hai câu hoàn toàn không khác nghĩa"], "correctAnswer": 0, "explanation": "लेना hướng lợi ích về phía chủ ngữ; देना hướng hành động ra phía người khác."},
            {"id": "l35_q8", "type": "mcq", "pedagogySource": "UT Austin §53 — Sudden Reaction", "prompt": "Cặp động từ sắc thái nào chuyên dùng để diễn tả phản ứng bật ra đột ngột (cười òa, khóc òa, giật mình)?", "options": ["पड़ना và उठना", "रखना và चुकना", "सकना và पाना", "होना và रहना"], "correctAnswer": 0, "explanation": "हँस पड़ना, रो पड़ना, चौंक उठना, चिल्ला उठना chuyên tả sự bùng phát đột ngột."},
        ],
    ))

    lessons.append(make_lesson(
        num=36, phase=9, day_range="Ngày 130–132",
        title="Cặp Nội động – Ngoại động Đối xứng (रुकना/रोकना, खुलना/खोलना, बिकना/बेचना)",
        hindi_title="अकर्मक और सकर्मक क्रिया-युग्म",
        summary="Khám phá quy luật hình thái Ấn–Âu giúp tự suy luận hàng trăm cặp Nội động (tự xảy ra / bị động tự nhiên) – Ngoại động (có tác nhân gây ra) qua 3 cơ chế: biến nguyên âm, thêm -आ và cặp होना/करना.",
        formula="Ngắn (Nội động I) → Dài/Mạnh (Ngoại động NE): रुकना→रोकना, खुलना→खोलना, कटना→काटना | +आ: उठना→उठाना | होना→करना",
        textbook_ref="UT Austin Part 2 §54 (tr. 228–238)",
        breakdown=[
            {"label": "Nhóm 1: Biến âm nguyên âm", "devanagari": "खुलना → खोलना | बिकना → बेचना | टूटना → तोड़ना", "roman": "khulnā → kholnā | biknā → becnā | ṭūṭnā → toṛnā", "note": "Nguyên âm yếu (उ, इ, अ) ở nội động mạnh hóa thành (ओ, ए, आ) ở ngoại động."},
            {"label": "Nhóm 2: Gắn hậu tố -आ", "devanagari": "उठना → उठाना | बनना → बनाना | पहुँचना → पहुँचाना", "roman": "uṭhnā → uṭhānā | bannā → banānā | pahũcnā → pahũcānā", "note": "Thêm -आ vào gốc nội động biến 'tự xảy ra' thành 'làm cho xảy ra'."},
            {"label": "Nhóm 3: होना ↔ करना", "devanagari": "शुरू होना ↔ शुरू करना | बंद होना ↔ बंद करना", "roman": "śurū honā ↔ śurū karnā | band honā ↔ band karnā", "note": "Cặp động từ phức cực kỳ đều đặn trong toàn bộ vốn từ vựng Hindi–Urdu."},
        ],
        challenge={
            "prompt": "Nói 'Ở Jaipur đồ đồng thau được bày bán rất nhiều' (dùng nội động từ बिकना — tự nhiên hơn bị động):",
            "answerHi": "जयपुर में पीतल के बर्तन बहुत बिकते हैं।",
            "answerRo": "jaypur mẽ pītal ke bartan bahut bikte haĩ.",
            "answerVi": "Ở Jaipur đồ đồng thau được bán rất chạy.",
        },
        concepts=[
            {"heading": "Tại sao Tiếng Hindi ít cần Thể Bị động? (Natural Passives)", "body": "Khi tiếng Việt hoặc tiếng Anh phải nói 'Cửa hàng được mở lúc 9 giờ' hay 'Bát bị vỡ rồi', người Ấn Độ ưu tiên dùng ĐỘNG TỪ NỘI ĐỘNG tương ứng: दुकान नौ बजे खुलती है (खुलना: tự mở/được mở), प्याला टूट गया (टूटना: bị vỡ). Đây là nét tư duy cốt lõi của tiếng Hindi!"},
            {"heading": "Quy luật Biến nguyên âm gốc Ấn–Âu (UT Austin §54.1)", "body": "Chỉ cần nhớ quy luật tăng bậc nguyên âm (अ→आ, इ→ए, उ→ओ), bạn làm chủ ngay hàng loạt cặp trụ cột: कटना/काटना (bị cắt/cắt), मरना/मारना (chết/đánh-giết), बिकना/बेचना (được bán/bán), दिखना/देखना (hiện ra/nhìn), रुकना/रोकना (dừng/chặn lại), खुलना/खोलना (mở ra/mở), धुलना/धोना (được giặt/giặt), निकलना/निकालना (đi ra/lấy ra)."},
            {"heading": "Quy luật Hậu tố -आ & Cặp होना/करना (UT Austin §54.2–54.3)", "body": "Nhóm hai gắn -आ vào gốc nội động (có thể rút ngắn nguyên âm dài đầu từ): उठना→उठाना (dậy/nhấc lên), घूमना→घुमाना (đi dạo/dẫn đi chơi), जागना→जगाना (thức giấc/đánh thức), गिरना→गिराना (rơi/làm rơi), बदलना (dùng cả hai). Nhóm ba đổi होना↔करना: तैयार होना/करना, ख़त्म होना/करना, मदद होना/करना."},
        ],
        cultural_note="Trong bài hội thoại *जयपुर* (UT Austin Lesson 12), người dẫn đường nói 'वहाँ पीतल के बरतन बिकते हैं' (Ở đó đồ đồng thau được bán) dùng nội động từ बिकना thay vì thể bị động dài dòng '*बेचे जाते हैं'.",
        vietnamese_contrast="Tiếng Việt thường dùng chung một động từ cho cả hai vai trò ('cửa mở' và 'tôi mở cửa'; 'xe dừng' và 'tài xế dừng xe'). Tiếng Hindi BẮT BUỘC dùng hai động từ khác nhau: दरवाज़ा खुला (खुलना) ≠ मैंने दरवाज़ा खोला (खोलना).",
        pattern_drill={
            "title": "Bật cặp Nội động (I) ↔ Ngoại động (NE) (UT Austin §54)",
            "patternHi": "गाड़ी रुकी ↔ ड्राइवर ने गाड़ी रोकी | बर्तन बिकते हैं ↔ कारीगर बेचते हैं",
            "patternVi": "Rèn phản xạ không bao giờ dùng nhầm nội động thay ngoại động",
            "source": "UT Austin First Year Hindi Part 2, §54",
            "slots": [
                ("बस रुकी — ड्राइवर ने बस रोकी।", "bas rukī — ḍrāivar ne bas rokī.", "Xe buýt dừng lại — Tài xế đã cho dừng xe buýt."),
                ("खिड़की खुली — मैंने खिड़की खोली।", "khiṛkī khulī — maĩne khiṛkī kholī.", "Cửa sổ mở ra — Tôi đã mở cửa sổ."),
                ("कपड़े धुल गए — धोबी ने कपड़े धोए।", "kapṛe dhul gae — dhobī ne kapṛe dhoe.", "Quần áo đã được giặt sạch — Người thợ giặt đã giặt quần áo."),
                ("चाय बनी — माँ ने चाय बनाई।", "cāy banī — mā̃ ne cāy banāī.", "Trà đã pha xong — Mẹ đã pha trà."),
            ],
        },
        examples_raw=[
            ("यह दुकान सुबह नौ बजे खुलती है।", "yah dukān subah nau baje khultī hai.", "Cửa hàng này mở cửa lúc 9 giờ sáng.", "यह दुकान (cửa hàng này) + सुबह नौ बजे (9g sáng) + खुलती है (mở ra [nội động])"),
            ("दुकानदार सुबह नौ बजे दुकान खोलता है।", "dukāndār subah nau baje dukān kholtā hai.", "Chủ cửa hàng mở cửa tiệm lúc 9 giờ sáng.", "दुकानदार (chủ tiệm) + दुकान खोलता है (mở tiệm [ngoại động])"),
            ("इस बाज़ार में पीतल की सुंदर थालियाँ बिकती हैं।", "is bāzār mẽ pītal kī sundar thāliyā̃ biktī haĩ.", "Ở khu chợ này có bán những chiếc mâm đồng thau tuyệt đẹp.", "पीतल की थालियाँ (mâm đồng thau) + बिकती हैं (được bán [nội động])"),
            ("बच्चा सुबह छह बजे जाग गया।", "baccā subah chah baje jāg gayā.", "Đứa bé tự thức dậy lúc 6 giờ sáng.", "बच्चा (đứa bé) + सुबह छह बजे (6g sáng) + जाग गया (tự tỉnh giấc [I])"),
            ("कृपया मुझे कल सुबह पाँच बजे जगा देना।", "kṛpayā mujhe kal subah pā̃c baje jagā denā.", "Xin hãy đánh thức tôi lúc 5 giờ sáng mai nhé.", "मुझे (tôi) + पाँच बजे (5 giờ) + जगा देना (đánh thức [ngoại động])"),
            ("अचानक बिजली कट गई और काम रुक गया।", "acānak bijlī kaṭ gaī aur kām ruk gayā.", "Đột nhiên điện bị cắt và công việc bị gián đoạn.", "बिजली कट गई (điện bị cắt [कटना]) + काम रुक गया (việc dừng lại [रुकना])"),
        ],
        extra_exercises=[
            {"id": "l36_q1", "type": "mcq", "pedagogySource": "UT Austin §54 — Intransitive Selection", "prompt": "Chọn động từ đúng cho câu 'Cái cốc bị vỡ rồi' (không nhắc tác nhân làm vỡ):", "options": ["गिलास तोड़ गया।", "गिलास टूट गया।", "गिलास ने टूट गया।", "गिलास तोड़ दिया।"], "correctAnswer": 1, "explanation": "टूटना là nội động từ ('tự vỡ/bị vỡ'), không dùng ने và chia theo गिलास."},
            {"id": "l36_q3", "type": "fill", "pedagogySource": "UT Austin §54 — Vowel Alternation", "prompt": "Điền ngoại động từ tương ứng với nội động từ 'बिकना' (được bán → bán):", "correctAnswer": "बेचना", "acceptedAnswers": ["बेचना"], "explanation": "बिकना (nội động) → बेचना (ngoại động: bán)."},
            {"id": "l36_q4", "type": "transform", "pedagogySource": "UT Austin §54 — Adding an Agent", "prompt": "Chuyển câu nội động 'खाना तैयार हो गया' sang câu ngoại động có tác nhân 'माँ ने':", "sourceSentence": "खाना तैयार हो गया।", "sourceRoman": "khānā taiyār ho gayā.", "correctAnswer": "माँ ने खाना तैयार कर दिया।", "acceptedAnswers": ["माँ ने खाना तैयार कर दिया।", "माँ ने खाना तैयार कर दिया", "माँ ने खाना तैयार किया।", "माँ ने खाना तैयार किया"], "explanation": "Đổi तैयार होना sang तैयार करना (hoặc तैयार कर दिया) với chủ ngữ माँ ने."},
            {"id": "l36_q6", "type": "mcq", "pedagogySource": "UT Austin §54 — Suffix -आ", "prompt": "Cặp nào sau đây là Nội động → Ngoại động chính xác?", "options": ["पहुँचना → पहुँचाना", "खोलना → खुलना", "काटना → कटना", "मारना → मरना"], "correctAnswer": 0, "explanation": "पहुँचना (tự đến nơi) → पहुँचाना (đưa ai/cái gì đến nơi). Các phương án khác đều bị đảo ngược chiều."},
            {"id": "l36_q8", "type": "mcq", "pedagogySource": "UT Austin §54 — Washing Pair", "prompt": "Phân biệt 'कपड़े धुल गए' và 'धोबी ने कपड़े धोए':", "options": ["Câu 1 nhấn mạnh trạng thái quần áo đã sạch (nội động), câu 2 nhấn mạnh người thợ giặt thực hiện (ngoại động)", "Câu 1 sai ngữ pháp", "Câu 2 là thì hiện tại", "Cả hai đều là thể sai khiến gián tiếp"], "correctAnswer": 0, "explanation": "धुलना là nội động từ (được giặt sạch); धोना là ngoại động từ (giặt)."},
        ],
    ))

    # =========================================================================
    # PHASE X (Days 136-150): Causatives, Auxiliary वाला, Since/Ago & Stative होना
    # =========================================================================
    lessons.append(make_lesson(
        num=37, phase=10, day_range="Ngày 136–138",
        title="Động từ Sai khiến Trực tiếp (समझाना, दिखाना, सुनाना, खिलाना, पिलाना, पढ़ाना)",
        hindi_title="प्रथम प्रेरणार्थक क्रियाएँ",
        summary="Chinh phục hệ thống Sai khiến Trực tiếp bậc 1 (gắn -आ / -ला vào động từ trung gian) giúp bạn phân biệt sắc nét hiểu/giải thích, nhìn/chỉ cho xem, nghe/kể, ăn/mời ăn, học/dạy.",
        formula="समझना→समझाना | देखना→दिखाना | सुनना→सुनाना | पढ़ना→पढ़ाना | सीखना→सिखाना | खाना→खिलाना | पीना→पिलाना",
        textbook_ref="UT Austin Part 2 §55.1–55.2 (tr. 239–242) · FSI Lesson 49",
        breakdown=[
            {"label": "Nhóm rút ngắn nguyên âm + आ", "devanagari": "देखना → दिखाना | सीखना → सिखाना", "roman": "dekhnā → dikhānā | sīkhnā → sikhānā", "note": "Nguyên âm dài ए/ई ở âm tiết đầu rút về इ ngắn khi gắn hậu tố -आ."},
            {"label": "Nhóm chèn -ल- (Gốc nguyên âm)", "devanagari": "खाना → खिलाना | पीना → पिलाना | देना → दिलाना", "roman": "khānā → khilānā | pīnā → pilānā | denā → dilānā", "note": "Các động từ gốc ngắn kết thúc bằng nguyên âm (खा, पी, दे, सो) chèn -ल- → खिलाना, पिलाना, सुलाना."},
            {"label": "Người nhận mang को", "devanagari": "माँ बच्चे को दूध पिलाती है", "roman": "mā̃ bacce ko dūdh pilātī hai", "note": "Trong sai khiến trực tiếp, người được dạy/mời/cho xem luôn đi với giới từ को!"},
        ],
        challenge={
            "prompt": "Nói 'Thầy giáo giải thích bài học cho các sinh viên' (dùng समझाना):",
            "answerHi": "अध्यापक छात्रों को पाठ समझाते हैं।",
            "answerRo": "adhyāpak chātrõ ko pāṭh samjhāte haĩ.",
            "answerVi": "Thầy giáo giải thích bài học cho các sinh viên.",
        },
        concepts=[
            {"heading": "Cơ chế Sai khiến Trực tiếp (Direct Causatives — UT Austin §55)", "body": "Khi bạn trực tiếp giúp/làm cho ai đó thực hiện hành động cảm giác hay nhận thức, tiếng Hindi không cần thêm chữ 'làm cho' mà biến đổi ngay gốc động từ: पढ़ना (học/đọc) → पढ़ाना (dạy học), सीखना (học kỹ năng) → सिखाना (chỉ dạy), सुनना (nghe) → सुनाना (kể/đọc cho nghe), देखना (xem) → दिखाना (cho xem/chỉ cho thấy)."},
            {"heading": "Quy luật biến âm khi gắn -आ và chèn -ल-", "body": "1) Âm đầu ngắn giữ nguyên: समझना→समझाना, सुनना→सुनाना, पढ़ना→पढ़ाना.\n2) Âm đầu dài rút ngắn (आ→अ, ई/ए→इ, ऊ/ओ→उ): देखना→दिखाना, सीखना→सिखाना, बोलना→बुलाना (gọi), बैठना→बिठाना.\n3) Gốc 1 âm tiết kết thúc nguyên âm chèn -ल-: खाना→खिलाना (mời/đút ăn), पीना→पिलाना (mời/cho uống), सोना→सुलाना (ru ngủ), रोना→रुलाना (làm khóc), धोना→धुलाना."},
            {"heading": "Cấu trúc Hai tân ngữ với को", "body": "Mọi động từ sai khiến trực tiếp đều thuộc nhóm NE và nhận hai tân ngữ: người tiếp nhận (luôn mang को) và sự vật/nội dung: दादी ने बच्चों को कहानी सुनाई (Bà nội đã kể chuyện cho lũ trẻ nghe — सुनाई chia theo कहानी [f.])."},
        ],
        cultural_note="Trong văn hóa hiếu khách Ấn Độ, chủ nhà hiếm khi nói lạnh lùng 'ăn đi', mà thường dùng động từ sai khiến trực tiếp đầy ấm áp: 'आज हम आपको अपने हाथ का बना खाना खिलाएँगे' (Hôm nay chúng tôi sẽ đãi ngài bữa cơm tự tay nấu).",
        vietnamese_contrast="Tiếng Việt phải dùng từ vựng hoàn toàn khác nhau ('học' vs 'dạy', 'nghe' vs 'kể', 'xem' vs 'cho xem', 'ăn' vs 'mời ăn'). Tiếng Hindi liên kết tất cả thành cặp gia đình hình thái siêu logic giúp nhớ 1 từ suy ra 2–3 từ!",
        pattern_drill={
            "title": "Luyện 4 cặp Sai khiến Trực tiếp Cốt lõi (FSI Lesson 49)",
            "patternHi": "X ने Y को Z दिखाया / सुनाया / समझाया / खिलाया",
            "patternVi": "Bật nhanh động từ gốc → sai khiến trực tiếp kèm tân ngữ को",
            "source": "FSI Hindi Lesson 49 & UT Austin Part 2 §55.1–55.2",
            "slots": [
                ("गाइड ने हमें पूरा किला दिखाया।", "gāiḍ ne hamẽ pūrā kilā dikhāyā.", "Hướng dẫn viên đã dẫn chúng tôi đi xem toàn bộ pháo đài."),
                ("दादाजी ने हमें एक पुरानी कहानी सुनाई।", "dādājī ne hamẽ ek purānī kahānī sunāī.", "Ông nội đã kể cho chúng tôi nghe một câu chuyện cổ."),
                ("मेज़बान ने मेहमानों को गरम चाय पिलाई।", "mezbān ne mehmānõ ko garam cāy pilāī.", "Chủ nhà đã mời các vị khách uống trà nóng."),
                ("माँ ने छोटे बच्चे को लोरी गा कर सुलाया।", "mā̃ ne choṭe bacce ko lorī gā kar sulāyā.", "Người mẹ hát ru cho em bé ngủ."),
            ],
        },
        examples_raw=[
            ("क्या आप मुझे यह नियम फिर से समझाएँगे?", "kyā āp mujhe yah niyam phir se samjhāẽge?", "Ngài có thể giải thích lại cho tôi quy tắc này không?", "आप मुझे (ngài cho tôi) + यह नियम (quy tắc này) + समझाएँगे (sẽ giải thích)"),
            ("दुकानदार ने ग्राहकों को नई साड़ियाँ दिखाईं।", "dukāndār ne grāhakõ ko naī sāṛiyā̃ dikhāī̃.", "Chủ tiệm đã cho khách hàng xem những chiếc sari mới.", "दुकानदार ने (chủ tiệm) + ग्राहकों को (cho khách) + नई साड़ियाँ दिखाईं (cho xem)"),
            ("प्रोफ़ेसर शर्मा विश्वविद्यालय में हिंदी पढ़ाते हैं।", "profesar śarmā viśvavidyālay mẽ hindī paṛhāte haĩ.", "Giáo sư Sharma giảng dạy tiếng Hindi tại trường đại học.", "विश्वविद्यालय में (tại đại học) + हिंदी पढ़ाते हैं (dạy tiếng Hindi)"),
            ("उसने मुझे तबला बजाना सिखाया था।", "usne mujhe tablā bajānā sikhāyā thā.", "Anh ấy đã từng dạy tôi cách chơi trống tabla.", "उसने (anh ấy) + मुझे (cho tôi) + तबला बजाना (chơi tabla) + सिखाया था (đã dạy)"),
            ("चाची ने हमें जयपुर की मशहूर मिठाई खिलाई।", "cācī ne hamẽ jaypur kī maśhūr miṭhāī khilāī.", "Cô đã đãi chúng tôi món bánh ngọt nổi tiếng của Jaipur.", "चाची ने (cô) + हमें (cho chúng tôi) + मिठाई खिलाई (đãi bánh ngọt)"),
            ("डॉक्टर ने मरीज़ को गरम पानी पिलाने को कहा।", "ḍŏkṭar ne marīz ko garam pānī pilāne ko kahā.", "Bác sĩ dặn hãy cho bệnh nhân uống nước ấm.", "मरीज़ को (cho bệnh nhân) + गरम पानी पिलाने को कहा (dặn cho uống nước ấm)"),
        ],
        extra_exercises=[
            {"id": "l37_q1", "type": "mcq", "pedagogySource": "UT Austin §55.2 — -ल- Insertion", "prompt": "Dạng sai khiến trực tiếp của 'पीना' (uống → mời/cho uống) là gì?", "options": ["पीआना", "पिलाना", "पियाना", "पिवना"], "correctAnswer": 1, "explanation": "पीना rút ngắn ई→इ và chèn -ल- tạo thành पिलाना."},
            {"id": "l37_q3", "type": "fill", "pedagogySource": "UT Austin §55.2 — Vowel Shortening", "prompt": "Điền động từ sai khiến trực tiếp của 'देखना' (cho xem): 'कृपया मुझे अपना टिकट ___इए।'", "correctAnswer": "दिखा", "acceptedAnswers": ["दिखा", "दिखाइए"], "explanation": "देखना → दिखाना (rút ए→इ); mệnh lệnh lịch sự là दिखाइए."},
            {"id": "l37_q4", "type": "transform", "pedagogySource": "FSI Lesson 49 — Middle to Direct Causative", "prompt": "Chuyển câu 'छात्र ने कविता सुनी' sang sai khiến trực tiếp với chủ ngữ 'अध्यापक ने':", "sourceSentence": "छात्र ने कविता सुनी।", "sourceRoman": "chātra ne kavitā sunī.", "correctAnswer": "अध्यापक ने छात्र को कविता सुनाई।", "acceptedAnswers": ["अध्यापक ने छात्र को कविता सुनाई।", "अध्यापक ने छात्र को कविता सुनाई"], "explanation": "सुनना → सुनाना; người nghe (छात्र) nhận giới từ को và सुनाई hợp giống với कविता [f.]."},
            {"id": "l37_q6", "type": "mcq", "pedagogySource": "UT Austin §55.1 — पढ़ाना vs. सिखाना", "prompt": "Cặp phân biệt nào sau đây chính xác?", "options": ["पढ़ना (đọc/học sách) → पढ़ाना (giảng dạy); सीखना (học kỹ năng) → सिखाना (chỉ dạy)", "पढ़ना → सिखाना", "सीखना → पढ़ाना", "सुनना → समझना"], "correctAnswer": 0, "explanation": "Mỗi động từ gốc có một dạng sai khiến trực tiếp tương ứng rõ ràng về ngữ âm lẫn ngữ nghĩa."},
            {"id": "l37_q8", "type": "mcq", "pedagogySource": "UT Austin §55.2 — Putting to Sleep", "prompt": "Dạng sai khiến trực tiếp của 'सोना' (ngủ → ru ngủ) là:", "options": ["सोआना", "सुलाना", "सुवाना", "सिलाना"], "correctAnswer": 1, "explanation": "सोना rút ngắn ओ→उ và chèn -ल- thành सुलाना (ru ngủ)."},
        ],
    ))

    lessons.append(make_lesson(
        num=38, phase=10, day_range="Ngày 139–141",
        title="Động từ Sai khiến Gián tiếp (-वाना) & Tác nhân Trung gian (से)",
        hindi_title="द्वितीय प्रेरणार्थक क्रियाएँ (-वाना)",
        summary="Làm chủ tầng Sai khiến Gián tiếp bậc 2 (nhờ/thuê người thứ ba thực hiện: बनवाना, धुलवाना, उठवाना, करवाना, बुलवाना) và quy tắc đánh dấu tác nhân trung gian bằng giới từ से.",
        formula="[Chủ thể yêu cầu] + [Tác nhân trung gian + से] + [Tân ngữ] + V-वाना (nhóm NE)",
        textbook_ref="UT Austin Part 2 §55.3 (tr. 242–245) & Lesson 13 · FSI Lesson 49",
        breakdown=[
            {"label": "Bộ ba 3 tầng hoàn chỉnh", "devanagari": "बनना → बनाना → बनवाना", "roman": "bannā → banānā → banvānā", "note": "Tự hình thành (I) → Tự tay xây/làm (NE) → Thuê/sai người khác xây (NE bậc 2)."},
            {"label": "Nhóm chèn -ल- + वाना", "devanagari": "धुलवाना / दिलवाना / खिलवाना / बुलवाना", "roman": "dhulvānā / dilvānā / khilvānā / bulvānā", "note": "धोना→धुलवाना (đem giặt tiệm), देना→दिलवाना (nhờ trao), बोलना→बुलवाना (cho người đi gọi)."},
            {"label": "Giới từ của Tác nhân", "devanagari": "कुली से सामान उठवाना", "roman": "kulī se sāmān uṭhvānā", "note": "Người thực hiện trực tiếp công việc luôn đi kèm giới từ से (KHÔNG dùng को!)."},
        ],
        challenge={
            "prompt": "Nói 'Hoàng đế Akbar đã cho xây dựng Buland Darwaza' (dùng अकबर ने + बनवाना):",
            "answerHi": "अकबर ने बुलंद दरवाज़ा बनवाया था।",
            "answerRo": "akbar ne buland darvāzā banvāyā thā.",
            "answerVi": "Hoàng đế Akbar đã cho xây dựng Buland Darwaza.",
        },
        concepts=[
            {"heading": "Khi nào PHẢI dùng Sai khiến Gián tiếp (-वाना)?", "body": "Trong tiếng Hindi, nếu bạn nói 'अकबर ने किला बनाया' nghe như chính tay vua Akbar xách gạch đi xây! Vì vua ra lệnh cho thợ xây làm, sử sách và bài đọc *फ़तहपुर सीकरी* (UT Austin Lesson 13) luôn dùng बनवाया था (cho xây dựng). Tương tự, khi đi cắt tóc (बाल कटवाना), may quần áo (कपड़े सिलवाना), giặt tiệm (कपड़े धुलवाना), sửa xe (गाड़ी ठीक करवाना) — bắt buộc dùng -वाना."},
            {"heading": "Tác nhân trung gian đi với से (UT Austin §55.3)", "body": "Người được nhờ/thuê làm trực tiếp đứng trước giới từ से: विदेशी कुलियों से सामान उठवाते हैं (Khách nước ngoài nhờ phu khuân vác mang hành lý); मेम साहब बैरे से धोबी को बुलवाएँगी (Bà chủ sẽ bảo bồi bàn đi gọi thợ giặt — lưu ý: बैरे से là người đi gọi, còn धोबी को là đối tượng được gọi!)."},
            {"heading": "Quy luật biến âm trước -वाना", "body": "Hầu hết động từ lấy gốc đã rút ngắn nguyên âm rồi gắn -वाना: करना→करवाना, लिखना→लिखवाना, पढ़ना→पढ़वाना, काटना→कटवाना, बेचना→बिकवाना, ख़रीदना→ख़रीदवाना, धोना→धुलवाना, भेजना→भिजवाना, दिखाना→दिखवाना."},
        ],
        cultural_note="Trong bài đọc *फ़तहपुर सीकरी* và *आगरा*, gần như mọi công trình kiến trúc vĩ đại của triều đại Mughal đều gắn với động từ बनवाना: 'बुलंद दरवाज़ा अकबर ने बनवाया था', 'ताज महल शाहजहाँ ने बनवाया था' — một chuẩn mực văn hóa và lịch sử không thể thay thế.",
        vietnamese_contrast="Tiếng Việt đặt từ 'nhờ / thuê / cho (xây)' tách rời trước động từ ('nhờ thợ giặt giặt đồ'). Tiếng Hindi nén trọn ý nghĩa đó vào đúng một hậu tố -वाना gắn trực tiếp vào thân động từ (धोबी से कपड़े धुलवाना).",
        pattern_drill={
            "title": "Bộ ba Nội động – Ngoại động – Sai khiến Gián tiếp (UT Austin §55.3)",
            "patternHi": "कपड़े धुले → धोबी ने धोए → मैंने धोबी से धुलवाए",
            "patternVi": "Làm chủ cả 3 tầng tác động và phân biệt से vs. को",
            "source": "UT Austin First Year Hindi Part 2, §55.3 & FSI Lesson 49",
            "slots": [
                ("अकबर ने लोगों से फ़तहपुर सीकरी बसवाया।", "akbar ne logõ se fatehpur sīkrī basvāyā.", "Vua Akbar đã cho dân chúng lập nên kinh đô Fatehpur Sikri."),
                ("मैं हर हफ़्ते धोबी से कपड़े धुलवाता हूँ।", "maĩ har hafte dhobī se kapṛe dhulvātā hū̃.", "Mỗi tuần tôi đều thuê thợ giặt giặt quần áo."),
                ("उन्होंने दरज़ी से नया कुर्ता सिलवाया।", "unhõne darzī se nayā kurtā silvāyā.", "Họ đã đặt thợ may may một chiếc áo kurta mới."),
                ("कृपया अपने दोस्त से यह पत्र भिजवा दीजिए।", "kṛpayā apne dost se yah patra bhijvā dījie.", "Xin hãy nhờ bạn của ngài chuyển gửi bức thư này giúp."),
            ],
        },
        examples_raw=[
            ("बुलंद दरवाज़ा बादशाह अकबर ने बनवाया था।", "buland darvāzā bādśāh akbar ne banvāyā thā.", "Cổng Buland Darwaza được Hoàng đế Akbar cho xây dựng.", "बुलंद दरवाज़ा (cổng Buland) + अकबर ने (vua Akbar) + बनवाया था (đã cho xây)"),
            ("विदेशी यात्री कुलियों से भारी सामान उठवाते हैं।", "videśī yātrī kuliyõ se bhārī sāmān uṭhvāte haĩ.", "Du khách nước ngoài thuê phu khuân vác mang hành lý nặng.", "कुलियों से (nhờ các phu) + भारी सामान (hành lý nặng) + उठवाते हैं (nhờ mang)"),
            ("मैंने कल नाई से अपने बाल कटवाए।", "maĩne kal nāī se apne bāl kaṭvāe.", "Hôm qua tôi đã đi tiệm cho thợ cắt tóc cắt tóc.", "मैंने (tôi) + नाई से (nhờ thợ cắt tóc) + अपने बाल कटवाए (cho cắt tóc)"),
            ("मेम साहब ने बैरे से टैक्सी बुलवाई।", "mem sāhab ne baire se ṭaiksī bulvāī.", "Bà chủ đã bảo người phục vụ gọi giúp một chiếc taxi.", "बैरे से (nhờ bồi bàn) + टैक्सी बुलवाई (cho gọi taxi [f.])"),
            ("कृपया मिस्त्री से यह पंखा ठीक करवा दीजिए।", "kṛpayā mistrī se yah paṅkhā ṭhīk karvā dījie.", "Xin hãy nhờ thợ sửa giúp chiếc quạt này.", "मिस्त्री से (nhờ thợ) + यह पंखा (chiếc quạt này) + ठीक करवा दीजिए (cho sửa)"),
            ("उन्होंने अपने वकील से नया समझौता लिखवाया।", "unhõne apne vakīl se nayā samjhautā likhvāyā.", "Ông ấy đã nhờ luật sư của mình soạn thảo bản thỏa thuận mới.", "अपने वकील से (nhờ luật sư mình) + समझौता लिखवाया (cho viết thỏa thuận)"),
        ],
        extra_exercises=[
            {"id": "l38_q1", "type": "mcq", "pedagogySource": "UT Austin §55.3 — Indirect Causative Agent", "prompt": "Trong câu 'Tôi nhờ thợ giặt giặt quần áo', giới từ nào đứng sau 'धोबी'?", "options": ["धोबी को", "धोबी से", "धोबी में", "धोबी पर"], "correctAnswer": 1, "explanation": "Tác nhân trung gian trực tiếp làm việc trong cấu trúc -वाना luôn đi với से: धोबी से कपड़े धुलवाना."},
            {"id": "l38_q3", "type": "fill", "pedagogySource": "UT Austin §55.3 — Building Causative", "prompt": "Điền động từ sai khiến gián tiếp của 'करना' (nhờ làm): 'मैंने उनसे यह काम ___या।'", "correctAnswer": "करवा", "acceptedAnswers": ["करवा", "करवाया"], "explanation": "करना → करवाना; ở quá khứ giống đực số ít là करवाया."},
            {"id": "l38_q4", "type": "transform", "pedagogySource": "UT Austin §55.3 — Direct to Indirect Causative", "prompt": "Chuyển câu 'दरज़ी ने कोट सिला' (Thợ may đã may áo khoác) sang 'मैंने दरज़ी से...' (Tôi đã đặt thợ may may áo khoác):", "sourceSentence": "दरज़ी ने कोट सिला।", "sourceRoman": "darzī ne koṭ silā.", "correctAnswer": "मैंने दरज़ी से कोट सिलवाया।", "acceptedAnswers": ["मैंने दरज़ी से कोट सिलवाया।", "मैंने दरज़ी से कोट सिलवाया"], "explanation": "Đổi सिला (tự may) thành सिलवाया (đặt may) và gắn से vào दरज़ी."},
            {"id": "l38_q6", "type": "mcq", "pedagogySource": "UT Austin §55.3 — Three-Tier Verb Family", "prompt": "Bộ ba Nội động → Ngoại động → Sai khiến Gián tiếp nào ĐÚNG hoàn toàn?", "options": ["धुलना → धोना → धुलवाना", "धोना → धुलना → धुलवाना", "कटना → कटवाना → काटना", "बनवाना → बनाना → बनना"], "correctAnswer": 0, "explanation": "धुलना (được giặt) → धोना (tự giặt) → धुलवाना (thuê giặt) đi đúng trình tự 3 tầng."},
            {"id": "l38_q8", "type": "mcq", "pedagogySource": "UT Austin Lesson 13 — Historical Accuracy", "prompt": "Vì sao câu 'ताज महल शाहजहाँ ने बनवाया था' tự nhiên hơn 'बनाया था'?", "options": ["Vì Hoàng đế ra lệnh cho kiến trúc sư và thợ thủ công xây dựng (sai khiến gián tiếp)", "Vì ताज महल là giống cái", "Vì là câu giả định", "Vì शाहजहाँ không dùng ने"], "correctAnswer": 0, "explanation": "बनवाना diễn tả chính xác việc người đứng đầu tài trợ và sai khiến nhân công xây dựng công trình."},
        ],
    ))

    lessons.append(make_lesson(
        num=39, phase=10, day_range="Ngày 142–144",
        title="Trợ động từ वाला ('Sắp sửa') & Khung Thời gian से ('Từ') vs. हुए ('Cách đây')",
        hindi_title="सहायक 'वाला' तथा समय-निर्देश ('से' और 'हुए')",
        summary="Vận dụng Nguyên mẫu xiên + वाला/वाली/वाले để diễn tả hành động sắp xảy ra tức thì ('about to', 'gần đến giờ') và phân biệt chặt chẽ से (kéo dài từ...) với हुए / पहले (cách đây...).",
        formula="V-नेवाला / V-नेवाली / V-नेवाले + है/था/होगा | [Khoảng TG] + से (đang tiếp diễn) | [Khoảng TG] + पहले / हुए (đã xảy ra)",
        textbook_ref="UT Austin Part 2 §56–§57 (tr. 258–263)",
        breakdown=[
            {"label": "Sắp sửa xảy ra", "devanagari": "गाड़ी छूटनेवाली है / दो बजनेवाले हैं", "roman": "gāṛī chūṭnevālī hai / do bajnevāle haĩ", "note": "Nguyên mẫu xiên (-ने) + वाला/वाली/वाले hợp giống–số với chủ ngữ."},
            {"label": "Kéo dài từ... (से)", "devanagari": "मैं एक साल से हिंदी पढ़ रहा हूँ", "roman": "maĩ ek sāl se hindī paṛh rahā hū̃", "note": "Tiếng Hindi dùng Hiện tại tiếp diễn (KHÔNG dùng hoàn thành!) đi với से cho việc vẫn còn đang làm."},
            {"label": "Cách đây... (हुए / पहले)", "devanagari": "कुछ देर हुई आया / दो साल हो गए", "roman": "kuch der huī āyā / do sāl ho gae", "note": "Mẫu đặc trưng: [X को V-ए] + [khoảng TG] + हो गए ('đã được X năm kể từ khi...')."},
        ],
        challenge={
            "prompt": "Nói 'Chuyến tàu sắp sửa rời bến rồi!' (dùng गाड़ी + छूटना + वाली है):",
            "answerHi": "गाड़ी छूटनेवाली है!",
            "answerRo": "gāṛī chūṭnevālī hai!",
            "answerVi": "Chuyến tàu sắp sửa rời bến rồi!",
        },
        concepts=[
            {"heading": "Trợ động từ Tương lai gần: V-नेवाला + होना (UT Austin §56)", "body": "Khi gắn वाला/वाली/वाले vào sau nguyên mẫu cách xiên (-ने) và đi kèm trợ động từ होना (है, था, होगा, हो), ta biểu thị sự việc sắp sửa diễn ra ngay lập tức: मैं शिक्षक से बात करनेवाला हूँ (Tôi sắp nói chuyện với thầy giáo), बारिश होनेवाली थी (Lúc đó trời đã sắp mưa rồi). Với đồng hồ: दो बजनेवाले हैं (Sắp 2 giờ rồi)."},
            {"heading": "'Từ khi / Được bao lâu rồi' với से (UT Austin §57.1)", "body": "Khác với tiếng Anh dùng Present Perfect ('have been studying'), tiếng Hindi dùng trực tiếp Hiện tại tiếp diễn (hoặc Quá khứ tiếp diễn) kết hợp với giới từ से: मैं सोमवार से यहाँ काम कर रहा हूँ (Tôi làm việc ở đây từ thứ Hai tới giờ), वह सुबह से इंतज़ार कर रही है (Cô ấy đợi từ sáng tới giờ)."},
            {"heading": "'Cách đây...' với पहले và Cấu trúc हुए / हो गए (UT Austin §57.2)", "body": "Ngoài cách đơn giản 'दो साल पहले' (2 năm trước), tiếng Hindi chuẩn có cấu trúc cực kỳ tinh tế dùng phân từ quá khứ của होना: (1) कुछ देर हुई वह यहाँ आया (Anh ấy mới tới đây cách đây một lát); (2) मुझे भारत आए हुए तीन साल हो गए (Đã được ba năm kể từ khi tôi đến Ấn Độ — chủ thể mang को + động từ ở phân từ quá khứ -ए!)."},
        ],
        cultural_note="Trên sân ga đường sắt Ấn Độ (भारतीय रेल), loa phát thanh luôn thông báo bằng cấu trúc -नेवाली है: 'यात्रीगण कृपया ध्यान दें, दून एक्सप्रेस प्लेटफ़ॉर्म नंबर सात पर आनेवाली है!' (Xin hành khách lưu ý, tàu Doon Express sắp vào sân ga số 7!).",
        vietnamese_contrast="Người Việt rất dễ hiểu cấu trúc से + hiện tại tiếp diễn vì gần gũi với 'tôi đang học từ năm ngoái đến giờ'; điểm cần luyện kỹ nhất là cấu trúc 'मुझे यहाँ आए दो साल हो गए' (dùng को + phân từ quá khứ आए).",
        pattern_drill={
            "title": "Luyện Sắp sửa (-नेवाला) & Khoảng thời gian (से / हो गए) (UT Austin §56–57)",
            "patternHi": "V-नेवाला है | [TG] से रहा हूँ | मुझे [V-ए] [TG] हो गए",
            "patternVi": "Làm chủ 3 mốc thời gian sát thực tế giao tiếp nhất",
            "source": "UT Austin First Year Hindi Part 2, §56–§57",
            "slots": [
                ("जल्दी चलिए, फ़िल्म शुरू होनेवाली है।", "jaldī calie, film śurū honevālī hai.", "Đi nhanh lên nào, bộ phim sắp bắt đầu rồi."),
                ("अब पाँच बजनेवाले हैं, दफ़्तर बंद होगा।", "ab pā̃c bajnevāle haĩ, daftar band hogā.", "Bây giờ sắp 5 giờ rồi, văn phòng sẽ đóng cửa."),
                ("हम तीन महीनों से हिंदी का अभ्यास कर रहे हैं।", "ham tīn mahīnõ se hindī kā abhyās kar rahe haĩ.", "Chúng tôi đã luyện tập tiếng Hindi suốt ba tháng nay."),
                ("उसे दिल्ली पहुँचे दो दिन हो गए हैं।", "use dillī pahũce do din ho gae haĩ.", "Anh ấy đã đến Delhi được hai ngày rồi."),
            ],
        },
        examples_raw=[
            ("मैं अभी प्रोफ़ेसर से मिलनेवाला हूँ।", "maĩ abhī profesar se milnevālā hū̃.", "Ngay bây giờ tôi sắp đi gặp giáo sư.", "मैं अभी (tôi ngay) + प्रोफ़ेसर से (với GS) + मिलनेवाला हूँ (sắp gặp [m.])"),
            ("लगता है कि अभी तेज़ बारिश होनेवाली है।", "lagtā hai ki abhī tez bāriś honevālī hai.", "Có vẻ như ngay lúc này trời sắp đổ mưa to.", "लगता है कि (có vẻ rằng) + तेज़ बारिश होनेवाली है (mưa to sắp xảy ra [f.])"),
            ("मैं पिछले सोमवार से इस पुस्तक को पढ़ रहा हूँ।", "maĩ pichle somvār se is pustak ko paṛh rahā hū̃.", "Tôi đã đọc quyển sách này từ thứ Hai tuần trước đến giờ.", "पिछले सोमवार से (từ thứ Hai trước) + पढ़ रहा हूँ (đang đọc)"),
            ("आदमी को हिंदुस्तान में पहुँचे दो साल हो गए।", "ādmī ko hindustān mẽ pahũce do sāl ho gae.", "Người đàn ông đó đã tới Ấn Độ được hai năm rồi.", "आदमी को (người đàn ông [को]) + पहुँचे (đã tới [-ए]) + दो साल हो गए (được 2 năm)"),
            ("अभी कुछ ही देर हुई वह दफ़्तर से निकला।", "abhī kuch hī der huī vah daftar se niklā.", "Anh ấy mới rời văn phòng cách đây chỉ một lát thôi.", "कुछ ही देर हुई (mới một lát [f.]) + वह दफ़्तर से निकला (anh ấy rời VP)"),
            ("क्या रेलगाड़ी प्लेटफ़ॉर्म पर आनेवाली थी?", "kyā relgāṛī pleṭfŏrm par ānevālī thī?", "Lúc đó chuyến tàu đã sắp vào sân ga rồi phải không?", "रेलगाड़ी (tàu [f.]) + आनेवाली थी (đã sắp đến)"),
        ],
        extra_exercises=[
            {"id": "l39_q1", "type": "mcq", "pedagogySource": "UT Austin §56 — Auxiliary वाला Agreement", "prompt": "Chọn đúng dạng cho câu 'Bây giờ sắp 8 giờ rồi':", "options": ["अब आठ बजनेवाला है।", "अब आठ बजनेवाले हैं।", "अब आठ बजनेवाली है।", "अब आठ बजता वाला है।"], "correctAnswer": 1, "explanation": "Từ 2 giờ trở lên là số nhiều giống đực nên phải chia बजनेवाले हैं."},
            {"id": "l39_q3", "type": "fill", "pedagogySource": "UT Austin §57.1 — Duration Since", "prompt": "Điền giới từ chỉ mốc thời gian bắt đầu: 'वह सुबह आठ बजे ___ पढ़ाई कर रही है।'", "correctAnswer": "से", "acceptedAnswers": ["से"], "explanation": "Dùng giới từ से kết hợp hiện tại tiếp diễn cho hành động kéo dài đến hiện tại."},
            {"id": "l39_q4", "type": "transform", "pedagogySource": "UT Austin §56 — About To", "prompt": "Chuyển 'अतिथि आएँगे' sang sắc thái 'Các vị khách sắp đến ngay rồi' (dùng आनेवाले हैं):", "sourceSentence": "अतिथि आएँगे।", "sourceRoman": "atithi āẽge.", "correctAnswer": "अतिथि आनेवाले हैं।", "acceptedAnswers": ["अतिथि आनेवाले हैं।", "अतिथि आनेवाले हैं"], "explanation": "Nguyên mẫu xiên आने + वाले + हैं (số nhiều) biểu thị 'sắp sửa đến'."},
            {"id": "l39_q6", "type": "mcq", "pedagogySource": "UT Austin §57.2 — Elapsed Time", "prompt": "Cấu trúc chuẩn cho 'Tôi đã rời quê hương được 5 năm rồi' là:", "options": ["मुझे गाँव छोड़े पाँच साल हो गए।", "मैंने गाँव छोड़ा पाँच साल हुए।", "मैं गाँव छोड़ने पाँच साल हो गया।", "मुझसे गाँव छोड़े पाँच साल हैं।"], "correctAnswer": 0, "explanation": "Chủ thể dùng को (मुझे) + phân từ quá khứ đuôi -ए (छोड़े) + khoảng thời gian + हो गए."},
            {"id": "l39_q8", "type": "mcq", "pedagogySource": "UT Austin §56 — Past Imminence", "prompt": "Câu 'मैं घर से निकलनेवाला था कि फ़ोन आ गया' có nghĩa là gì?", "options": ["Tôi vừa định/sắp bước ra khỏi nhà thì có điện thoại gọi tới", "Tôi đã ra khỏi nhà từ lâu rồi", "Tôi không muốn ra khỏi nhà", "Tôi thường xuyên gọi điện ở nhà"], "correctAnswer": 0, "explanation": "V-नेवाला था diễn tả một hành động đã ở ngay sát ngưỡng xảy ra trong quá khứ."},
        ],
    ))

    lessons.append(make_lesson(
        num=40, phase=10, day_range="Ngày 145–147",
        title="Đối lập होना Tĩnh (Stative) vs. Động (Non-Stative) & Chân lý Khái quát (होता है)",
        hindi_title="स्थितिवाचक और घटनावाचक 'होना'",
        summary="Phân biệt tinh tế giữa होना tĩnh (là/đang ở trạng thái: था / है), होना động (trở nên/xảy ra: हुआ / हो गया / हो रहा है) và chân lý khái quát không đổi (होता है / होती है).",
        formula="Trạng thái: X था (đã từng là) ≠ Quá trình/Biến đổi: X हुआ / हो गया (đã trở nên/xảy ra) | Chân lý: X होता है",
        textbook_ref="UT Austin Part 2 §58 (tr. 264–270)",
        breakdown=[
            {"label": "Tĩnh (था) vs. Động (हुआ)", "devanagari": "खाना तैयार था ≠ खाना तैयार हुआ", "roman": "khānā taiyār thā ≠ khānā taiyār huā", "note": "था = đã sẵn sàng từ trước đó; हुआ = vừa hoàn tất quá trình chuyển sang sẵn sàng."},
            {"label": "Nhận thức: मालूम था vs. मालूम हुआ", "devanagari": "मुझे पता था ≠ मुझे पता चला / मालूम हुआ", "roman": "mujhe patā thā ≠ mujhe mālūm huā", "note": "मालूम था = tôi đã biết sẵn; मालूम हुआ = tôi vừa mới phát hiện / biết ra."},
            {"label": "Chân lý Khái quát (होता है)", "devanagari": "रेगिस्तान में पानी की कमी होती है", "roman": "registān mẽ pānī kī kamī hotī hai", "note": "Khác với है (ngay lúc này), होता है/होती है khẳng định quy luật phổ quát đúng mọi lúc!"},
        ],
        challenge={
            "prompt": "Nói 'Nghe tin đó, tôi đã cảm thấy rất buồn' (dùng मुझे + बहुत दुख + हुआ):",
            "answerHi": "वह ख़बर सुन कर मुझे बहुत दुख हुआ।",
            "answerRo": "vah khabar sun kar mujhe bahut dukh huā.",
            "answerVi": "Nghe tin đó, tôi đã cảm thấy rất buồn.",
        },
        concepts=[
            {"heading": "Sự khác biệt sống còn giữa था và हुआ (UT Austin §58.1)", "body": "Người học sơ cấp hay nhầm quá khứ của होना chỉ có था. Thực tế, था chỉ mô tả TRẠNG THÁI TĨNH sẵn có trong quá khứ (रोटी बासी थी — bánh mì lúc đó vốn đã cũ; मुझे उसका नाम मालूम था — tôi đã biết tên anh ta sẵn). Ngược lại, हुआ / हो गया diễn tả SỰ BIẾN ĐỔI hoặc SỰ KIỆN XẢY RA (रोटी बासी हो गई — bánh mì đã trở nên cũ; मुझे उसका नाम मालूम हुआ — tôi vừa biết được tên anh ta; कल बैठक हुई — hôm qua có một cuộc họp diễn ra)."},
            {"heading": "Chân lý phổ quát & Thuộc tính bản chất: होता है (UT Austin §58.2)", "body": "Khi so sánh 'यह केला पीला है' (Quả chuối NÀY màu vàng) với 'पके केले पीले होते हैं' (Chuối chín thì vốn dĩ màu vàng), ta thấy ngay vai trò của होता है/होती है/होते हैं: dùng để diễn tả bản chất tự nhiên, tập quán vùng miền, hoặc định nghĩa khoa học."},
            {"heading": "Kết hợp với tính từ cảm xúc (खुशी हुई / दुख हुआ / अफ़सोस हुआ)", "body": "Để nói 'Tôi rất vui khi gặp ngài', tiếng Hindi luôn dùng quá khứ ĐỘNG của होना với chủ ngữ को: आपसे मिल कर मुझे बहुत ख़ुशी हुई (không nói '*ख़ुशी थी'!). Tương tự: मुझे यह सुन कर बहुत अफ़सोस हुआ (Tôi lấy làm tiếc khi nghe điều này)."},
        ],
        cultural_note="Câu giao tiếp vàng khi mới làm quen ở Ấn Độ — 'आपसे मिल कर बहुत ख़ुशी हुई' — chính là ứng dụng kinh điển của động từ होना động (हुई, chia theo ख़ुशी giống cái) để diễn tả cảm xúc niềm vui nảy sinh ngay tại khoảnh khắc gặp gỡ.",
        vietnamese_contrast="Tiếng Việt thường dùng chung chữ 'là / có / bị' cho cả trạng thái lẫn biến cố. Phân biệt rạch ròi giữa है vs. होता है và था vs. हुआ giúp câu tiếng Hindi của bạn đạt độ chính xác học thuật rõ rệt.",
        pattern_drill={
            "title": "Đối chiếu Tĩnh (है / था) vs. Động (हुआ) vs. Chân lý (होता है) (UT Austin §58)",
            "patternHi": "है (hiện tại) ≠ होता है (chân lý) | था (trạng thái) ≠ हुआ (sự kiện/biến đổi)",
            "patternVi": "Chọn đúng dạng होना theo sắc thái tình huống",
            "source": "UT Austin First Year Hindi Part 2, §58",
            "slots": [
                ("पके हुए आम मीठे होते हैं।", "pake hue ām mīṭhe hote haĩ.", "Xoài chín thì vốn dĩ ngọt (chân lý chung)."),
                ("आज बहुत तेज़ बारिश हुई।", "āj bahut tez bāriś huī.", "Hôm nay đã xảy ra một trận mưa rất lớn (sự kiện)."),
                ("आपसे मिल कर मुझे बहुत ख़ुशी हुई।", "āpse mil kar mujhe bahut khuśī huī.", "Gặp được ngài tôi cảm thấy rất vui (cảm xúc nảy sinh)."),
                ("लखनऊ में गर्मियों में बहुत गर्मी होती है।", "lakhnaū mẽ garmiyõ mẽ bahut garmī hotī hai.", "Ở Lucknow vào mùa hè thường rất nóng (quy luật khí hậu)."),
            ],
        },
        examples_raw=[
            ("राजस्थान के रेगिस्तान में पानी की कमी होती है।", "rājasthān ke registān mẽ pānī kī kamī hotī hai.", "Ở sa mạc Rajasthan luôn có sự thiếu hụt nước.", "रेगिस्तान में (ở sa mạc) + पानी की कमी (thiếu nước [f.]) + होती है (luôn có [chân lý])"),
            ("फ़तहपुर सीकरी में बाद में पानी की कमी हो गई।", "fatehpur sīkrī mẽ bād mẽ pānī kī kamī ho gaī.", "Về sau ở Fatehpur Sikri đã phát sinh tình trạng thiếu nước.", "बाद में (về sau) + पानी की कमी हो गई (đã xảy ra thiếu nước [biến cố])"),
            ("पहले मुझे इस नियम का कारण मालूम नहीं था।", "pahle mujhe is niyam kā kāraṇ mālūm nahī̃ thā.", "Trước đây tôi vốn không biết lý do của quy tắc này.", "पहले (trước đây) + मालूम नहीं था (vốn không biết [trạng thái tĩnh])"),
            ("कल व्याख्यान सुन कर मुझे असली कारण मालूम हुआ।", "kal vyākhyān sun kar mujhe aslī kāraṇ mālūm huā.", "Hôm qua nghe bài giảng xong tôi mới biết được nguyên nhân thật sự.", "व्याख्यान सुन कर (nghe bài giảng xong) + मालूम हुआ (mới biết ra [động])"),
            ("यह आम आज बहुत मीठा है।", "yah ām āj bahut mīṭhā hai.", "Quả xoài này hôm nay rất ngọt (chỉ riêng quả này lúc này).", "यह आम (quả xoài này) + बहुत मीठा है (đang rất ngọt)"),
            ("रविवार को बाज़ार में बहुत भीड़ होती है।", "ravivār ko bāzār mẽ bahut bhīṛ hotī hai.", "Vào ngày Chủ nhật, ở chợ thường rất đông người.", "रविवार को (vào Chủ nhật) + बहुत भीड़ होती है (thường rất đông [f.])"),
        ],
        extra_exercises=[
            {"id": "l40_q1", "type": "mcq", "pedagogySource": "UT Austin §58.2 — General Truth", "prompt": "Chọn câu đúng diễn đạt chân lý khoa học 'Nước biển thì mặn (खारा)':", "options": ["समुद्र का पानी खारा है।", "समुद्र का पानी खारा होता है।", "समुद्र का पानी खारा हुआ।", "समुद्र का पानी खारा हो रहा है।"], "correctAnswer": 1, "explanation": "Đặc tính tự nhiên đúng mọi lúc mọi nơi dùng होता है (खारा होता है)."},
            {"id": "l40_q3", "type": "fill", "pedagogySource": "UT Austin §58.1 — Event Past", "prompt": "Điền quá khứ động của होना (giống cái số ít) cho câu 'Hôm qua hội nghị (सभा [f.]) đã diễn ra': 'कल शाम एक बड़ी सभा ___।'", "correctAnswer": "हुई", "acceptedAnswers": ["हुई"], "explanation": "Sự kiện xảy ra (diễn ra) dùng हुआ/हुई; सभा là danh từ giống cái nên chọn हुई."},
            {"id": "l40_q4", "type": "transform", "pedagogySource": "UT Austin §58.1 — Stative to Change of State", "prompt": "Chuyển câu trạng thái 'मौसम ठंडा था' (Trời lúc đó lạnh) sang biến đổi 'Trời đã trở nên lạnh':", "sourceSentence": "मौसम ठंडा था।", "sourceRoman": "mausam ṭhaṇḍā thā.", "correctAnswer": "मौसम ठंडा हो गया।", "acceptedAnswers": ["मौसम ठंडा हो गया।", "मौसम ठंडा हो गया", "मौसम ठंडा हुआ।", "मौसम ठंडा हुआ"], "explanation": "Đổi था (tĩnh) sang हो गया hoặc हुआ (chuyển biến trạng thái)."},
            {"id": "l40_q6", "type": "mcq", "pedagogySource": "UT Austin §58.1 — मालूम था vs. मालूम हुआ", "prompt": "Sự khác nhau giữa 'मुझे उसका पता मालूम था' và 'मुझे उसका पता मालूम हुआ' là:", "options": ["Câu 1: tôi đã biết sẵn địa chỉ; Câu 2: tôi vừa tìm ra/mới biết địa chỉ", "Câu 1 là tương lai, câu 2 là quá khứ", "Câu 1 sai giới từ", "Hai câu hoàn toàn giống nhau"], "correctAnswer": 0, "explanation": "मालूम था diễn tả trạng thái kiến thức sẵn có; मालूम हुआ diễn tả khoảnh khắc tiếp nhận thông tin mới."},
            {"id": "l40_q8", "type": "mcq", "pedagogySource": "UT Austin §58 — Politeness Formula", "prompt": "Câu chúc mừng/chào hỏi chuẩn mực 'Rất vui được gặp ngài' là:", "options": ["आपसे मिल कर बहुत ख़ुशी थी।", "आपसे मिल कर बहुत ख़ुशी हुई।", "आपसे मिल कर बहुत ख़ुशी हुआ।", "आपसे मिल कर बहुत ख़ुशी होती थी।"], "correctAnswer": 1, "explanation": "ख़ुशी là danh từ giống cái, và niềm vui mới phát sinh ngay khi gặp nên dùng हुई."},
        ],
    ))

    # =========================================================================
    # PHASE XI (Days 151-165): Relative Clauses, Passive, Inability, Iterative & Continuous
    # =========================================================================
    lessons.append(make_lesson(
        num=41, phase=11, day_range="Ngày 151–153",
        title="Mệnh đề Quan hệ Nâng cao (जो / जिस / जिन / जिसे / जिन्होंने) & Rút gọn -नेवाला",
        hindi_title="संबंधवाचक उपवाक्य और '-नेवाला' संक्षेपण",
        summary="Nắm trọn hệ biến cách đại từ quan hệ जो (जिस, जिन, जिसे, जिन्हें, जिसने, जिन्होंने), nghệ thuật đảo mệnh đề quan hệ lên trước và rút gọn mệnh đề quan hệ thành định ngữ -नेवाला.",
        formula="जो [trực] | जिस / जिन [+ PP] | जिसने / जिन्होंने [+ ने] | जो ... करता है → ... करनेवाला [N]",
        textbook_ref="UT Austin Part 2 §59 (tr. 271–274)",
        breakdown=[
            {"label": "Hệ biến cách của जो", "devanagari": "जो → जिस (ít) / जिन (nhiều) | जिसने / जिन्होंने", "roman": "jo → jis / jin | jisne / jinhõne", "note": "Tương xứng hoàn toàn với cặp वह → उस / उन và उसने / उन्होंने!"},
            {"label": "Đặt trước & Hồi chỉ", "devanagari": "फ़र्श पर जो निशान हैं, उन्हें अकबर ने बनवाया था", "roman": "farś par jo niśān haĩ, unhẽ akbar ne banvāyā thā", "note": "Đặt mệnh đề जो lên đầu, mệnh đề chính gọi lại bằng वह / उसे / उन्हें."},
            {"label": "Rút gọn sang -नेवाला", "devanagari": "जो धोबी होटल में काम करते हैं → होटल में काम करनेवाले धोबी", "roman": "hoṭal mẽ kām karnevāle dhobī", "note": "Văn phong báo chí và học thuật rút gọn mệnh đề जो bằng định ngữ -नेवाला đặt trước danh từ."},
        ],
        challenge={
            "prompt": "Rút gọn cụm 'जो छात्र हिंदी सीखते हैं' (những sinh viên học tiếng Hindi) bằng -नेवाले:",
            "answerHi": "हिंदी सीखनेवाले छात्र",
            "answerRo": "hindī sīkhnevāle chātra",
            "answerVi": "Những sinh viên học tiếng Hindi.",
        },
        concepts=[
            {"heading": "Bảng biến cách trọn vẹn của Đại từ Quan hệ जो (UT Austin §59)", "body": "Số ít: trực cách जो, cách xiên जिस (जिसको/जिसे, जिससे, जिसमें, जिसका), tác cách जिसने. Số nhiều (hoặc kính trọng): trực cách जो, cách xiên जिन (जिनको/जिन्हें, जिनसे, जिनमें, जिनका), tác cách जिन्होंने. Chỉ cần ghép nhớ song song với वह/उस/उन/उन्होंने là không bao giờ nhầm lẫn."},
            {"heading": "Vị trí Đứng trước Danh từ & Thay thế Hồi chỉ", "body": "Khác với tiếng Việt/Anh hay nhồi mệnh đề quan hệ ngay giữa câu, tiếng Hindi chuẩn thích đẩy mệnh đề जो lên đầu và đặt đại từ hồi chỉ (वह, उसे, उन्हें, वे) ở mệnh đề chính: जिस कमरे में हम ठहरे थे, वह बहुत हवादार था (Căn phòng mà chúng tôi nghỉ lại ấy rất thoáng mát)."},
            {"heading": "Kỹ thuật Rút gọn sang Định ngữ -नेवाला (UT Austin §59)", "body": "Bất kỳ mệnh đề quan hệ chủ động nào ở hiện tại/tương lai đều có thể nén gọn thành cụm tính từ đứng trước danh từ bằng -नेवाला/वाली/वाले: अशोका होटल में काम करनेवाले धोबियों को बहुत तनख़्वाह मिलती है (Những người thợ giặt làm việc ở khách sạn Ashoka nhận lương rất cao)."},
        ],
        cultural_note="Trong bài đọc *फ़तहपुर सीकरी* (UT Austin Lesson 13), câu hướng dẫn kinh điển 'फ़र्श पर जो निशान हैं, उन्हें अकबर ने पच्चीसी खेलने के लिए बनवाए थे' là mẫu câu hoàn mỹ kết hợp mệnh đề quan hệ đặt trước, đại từ hồi chỉ उन्हें và động từ sai khiến gián tiếp बनवाए थे.",
        vietnamese_contrast="Tiếng Việt đặt mệnh đề quan hệ phía sau danh từ ('người đàn ông mà tôi đã gặp hôm qua'). Tiếng Hindi đẩy cả mệnh đề có जिस lên trước danh từ hoặc kéo ra đầu câu, rồi dùng đại từ वह/उसे chốt lại ở vế sau.",
        pattern_drill={
            "title": "Luyện Hệ biến cách जो & Nén câu -नेवाला (UT Austin §59)",
            "patternHi": "जिसने... उसने | जिन्हें... उन्हें | [Cụm] करनेवाला [N]",
            "patternVi": "Vận hành trơn tru cả hai kiểu câu phức B1",
            "source": "UT Austin First Year Hindi Part 2, §59",
            "slots": [
                ("जिसने यह किताब लिखी है, वे मेरे गुरु हैं।", "jisne yah kitāb likhī hai, ve mere guru haĩ.", "Người đã viết quyển sách này chính là thầy tôi."),
                ("जिन लोगों ने मदद की, उन्हें धन्यवाद।", "jin logõ ne madad kī, unhẽ dhanyavād.", "Xin cảm ơn những người đã giúp đỡ."),
                ("दिल्ली जानेवाली गाड़ी प्लेटफ़ॉर्म दो पर खड़ी है।", "dillī jānevālī gāṛī pleṭfŏrm do par khaṛī hai.", "Chuyến tàu đi Delhi đang đỗ ở sân ga số hai."),
                ("जिस शहर की बात आप कर रहे हैं, वह राजस्थान में है।", "jis śahar kī bāt āp kar rahe haĩ, vah rājasthān mẽ hai.", "Thành phố mà ngài đang nhắc tới nằm ở Rajasthan."),
            ],
        },
        examples_raw=[
            ("फ़र्श पर जो निशान हैं, उन्हें अकबर ने बनवाया था।", "farś par jo niśān haĩ, unhẽ akbar ne banvāyā thā.", "Những ô kẻ trên sàn là do Hoàng đế Akbar cho khắc nên.", "फ़र्श पर जो निशान हैं (những dấu trên sàn) + उन्हें (chúng [hồi chỉ]) + बनवाया था"),
            ("जिन्होंने यह पुल बनाया, वे बड़े इंजीनियर थे।", "jinhõne yah pul banāyā, ve baṛe iñjīniyar the.", "Những người đã xây cây cầu này là các kỹ sư tài ba.", "जिन्होंने (những người đã [số nhiều+ने]) + वे बड़े इंजीनियर थे (họ là kỹ sư lớn)"),
            ("जिसे आप ढूँढ रहे हैं, वह पुस्तकालय में बैठा है।", "jise āp ḍhū̃ḍh rahe haĩ, vah pustakālay mẽ baiṭhā hai.", "Người mà ngài đang tìm kiếm đang ngồi trong thư viện.", "जिसे (người mà [= जिसको]) + वह पुस्तकालय में बैठा है (anh ấy đang ngồi ở thư viện)"),
            ("अशोका होटल में काम करनेवाले कर्मचारी बहुत विनम्र हैं।", "aśokā hoṭal mẽ kām karnevāle karmacārī bahut vinamra haĩ.", "Các nhân viên làm việc ở khách sạn Ashoka rất lịch sự.", "काम करनेवाले (làm việc [-नेवाले]) + कर्मचारी (nhân viên) + बहुत विनम्र हैं"),
            ("जिस दुकान से मैंने ये जूते ख़रीदे, वह बंद हो गई।", "jis dukān se maĩne ye jūte kharīde, vah band ho gaī.", "Cửa hàng mà tôi mua đôi giày này đã đóng cửa rồi.", "जिस दुकान से (từ cửa hàng mà) + वह बंद हो गई (nó đã đóng cửa)"),
            ("सुबह जल्दी उठनेवाले लोग अधिक स्वस्थ रहते हैं।", "subah jaldī uṭhnevāle log adhik svasth rahte haĩ.", "Những người dậy sớm vào buổi sáng thường khỏe mạnh hơn.", "सुबह जल्दी उठनेवाले (dậy sớm) + लोग (mọi người) + स्वस्थ रहते हैं (sống khỏe)"),
        ],
        extra_exercises=[
            {"id": "l41_q1", "type": "mcq", "pedagogySource": "UT Austin §59 — Ergative Plural Relative", "prompt": "Dạng tác cách số nhiều / kính trọng của đại từ quan hệ 'जो' (+ ने) là gì?", "options": ["जिसने", "जिन्होंने", "जोने", "जिनको"], "correctAnswer": 1, "explanation": "जो số nhiều + ने hợp thành जिन्होंने (tương tự वे + ने → उन्होंने)."},
            {"id": "l41_q3", "type": "fill", "pedagogySource": "UT Austin §59 — Oblique Relative", "prompt": "Điền đại từ quan hệ cách xiên số ít trước में: '___ घर में वे रहते हैं, वह बहुत बड़ा है।'", "correctAnswer": "जिस", "acceptedAnswers": ["जिस"], "explanation": "Trước danh từ ở cách xiên (घर में), जो đổi thành जिस (số ít)."},
            {"id": "l41_q4", "type": "transform", "pedagogySource": "UT Austin §59 — Participial Reduction", "prompt": "Rút gọn mệnh đề 'जो गाड़ी जयपुर जाती है' thành cụm định ngữ dùng -नेवाली:", "sourceSentence": "जो गाड़ी जयपुर जाती है", "sourceRoman": "jo gāṛī jaypur jātī hai", "correctAnswer": "जयपुर जानेवाली गाड़ी", "acceptedAnswers": ["जयपुर जानेवाली गाड़ी"], "explanation": "Đẩy động từ sang nguyên mẫu xiên + वाली hợp giống cái với गाड़ी: जयपुर जानेवाली गाड़ी."},
            {"id": "l41_q6", "type": "mcq", "pedagogySource": "UT Austin §59 — Contracted Forms", "prompt": "Cặp viết gọn chuẩn tương đương với 'जिसको' và 'जिनको' là:", "options": ["जिसे và जिन्हें", "जिसने và जिन्होंने", "जिसमें và जिनमें", "जिसका và जिनका"], "correctAnswer": 0, "explanation": "जिसको = जिसे; जिनको = जिन्हें (hoàn toàn tương tự उसको = उसे, उनको = उन्हें)."},
            {"id": "l41_q8", "type": "mcq", "pedagogySource": "UT Austin §59 — Correlative Match", "prompt": "Trong câu 'जिन छात्रों ने अच्छा लिखा, ___ पुरस्कार मिला', đại từ hồi chỉ nào điền vào chỗ trống?", "options": ["उसे", "उन्हें", "उसने", "वह"], "correctAnswer": 1, "explanation": "Chủ ngữ ở vế đầu là số nhiều (जिन छात्रों) và मिलना đòi hỏi chủ thể mang को → उन्हें (उनको)."},
        ],
    ))

    lessons.append(make_lesson(
        num=42, phase=11, day_range="Ngày 154–156",
        title="Thể Bị động (कर्मवाच्य: Phân từ Quá khứ + जाना & Tác nhân के द्वारा)",
        hindi_title="कर्मवाच्य और औपचारिक शैली",
        summary="Xây dựng Thể Bị động ở mọi thì và thức (बोला जाता है, खोला गया, बनाई जाएँगी, खा ली जाएँगी), ngoại lệ जाया गया, quy tắc khóa को và cách nêu tác nhân trang trọng bằng के द्वारा.",
        formula="[Đối tượng] + [Phân từ quá khứ] + जाना (chia mọi thì) | Tác nhân trang trọng: [X] के द्वारा",
        textbook_ref="UT Austin Part 2 §60.1–60.2 (tr. 286–294) · FSI Lesson 50",
        breakdown=[
            {"label": "Công thức Bị động", "devanagari": "हिंदी बोली जाती है / दरवाज़ा खोला गया", "roman": "hindī bolī jātī hai / darvāzā kholā gayā", "note": "Cả phân từ quá khứ lẫn trợ động từ जाना đều hợp giống–số với đối tượng chịu tác động."},
            {"label": "Luật khóa को (Bất biến)", "devanagari": "मेम साहब को बुलाया गया / मेहमानों को भेजा जाएगा", "roman": "mem sāhab ko bulāyā gayā", "note": "Khi đối tượng (thường là người) mang को, cả cụm bị động khóa ở nam số ít (बुलाया गया)."},
            {"label": "Tác nhân trang trọng", "devanagari": "प्रधानमंत्री के द्वारा प्रस्ताव स्वीकार किया गया", "roman": "pradhānmantrī ke dvārā prastāv svīkār kiyā gayā", "note": "Báo chí và văn bản hành chính nêu tác nhân bằng के द्वारा (KHÔNG dùng से cho bị động khẳng định!)."},
        ],
        challenge={
            "prompt": "Nói 'Vào dịp lễ Eid, những chiếc xích đu được dựng lên' (dùng ईद के समय + झूले + लगाना ở bị động hiện tại):",
            "answerHi": "ईद के समय झूले लगाए जाते हैं।",
            "answerRo": "īd ke samay jhūle lagāe jāte haĩ.",
            "answerVi": "Vào dịp lễ Eid, những chiếc xích đu được dựng lên.",
        },
        concepts=[
            {"heading": "Cấu tạo Thể Bị động chuẩn mực (UT Austin §60.1)", "body": "Lấy PHÂN TỪ QUÁ KHỨ của động từ chính ghép với trợ động từ जाना chia ở bất kỳ thì/thức nào: Hiện tại (यहाँ हिंदी बोली जाती है — Ở đây tiếng Hindi được nói), Tiếp diễn (नया पुल बनाया जा रहा है — Cây cầu mới đang được xây), Quá khứ (कमरा साफ़ किया गया — Căn phòng đã được dọn), Tương lai (कुरसियाँ बनाई जाएँगी — Những chiếc ghế sẽ được làm), Giả định (ताकि काम पूरा किया जाए)."},
            {"heading": "Ngoại lệ जाया của जाना & Kết hợp với Động từ ghép / सकना", "body": "Trong thể bị động (và thể tái diễn), phân từ quá khứ của bản thân động từ जाना là जाया (KHÔNG phải गया!): वहाँ नहीं जाया जा सकता (Không thể đi tới đó được). Bị động cũng kết hợp mượt mà với sắc thái लेना/देना (सब सब्ज़ियाँ खा ली जाएँगी) và सकना (यह फ़िल्म देखी जा सकती है)."},
            {"heading": "Quy tắc Khóa को & Tác nhân के द्वारा (UT Austin §60.2)", "body": "Trong đa số câu bị động đời sống, tiếng Hindi LƯỢC BỎ tác nhân. Chỉ khi viết báo chí/hành chính cần nêu rõ cơ quan hay nhân vật thực hiện mới thêm '[Tác nhân] के द्वारा': सरकार के द्वारा नई योजना घोषित की गई (Chính phủ đã công bố kế hoạch mới). Nếu đối tượng mang को (người), động từ khóa ở nam số ít: छात्रों को सूचित किया गया."},
        ],
        cultural_note="Trong bài đọc *लखनऊ और ईद* (UT Austin Lesson 14), thể bị động hiện tại mô tả phong tục văn hóa cực tự nhiên: 'यह ईद मिलना कहा जाता है' (Nghi thức ôm nhau này được gọi là Eid Milna) và 'ईद के समय झूले लगाए जाते हैं' (Vào dịp Eid người ta dựng xích đu).",
        vietnamese_contrast="Người Việt hay dịch 'được/bị' trong tiếng Việt theo lối 'bởi' (से). Hãy nhớ: bị động KHẲNG ĐỊNH trong tiếng Hindi dùng के द्वारा (rất trang trọng) hoặc bỏ tác nhân; còn से chỉ dành cho mẫu Bất lực phủ định ở Bài 43!",
        pattern_drill={
            "title": "Biến đổi Thể Bị động qua 4 Thì (FSI Lesson 50)",
            "patternHi": "किया जाता है · किया जा रहा है · किया गया · किया जाएगा",
            "patternVi": "Chia thành thạo trợ động từ जाना ở mọi mốc thời gian",
            "source": "FSI Hindi Lesson 50 & UT Austin Part 2 §60",
            "slots": [
                ("भारत में अनेक भाषाएँ बोली जाती हैं।", "bhārat mẽ anek bhāṣāẽ bolī jātī haĩ.", "Ở Ấn Độ có rất nhiều ngôn ngữ được sử dụng."),
                ("शहर में नई मेट्रो लाइन बनाई जा रही है।", "śahar mẽ naī meṭro lāin banāī jā rahī hai.", "Một tuyến tàu điện ngầm mới đang được xây trong thành phố."),
                ("सभी यात्रियों को समय पर सूचित किया गया।", "sabhī yātriyõ ko samay par sūcit kiyā gayā.", "Toàn bộ hành khách đã được thông báo kịp thời."),
                ("कल इस विषय पर अंतिम निर्णय लिया जाएगा।", "kal is viṣay par antim nirṇay liyā jāegā.", "Ngày mai quyết định cuối cùng về vấn đề này sẽ được đưa ra."),
            ],
        },
        examples_raw=[
            ("उत्तर भारत में हिंदी के साथ-साथ उर्दू भी बोली जाती है।", "uttar bhārat mẽ hindī ke sāth-sāth urdū bhī bolī jātī hai.", "Ở miền Bắc Ấn Độ, tiếng Urdu cũng được nói song song với tiếng Hindi.", "हिंदी के साथ-साथ (cùng với Hindi) + उर्दू भी बोली जाती है (Urdu cũng được nói [f.])"),
            ("लखनऊ में नमाज़ के बाद गले मिलना 'ईद मिलना' कहा जाता है।", "lakhnaū mẽ namāz ke bād gale milnā 'īd milnā' kahā jātā hai.", "Ở Lucknow, việc ôm nhau sau lễ cầu nguyện được gọi là 'Eid Milna'.", "गले मिलना (ôm nhau) + 'ईद मिलना' कहा जाता है (được gọi là Eid Milna)"),
            ("प्रधानमंत्री के द्वारा यह प्रस्ताव स्वीकार किया गया।", "pradhānmantrī ke dvārā yah prastāv svīkār kiyā gayā.", "Đề xuất này đã được Thủ tướng chấp thuận.", "प्रधानमंत्री के द्वारा (bởi Thủ tướng) + प्रस्ताव स्वीकार किया गया (đề xuất được duyệt)"),
            ("आगंतुकों को मुख्य द्वार पर बुलाया गया था।", "āgantukõ ko mukhya dvār par bulāyā gayā thā.", "Các vị khách đã được mời tới cổng chính (khóa nam số ít vì को).", "आगंतुकों को (các vị khách [को]) + बुलाया गया था (được mời [m.sg.])"),
            ("यह कठिन समस्या बातचीत से सुलझाई जा सकती है।", "yah kaṭhin samasyā bātcīt se suljhāī jā saktī hai.", "Vấn đề hóc búa này có thể được giải quyết bằng đối thoại.", "यह कठिन समस्या (vấn đề khó [f.]) + सुलझाई जा सकती है (có thể được gỡ rối)"),
            ("अतिथियों के आने से पहले सब कमरे सजा दिए जाएँगे।", "atithiyõ ke āne se pahle sab kamre sajā die jāẽge.", "Trước khi khách đến, tất cả các phòng sẽ được trang trí xong.", "सब कमरे (các phòng [m.pl.]) + सजा दिए जाएँगे (sẽ được trang trí xong)"),
        ],
        extra_exercises=[
            {"id": "l42_q1", "type": "mcq", "pedagogySource": "UT Austin §60.1 — Passive Formula", "prompt": "Cấu trúc chuẩn của Thể Bị động trong tiếng Hindi là:", "options": ["Nguyên mẫu + करना", "Phân từ quá khứ + जाना", "Phân từ hiện tại + रहना", "Gốc động từ + देना"], "correctAnswer": 1, "explanation": "Thể bị động luôn ghép Phân từ quá khứ của động từ chính với trợ động từ जाना."},
            {"id": "l42_q3", "type": "fill", "pedagogySource": "UT Austin §60.1 — ko-Lock in Passive", "prompt": "Điền động từ bị động quá khứ (khóa nam số ít vì को): 'मेम साहब को स्टेशन पर ___ गया।' (बुलना → बुलाना):", "correctAnswer": "बुलाया", "acceptedAnswers": ["बुलाया"], "explanation": "Khi đối tượng mang को (मेम साहब को), phân từ bị động khóa ở nam số ít बुलाया गया."},
            {"id": "l42_q4", "type": "transform", "pedagogySource": "FSI Lesson 50 — Active to Passive", "prompt": "Chuyển câu chủ động 'वे यहाँ मिठाइयाँ बनाते हैं' sang bị động lược chủ ngữ ('Ở đây bánh ngọt được làm'):", "sourceSentence": "वे यहाँ मिठाइयाँ बनाते हैं।", "sourceRoman": "ve yahā̃ miṭhāiyā̃ banāte haĩ.", "correctAnswer": "यहाँ मिठाइयाँ बनाई जाती हैं।", "acceptedAnswers": ["यहाँ मिठाइयाँ बनाई जाती हैं।", "यहाँ मिठाइयाँ बनाई जाती हैं"], "explanation": "मिठाइयाँ là giống cái số nhiều nên chia बनाई जाती हैं."},
            {"id": "l42_q6", "type": "mcq", "pedagogySource": "UT Austin §60.2 — Formal Agent", "prompt": "Trong văn phong báo chí, giới từ nào đánh dấu tác nhân trong câu bị động khẳng định?", "options": ["के द्वारा", "के मारे", "के अलावा", "के बिना"], "correctAnswer": 0, "explanation": "के द्वारा (bởi / thông qua) là giới từ chuẩn đánh dấu tác nhân trong thể bị động trang trọng."},
            {"id": "l42_q8", "type": "mcq", "pedagogySource": "UT Austin §60.1 — जाना in Passive", "prompt": "Trong thể bị động ('Không thể đi tới nơi đó được'), phân từ quá khứ của जाना viết như thế nào?", "options": ["गया जा सकता", "जाया जा सकता", "जाता जा सकता", "गए जा सकता"], "correctAnswer": 1, "explanation": "Khi chính जाना đứng trong thể bị động, phân từ quá khứ của nó đổi từ गया thành जाया!"},
        ],
    ))

    lessons.append(make_lesson(
        num=43, phase=11, day_range="Ngày 157–159",
        title="Cấu trúc Bất lực Thể chất & Tâm lý (मुझसे नहीं किया जाता / नहीं बैठा गया)",
        hindi_title="असमर्थतावाचक कर्मवाच्य",
        summary="Sử dụng cấu trúc bị động với tác nhân mang से (मुझसे, उससे, हमसे) để diễn đạt sự bất lực khách quan về sức khỏe, tuổi tác, cảm xúc hay hoàn cảnh — điểm sáng độc đáo của ngữ pháp Hindi.",
        formula="[Chủ thể + से] + ([Tân ngữ]) + नहीं + [Phân từ quá khứ] + जाना (dùng được cho CẢ nội động từ!)",
        textbook_ref="UT Austin Part 2 §60.3 (tr. 295–298) · FSI Lesson 50",
        breakdown=[
            {"label": "Bất lực với Ngoại động từ", "devanagari": "मुझसे यह भारी बक्सा नहीं उठाया जाता", "roman": "mujhse yah bhārī baksā nahī̃ uṭhāyā jātā", "note": "Nghĩa sâu hơn सकना: không phải cấm đoán, mà sức lực/tâm lý không kham nổi!"},
            {"label": "Bất lực với Nội động từ!", "devanagari": "उससे ज़्यादा देर नहीं बैठा गया / नहीं चला जाता", "roman": "usse zyādā der nahī̃ baiṭhā gayā", "note": "Độc nhất vô nhị: nội động từ (चलना, बैठना, सोना, रुकना) cũng tạo bị động bất lực, luôn chia nam số ít."},
            {"label": "Tương phản với सकना", "devanagari": "मैं नहीं जा सका ≠ मुझसे नहीं जाया गया", "roman": "maĩ nahī̃ jā sakā ≠ mujhse nahī̃ jāyā gayā", "note": "सकना = không thể (trung tính); मुझसे...जाया गया = tôi không đành lòng / không đủ sức đi nổi."},
        ],
        challenge={
            "prompt": "Nói 'Ông cụ không thể đi bộ xa nổi nữa' (dùng बूढ़े आदमी से + ज़्यादा दूर + चलना):",
            "answerHi": "बूढ़े आदमी से ज़्यादा दूर नहीं चला जाता।",
            "answerRo": "būṛhe ādmī se zyādā dūr nahī̃ calā jātā.",
            "answerVi": "Ông cụ không thể đi bộ xa nổi nữa.",
        },
        concepts=[
            {"heading": "Sắc thái 'Không kham nổi / Không đành lòng' (UT Austin §60.3)", "body": "Khi gắn giới từ से vào chủ thể và đặt câu ở Thể Bị động Phủ định (hoặc nghi vấn tu từ), tiếng Hindi diễn tả sự bất lực xuất phát từ thể chất (mệt, ốm, già yếu) hoặc tâm lý (ngại, xúc động, chán ghét): मुझसे इतना तीखा खाना नहीं खाया जाता (Tôi không ăn nổi đồ cay thế này đâu), उससे यह दुख देखा नहीं गया (Cô ấy không đành lòng chứng kiến nỗi đau này)."},
            {"heading": "Bị động Vô nhân xưng của Nội động từ", "body": "Điểm kỳ diệu khiến sinh viên ngôn ngữ học thích thú: trong tiếng Hindi, cấu trúc bất lực này dùng được với CẢ NỘI ĐỘNG TỪ (बैठना, चलना, सोना, हँसना, बोलना, जाना)! Vì không có tân ngữ, động từ luôn khóa ở ngôi 3 giống đực số ít: मरीज़ से ठीक से सोया नहीं जाता (Bệnh nhân không thể nào ngủ yên giấc nổi), हमसे उनके साथ नहीं बैठा गया (Chúng tôi không ngồi nổi cùng họ)."},
            {"heading": "Ứng dụng trong Câu hỏi Tu từ (क्या आपसे...?) ", "body": "Dù 90% xuất hiện trong câu phủ định với नहीं, cấu trúc này cũng dùng rất tinh tế trong câu hỏi kiểm tra sức chịu đựng: क्या आपसे इतना भारी थैला उठाया जाएगा? (Liệu ngài có nhấc nổi cái túi nặng thế này không đấy?)."},
        ],
        cultural_note="Trong giao tiếp gia đình Ấn Độ, khi muốn từ chối lịch sự lời ép ăn thêm đồ ngọt của chủ nhà mà không làm họ phật ý, câu tuyệt vời nhất là 'माफ़ कीजिए, अब मुझसे और नहीं खाया जाएगा!' (Xin lỗi nhé, giờ tôi thực sự không ăn nổi thêm nữa đâu — do no quá chứ không phải đồ ăn không ngon!).",
        vietnamese_contrast="Tiếng Việt diễn tả sắc thái này bằng phó từ 'nổi / đành lòng' đứng sau động từ ('không đi nổi', 'không ăn nổi', 'không nhìn đành'). Tiếng Hindi biến chủ ngữ thành [X + से] và đưa động từ về bị động.",
        pattern_drill={
            "title": "Luyện Mẫu Bất lực với Ngoại & Nội động từ (FSI Lesson 50)",
            "patternHi": "मुझसे [O] नहीं [V-आ] जाता / जाएगा | उससे नहीं चला/बैठा/सोया जाता",
            "patternVi": "Phân biệt chia theo tân ngữ (ngoại động) và khóa nam số ít (nội động)",
            "source": "FSI Hindi Lesson 50 & UT Austin Part 2 §60.3",
            "slots": [
                ("इतनी गर्मी में मुझसे काम नहीं किया जाता।", "itnī garmī mẽ mujhse kām nahī̃ kiyā jātā.", "Trời nóng thế này tôi không làm việc nổi."),
                ("उनसे विदेशी भाषाएँ आसानी से नहीं बोली जातीं।", "unse videśī bhāṣāẽ āsānī se nahī̃ bolī jātī̃.", "Họ không thể nói trôi chảy các ngoại ngữ được."),
                ("दर्द के मारे रोगी से उठा नहीं गया।", "dard ke māre rogī se uṭhā nahī̃ gayā.", "Vì quá đau nên người bệnh không gượng dậy nổi."),
                ("इतना शोर है कि हमसे पढ़ा नहीं जा रहा।", "itnā śor hai ki hamse paṛhā nahī̃ jā rahā.", "Ồn ào đến mức chúng tôi không học nổi nữa."),
            ],
        },
        examples_raw=[
            ("मुझसे यह काम अकेले नहीं किया जाएगा।", "mujhse yah kām akele nahī̃ kiyā jāegā.", "Một mình tôi sẽ không làm nổi công việc này đâu.", "मुझसे (bởi tôi [से]) + यह काम (việc này) + नहीं किया जाएगा (sẽ không làm nổi)"),
            ("उससे इतनी ऊँची सीढ़ियाँ नहीं चढ़ी जातीं।", "usse itnī ū̃cī sīṛhiyā̃ nahī̃ caṛhī jātī̃.", "Bà ấy không leo nổi những bậc cầu thang cao như thế.", "उससे (bởi bà ấy) + ऊँची सीढ़ियाँ (cầu thang cao [f.pl.]) + नहीं चढ़ी जातीं"),
            ("हमसे वहाँ एक मिनट भी नहीं बैठा गया।", "hamse vahā̃ ek minaṭ bhī nahī̃ baiṭhā gayā.", "Chúng tôi không thể ngồi nổi ở đó lấy một phút.", "हमसे (chúng tôi [से]) + एक मिनट भी (dù 1 phút) + नहीं बैठा गया (không ngồi nổi)"),
            ("गर्मी के कारण कल रात मुझसे ठीक से सोया नहीं गया।", "garmī ke kāraṇ kal rāt mujhse ṭhīk se soyā nahī̃ gayā.", "Vì trời nóng nên đêm qua tôi không tài nào ngủ ngon nổi.", "कल रात (đêm qua) + मुझसे (tôi [से]) + सोया नहीं गया (không ngủ nổi)"),
            ("माफ़ कीजिए, अब मुझसे और मिठाई नहीं खाई जाएगी।", "māf kījie, ab mujhse aur miṭhāī nahī̃ khāī jāegī.", "Xin lỗi, giờ tôi thực sự không ăn nổi thêm bánh ngọt nữa đâu.", "मुझसे (tôi [से]) + और मिठाई (thêm bánh [f.]) + नहीं खाई जाएगी"),
            ("क्या आपसे यह भारी संदूक़ उठाया जा सकेगा?", "kyā āpse yah bhārī sandūq uṭhāyā jā sakegā?", "Liệu ngài có nhấc nổi chiếc rương nặng này không?", "आपसे (ngài [से]) + भारी संदूक़ (rương nặng [m.]) + उठाया जा सकेगा"),
        ],
        extra_exercises=[
            {"id": "l43_q1", "type": "mcq", "pedagogySource": "UT Austin §60.3 — Inability Preposition", "prompt": "Giới từ nào đứng sau chủ thể trong cấu trúc Bất lực ('Tôi không đi bộ nổi')?", "options": ["मुझको", "मुझसे", "मैंने", "मेरे द्वारा"], "correctAnswer": 1, "explanation": "Cấu trúc bất lực thể chất/tâm lý luôn dùng giới từ से gắn vào chủ thể (मुझसे, उससे, आपसे)."},
            {"id": "l43_q3", "type": "fill", "pedagogySource": "UT Austin §60.3 — Intransitive Inability", "prompt": "Điền phân từ quá khứ của चलना (nam số ít) cho câu: 'थकान के कारण मुझसे और नहीं ___ जाता।'", "correctAnswer": "चला", "acceptedAnswers": ["चला"], "explanation": "Nội động từ trong mẫu bất lực luôn khóa ở nam số ít: नहीं चला जाता."},
            {"id": "l43_q4", "type": "transform", "pedagogySource": "FSI Lesson 50 — Ability to Physical Inability", "prompt": "Chuyển 'मैं यह बोझ नहीं उठा सकता' sang sắc thái bất lực thể chất dùng मुझसे:", "sourceSentence": "मैं यह बोझ नहीं उठा सकता।", "sourceRoman": "maĩ yah bojh nahī̃ uṭhā saktā.", "correctAnswer": "मुझसे यह बोझ नहीं उठाया जाता।", "acceptedAnswers": ["मुझसे यह बोझ नहीं उठाया जाता।", "मुझसे यह बोझ नहीं उठाया जाता"], "explanation": "Đổi मैं → मुझसे và उठा सकता → उठाया जाता (hợp giống đực với बोझ)."},
            {"id": "l43_q6", "type": "mcq", "pedagogySource": "UT Austin §60.3 — Agreement with Object", "prompt": "Chọn câu chia đúng giống–số cho 'Chị ấy không ăn nổi ớt cay (तीखी मिर्च [f.])':", "options": ["उससे तीखी मिर्च नहीं खाया जाता।", "उससे तीखी मिर्च नहीं खाई जाती।", "उसने तीखी मिर्च नहीं खाई जाती।", "उसको तीखी मिर्च नहीं खाई जाती।"], "correctAnswer": 1, "explanation": "मिर्च là giống cái số ít nên phải chia खाई जाती với chủ thể उससे."},
            {"id": "l43_q8", "type": "mcq", "pedagogySource": "UT Austin §60.3 — Intransitive Exception", "prompt": "Câu 'रोगी से नहीं सोया गया' minh họa đặc điểm ngữ pháp độc đáo nào của tiếng Hindi?", "options": ["Ngay cả nội động từ (सोना) cũng lập được bị động vô nhân xưng để chỉ sự bất lực", "सोना là ngoại động từ nhóm NE", "गया là thì tương lai", "रोगी phải đi với ने"], "correctAnswer": 0, "explanation": "Tiếng Hindi cho phép lập bị động vô nhân xưng (luôn nam số ít) với nội động từ để tả bất lực."},
        ],
    ))

    lessons.append(make_lesson(
        num=44, phase=11, day_range="Ngày 160–162",
        title="Thể Tái diễn (-आ करना) & Thể Liên tục (-ता रहना / -ता जाना / -ता आना)",
        hindi_title="अभ्यासबोधक (-आ करना) और सातत्यबोधक क्रियाएँ",
        summary="Phân biệt rạch ròi thói quen tái diễn đều đặn (-आ करना, luôn dùng जाया करना — không dùng *गया करना) với 3 sắc thái liên tục: kiên trì (-ता रहना), tiến triển (-ता जाना) và truyền thống kéo dài (-ता आना).",
        formula="Tái diễn: [V-आ bất biến] + करना (जाया करना!) | Liên tục: V-ता/ती/ते + रहना / जाना / आना",
        textbook_ref="UT Austin Part 2 §61–§62 (tr. 299–310)",
        breakdown=[
            {"label": "Thể Tái diễn (-आ करना)", "devanagari": "मैं रोज़ टहला करता हूँ / आया-जाया करते थे", "roman": "maĩ roz ṭahlā kartā hū̃ / āyā-jāyā karte the", "note": "Phân từ quá khứ KHÓA ở đuôi -आ (bất biến cả với chủ ngữ nữ!); जाना → जाया!"},
            {"label": "Kiên trì / Liên miên", "devanagari": "हम हिंदी बोलते रहेंगे / बारिश होती रही", "roman": "ham hindī bolte rahẽge / bāriś hotī rahī", "note": "V-ता रहना = cứ tiếp tục làm mãi không ngừng; lưu ý KHÔNG dùng ने ở quá khứ!"},
            {"label": "Tiến triển & Kéo dài", "devanagari": "सीखते जाते हैं (tiến dần) | रहते आए हैं (từ xưa tới nay)", "roman": "sīkhte jāte haĩ | rahte āe haĩ", "note": "-ता जाना tả tiến trình tăng tiến; -ता आना tả truyền thống kéo dài từ quá khứ đến hiện tại."},
        ],
        challenge={
            "prompt": "Nói 'Ngày xưa rất nhiều người vẫn hay lui tới nơi này' (dùng यहाँ बहुत लोग + आया-जाया करते थे):",
            "answerHi": "पहले यहाँ बहुत लोग आया-जाया करते थे।",
            "answerRo": "pahle yahā̃ bahut log āyā-jāyā karte the.",
            "answerVi": "Ngày xưa rất nhiều người vẫn hay lui tới nơi này.",
        },
        concepts=[
            {"heading": "Thể Tái diễn -आ करना & Ngoại lệ Vàng जाया करना (UT Austin §61)", "body": "Để diễn tả một thói quen đều đặn hoặc lời khuyên làm thường xuyên ('hãy hay ghé chơi nhé', 'ngày xưa tôi thường hay...'), lấy phân từ quá khứ ở dạng TRUNG TÍNH NAM SỐ ÍT (bất biến -आ) ghép với करना chia theo chủ ngữ: मैं हिंदी बोला करूँगी (Tôi sẽ thường xuyên nói tiếng Hindi — dù chủ ngữ nữ vẫn là बोला!). Đặc biệt: quá khứ của जाना ở cấu trúc này LUÔN là जाया (कभी-कभी आया-जाया कीजिए — Thỉnh thoảng hãy ghé qua chơi nhé)."},
            {"heading": "Thể Liên tục với रहना vs. जाना (UT Austin §62.1–62.2)", "body": "Cả phân từ hiện tại (-ता/ती/ते) lẫn trợ động từ đều hợp giống–số với chủ ngữ:\n• V-ता रहना: tiếp tục làm mãi một việc (वह रात भर पढ़ती रही — Cô ấy cứ học suốt cả đêm).\n• V-ता जाना: làm liên tục theo chiều hướng tiến triển dần lên hoặc từng bước một (छात्र हिंदी सीखते जाते हैं — Sinh viên ngày càng học tiến bộ dần; कीमतें बढ़ती जा रही हैं — Giá cả cứ ngày một tăng lên)."},
            {"heading": "Thể Liên tục Truyền thống với आना (UT Austin §62.3)", "body": "V-ता आना (thường chia ở Hiện tại hoàn thành आया है / आए हैं) diễn tả một hành động hay tập tục đã duy trì liên tục suốt nhiều năm từ quá khứ cho đến tận hiện tại: हम दस साल से इसी घर में रहते आए हैं (Chúng tôi đã sống trong ngôi nhà này suốt mười năm qua); यह परंपरा सदियों से चली आ रही है (Truyền thống này đã tiếp nối qua nhiều thế kỷ)."},
        ],
        cultural_note="Câu tạm biệt thân tình bậc nhất giữa bạn bè hay hàng xóm Ấn Độ là 'आया-जाया कीजिए!' (Nhớ thỉnh thoảng ghé chơi qua lại thường xuyên nhé!) — dùng chính dạng mệnh lệnh thể tái diễn với जाया.",
        vietnamese_contrast="Người Việt hay dịch 'tôi vẫn hay đi chợ' thành '*मैं बाज़ार गया करता हूँ' vì quen quá khứ गया. Hãy khắc sâu ngoại lệ bắt buộc: trong thể tái diễn (và bị động), जाना đổi thành जाया → 'जाया करता हूँ'!",
        pattern_drill={
            "title": "Luyện 4 Thể Tần suất & Liên tục (UT Austin §61–62)",
            "patternHi": "जाया करता था · बोलती रही · बढ़ता जा रहा है · रहते आए हैं",
            "patternVi": "Kiểm soát phân từ bất biến (-आ) vs. phân từ biến đổi (-ता/ती/ते)",
            "source": "UT Austin First Year Hindi Part 2, §61–§62",
            "slots": [
                ("छुट्टियों में हम दादाजी के गाँव जाया करते थे।", "chuṭṭiyõ mẽ ham dādājī ke gā̃v jāyā karte the.", "Vào các kỳ nghỉ, chúng tôi vẫn thường về làng ông nội."),
                ("कृपया समय मिलने पर हमें पत्र लिखा कीजिए।", "kṛpayā samay milne par hamẽ patra likhā kījie.", "Khi nào có thời gian xin hãy thường xuyên viết thư cho chúng tôi nhé."),
                ("कल शाम से लगातार बारिश होती रही।", "kal śām se lagātār bāriś hotī rahī.", "Từ chiều hôm qua trời cứ mưa rả rích không ngớt."),
                ("वे बीस सालों से यहाँ संगीत सिखाते आए हैं।", "ve bīs sālõ se yahā̃ saṅgīt sikhāte āe haĩ.", "Ông ấy đã giảng dạy âm nhạc ở đây suốt hai mươi năm nay."),
            ],
        },
        examples_raw=[
            ("बचपन में मैं रोज़ शाम को नदी के किनारे जाया करता था।", "bacpan mẽ maĩ roz śām ko nadī ke kināre jāyā kartā thā.", "Hồi nhỏ mỗi buổi chiều tôi vẫn thường ra bờ sông chơi.", "बचपन में (hồi nhỏ) + नदी के किनारे (bờ sông) + जाया करता था (vẫn thường đi [जाया!])"),
            ("आप कभी-कभी हमारे घर आया-जाया कीजिए।", "āp kabhī-kabhī hamāre ghar āyā-jāyā kījie.", "Thỉnh thoảng ngài nhớ ghé qua nhà chúng tôi chơi nhé.", "कभी-कभी (thỉnh thoảng) + आया-जाया कीजिए (hãy thường xuyên qua lại)"),
            ("वह घंटों तक चुपचाप किताब पढ़ती रही।", "vah ghaṇṭõ tak cupcāp kitāb paṛhtī rahī.", "Cô ấy cứ lặng lẽ đọc sách suốt nhiều tiếng đồng hồ.", "घंटों तक (suốt nhiều giờ) + पढ़ती रही (cứ tiếp tục đọc [0-ने vì रहना])"),
            ("अभ्यास करने से आपकी हिंदी बेहतर होती जाएगी।", "abhyās karne se āpkī hindī behtar hotī jāegī.", "Nhờ luyện tập, tiếng Hindi của ngài sẽ ngày càng tốt lên.", "अभ्यास करने से (nhờ luyện tập) + बेहतर होती जाएगी (sẽ ngày càng tốt dần)"),
            ("भारत में यह त्योहार सदियों से मनाया जाता आया है।", "bhārat mẽ yah tyohār sadiyõ se manāyā jātā āyā hai.", "Ở Ấn Độ lễ hội này đã được tổ chức xuyên suốt nhiều thế kỷ qua.", "सदियों से (suốt nhiều thế kỷ) + मनाया जाता आया है (vẫn luôn được tổ chức)"),
            ("मेरी बहन रोज़ सुबह योग किया करती है।", "merī bahan roz subah yog kiyā kartī hai.", "Em gái tôi vẫn thường tập yoga mỗi sáng (किया bất biến!).", "मेरी बहन (em gái tôi [f.]) + योग किया करती है (vẫn thường tập yoga)"),
        ],
        extra_exercises=[
            {"id": "l44_q1", "type": "mcq", "pedagogySource": "UT Austin §61 — Irregular जाया", "prompt": "Câu nào đúng ngữ pháp cho 'Hồi xưa tôi vẫn thường đi Agra'?", "options": ["पहले मैं आगरा गया करता था।", "पहले मैं आगरा जाया करता था।", "पहले मैं आगरा जाता करता था।", "पहले मैंने आगरा जाया करता था।"], "correctAnswer": 1, "explanation": "Trong cấu trúc tái diễn -आ करना, động từ जाना bắt buộc dùng dạng जाया."},
            {"id": "l44_q3", "type": "fill", "pedagogySource": "UT Austin §61 — Invariant First Participle", "prompt": "Điền phân từ bất biến của बोलना cho chủ ngữ nữ: 'सुनीता रोज़ हिंदी ___ करती है।'", "correctAnswer": "बोला", "acceptedAnswers": ["बोला"], "explanation": "Phân từ đầu tiên trong -आ करना luôn cố định ở dạng nam số ít (बोला); chỉ करना chia thành करती है."},
            {"id": "l44_q4", "type": "transform", "pedagogySource": "UT Austin §62.1 — Continuous -ता रहना", "prompt": "Đổi 'बच्चा रोया' sang 'Đứa bé cứ khóc mãi không thôi' (dùng -ता रहना ở quá khứ):", "sourceSentence": "बच्चा रोया।", "sourceRoman": "baccā royā.", "correctAnswer": "बच्चा रोता रहा।", "acceptedAnswers": ["बच्चा रोता रहा।", "बच्चा रोता रहा"], "explanation": "Phân từ hiện tại रोता + quá khứ रहा (không dùng ने)."},
            {"id": "l44_q6", "type": "mcq", "pedagogySource": "UT Austin §62.2 — Gradual Progression", "prompt": "Sự khác biệt giữa 'वह काम करता रहा' và 'जनसंख्या बढ़ती जा रही है' là gì?", "options": ["-ता रहना chỉ sự tiếp diễn không ngừng; -ता जाना chỉ sự biến đổi tăng tiến từng bước", "-ता जाना là thể bị động", "-ता रहना dùng cho tương lai", "Hai cấu trúc đều cần tiểu từ ने"], "correctAnswer": 0, "explanation": "बढ़ती जा रही है nhấn mạnh quá trình tăng tiến liên tục theo thời gian."},
            {"id": "l44_q8", "type": "mcq", "pedagogySource": "UT Austin §62.3 — Historical Continuity", "prompt": "Để nói 'Chúng tôi đã sống ở thành phố này suốt 15 năm nay (từ xưa tới nay)', trợ động từ nào chuẩn xác nhất?", "options": ["हम पंद्रह साल से इस शहर में रहते आए हैं।", "हम पंद्रह साल से इस शहर में रहा करते हैं।", "हम पंद्रह साल से इस शहर में रह चुके।", "हम पंद्रह साल से इस शहर में रहनेवाले हैं।"], "correctAnswer": 0, "explanation": "रहते आए हैं (-ता आना) chuyên tả hành động/tập tục kéo dài liên tục từ quá khứ đến hiện tại."},
        ],
    ))

    # =========================================================================
    # PHASE XII (Days 166-180): Permissive, 5-Way Lagna, Hypothetical & B1 Synthesis
    # =========================================================================
    lessons.append(make_lesson(
        num=45, phase=12, day_range="Ngày 166–168",
        title="Cấu trúc Cho phép (-ने देना) & Khởi phát Hành động (-ने लगना)",
        hindi_title="अनुमतिबोधक (-ने देना) और आरंभबोधक (-ने लगना)",
        summary="Sử dụng cặp song sinh Nguyên mẫu cách xiên (-ने) + देना ('cho phép / để cho ai làm gì' — nhóm NE) đối lập với -ने + लगना ('bắt đầu làm gì' — nhóm I không có ने).",
        formula="Cho phép: [X ने] [Y को] V-ने + देना (NE) | Bắt đầu: [X] V-ने + लगना (0-NE!)",
        textbook_ref="UT Austin Part 2 §63 & §64.5 (tr. 311–313, 319–320)",
        breakdown=[
            {"label": "Cho phép (-ने देना)", "devanagari": "उसे जाने दो / मुझे बोलने दीजिए", "roman": "use jāne do / mujhe bolne dījie", "note": "Người được phép mang को; vì देना là ngoại động từ nên quá khứ LUÔN dùng ने!"},
            {"label": "Khởi phát (-ने लगना)", "devanagari": "नौकर काम करने लगा / बारिश होने लगी", "roman": "naukar kām karne lagā / bāriś hone lagī", "note": "Vì लगना là nội động từ nên quá khứ KHÔNG dùng ने; chia theo chủ ngữ!"},
            {"label": "Xin phép trang trọng", "devanagari": "इजाज़त (Urdu) / आज्ञा (Hindi) देना–लेना", "roman": "ijāzat / ājñā denā-lenā", "note": "Đạt mức độ trang trọng học thuật: 'मुझे जाने की इजाज़त दीजिए'."},
        ],
        challenge={
            "prompt": "Nói 'Thấy con ma, vị Bà-la-môn bắt đầu hoảng sợ' (dùng ब्राह्मण + घबराना + लगा):",
            "answerHi": "भूत को देख कर ब्राह्मण घबराने लगा।",
            "answerRo": "bhūt ko dekh kar brāhmaṇ ghabrāne lagā.",
            "answerVi": "Thấy con ma, vị Bà-la-môn bắt đầu hoảng sợ.",
        },
        concepts=[
            {"heading": "Cấu trúc Cho phép / Để mặc: V-ने देना (UT Austin §63)", "body": "Ghép nguyên mẫu cách xiên (-ने) với động từ देना để diễn đạt 'cho phép ai làm gì' hoặc 'cứ để kệ đi' (जाने दो — Thôi bỏ qua đi!; रहने दीजिए — Thôi khỏi cần đâu ạ!). Ở thì quá khứ hoàn thành, vì देना là động từ NE, chủ ngữ BẮT BUỘC nhận ने: महिला ने बैरे को खाना लाने दिया (Người phụ nữ đã cho phép bồi bàn mang đồ ăn ra)."},
            {"heading": "Cấu trúc Khởi phát: V-ने लगना (UT Austin §64.5)", "body": "Ghép nguyên mẫu cách xiên (-ने) với động từ लगना để diễn đạt hành động 'bắt đầu' diễn ra tự nhiên hoặc tức thì: अचानक बारिश होने लगी (Đột nhiên trời bắt đầu đổ mưa), वह हँसने लगी (Cô ấy bật cười / bắt đầu cười), बच्चा हिंदी बोलने लगा है (Đứa bé đã bắt đầu biết nói tiếng Hindi). Vì लगना thuộc nhóm I, TUYỆT ĐỐI KHÔNG dùng ने trong quá khứ!"},
            {"heading": "Danh từ Xin phép Trang trọng: इजाज़त [f.] & आज्ञा [f.]", "body": "Trong các buổi thuyết trình, phỏng vấn hay thư từ B1, dùng cặp danh từ giống cái इजाज़त (Urdu) hoặc आज्ञा (Hindi): क्या मुझे अंदर आने की इजाज़त है? (Tôi có được phép vào trong không?), गुरु जी की आज्ञा से (Với sự cho phép của thầy)."},
        ],
        cultural_note="Hai cụm '-ने देना' tần suất cao nhất trên đường phố Ấn Độ là 'जाने दो!' (Thôi kệ/bỏ qua đi!) và 'रहने दीजिए!' (Thôi anh cứ để đó, đừng bận tâm/khỏi cần đâu ạ — dùng khi từ chối người khác trả tiền hay làm phiền hộ mình).",
        vietnamese_contrast="Cùng đứng sau nguyên mẫu xiên -ने, nhưng देना (cho phép) dùng ने ở quá khứ còn लगना (bắt đầu) lại KHÔNG dùng ने — hãy kiểm tra động từ cuối cụm để tránh nhầm lẫn!",
        pattern_drill={
            "title": "Đối lập -ने देना (NE) & -ने लगना (0-NE) (UT Austin §63–64)",
            "patternHi": "उसने मुझे जाने दिया (NE) ↔ वह जाने लगा (0-NE)",
            "patternVi": "Luyện phản xạ phân biệt hai cấu trúc -ने quan trọng nhất tiếng Hindi",
            "source": "UT Austin First Year Hindi Part 2, §63 & §64.5",
            "slots": [
                ("कृपया मुझे अपनी बात पूरी करने दीजिए।", "kṛpayā mujhe apnī bāt pūrī karne dījie.", "Xin hãy để tôi nói cho hết ý của mình."),
                ("हम जनता की एकता को टूटने नहीं देंगे।", "ham jantā kī ektā ko ṭūṭne nahī̃ dẽge.", "Chúng ta sẽ không để sự đoàn kết của nhân dân bị phá vỡ."),
                ("धूप ढलते ही ठंडी हवा चलने लगी।", "dhūp ḍhalte hī ṭhaṇḍī havā calne lagī.", "Vừa tắt nắng là gió mát bắt đầu thổi."),
                ("रहीम बहुत मन लगा कर काम करने लगा।", "rahīm bahut man lagā kar kām karne lagā.", "Rahim bắt đầu làm việc rất tận tâm."),
            ],
        },
        examples_raw=[
            ("अरे, जाने दो, छोटी-सी बात पर गुस्सा मत करो।", "are, jāne do, choṭī-sī bāt par gussā mat karo.", "Ôi thôi bỏ qua đi, đừng giận vì chuyện nhỏ nhặt.", "जाने दो (thôi bỏ qua đi) + छोटी-सी बात पर (vì chuyện nhỏ) + गुस्सा मत करो"),
            ("माता-पिता ने बेटी को विदेश में पढ़ने दिया।", "mātā-pitā ne beṭī ko videś mẽ paṛhne diyā.", "Bố mẹ đã cho phép con gái đi du học nước ngoài.", "माता-पिता ने (bố mẹ [ने]) + बेटी को (con gái) + पढ़ने दिया (cho phép học)"),
            ("मंच पर आते ही वह आत्मविश्वास से बोलने लगी।", "mañc par āte hī vah ātmaviśvās se bolne lagī.", "Vừa bước lên sân khấu, cô ấy bắt đầu phát biểu đầy tự tin.", "मंच पर आते ही (vừa lên sân khấu) + वह बोलने लगी (cô ấy bắt đầu nói [0-ने])"),
            ("सुबह के छह बजते ही पक्षी चहचहाने लगे।", "subah ke chah bajte hī pakṣī cahcahāne lage.", "Vừa điểm 6 giờ sáng là chim chóc bắt đầu hót líu lo.", "छह बजते ही (vừa 6 giờ) + पक्षी चहचहाने लगे (chim bắt đầu hót)"),
            ("अब काफी देर हो गई है, मुझे जाने की इजाज़त दीजिए।", "ab kāfī der ho gaī hai, mujhe jāne kī ijāzat dījie.", "Bây giờ đã khá muộn rồi, xin cho phép tôi cáo từ.", "जाने की इजाज़त (sự cho phép ra về [f.]) + दीजिए (xin ban cho)"),
            ("रहन दीजिए, मैं यह सामान ख़ुद उठा लूँगा।", "rahne dījie, maĩ yah sāmān khud uṭhā lū̃gā.", "Thôi cứ để đấy ạ, tôi sẽ tự nhấc hành lý này.", "रहने दीजिए (thôi khỏi ạ) + मैं ख़ुद उठा लूँगा (tôi tự nhấc)"),
        ],
        extra_exercises=[
            {"id": "l45_q1", "type": "mcq", "pedagogySource": "UT Austin §63 vs. §64.5 — NE Contrast", "prompt": "Cặp câu quá khứ nào sau đây ĐÚNG hoàn toàn về tiểu từ ने?", "options": ["उसने मुझे जाने दिया। / वह काम करने लगा।", "वह मुझे जाने दिया। / उसने काम करने लगा।", "उसने मुझे जाने दिया। / उसने काम करने लगा।", "वह मुझे जाने दिया। / वह काम करने लगा।"], "correctAnswer": 0, "explanation": "देना là ngoại động từ (cần ने: उसने); लगना là nội động từ (không dùng ने: वह)."},
            {"id": "l45_q3", "type": "fill", "pedagogySource": "UT Austin §64.5 — Inceptive Form", "prompt": "Điền nguyên mẫu cách xiên của होना: 'अचानक तेज़ हवा चलने और बारिश ___ लगी।'", "correctAnswer": "होने", "acceptedAnswers": ["होने"], "explanation": "Trước लगना luôn là nguyên mẫu cách xiên đuôi -ने: बारिश होने लगी."},
            {"id": "l45_q4", "type": "transform", "pedagogySource": "UT Austin §63 — Polite Permissive", "prompt": "Đổi câu 'मुझे अंदर आने दो' sang mức lịch sự với ngôi आप:", "sourceSentence": "मुझे अंदर आने दो।", "sourceRoman": "mujhe andar āne do.", "correctAnswer": "मुझे अंदर आने दीजिए।", "acceptedAnswers": ["मुझे अंदर आने दीजिए।", "मुझे अंदर आने दीजिए", "कृपया मुझे अंदर आने दीजिए।", "कृपया मुझे अंदर आने दीजिए"], "explanation": "Đổi दो (ngôi तुम) thành दीजिए (ngôi आप)."},
            {"id": "l45_q6", "type": "mcq", "pedagogySource": "UT Austin §63 — Idiomatic रहने दीजिए", "prompt": "Trong giao tiếp hằng ngày, cụm 'रहने दीजिए' thường dùng để nói điều gì?", "options": ["Thôi khỏi cần đâu ạ / Đừng bận tâm", "Hãy ở lại đây mãi mãi", "Đừng rời khỏi phòng", "Xin mời bắt đầu"], "correctAnswer": 0, "explanation": "रहने दीजिए là cách từ chối nhẹ nhàng, lịch sự ('thôi khỏi phiền ạ')."},
            {"id": "l45_q8", "type": "mcq", "pedagogySource": "UT Austin §63 — Formal Permission", "prompt": "Danh từ 'इजाज़त' (sự cho phép) thuộc giống nào trong tiếng Hindi?", "options": ["Giống đực", "Giống cái", "Cả hai giống", "Không xác định"], "correctAnswer": 1, "explanation": "Cả इजाज़त lẫn आज्ञा đều là danh từ giống cái (जाने की इजाज़त, गुरु की आज्ञा)."},
        ],
    ))

    lessons.append(make_lesson(
        num=46, phase=12, day_range="Ngày 169–171",
        title="Toàn tập 5 Nghĩa Cốt lõi của Động từ Đa năng लगना",
        hindi_title="'लगना' क्रिया के पाँच प्रमुख प्रयोग",
        summary="Hệ thống hóa toàn bộ 5 trường nghĩa cốt lõi của लगना (động từ đa nghĩa quan trọng nhất tiếng Hindi): (1) Cảm giác, (2) Lắp đặt/Gắn/Đầu tư, (3) Có vẻ như, (4) Tốn thời gian–tiền bạc, (5) Bắt đầu (-ने लगना).",
        formula="1) Cảm giác (भूख) · 2) Gắn/Đầu tư (लगना/लगाना) · 3) Có vẻ (लगता है कि) · 4) Tốn TG/Tiền · 5) Bắt đầu (-ने लगना)",
        textbook_ref="UT Austin Part 2 §64 (tr. 314–320)",
        breakdown=[
            {"label": "Nghĩa 2: Gắn / Đầu tư", "devanagari": "मन लगाना / पता लगाना / समय लगाना / दरवाज़ा लगना", "roman": "man lagānā / patā lagānā / darvāzā lagnā", "note": "Cặp nội–ngoại लगना/लगाना tạo hàng chục thành ngữ (chú tâm, điều tra, treo, dán)."},
            {"label": "Nghĩa 3: Có vẻ / Trông giống", "devanagari": "यह महल-सा लगता है / मुझे लगता है कि...", "roman": "yah mahal-sā lagtā hai / mujhe lagtā hai ki...", "note": "Biểu thị cảm quan chủ quan ('trông có vẻ như...', 'theo tôi thấy thì...')."},
            {"label": "Nghĩa 4: Tốn Thời gian & Chi phí", "devanagari": "आगरा जाने में तीन घंटे लगते हैं / सौ रुपये लगे", "roman": "āgrā jāne mẽ tīn ghaṇṭe lagte haĩ", "note": "Cấu trúc 'V-ने में + [TG/Tiền] + लगना' cực kỳ thiết yếu trong giao tiếp thực tế."},
        ],
        challenge={
            "prompt": "Nói 'Đi từ Delhi đến Agra mất khoảng ba tiếng đồng hồ' (dùng दिल्ली से आगरा जाने में... लगते हैं):",
            "answerHi": "दिल्ली से आगरा जाने में लगभग तीन घंटे लगते हैं।",
            "answerRo": "dillī se āgrā jāne mẽ lagbhag tīn ghaṇṭe lagte haĩ.",
            "answerVi": "Đi từ Delhi đến Agra mất khoảng ba tiếng đồng hồ.",
        },
        concepts=[
            {"heading": "Nghĩa 1 & 2: Cảm giác (भूख लगना) và Gắn kết – Đầu tư (लगना/लगाना)", "body": "Ngoài nhóm cảm giác đã học (भूख, प्यास, ठंड, डर, नींद, चोट लगना — bị thương), cặp nội/ngoại लगना ↔ लगाना diễn tả sự gắn vào một vị trí hoặc đặt tâm sức: दीवार पर तस्वीर लगी है (tranh treo trên tường), लिफ़ाफ़े पर टिकट लगाना (dán tem), काम में मन/ध्यान लगाना (tập trung tâm trí vào việc), पता लगाना (dò hỏi/tìm hiểu ra)."},
            {"heading": "Nghĩa 3: Cảm quan & Đánh giá ('Trông có vẻ / Thấy rằng')", "body": "Khi đứng sau tính từ hoặc cụm -सा/-सी/-से, लगना mang nghĩa 'có vẻ / cảm thấy như': जयपुर की इमारतें बहुत सुंदर लगती हैं (Các tòa nhà ở Jaipur trông thật đẹp), यह हवेली महल-सी लगती है (Tòa dinh thự này trông như cung điện vậy). Mở đầu nhận định: मुझे लगता है कि आप सही कह रहे हैं (Tôi thấy rằng ngài nói đúng)."},
            {"heading": "Nghĩa 4 & 5: Tiêu tốn Thời gian/Tiền bạc & Khởi phát (-ने लगना)", "body": "Diễn tả chi phí thời gian hay tiền của để làm một việc: इस काम को पूरा करने में दो सप्ताह लगे (Hoàn thành việc này đã tốn hai tuần), टिकट में पाँच सौ रुपये लगे (Vé tốn 500 rupee). Cuối cùng là nghĩa 5 khởi phát hành động (V-ने लगना) đã luyện ở Bài 45."},
        ],
        cultural_note="Trong *सेठ जी का नौकर* (UT Austin Part 2 p. 44), tác giả khen người hầu Rahim bằng thành ngữ đẹp 'वह अपने मालिक का काम बहुत जी लगाकर करता था' (Anh ấy làm việc cho chủ rất hết lòng — जी लगाना = đặt trọn tâm huyết).",
        vietnamese_contrast="Một chữ लगना duy nhất trong tiếng Hindi gánh tới 5 nhóm động từ hoàn toàn khác nhau trong tiếng Việt: 'thấy (đói/đẹp)', 'dán/treo/tập trung', 'có vẻ như', 'mất/tốn (giờ/tiền)', và 'bắt đầu'.",
        pattern_drill={
            "title": "Xoay 4 Nghĩa Thực chiến của लगना (UT Austin §64)",
            "patternHi": "लगता है कि... · जाने में [TG] लगते हैं · मन लगाना · अच्छा लगना",
            "patternVi": "Nhận diện ngay sắc thái của लगना theo từ đi kèm trong câu",
            "source": "UT Austin First Year Hindi Part 2, §64",
            "slots": [
                ("मुझे लगता है कि आज शाम बारिश होगी।", "mujhe lagtā hai ki āj śām bāriś hogī.", "Tôi cảm thấy rằng chiều nay trời sẽ mưa."),
                ("लखनऊ से दिल्ली जाने में छह घंटे लगते हैं।", "lakhnaū se dillī jāne mẽ chah ghaṇṭe lagte haĩ.", "Đi từ Lucknow đến Delhi mất sáu tiếng đồng hồ."),
                ("पढ़ाई में पूरा ध्यान लगाना बहुत ज़रूरी है।", "paṛhāī mẽ pūrā dhyān lagānā bahut zarūrī hai.", "Tập trung toàn bộ sự chú ý vào việc học rất quan trọng."),
                ("ताज महल चाँदनी रात में स्वप्न-सा लगता है।", "tāj mahal cā̃dnī rāt mẽ svapn-sā lagtā hai.", "Taj Mahal trong đêm trăng trông tựa như một giấc mộng."),
            ],
        },
        examples_raw=[
            ("इस ऐतिहासिक इमारत को बनाने में बीस साल लगे थे।", "is aitihāsik imārat ko banāne mẽ bīs sāl lage the.", "Để xây dựng công trình lịch sử này đã mất hai mươi năm.", "बनाने में (trong việc xây) + बीस साल लगे थे (đã mất 20 năm)"),
            ("रहीम अपने मालिक का काम बहुत जी लगा कर करता था।", "rahīm apne mālik kā kām bahut jī lagā kar kartā thā.", "Rahim làm công việc cho chủ nhân vô cùng tận tụy.", "जी लगा कर (hết lòng/đặt tâm trí) + काम करता था (làm việc)"),
            ("मुझे यह नया उपन्यास बहुत रोचक लगा।", "mujhe yah nayā upanyās bahut rocak lagā.", "Tôi thấy cuốn tiểu thuyết mới này rất lôi cuốn.", "मुझे (với tôi [को]) + यह नया उपन्यास (tiểu thuyết mới [m.]) + रोचक लगा (thấy hay)"),
            ("पुलिस ने दो दिन में चोर का पता लगा लिया।", "pulis ne do din mẽ cor kā patā lagā liyā.", "Cảnh sát đã điều tra ra tung tích tên trộm trong hai ngày.", "चोर का पता लगा लिया (đã tìm ra manh mối/tung tích tên trộm)"),
            ("डाकघर से लिफ़ाफ़े पर टिकट लगवा लीजिए।", "ḍākghar se lifāfe par ṭikaṭ lagvā lījie.", "Hãy ra bưu điện nhờ dán tem lên phong bì nhé.", "लिफ़ाफ़े पर (trên phong bì) + टिकट लगवा लीजिए (nhờ dán tem [sai khiến của लगाना])"),
            ("मुझे लगता है कि हम सही रास्ते पर जा रहे हैं।", "mujhe lagtā hai ki ham sahī rāste par jā rahe haĩ.", "Tôi có cảm giác rằng chúng ta đang đi đúng hướng.", "मुझे लगता है कि (tôi thấy rằng) + हम सही रास्ते पर जा रहे हैं"),
        ],
        extra_exercises=[
            {"id": "l46_q1", "type": "mcq", "pedagogySource": "UT Austin §64.4 — Time/Money Cost", "prompt": "Giới từ nào đứng sau nguyên mẫu để nói 'Mất 2 tiếng để đến sân bay'?", "options": ["हवाई अड्डे जाने को दो घंटे लगते हैं।", "हवाई अड्डे जाने में दो घंटे लगते हैं।", "हवाई अड्डे जाने पर दो घंटे लगते हैं।", "हवाई अड्डे जाने से दो घंटे लगते हैं।"], "correctAnswer": 1, "explanation": "Cấu trúc tiêu tốn thời gian/tiền bạc luôn dùng [V-ने में] + [TG/Tiền] + लगना."},
            {"id": "l46_q3", "type": "fill", "pedagogySource": "UT Austin §64.2 — Paying Attention", "prompt": "Điền động từ ngoại động tương ứng với लगना để nói 'tập trung tâm trí': 'पढ़ाई में मन ___ओ।'", "correctAnswer": "लगा", "acceptedAnswers": ["लगा", "लगाओ"], "explanation": "मन लगाना (đặt tâm trí/chú tâm); dạng mệnh lệnh ngôi तुम là लगाओ."},
            {"id": "l46_q4", "type": "transform", "pedagogySource": "UT Austin §64.3 — Seeming / Opinion", "prompt": "Đổi câu khẳng định 'यह शहर बहुत सुंदर है' sang cảm nhận chủ quan 'Tôi thấy thành phố này rất đẹp' (dùng मुझे... लगता है):", "sourceSentence": "यह शहर बहुत सुंदर है।", "sourceRoman": "yah śahar bahut sundar hai.", "correctAnswer": "मुझे यह शहर बहुत सुंदर लगता है।", "acceptedAnswers": ["मुझे यह शहर बहुत सुंदर लगता है।", "मुझे यह शहर बहुत सुंदर लगता है"], "explanation": "Thêm मुझे (को) và đổi है sang लगता है hợp giống đực với शहर."},
            {"id": "l46_q6", "type": "mcq", "pedagogySource": "UT Austin §64.2 — Idiom पता लगाना", "prompt": "Thành ngữ 'पता लगाना' có nghĩa là gì?", "options": ["Đánh mất địa chỉ", "Tìm hiểu / điều tra ra sự thật hay tung tích", "Dán nhãn lên hộp", "Bắt đầu đi"], "correctAnswer": 1, "explanation": "पता चलना = tự biết/lộ ra; पता लगाना = chủ động tìm hiểu/điều tra ra."},
            {"id": "l46_q8", "type": "mcq", "pedagogySource": "UT Austin §64 — Five-Way Recognition", "prompt": "Trong câu 'चोट लगने के कारण वह खेल न सका', từ 'लगना' mang nghĩa nào?", "options": ["Bị thương / gặp tác động vật lý (चोट लगना)", "Tốn thời gian", "Có vẻ như", "Bắt đầu chơi"], "correctAnswer": 0, "explanation": "चोट लगना là cụm cố định nghĩa là 'bị thương / bị va đau'."},
        ],
    ))

    lessons.append(make_lesson(
        num=47, phase=12, day_range="Ngày 172–174",
        title="Thức Giả định Không có thật (Hypothetical / Contrafactual: अगर पढ़ता, तो...)",
        hindi_title="हेतुहेतुमद् भूतकाल (काल्पनिक शर्त)",
        summary="Diễn đạt trọn vẹn câu điều kiện không có thật ở hiện tại và quá khứ (Loại 2 & Loại 3) bằng phân từ hiện tại trần (चलता — không có है/था!) và dạng hoàn thành (चला होता), kèm lời ước nuối tiếc काश कि...",
        formula="Đơn: अगर + V-ता/ती/ते, तो + V-ता/ती/ते (0 trợ động từ!) | Quá khứ: अगर + [V quá khứ] होता, तो + [V quá khứ] होता",
        textbook_ref="UT Austin Part 2 §65 (tr. 321–322) · FSI Lesson 48",
        breakdown=[
            {"label": "Giả định Đơn (Trái hiện tại/quá khứ)", "devanagari": "अगर मैं ख़ूब पढ़ता, तो फ़ेल न होता", "roman": "agar maĩ khūb paṛhtā, to fel na hotā", "note": "Cả hai vế chỉ dùng phân từ hiện tại (-ता/ती/ते) KHÔNG có है hay था; phủ định bằng न!"},
            {"label": "Giả định Hoàn thành (Tiếc nuối quá khứ)", "devanagari": "अगर वह समय पर आया होता, तो ट्रेन मिल गई होती", "roman": "agar vah samay par āyā hotā, to ṭren mil gaī hotī", "note": "Phân từ quá khứ + होता/होती/होते nhấn mạnh sự việc ĐÃ lỡ hoàn toàn trong quá khứ."},
            {"label": "Ước muốn nuối tiếc (काश कि)", "devanagari": "काश कि मुझे और समय मिला होता!", "roman": "kāś ki mujhe aur samay milā hotā!", "note": "काश (कि) = 'Giá như mà...' — kết hợp hoàn hảo với giả định đơn hoặc hoàn thành."},
        ],
        challenge={
            "prompt": "Nói 'Nếu tôi có thời gian thì tôi đã đi Jaipur rồi' (dùng अगर मेरे पास समय होता, तो...):",
            "answerHi": "अगर मेरे पास समय होता, तो मैं जयपुर जाता।",
            "answerRo": "agar mere pās samay hotā, to maĩ jaypur jātā.",
            "answerVi": "Nếu tôi có thời gian thì tôi đã đi Jaipur rồi.",
        },
        concepts=[
            {"heading": "Sức mạnh của Phân từ Trần không trợ động từ (Simple Contrafactual)", "body": "Chỉ cần bỏ sạch trợ động từ है/था ở cả hai vế của câu điều kiện अगर/यदि... तो..., câu tiếng Hindi lập tức chuyển sang giả thuyết TRÁI VỚI THỰC TẾ: अगर मैं चिड़िया होता, तो आकाश में उड़ता (Giá như tôi là chim thì tôi sẽ bay trên bầu trời); अगर मैं ख़ूब पढ़ता, तो परीक्षा में फ़ेल न होता (Nếu tôi học chăm chỉ thì đã không trượt kỳ thi). Lưu ý tiểu từ phủ định chuẩn vẫn là न!"},
            {"heading": "Giả định Hoàn thành Quá khứ (Perfect Contrafactual — V-आ होता)", "body": "Để nhấn mạnh sự việc đã kết thúc trái ngược hoàn toàn trong quá khứ (tương đương Conditional Type 3), dùng Phân từ quá khứ + होता/होती/होते (và vẫn giữ nguyên luật ने của thì quá khứ!): अगर आपने मुझे पहले बताया होता, तो मैंने आपकी मदद की होती (Giá như ngài báo tôi sớm hơn thì tôi đã giúp ngài rồi)."},
            {"heading": "Cảm thán Nuối tiếc với काश (कि) & Mong ước bất thành", "body": "Mở đầu bằng काश hoặc काश कि ('Ước gì / Giá mà...') để bày tỏ nỗi tiếc nuối sâu sắc: काश मैं आज भारत में होता! (Ước gì hôm nay tôi đang ở Ấn Độ!), काश कि मुझे और पैसे मिले होते! (Giá như tôi nhận được nhiều tiền hơn!). Sau 'मैं चाहता था कि...' (quá khứ), mệnh đề phụ cũng dùng dạng hoàn thành giả định: मैं चाहता था कि वह न आया होता."},
        ],
        cultural_note="Trong thơ ca Urdu–Hindi (शायरी) và điện ảnh kinh điển Bollywood, काश (Kāś — Giá như mà...) là từ cảm thán giàu chất trữ tình nhất để mở đầu một câu giả định không có thật đầy hoài niệm.",
        vietnamese_contrast="Người Việt rất dễ lỡ tay thêm 'था' vào cuối câu giả định ('*अगर मैं जाता था'), làm biến câu điều kiện không có thật thành câu kể thói quen quá khứ! Hãy nhớ: Giả định Không có thật TUYỆT ĐỐI bỏ था/है.",
        pattern_drill={
            "title": "Luyện Điều kiện Không có thật Đơn & Hoàn thành (FSI Lesson 48)",
            "patternHi": "अगर V-ता, तो V-ता | अगर V-आ होता, तो V-आ होता | काश कि...",
            "patternVi": "Rèn phản xạ bỏ trợ động từ है/था và dùng phủ định न",
            "source": "FSI Hindi Lesson 48 & UT Austin Part 2 §65",
            "slots": [
                ("अगर मेरे पास पैसे होते, तो मैं नई किताबें ख़रीदता।", "agar mere pās paise hote, to maĩ naī kitābẽ kharīdtā.", "Nếu tôi có tiền thì tôi sẽ mua những quyển sách mới."),
                ("अगर बारिश न होती, तो हम आगरा घूमने जाते।", "agar bāriś na hotī, to ham āgrā ghūmne jāte.", "Nếu trời không mưa thì chúng tôi đã đi dạo Agra rồi."),
                ("अगर तुमने मेहनत की होती, तो ज़रूर सफल हुए होते।", "agar tumne mehnat kī hotī, to zarūr saphal hue hote.", "Giá như bạn đã nỗ lực thì chắc chắn bạn đã thành công rồi."),
                ("काश मैं भी उस समारोह में शामिल हो पाता!", "kāś maĩ bhī us samāroh mẽ śāmil ho pātā!", "Ước gì tôi cũng có thể tham dự buổi lễ đó!"),
            ],
        },
        examples_raw=[
            ("अगर मैं ख़ूब पढ़ता, तो परीक्षा में फ़ेल न होता।", "agar maĩ khūb paṛhtā, to parīkṣā mẽ fel na hotā.", "Nếu tôi học hành chăm chỉ thì đã không trượt kỳ thi.", "अगर मैं ख़ूब पढ़ता (nếu tôi học chăm [0-था]) + तो फ़ेल न होता (thì không trượt)"),
            ("यदि आज छुट्टी होती, तो हम पहाड़ों पर जाते।", "yadi āj chuṭṭī hotī, to ham pahāṛõ par jāte.", "Giá như hôm nay là ngày nghỉ thì chúng tôi đã lên núi chơi.", "यदि आज छुट्टी होती (nếu hôm nay nghỉ) + तो हम जाते (thì chúng tôi đi)"),
            ("अगर गाड़ी समय पर आई होती, तो हम देर से न पहुँचते।", "agar gāṛī samay par āī hotī, to ham der se na pahũcte.", "Giá như tàu đến đúng giờ thì chúng tôi đã chẳng đến muộn.", "समय पर आई होती (đã đến đúng giờ [f.]) + देर से न पहुँचते (chẳng đến muộn)"),
            ("काश कि मुझे उस समय किसी ने सही सलाह दी होती!", "kāś ki mujhe us samay kisī ne sahī salāh dī hotī!", "Giá như hồi đó có ai đó cho tôi một lời khuyên đúng đắn!", "काश कि (giá mà) + किसी ने सही सलाह दी होती (có ai cho lời khuyên [f.])"),
            ("अगर आप हिंदी न जानते, तो यह उपन्यास कैसे पढ़ते?", "agar āp hindī na jānte, to yah upanyās kaise paṛhte?", "Nếu ngài không biết tiếng Hindi thì làm sao đọc được tiểu thuyết này?", "हिंदी न जानते (không biết Hindi) + कैसे पढ़ते (làm sao đọc)"),
            ("मैं चाहता था कि वह उस दिन वहाँ न गया होता।", "maĩ cāhtā thā ki vah us din vahā̃ na gayā hotā.", "Tôi đã ước sao ngày hôm đó anh ấy đừng tới đó.", "मैं चाहता था कि (tôi đã muốn rằng) + वह न गया होता (anh ấy đã không đi)"),
        ],
        extra_exercises=[
            {"id": "l47_q1", "type": "mcq", "pedagogySource": "UT Austin §65 — Contrafactual Marker", "prompt": "Điểm nhận diện hình thái quan trọng nhất của Thức Giả định Không có thật đơn là gì?", "options": ["Dùng phân từ hiện tại (-ता/ती/ते) KHÔNG có trợ động từ है hay था đi kèm", "Luôn kết thúc bằng होगा", "Luôn thêm -गा vào cuối động từ", "Không bao giờ dùng với अगर"], "correctAnswer": 0, "explanation": "Việc bỏ sạch है/था biến phân từ hiện tại trần (पढ़ता, होता) thành thức giả định trái thực tế."},
            {"id": "l47_q3", "type": "fill", "pedagogySource": "UT Austin §65 — Contrafactual Negation", "prompt": "Điền tiểu từ phủ định chuẩn của câu điều kiện không có thật: 'अगर बारिश ___ होती, तो मैच शुरू होता।'", "correctAnswer": "न", "acceptedAnswers": ["न"], "explanation": "Cả hai thức giả định trong tiếng Hindi chuẩn đều ưu tiên phủ định bằng न."},
            {"id": "l47_q4", "type": "transform", "pedagogySource": "FSI Lesson 48 — Real to Contrafactual", "prompt": "Chuyển câu điều kiện có thật 'अगर समय मिलेगा, तो मैं आऊँगा' sang giả định không có thật (nam số ít):", "sourceSentence": "अगर समय मिलेगा, तो मैं आऊँगा।", "sourceRoman": "agar samay milegā, to maĩ āū̃gā.", "correctAnswer": "अगर समय मिलता, तो मैं आता।", "acceptedAnswers": ["अगर समय मिलता, तो मैं आता।", "अगर समय मिलता, तो मैं आता"], "explanation": "Đưa cả hai động từ về phân từ hiện tại trần मिलता và आता (không trợ động từ)."},
            {"id": "l47_q6", "type": "mcq", "pedagogySource": "UT Austin §65 — Perfect Contrafactual with ने", "prompt": "Chọn câu Giả định Hoàn thành đúng cho 'Giá như anh ấy đã đọc bức thư này (पत्र [m.])':", "options": ["अगर वह यह पत्र पढ़ा होता।", "अगर उसने यह पत्र पढ़ा होता।", "अगर उसने यह पत्र पढ़ता था।", "अगर वह यह पत्र पढ़े होता।"], "correctAnswer": 1, "explanation": "Thể hoàn thành của ngoại động từ पढ़ना vẫn tuân thủ quy tắc tác cách ने → उसने पढ़ा होता."},
            {"id": "l47_q8", "type": "mcq", "pedagogySource": "UT Austin §65 — Exclamation काश", "prompt": "Từ cảm thán 'काश कि' ở đầu câu diễn đạt thái độ gì?", "options": ["Ước gì / Giá như mà (nuối tiếc điều không có thật)", "Chắc chắn sẽ xảy ra", "Mệnh lệnh khẩn cấp", "Nguyên nhân trực tiếp"], "correctAnswer": 0, "explanation": "काश (कि) là dấu hiệu cảm thán mở đầu câu ước muốn trái thực tế."},
        ],
    ))

    lessons.append(make_lesson(
        num=48, phase=12, day_range="Ngày 175–177",
        title="Tổng hợp Ma trận 17 dạng Động từ Hindi, Văn phong Báo chí & Diễn thuyết B1",
        hindi_title="क्रिया-रूप सारणी, समाचार-शैली और बी-१ अभिव्यक्ति",
        summary="Đúc kết toàn bộ Ma trận 17 dạng thì–thức tiếng Hindi (UT Austin Appendix tr. 323–325), giải mã cú pháp báo chí–đài phát thanh Akashvani và cấu trúc lập luận diễn thuyết 10 phút chuẩn B1.",
        formula="4 Trục (Hiện tại · Quá khứ · Phỏng đoán · Giả định) × 3 Thể (Thường xuyên · Tiếp diễn · Hoàn thành) + Tương lai/Mệnh lệnh",
        textbook_ref="UT Austin Part 2 Appendix (tr. 323–325) & News Broadcasts (tr. 32, 149, 192, 201)",
        breakdown=[
            {"label": "Ma trận 17 dạng Động từ", "devanagari": "चलता है / था / होगा / हो / ∅ | चल रहा... | चला...", "roman": "Habitual · Progressive · Perfect × 4–5 Moods", "note": "Toàn bộ hệ thống động từ Hindi quy về 3 phân từ nhân với 5 cột trợ động từ!"},
            {"label": "Văn phong Báo chí & Radio", "devanagari": "आकाशवाणी दिल्ली से समाचार | के अनुसार | के द्वारा", "roman": "ākāśvāṇī dillī se samācār", "note": "Đặc trưng: bị động trang trọng, giới từ phức Sanskrit (एवं, तथा, परंतु, द्वारा) và lược trợ động từ ở tiêu đề."},
            {"label": "Khung Diễn thuyết B1 (10 phút)", "devanagari": "प्रथम बात · दूसरी ओर · इसके बावजूद · निष्कर्षतः", "roman": "pratham bāt · dūsrī or · iske bāvjūd · niṣkarṣataḥ", "note": "Liên kết lập luận đa chiều bằng từ nối học thuật để đạt chuẩn giao tiếp B1."},
        ],
        challenge={
            "prompt": "Nói 'Đây là đài phát thanh Akashvani Delhi — bây giờ xin mời nghe bản tin' (mở đầu kinh điển của All India Radio):",
            "answerHi": "यह आकाशवाणी का दिल्ली केंद्र है, अब आप समाचार सुनिए।",
            "answerRo": "yah ākāśvāṇī kā dillī kendra hai, ab āp samācār sunie.",
            "answerVi": "Đây là trung tâm Delhi của đài Akashvani, bây giờ xin mời quý vị nghe tin tức.",
        },
        concepts=[
            {"heading": "Bức tranh Toàn cảnh: Ma trận 17 dạng Thì–Thức (UT Austin Appendix)", "body": "Toàn bộ hệ thống động từ tiếng Hindi bạn đã chinh phục suốt 180 ngày thực chất siêu đối xứng:\n• 3 Dạng độc lập: Mệnh lệnh (चलो/चलिए/चलिएगा), Giả định đơn (चलूँ/चले), Tương lai (चलेगा).\n• 3 Thể (Thường xuyên -ता, Tiếp diễn रहा, Hoàn thành चला) × 4 Cột Trợ động từ: Hiện tại (है), Quá khứ (था), Phỏng đoán (होगा), Giả định (हो) — cộng thêm Quá khứ đơn trần (चला) và Giả định không có thật (चलता / चला होता)."},
            {"heading": "Giải mã Ngôn ngữ Báo chí & Phát thanh (समाचार-पत्र एवं आकाशवाणी)", "body": "Bản tin Hindi chuẩn ưu tiên lớp từ vựng तत्सम (gốc Sanskrit): एवं/तथा (và), परंतु/किंतु (nhưng), घोषणा की गई (đã được công bố), संभावना है (có khả năng), तापमान (nhiệt độ), राजधानी (thủ đô), बैठक (cuộc họp). Tiêu đề báo thường lược bỏ है/गया để nén thông tin tối đa."},
            {"heading": "Chiến lược Diễn thuyết & Tranh luận B1 (10 phút không phiên âm)", "body": "Để hoàn thành mốc Ngày 180, bài nói B1 của bạn cần vận dụng nhuần nhuyễn ít nhất 5 cấu trúc Tập II: một mệnh đề quan hệ đặt trước (जिस...), một câu bị động hoặc bất lực (किया जाता है / मुझसे...), một phân từ đồng thời (-ते हुए), một giới từ phức lập luận (के बावजूद / की तुलना में) và một câu giả định (अगर... तो...)."},
        ],
        cultural_note="Câu mở đầu 'यह आकाशवाणी है, अब आप समाचार सुनिए' của Đài Phát thanh Toàn Ấn (All India Radio — thành lập từ 1936) đã trở thành thanh âm quen thuộc gắn bó với nhiều thế hệ người Ấn Độ và là chuẩn mực phát âm tiếng Hindi phát thanh (शुद्ध हिंदी).",
        vietnamese_contrast="Ở ngưỡng B1, sự khác biệt giữa tiếng Hindi giao tiếp đường phố (Hindustani/Urdu-rich) và tiếng Hindi báo chí (Shuddh/Sanskrit-rich) lớn hơn nhiều so với tiếng Việt. Nắm song song cả hai lớp từ (ví dụ: खबर/समाचार, वक़्त/समय, मुश्किल/कठिन, ख़िलाफ़/विरुद्ध) giúp bạn đọc báo lẫn trò chuyện đời thường đều tự nhiên.",
        pattern_drill={
            "title": "Diễn thuyết & Bản tin B1 — 4 Liên từ Học thuật (UT Austin Part 2)",
            "patternHi": "के अनुसार · दूसरी ओर · इसके बावजूद · निष्कर्ष रूप में",
            "patternVi": "Rèn khẩu khí phát thanh viên và diễn giả B1 mạch lạc",
            "source": "UT Austin Part 2 News Broadcasts & B1 Synthesis",
            "slots": [
                ("यह आकाशवाणी का दिल्ली केंद्र है, अब समाचार सुनिए।", "yah ākāśvāṇī kā dillī kendra hai, ab samācār sunie.", "Đây là trung tâm Delhi của đài Akashvani, mời nghe bản tin."),
                ("एक ओर तकनीक तेज़ी से बढ़ रही है, दूसरी ओर संस्कृति भी जीवित है।", "ek or taknīk tezī se baṛh rahī hai, dūsrī or saṃskṛti bhī jīvit hai.", "Một mặt công nghệ phát triển nhanh, mặt khác văn hóa vẫn sống động."),
                ("अनेक चुनौतियों के बावजूद भारत की अर्थव्यवस्था आगे बढ़ी है।", "anek cunautiyõ ke bāvjūd bhārat kī arthvyavasthā āge baṛhī hai.", "Bất chấp nhiều thách thức, kinh tế Ấn Độ vẫn tiến bước."),
                ("अंततः मैं यही कहूँगा कि भाषा संस्कृति का सेतु होती है।", "antataḥ maĩ yahī kahū̃gā ki bhāṣā saṃskṛti kā setu hotī hai.", "Sau cùng tôi chỉ muốn nói rằng ngôn ngữ là nhịp cầu của văn hóa."),
            ],
        },
        examples_raw=[
            ("मौसम विभाग के अनुसार राजधानी में हल्की वर्षा होने की संभावना है।", "mausam vibhāg ke anusār rājdhānī mẽ halkī varṣā hone kī sambhāvnā hai.", "Theo cơ quan khí tượng, thủ đô có khả năng có mưa nhẹ.", "मौसम विभाग के अनुसार (theo cơ quan khí tượng) + वर्षा होने की संभावना (khả năng có mưa)"),
            ("विदेश मंत्रियों की बैठक में अनेक महत्वपूर्ण निर्णय लिए गए।", "videś mantriyõ kī baiṭhak mẽ anek mahatvapūrṇa nirṇay lie gae.", "Tại hội nghị bộ trưởng ngoại giao, nhiều quyết định quan trọng đã được thông qua.", "बैठक में (trong hội nghị) + महत्वपूर्ण निर्णय लिए गए (quyết định quan trọng được đưa ra)"),
            ("सौ अस्सी दिनों के अभ्यास के बाद अब मैं हिंदी अख़बार पढ़ सकता हूँ।", "sau assī dinõ ke abhyās ke bād ab maĩ hindī akhbār paṛh saktā hū̃.", "Sau 180 ngày rèn luyện, giờ đây tôi đã có thể đọc báo tiếng Hindi.", "अभ्यास के बाद (sau luyện tập) + हिंदी अख़बार पढ़ सकता हूँ (đọc được báo Hindi)"),
            ("यदि हम प्रतिदिन अभ्यास करते रहें, तो भाषा सहज होती जाती है।", "yadi ham pratidin abhyās karte rahẽ, to bhāṣā sahaj hotī jātī hai.", "Nếu chúng ta tiếp tục luyện tập mỗi ngày thì ngôn ngữ sẽ dần trở nên tự nhiên.", "अभ्यास करते रहें (tiếp tục luyện [giả định]) + सहज होती जाती है (dần tự nhiên)"),
            ("भारतीय क्रिकेट टीम जीत कर स्वदेश लौट आई।", "bhārtīya krikeṭ ṭīm jīt kar svadeś lauṭ āī.", "Đội tuyển cricket Ấn Độ đã giành chiến thắng và trở về nước.", "जीत कर (chiến thắng rồi) + स्वदेश लौट आई (trở về quê hương [văn báo chí])"),
            ("भाषा केवल शब्दों का समूह नहीं, बल्कि सोचने की नई दृष्टि होती है।", "bhāṣā keval śabdõ kā samūh nahī̃, balki socne kī naī dṛṣṭi hotī hai.", "Ngôn ngữ không chỉ là tập hợp từ vựng, mà là một góc nhìn tư duy mới.", "केवल... नहीं, बल्कि... (không chỉ... mà còn...) + दृष्टि होती है (chân lý khái quát)"),
        ],
        extra_exercises=[
            {"id": "l48_q1", "type": "mcq", "pedagogySource": "UT Austin Appendix — Verb Matrix", "prompt": "Dạng 'वह पढ़ता होगा' nằm ở giao điểm nào trong Ma trận 17 dạng động từ Hindi?", "options": ["Thể Thường xuyên (Habitual) × Cột Phỏng đoán (Presumptive)", "Thể Tiếp diễn × Cột Giả định", "Thể Hoàn thành × Cột Quá khứ", "Thể Bị động × Cột Tương lai"], "correctAnswer": 0, "explanation": "पढ़ता là phân từ thường xuyên, होगा là trợ động từ phỏng đoán → Habitual Presumptive."},
            {"id": "l48_q3", "type": "fill", "pedagogySource": "UT Austin News Broadcasts — Formal Register", "prompt": "Điền từ nối gốc Sanskrit đồng nghĩa với 'लेकिन' (nhưng) trong văn phong báo chí: 'मौसम सुहावना था, ___ शाम को वर्षा हुई।'", "correctAnswer": "परंतु", "acceptedAnswers": ["परंतु", "किंतु", "किन्तु", "परन्तु"], "explanation": "परंतु hoặc किंतु là liên từ đối lập chuẩn mực của văn phong báo chí–học thuật Hindi."},
            {"id": "l48_q4", "type": "transform", "pedagogySource": "UT Austin News Style — Headline Compression", "prompt": "Chuyển câu 'सरकार ने नया नियम घोषित किया है' sang văn phong Bị động bản tin (bỏ chủ ngữ सरकार):", "sourceSentence": "सरकार ने नया नियम घोषित किया है।", "sourceRoman": "sarkār ne nayā niyam ghoṣit kiyā hai.", "correctAnswer": "नया नियम घोषित किया गया है।", "acceptedAnswers": ["नया नियम घोषित किया गया है।", "नया नियम घोषित किया गया है", "नया नियम घोषित किया गया"], "explanation": "Bản tin thời sự thường đưa tân ngữ lên đầu và chuyển sang bị động घोषित किया गया है."},
            {"id": "l48_q6", "type": "mcq", "pedagogySource": "UT Austin Part 2 — Stylistic Pairs", "prompt": "Cặp từ đồng nghĩa [Đời sống / Urdu ↔ Báo chí / Sanskrit] nào sau đây ĐÚNG?", "options": ["ख़बर ↔ समाचार", "वक़्त ↔ किताब", "बारिश ↔ सड़क", "मुश्किल ↔ आसान"], "correctAnswer": 0, "explanation": "ख़बर (Urdu) và समाचार (Sanskrit) đều nghĩa là 'tin tức'."},
            {"id": "l48_q8", "type": "mcq", "pedagogySource": "UT Austin Appendix — Full Synthesis", "prompt": "Trong câu 'अगर आपने अभ्यास किया होता, तो आप बिना रुके बोल पाते', câu kết hợp những cấu trúc Tập II nào?", "options": ["Giả định Không có thật hoàn thành + बिना + phân từ quá khứ + पाना", "Thể bị động + Tái diễn -आ करना", "Mệnh lệnh siêu lịch sự + Chủ ngữ को", "Phỏng đoán tiếp diễn + Sai khiến gián tiếp"], "correctAnswer": 0, "explanation": "किया होता (giả định hoàn thành) + बिना रुके (không dừng) + बोल पाते (có thể nói — contrafactual)."},
        ],
    ))

    return lessons


def build_daily_plan_180() -> list:
    existing_90 = json.loads((CONTENT / "daily_plan_90.json").read_text(encoding="utf-8"))
    assert len(existing_90) == 90, f"Expected 90 days in daily_plan_90.json, got {len(existing_90)}"

    # Track II: Days 91-180 (6 Phases × 15 days = 90 days)
    # Vocab batches progress smoothly from #563 to #922 (4 new words/day × 90 days = 360 cards)
    # Phase layout (15 days per phase):
    #   Day +0, +1: Lesson A (2 days)
    #   Day +2:     FSI Drill A
    #   Day +3, +4: Lesson B (2 days)
    #   Day +5:     Reading A
    #   Day +6, +7: Lesson C (2 days)
    #   Day +8:     Speaking & Communication Refresh / Shadowing Review
    #   Day +9, +10: Lesson D (2 days)
    #   Day +11:    FSI Drill B (or Reading B)
    #   Day +12:    Reading B (or FSI Drill B)
    #   Day +13:    Phase Synthesis Review
    #   Day +14:    Phase Checkpoint Exam (Days 105, 120, 135, 150, 165, 180)
    phase_configs = [
        {
            "phase": 7, "roman": "VII", "start_day": 91,
            "lessons": [
                ("l25", "Bài 25: Đại từ & Tính từ Bất định (कुछ / कोई / किसी)"),
                ("l26", "Bài 26: Thức Giả định — Cấu tạo, Phủ định न & Đề nghị"),
                ("l27", "Bài 27: Giả định trong Ước muốn (कि), Điều kiện & Nghi ngờ"),
                ("l28", "Bài 28: Mệnh lệnh Siêu lịch sự (-इयेगा), कहना & Cảm giác लगना"),
            ],
            "readings": [
                ("r9", "seth_ji_ka_naukar", "Đọc B1 #9: सेठ जी का नौकर (Người hầu của ông chủ giàu)"),
                ("r10", "agra_taj_mahal", "Đọc B1 #10: आगरा और ताज महल (Agra, Taj Mahal & Trả giá xe kéo)"),
            ],
            "drills": [
                ("fsi13", "FSI Bài 41: Phản xạ Thức Giả định & Lời đề nghị (M–C Phase)"),
            ],
            "comm_slug": "comm_hotel",
            "comm_title": "Luyện nói nâng cao: Đặt phòng, Khiếu nại lịch sự (-इयेगा) & Kể chuyện",
            "cp_id": "cp7",
            "cp_title": "Bài thi Chặng VII (Ngày 105): Giả định, Bất định & Nghi thức Bậc cao",
        },
        {
            "phase": 8, "roman": "VIII", "start_day": 106,
            "lessons": [
                ("l29", "Bài 29: Thì Phỏng đoán (होगा / -ता होगा / -रहा होगा)"),
                ("l30", "Bài 30: Hệ thống 4 thì Hoàn thành & Ngoại lệ 0-ने"),
                ("l31", "Bài 31: Giới từ Phức (संयुक्त परसर्ग) & Trạng từ"),
                ("l32", "Bài 32: Cấu trúc बिना + Phân từ Quá khứ & Liên kết -कर"),
            ],
            "readings": [
                ("r11", "delhi_station_haridwar", "Đọc B1 #11: दिल्ली स्टेशन का कुली और हरिद्वार (Ga Delhi & Thánh địa Haridwar)"),
            ],
            "drills": [
                ("fsi14", "FSI Bài 47: Phản xạ Thì Phỏng đoán Đơn, Tiếp diễn & Hoàn thành"),
                ("fsi19", "FSI Tập II: Phản xạ Chuỗi hành động -कर & बिना + Phân từ Quá khứ"),
            ],
            "comm_slug": "comm_transport",
            "comm_title": "Luyện nói nâng cao: Thương lượng nhà ga, hỏi lộ trình với -कर & बिना",
            "cp_id": "cp8",
            "cp_title": "Bài thi Chặng VIII (Ngày 120): Phỏng đoán, 4 thì Hoàn thành & Giới từ Phức",
        },
        {
            "phase": 9, "roman": "IX", "start_day": 121,
            "lessons": [
                ("l33", "Bài 33: Phân từ Hiện tại (-ता हुआ, -ते हुए, -ते-ते)"),
                ("l34", "Bài 34: Phân từ Quá khứ (बैठा हुआ, पढ़ा-लिखा) & 6 Sắc thái -कर"),
                ("l35", "Bài 35: Động từ Sắc thái Nâng cao (उठना, पड़ना, बैठना, डालना)"),
                ("l36", "Bài 36: Cặp Nội động – Ngoại động Đối xứng (खुलना/खोलना, बिकना/बेचना)"),
            ],
            "readings": [
                ("r12", "bhoot_aur_mahabhoot", "Đọc B1 #12: भूत और महाभूत (Truyện dân gian Hồn ma và Đại ma)"),
                ("r13", "jaipur_gulabi_shahar", "Đọc B1 #13: जयपुर — गुलाबी शहर (Jaipur Thành phố Hồng & Hawa Mahal)"),
            ],
            "drills": [
                ("fsi18", "FSI Bài 51: Phản xạ Phân từ Hiện tại (-ते हुए) & Quá khứ Trạng thái"),
            ],
            "comm_slug": "comm_market",
            "comm_title": "Luyện nói nâng cao: Miêu tả hàng thủ công Jaipur bằng Phân từ & Nội động",
            "cp_id": "cp9",
            "cp_title": "Bài thi Chặng IX (Ngày 135): Phân từ, Động từ Sắc thái & Nội/Ngoại động",
        },
        {
            "phase": 10, "roman": "X", "start_day": 136,
            "lessons": [
                ("l37", "Bài 37: Động từ Sai khiến Trực tiếp (समझाना, दिखाना, खिलाना, पिलाना)"),
                ("l38", "Bài 38: Động từ Sai khiến Gián tiếp (-वाना) & Tác nhân से"),
                ("l39", "Bài 39: Trợ động từ वाला ('Sắp sửa') & Khung Thời gian से / हुए"),
                ("l40", "Bài 40: Đối lập होना Tĩnh (था) vs. Động (हुआ) & Chân lý (होता है)"),
            ],
            "readings": [
                ("r14", "fatehpur_sikri", "Đọc B1 #14: फ़तहपुर सीकरी — अकबर की राजधानी (Kinh đô của Hoàng đế Akbar)"),
            ],
            "drills": [
                ("fsi16", "FSI Bài 49: Phản xạ Hệ 3 tầng Nội động – Ngoại động – Sai khiến (-वाना)"),
            ],
            "comm_slug": "comm_airport",
            "comm_title": "Luyện nói nâng cao: Lịch trình sắp khởi hành (-नेवाला) & Nhờ dịch vụ (-वाना)",
            "cp_id": "cp10",
            "cp_title": "Bài thi Chặng X (Ngày 150): Sai khiến 2 tầng, वाला & होना Tĩnh–Động",
        },
        {
            "phase": 11, "roman": "XI", "start_day": 151,
            "lessons": [
                ("l41", "Bài 41: Mệnh đề Quan hệ Nâng cao (जिस/जिन/जिन्होंने) & Rút gọn -नेवाला"),
                ("l42", "Bài 42: Thể Bị động (कर्मवाच्य) & Tác nhân trang trọng के द्वारा"),
                ("l43", "Bài 43: Cấu trúc Bất lực Thể chất/Tâm lý (मुझसे नहीं किया जाता)"),
                ("l44", "Bài 44: Thể Tái diễn (-आ करना) & Liên tục (-ता रहना / जाना / आना)"),
            ],
            "readings": [
                ("r15", "lucknow_eid", "Đọc B1 #15: लखनऊ और ईद का त्योहार (Lucknow, Imambara & Lễ hội Eid)"),
            ],
            "drills": [
                ("fsi17", "FSI Bài 50: Phản xạ Thể Bị động & Bất lực Thể chất (मुझसे नहीं...)"),
                ("fsi20", "FSI Tập II: Phản xạ Thể Tái diễn (जाया करना) & Cho phép (-ने देना)"),
            ],
            "comm_slug": "comm_restaurant",
            "comm_title": "Luyện nói nâng cao: Từ chối khéo bằng mẫu Bất lực & Kể phong tục bằng Bị động",
            "cp_id": "cp11",
            "cp_title": "Bài thi Chặng XI (Ngày 165): Quan hệ, Bị động, Bất lực & Thể Tái diễn",
        },
        {
            "phase": 12, "roman": "XII", "start_day": 166,
            "lessons": [
                ("l45", "Bài 45: Cấu trúc Cho phép (-ने देना) & Khởi phát (-ने लगना)"),
                ("l46", "Bài 46: Toàn tập 5 Nghĩa cốt lõi của लगना"),
                ("l47", "Bài 47: Thức Giả định Không có thật (अगर पढ़ता, तो...) & काश कि"),
                ("l48", "Bài 48: Tổng hợp Ma trận 17 dạng Động từ, Báo chí & Diễn thuyết B1"),
            ],
            "readings": [
                ("r16", "akashvani_samachar", "Đọc B1 #16: आकाशवाणी दिल्ली — विश्व समाचार व मौसम (Bản tin Đài Phát thanh Ấn Độ)"),
            ],
            "drills": [
                ("fsi15", "FSI Bài 48: Phản xạ Điều kiện Không có thật & Cảm thán काश कि"),
            ],
            "comm_slug": "comm_health",
            "comm_title": "Diễn thuyết Tốt nghiệp B1 (10 phút): Trình bày quan điểm không nhìn phiên âm",
            "cp_id": "cp12",
            "cp_title": "Kỳ thi Tốt nghiệp Chặng XII (Ngày 180): Đánh giá Toàn diện B1 (Tập I + II)",
        },
    ]

    track2_days = []
    vocab_cursor = 563  # Follows v562 of Track I

    def next_batch(count: int = 4) -> list:
        nonlocal vocab_cursor
        start = vocab_cursor
        end = min(922, vocab_cursor + count - 1)
        vocab_cursor = min(923, end + 1)
        if start > 922:
            return [563, 922]
        return [start, end]

    for cfg in phase_configs:
        p = cfg["phase"]
        rom = cfg["roman"]
        sd = cfg["start_day"]
        L = cfg["lessons"]
        R = cfg["readings"]
        D = cfg["drills"]

        def add_day(offset: int, title: str, dtype: str, focus: str, tasks: list, extra: dict = None, vcount: int = 4):
            day_num = sd + offset
            week_num = ((day_num - 1) // 7) + 1
            vb = next_batch(vcount)
            # Replace placeholder {vb} in first task label
            final_tasks = []
            for t in tasks:
                lbl = t["label"].replace("{vb}", f"#{vb[0]}–#{vb[1]}")
                final_tasks.append({"minutes": t["minutes"], "label": lbl, "linkTo": t["linkTo"]})
            item = {
                "day": day_num,
                "phase": p,
                "week": week_num,
                "title": title,
                "type": dtype,
                "focusSummary": focus,
                "vocabBatch": vb,
                "tasks": final_tasks,
            }
            if extra:
                item.update(extra)
            track2_days.append(item)

        # Helper for standard 2-day lesson block
        def add_lesson_pair(off: int, lid: str, ltitle: str):
            add_day(
                off, f"{ltitle} (Phần 1)", "lesson",
                f"Xem video khẩu hình, đọc lý thuyết học thuật và luyện 6 câu mẫu + Pattern Drill của {lid.upper()}.",
                [
                    {"minutes": 10, "label": "Ôn SM-2 & nạp từ B1 ({vb})", "linkTo": "/flashcards"},
                    {"minutes": 25, "label": f"Học Video, Lý thuyết & Pattern Drill {lid.upper()}", "linkTo": f"/lessons/{lid}"},
                    {"minutes": 15, "label": f"Shadowing chậm → chuẩn {lid.upper()} (tắt phiên âm)", "linkTo": f"/lessons/{lid}"},
                    {"minutes": 10, "label": "Tự thu âm 5 câu ứng dụng chuẩn B1", "linkTo": "/speaking"},
                ],
                {"lessonId": lid},
            )
            add_day(
                off + 1, f"{ltitle} (Phần 2: Bài tập & Ứng dụng)", "lesson",
                f"Hoàn thành trọn bộ 8 bài tập đa dạng (nghe chép, biến đổi, sắp xếp) và tự đặt câu mở rộng cho {lid.upper()}.",
                [
                    {"minutes": 10, "label": "Ôn SM-2 & nạp từ B1 ({vb})", "linkTo": "/flashcards"},
                    {"minutes": 25, "label": f"Hoàn thành 8 bài tập chuyên sâu {lid.upper()}", "linkTo": f"/lessons/{lid}"},
                    {"minutes": 15, "label": "Luyện phản xạ nói không nhìn phiên âm", "linkTo": "/speaking"},
                    {"minutes": 10, "label": "Tổng kết lỗi sai vào sổ tay ngữ pháp", "linkTo": "/timer"},
                ],
                {"lessonId": lid},
            )

        # Offset 0-1: Lesson 1
        add_lesson_pair(0, L[0][0], L[0][1])

        # Offset 2: First FSI Drill
        d0_id, d0_title = D[0]
        add_day(
            2, d0_title, "drill",
            "Luyện xây câu ngược (Backwards Buildup), khuôn thay thế M-Phase và đối thoại ứng dụng C-Phase chuẩn FSI.",
            [
                {"minutes": 10, "label": "Ôn SM-2 & nạp từ B1 ({vb})", "linkTo": "/flashcards"},
                {"minutes": 25, "label": f"Hoàn thành tổ hợp FSI {d0_id.upper()}", "linkTo": "/practice"},
                {"minutes": 15, "label": f"Ôn nhanh Pattern Drill {L[0][0].upper()}", "linkTo": f"/lessons/{L[0][0]}"},
                {"minutes": 10, "label": "Ghi âm đối thoại C-Phase & tự chấm", "linkTo": "/speaking"},
            ],
            {"drillId": d0_id},
        )

        # Offset 3-4: Lesson 2
        add_lesson_pair(3, L[1][0], L[1][1])

        # Offset 5: First B1 Reading
        r0_id, r0_slug, r0_title = R[0]
        add_day(
            5, r0_title, "reading",
            "Đọc hiểu văn bản nguyên bản UT Austin Part 2 không phiên âm, nghe bản thu toàn bài và làm 4 câu hỏi đọc hiểu.",
            [
                {"minutes": 10, "label": "Ôn SM-2 & nạp từ B1 ({vb})", "linkTo": "/flashcards"},
                {"minutes": 30, "label": f"Đọc hiểu & xem Video B1 {r0_id.upper()}", "linkTo": f"/readings/{r0_slug}"},
                {"minutes": 10, "label": "Tra cứu chú giải từ vựng & sắc thái văn hóa", "linkTo": f"/readings/{r0_slug}"},
                {"minutes": 10, "label": "Tóm tắt nội dung bài đọc bằng miệng (2 phút)", "linkTo": "/speaking"},
            ],
            {"readingId": r0_id},
        )

        # Offset 6-7: Lesson 3
        add_lesson_pair(6, L[2][0], L[2][1])

        # Offset 8: Communication / Applied Speaking Synthesis
        add_day(
            8, cfg["comm_title"], "communication",
            "Áp dụng trực tiếp cấu trúc ngữ pháp Tập II vào tình huống giao tiếp thực chiến với video khẩu hình và ghi âm đối thoại.",
            [
                {"minutes": 10, "label": "Ôn SM-2 & nạp từ B1 ({vb})", "linkTo": "/flashcards"},
                {"minutes": 25, "label": "Luyện hội thoại & mở rộng mẫu câu B1", "linkTo": f"/communication/{cfg['comm_slug']}"},
                {"minutes": 15, "label": "Thu âm độc thoại 3–5 phút tích hợp ngữ pháp Chặng " + rom, "linkTo": "/speaking"},
                {"minutes": 10, "label": "Bấm giờ ôn tổng hợp 60 phút", "linkTo": "/timer"},
            ],
            {"scenarioSlug": cfg["comm_slug"]},
        )

        # Offset 9-10: Lesson 4
        add_lesson_pair(9, L[3][0], L[3][1])

        # Offset 11: Second FSI Drill (if available) else Shadowing & Reading Deepening
        if len(D) > 1:
            d1_id, d1_title = D[1]
            add_day(
                11, d1_title, "drill",
                "Tăng tốc phản xạ nói không dịch thầm qua bài tập M-Phase & C-Phase nâng cao của Chặng " + rom + ".",
                [
                    {"minutes": 10, "label": "Ôn SM-2 & nạp từ B1 ({vb})", "linkTo": "/flashcards"},
                    {"minutes": 25, "label": f"Hoàn thành tổ hợp FSI {d1_id.upper()}", "linkTo": "/practice"},
                    {"minutes": 15, "label": f"Ôn bài tập khó nhất của {L[2][0].upper()} & {L[3][0].upper()}", "linkTo": f"/lessons/{L[3][0]}"},
                    {"minutes": 10, "label": "Tự thu âm & đối chiếu nhịp điệu bản xứ", "linkTo": "/speaking"},
                ],
                {"drillId": d1_id},
            )
        else:
            add_day(
                11, f"Luyện Phản xạ Ngữ pháp Chặng {rom} ({L[2][0].upper()}–{L[3][0].upper()})", "drill",
                "Rèn chuyển đổi câu tốc độ cao, luyện nghe chậm–nhanh và khắc phục triệt để các ngoại lệ của Chặng " + rom + ".",
                [
                    {"minutes": 10, "label": "Ôn SM-2 & nạp từ B1 ({vb})", "linkTo": "/flashcards"},
                    {"minutes": 20, "label": f"Luyện lại FSI {d0_id.upper()} & Phòng thí nghiệm", "linkTo": "/practice"},
                    {"minutes": 20, "label": f"Shadowing toàn bộ câu mẫu {L[3][0].upper()}", "linkTo": f"/lessons/{L[3][0]}"},
                    {"minutes": 10, "label": "Thu âm trả lời 5 câu hỏi nhanh", "linkTo": "/speaking"},
                ],
                {"drillId": d0_id},
            )

        # Offset 12: Second Reading (if available) else Intensive Re-reading & Dictation
        if len(R) > 1:
            r1_id, r1_slug, r1_title = R[1]
            add_day(
                12, r1_title, "reading",
                "Đọc hiểu sâu bài đọc văn hóa–lịch sử thứ hai của Chặng " + rom + ", đối chiếu văn phong Hindi–Urdu và trả lời trắc nghiệm.",
                [
                    {"minutes": 10, "label": "Ôn SM-2 & nạp từ B1 ({vb})", "linkTo": "/flashcards"},
                    {"minutes": 30, "label": f"Đọc hiểu & xem Video B1 {r1_id.upper()}", "linkTo": f"/readings/{r1_slug}"},
                    {"minutes": 10, "label": "Ghi chép cụm từ cố định & giới từ phức", "linkTo": f"/readings/{r1_slug}"},
                    {"minutes": 10, "label": "Kể lại câu chuyện bằng lời của chính bạn", "linkTo": "/speaking"},
                ],
                {"readingId": r1_id},
            )
        else:
            add_day(
                12, f"Nghe chép Chính tả & Phân tích Văn bản B1 ({r0_id.upper()})", "review",
                "Nghe lại toàn bộ bài đọc B1 Chặng " + rom + " ở tốc độ bản xứ, chép chính tả đoạn trọng tâm và luyện đọc diễn cảm.",
                [
                    {"minutes": 10, "label": "Ôn SM-2 & nạp từ B1 ({vb})", "linkTo": "/flashcards"},
                    {"minutes": 25, "label": f"Nghe chép & Shadowing bài đọc {r0_id.upper()}", "linkTo": f"/readings/{r0_slug}"},
                    {"minutes": 15, "label": "Ôn hệ số đếm, phân số & giờ giấc nâng cao", "linkTo": "/practice"},
                    {"minutes": 10, "label": "Đọc to ghi âm trọn bài đọc không nhìn phiên âm", "linkTo": "/speaking"},
                ],
                {"readingId": r0_id},
            )

        # Offset 13: Phase Synthesis Review
        add_day(
            13, f"Tổng ôn Hệ thống Chặng {rom} ({L[0][0].upper()}–{L[3][0].upper()})", "review",
            "Hệ thống hóa toàn bộ công thức, ngoại lệ, bảng từ vựng Chặng " + rom + " và kiểm tra lại mọi câu sai trước ngày thi.",
            [
                {"minutes": 15, "label": "Ôn sạch hàng đợi SM-2 toàn Chặng " + rom + " ({vb})", "linkTo": "/flashcards"},
                {"minutes": 20, "label": f"Tổng ôn 4 bài học {L[0][0].upper()}–{L[3][0].upper()}", "linkTo": "/lessons"},
                {"minutes": 15, "label": "Ôn nhanh FSI & Ghi chú so sánh Việt–Hindi", "linkTo": "/practice"},
                {"minutes": 10, "label": "Chuẩn bị tâm thế cho Bài thi Chặng " + rom, "linkTo": "/timer"},
            ],
            vcount=4,
        )

        # Offset 14: Phase Checkpoint Exam (Days 105, 120, 135, 150, 165, 180)
        add_day(
            14, cfg["cp_title"], "checkpoint",
            "Làm Bài thi Kiểm tra Chặng " + rom + " (10 câu tổng hợp Nghe – Ngữ pháp – Đọc hiểu, chuẩn đạt >= 75%) và xuất bản sao lưu JSON.",
            [
                {"minutes": 10, "label": "Khởi động nhanh SM-2 ({vb})", "linkTo": "/flashcards"},
                {"minutes": 30, "label": f"Thi Bài kiểm tra Chặng {rom} ({cfg['cp_id'].upper()})", "linkTo": "/practice"},
                {"minutes": 10, "label": "Rà soát giải thích chi tiết từng câu hỏi", "linkTo": "/practice"},
                {"minutes": 10, "label": "Ghi âm bài nói tổng kết Chặng " + rom, "linkTo": "/speaking"},
            ],
            {"checkpointId": cfg["cp_id"]},
            vcount=4,
        )

    full_180 = existing_90 + track2_days
    assert len(full_180) == 180, f"Expected 180 days, got {len(full_180)}"
    for i, item in enumerate(full_180, start=1):
        assert item["day"] == i, f"Day mismatch at index {i}: {item['day']}"
    return full_180


def main():
    lessons_t2 = build_track2_lessons()
    assert len(lessons_t2) == 24, f"Expected 24 Track II lessons, got {len(lessons_t2)}"
    for idx, l in enumerate(lessons_t2, start=25):
        assert l["id"] == f"l{idx}"
        assert len(l["examples"]) == 6, f"{l['id']} examples != 6"
        assert len(l["exercises"]) == 8, f"{l['id']} exercises != 8"
        assert len(l["patternDrill"]["slots"]) == 4, f"{l['id']} patternDrill != 4"
        assert len(l["concepts"]) == 3, f"{l['id']} concepts != 3"

    out_lessons = CONTENT / "curriculum_track2.json"
    out_lessons.write_text(json.dumps(lessons_t2, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Wrote {len(lessons_t2)} Track II lessons -> {out_lessons}")

    plan_180 = build_daily_plan_180()
    out_plan = CONTENT / "daily_plan_180.json"
    out_plan.write_text(json.dumps(plan_180, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Wrote {len(plan_180)} days -> {out_plan}")


if __name__ == "__main__":
    main()

