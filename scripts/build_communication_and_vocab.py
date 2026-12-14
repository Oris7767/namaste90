"""
Builds:
  1. content/communication_scenarios.json (8 real-world everyday Hindi scenarios, 80 phrases, 8 two-speaker dialogues, 24 situational audio quizzes)
  2. Appends 120 additional curated Hindi words to content/vocab_core_1000.json (total 240 words with gender & [N] tags)
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT_DIR = ROOT / "content"


def build_scenario(
    num: int,
    slug: str,
    title: str,
    hindi_title: str,
    level: str,
    summary: str,
    cultural_note: str,
    key_vocab: list[tuple[str, str, str, str | None]],
    phrases_raw: list[tuple[str, str, str, str]],
    dialogue_title: str,
    dialogue_setting: str,
    dialogue_lines: list[tuple[str, str, str, str, str]],
    quiz_raw: list[tuple[str, int, list[str], int, str]],
):
    sid = f"comm_{slug}"
    phrases = []
    for idx, (hi, ro, vi, note) in enumerate(phrases_raw, start=1):
        pid = f"{sid}_p{idx}"
        phrases.append({
            "id": pid,
            "hi": hi,
            "ro": ro,
            "vi": vi,
            "contextNote": note,
            "audioNormalUrl": f"/media/audio/comm/{pid}_normal.mp3",
            "audioSlowUrl": f"/media/audio/comm/{pid}_slow.mp3",
        })

    lines = []
    for idx, (speaker, voice, hi, ro, vi) in enumerate(dialogue_lines, start=1):
        lid = f"{sid}_d{idx}"
        lines.append({
            "id": lid,
            "speaker": speaker,
            "voice": voice,
            "hi": hi,
            "ro": ro,
            "vi": vi,
            "audioUrl": f"/media/audio/comm/{lid}.mp3",
        })

    quizzes = []
    for idx, (prompt, phrase_idx, options, correct_idx, explanation) in enumerate(quiz_raw, start=1):
        pid = f"{sid}_p{phrase_idx}"
        quizzes.append({
            "id": f"{sid}_q{idx}",
            "prompt": prompt,
            "audioUrl": f"/media/audio/comm/{pid}_slow.mp3",
            "options": options,
            "correctAnswer": correct_idx,
            "explanation": explanation,
        })

    # Video duration: Intro 8s + 6 featured phrases (6s each = 36s) + Dialogue 22s = 66s
    return {
        "id": sid,
        "number": num,
        "slug": slug,
        "title": title,
        "hindiTitle": hindi_title,
        "level": level,
        "summary": summary,
        "culturalNote": cultural_note,
        "keyVocab": [
            {"hi": hi, "ro": ro, "vi": vi, "gender": g} for (hi, ro, vi, g) in key_vocab
        ],
        "video": {
            "url": f"/media/video/{sid}.mp4",
            "durationSec": 66,
            "subtitles": {
                "devanagariVtt": f"/media/subtitles/{sid}_hi.vtt",
                "romanVtt": f"/media/subtitles/{sid}_ro.vtt",
                "vietnameseVtt": f"/media/subtitles/{sid}_vi.vtt",
            },
        },
        "shadowingAudio": {
            "url": f"/media/audio/comm/{sid}_shadowing.mp3",
            "timestampsUrl": f"/media/audio/comm/{sid}_timestamps.json",
        },
        "phrases": phrases,
        "dialogue": {
            "title": dialogue_title,
            "setting": dialogue_setting,
            "fullAudioUrl": f"/media/audio/comm/{sid}_dialogue_full.mp3",
            "lines": lines,
        },
        "quiz": quizzes,
    }


SCENARIOS = [
    # 1. DAILY GREETINGS & EVERYDAY COMMUNICATION
    build_scenario(
        1, "daily",
        "Giao tiếp thường ngày & Xã giao chuẩn mực",
        "दैनिक बातचीत और शिष्टाचार",
        "A0 – A1",
        "10 mẫu câu chào hỏi, giới thiệu, cảm ơn, xin lỗi, hỏi thăm sức khỏe và từ biệt dùng mỗi ngày trong xã hội Ấn Độ.",
        "Người Ấn Độ thường thêm kính ngữ जी (jī) sau tên hoặc chức danh (शर्मा जी, दीदी जी) và chắp tay chào नमस्ते vào mọi khung giờ trong ngày.",
        [
            ("नमस्ते", "namaste", "xin chào / tạm biệt", None),
            ("माफ़ कीजिए", "māf kījie", "xin lỗi / cho tôi hỏi", None),
            ("तबियत", "tabiyat", "sức khỏe", "f"),
            ("परिचय", "paricay", "sự giới thiệu", "m"),
            ("फिर मिलेंगे", "phir milẽge", "hẹn gặp lại", None),
        ],
        [
            ("नमस्ते! आपका क्या हाल है?", "namaste! āpkā kyā hāl hai?", "Xin chào! Dạo này ngài thế nào?", "Chào hỏi lịch sự với người mới gặp hoặc người lớn tuổi."),
            ("मैं बिलकुल ठीक हूँ, धन्यवाद। और आप?", "maĩ bilkul ṭhīk hū̃, dhanyavād. aur āp?", "Tôi hoàn toàn khỏe, cảm ơn. Còn ngài thì sao?", "Câu đáp chuẩn mực và hỏi lại đầy thiện chí."),
            ("मेरा नाम मिन्ह है, मैं वियतनाम से हूँ।", "merā nām minh hai, maĩ viyatnām se hū̃.", "Tên tôi là Minh, tôi đến từ Việt Nam.", "Mẫu câu giới thiệu tên và quốc tịch."),
            ("आपसे मिलकर बहुत खुशी हुई।", "āpse milkar bahut ḵẖuśī huī.", "Rất vui được gặp ngài.", "Dùng sau khi trao đổi tên lần đầu."),
            ("माफ़ कीजिए, मैं हिन्दी अभी सीख रहा हूँ।", "māf kījie, maĩ hindī abhī sīkh rahā hū̃.", "Xin lỗi, tôi hiện mới đang học tiếng Hindi.", "Rất hữu ích để người bản xứ nói chậm và rõ hơn."),
            ("कृपया थोड़ा धीरे बोलिए।", "kṛpayā thoṛā dhīre bolie.", "Làm ơn hãy nói chậm lại một chút.", "Câu cứu cánh quan trọng nhất cho người mới học."),
            ("क्या आप यह फिर से बोल सकते हैं?", "kyā āp yah phir se bol sakte haĩ?", "Ngài có thể nhắc lại câu đó được không?", "Yêu cầu lặp lại lịch sự."),
            ("कोई बात नहीं, चिंता मत कीजिए।", "koī bāt nahī̃, cintā mat kījie.", "Không có gì đâu, đừng lo lắng.", "Đáp lại lời xin lỗi hoặc cảm ơn."),
            ("बहुत-बहुत धन्यवाद, आपने बड़ी मदद की।", "bahut-bahut dhanyavād, āpne baṛī madad kī.", "Cảm ơn rất nhiều, ngài đã giúp đỡ tôi rất lớn.", "Bày tỏ lòng biết ơn trang trọng."),
            ("अच्छा, अब मैं चलता हूँ। फिर मिलेंगे!", "acchā, ab maĩ caltā hū̃. phir milẽge!", "Thôi, bây giờ tôi xin phép đi. Hẹn gặp lại!", "Cách chào tạm biệt tự nhiên của người Ấn (nam nói चलता, nữ nói चलती)."),
        ],
        "Gặp gỡ người bạn mới tại công viên Delhi",
        "Minh (nam) bắt chuyện lịch sự với Ananya (nữ) vào buổi sáng.",
        [
            ("Minh", "male", "नमस्ते जी! क्या मैं यहाँ बैठ सकता हूँ?", "namaste jī! kyā maĩ yahā̃ baiṭh saktā hū̃?", "Xin chào! Tôi có thể ngồi ở đây không?"),
            ("Ananya", "female", "जी हाँ, ज़रूर बैठिए। क्या आप यहाँ नए हैं?", "jī hā̃, zarūr baiṭhie. kyā āp yahā̃ nae haĩ?", "Vâng, xin mời ngồi. Anh mới đến đây à?"),
            ("Minh", "male", "जी, मेरा नाम मिन्ह है। मैं वियतनाम से आया हूँ।", "jī, merā nām minh hai. maĩ viyatnām se āyā hū̃.", "Vâng, tên tôi là Minh. Tôi từ Việt Nam sang."),
            ("Ananya", "female", "आपसे मिलकर खुशी हुई! आपकी हिन्दी तो बहुत साफ़ है।", "āpse milkar ḵẖuśī huī! āpkī hindī to bahut sāf hai.", "Rất vui được gặp anh! Tiếng Hindi của anh phát âm rõ thật đấy."),
            ("Minh", "male", "धन्यवाद, मैं अभी सीख रहा हूँ। कृपया थोड़ा धीरे बोलिए।", "dhanyavād, maĩ abhī sīkh rahā hū̃. kṛpayā thoṛā dhīre bolie.", "Cảm ơn chị, tôi mới đang học thôi. Xin chị nói chậm chút nhé."),
            ("Ananya", "female", "कोई बात नहीं! फिर मिलेंगे, नमस्ते।", "koī bāt nahī̃! phir milẽge, namaste.", "Không sao đâu! Hẹn gặp lại, chào anh."),
        ],
        [
            ("Nghe mẫu câu và chọn đúng ý nghĩa tiếng Việt:", 6, ["Làm ơn hãy nói chậm lại một chút.", "Tôi không biết đường.", "Hẹn gặp lại ngày mai.", "Rất vui được gặp ngài."], 0, "थोड़ा धीरे बोलिए = hãy nói chậm lại một chút."),
            ("Nghe câu chào tạm biệt và chọn đúng bản Devanagari:", 10, ["अच्छा, अब मैं चलता हूँ। फिर मिलेंगे!", "नमस्ते! आपका क्या हाल है?", "कोई बात नहीं, चिंता मत कीजिए।", "आपसे मिलकर बहुत खुशी हुई।"], 0, "चलता हूँ (hoặc चलती हूँ) là cách nói thành ngữ cho 'tôi xin phép đi về'."),
            ("Khi muốn nhờ người bản xứ lặp lại câu vừa nói, câu nào lịch sự nhất?", 7, ["क्या आप यह फिर से बोल सकते हैं?", "चुप रहो!", "मुझे नहीं मालूम।", "बाहर जाओ।"], 0, "फिर से (phir se) nghĩa là 'một lần nữa'."),
        ],
    ),

    # 2. AT THE AIRPORT & IMMIGRATION
    build_scenario(
        2, "airport",
        "Tại sân bay, Thủ tục nhập cảnh & Hành lý",
        "हवाई अड्डे पर बातचीत",
        "A1",
        "10 mẫu câu thiết yếu khi làm thủ tục check-in, qua hải quan, tìm cổng lên máy bay, nhận hành lý và gọi taxi rời sân bay Ấn Độ.",
        "Tại các sân bay lớn như Delhi (IGI) hay Mumbai, nhiều từ chuyên ngành hàng không dùng song song cả tiếng Anh Ấn hóa (बोर्डिंग पास, पासपोर्ट) lẫn từ Hindi (हवाई अड्डा, सामान).",
        [
            ("हवाई अड्डा", "havāī aḍḍā", "sân bay", "m"),
            ("हवाई जहाज़", "havāī jahāz", "máy bay", "m"),
            ("सामान", "sāmān", "hành lý, đồ đạc", "m"),
            ("पासपोर्ट", "pāsporṭ", "hộ chiếu", "m"),
            ("उड़ान", "uṛān", "chuyến bay", "f"),
        ],
        [
            ("यह लीजिए मेरा पासपोर्ट और टिकट।", "yah lījie merā pāsporṭ aur ṭikaṭ.", "Đây là hộ chiếu và vé máy bay của tôi.", "Đưa giấy tờ tại quầy check-in hoặc nhập cảnh."),
            ("मैं घूमने के लिए दो हफ़्ते भारत आया हूँ।", "maĩ ghūmne ke lie do hafte bhārat āyā hū̃.", "Tôi đến Ấn Độ hai tuần để du lịch.", "Trả lời câu hỏi mục đích nhập cảnh của hải quan."),
            ("मेरी उड़ान किस गेट से जाएगी?", "merī uṛān kis geṭ se jāegī?", "Chuyến bay của tôi khởi hành ở cổng nào?", "Hỏi số cổng lên máy bay (उड़ान giống cái)."),
            ("बोर्डिंग किस समय शुरू होगी?", "borḍiṅg kis samay śurū hogī?", "Mấy giờ bắt đầu lên máy bay?", "Hỏi giờ boarding tại sân bay."),
            ("क्या मुझे खिड़की वाली सीट मिल सकती है?", "kyā mujhe khiṛkī vālī sīṭ mil saktī hai?", "Tôi có thể xin ghế cạnh cửa sổ không?", "Dùng hậu tố -वाली từ Rupert Snell Unit 10.5."),
            ("सामान कहाँ से मिलेगा?", "sāmān kahā̃ se milegā?", "Tôi nhận hành lý ký gửi ở khu vực nào?", "Hỏi băng chuyền hành lý (baggage claim)."),
            ("मेरा एक सूटकेस अभी तक नहीं आया है।", "merā ek sūṭkes abhī tak nahī̃ āyā hai.", "Một chiếc vali của tôi đến giờ vẫn chưa ra.", "Báo thất lạc hành lý tại quầy Lost & Found."),
            ("क्या यहाँ मुद्रा बदलने का काउंटर है?", "kyā yahā̃ mudrā badalne kā kāuṇṭar hai?", "Ở đây có quầy đổi tiền ngoại tệ không?", "Đổi USD/VND sang đồng Rupee Ấn Độ."),
            ("प्रीपेड टैक्सी काउंटर किस तरफ़ है?", "prīpeḍ ṭaiksī kāuṇṭar kis taraf hai?", "Quầy taxi trả trước nằm ở phía nào?", "Mẹo an toàn khi hạ cánh ở sân bay Delhi/Mumbai."),
            ("क्या मेरी फ़्लाइट समय पर है या देर से है?", "kyā merī flāiṭ samay par hai yā der se hai?", "Chuyến bay của tôi đúng giờ hay bị trễ?", "Hỏi trạng thái chuyến bay."),
        ],
        "Làm thủ tục và hỏi đường tại sân bay Indira Gandhi",
        "Hành khách Minh hỏi nhân viên mặt đất Priya về cổng bay và hành lý.",
        [
            ("Priya", "female", "नमस्ते सर, कृपया अपना पासपोर्ट और टिकट दिखाइए।", "namaste sar, kṛpayā apnā pāsporṭ aur ṭikaṭ dikhāie.", "Xin chào anh, vui lòng cho xem hộ chiếu và vé ạ."),
            ("Minh", "male", "यह लीजिए। क्या मुझे खिड़की वाली सीट मिल सकती है?", "yah lījie. kyā mujhe khiṛkī vālī sīṭ mil saktī hai?", "Đây ạ. Tôi có thể lấy ghế cạnh cửa sổ được không?"),
            ("Priya", "female", "जी हाँ, सीट नंबर बारह ए मिल गई है। यह आपका बोर्डिंग पास है।", "jī hā̃, sīṭ nambar bārah e mil gaī hai. yah āpkā borḍiṅg pās hai.", "Vâng được ạ, ghế số 12A. Đây là thẻ lên máy bay của anh."),
            ("Minh", "male", "धन्यवाद। मेरी उड़ान किस गेट से जाएगी?", "dhanyavād. merī uṛān kis geṭ se jāegī?", "Cảm ơn. Chuyến bay của tôi đi từ cổng nào vậy?"),
            ("Priya", "female", "गेट नंबर सात से। बोर्डिंग चार बजे शुरू होगी।", "geṭ nambar sāt se. borḍiṅg cār baje śurū hogī.", "Từ cổng số 7 ạ. Lên máy bay bắt đầu lúc 4 giờ."),
            ("Minh", "male", "बहुत शुक्रिया, आपका दिन शुभ हो।", "bahut śukriyā, āpkā din śubh ho.", "Cảm ơn rất nhiều, chúc chị một ngày tốt lành."),
        ],
        [
            ("Nghe câu hỏi tại sân bay và chọn nghĩa đúng:", 3, ["Chuyến bay của tôi khởi hành ở cổng nào?", "Quầy đổi tiền ở đâu?", "Tôi bị mất hộ chiếu.", "Vali của tôi quá nặng."], 0, "उड़ान (chuyến bay) + किस गेट से (từ cổng nào)."),
            ("Nghe câu báo sự cố hành lý và chọn đáp án đúng:", 7, ["मेरा एक सूटकेस अभी तक नहीं आया है।", "सामान कहाँ से मिलेगा?", "यह लीजिए मेरा पासपोर्ट।", "प्रीपेड टैक्सी किस तरफ़ है?"], 0, "अभी तक नहीं आया है = 'đến giờ vẫn chưa đến'."),
            ("Cụm từ 'खिड़की वाली सीट' có nghĩa là gì?", 5, ["Ghế cạnh cửa sổ", "Ghế lối đi", "Cửa thoát hiểm", "Phòng chờ sân bay"], 0, "खिड़की (cửa sổ) + hậu tố -वाली gắn với सीट [f.]."),
        ],
    ),

    # 3. AT THE MARKET & BARGAINING
    build_scenario(
        3, "market",
        "Đi chợ, Mua sắm & Mặc cả giá",
        "बाज़ार और ख़रीदारी",
        "A1",
        "10 mẫu câu hỏi giá, xem hàng, chọn cỡ/màu, mặc cả khéo léo và thanh toán tiền lẻ khi đi chợ truyền thống Ấn Độ.",
        "Theo Appendix 2 của Rupert Snell (*Money and Shopping*), khi mặc cả ở chợ Ấn Độ, hãy dùng thái độ vui vẻ và mẫu câu lịch sự 'भाव कुछ कम कर दीजिए' (bớt giá chút đi nhé).",
        [
            ("दाम / क़ीमत", "dām / qīmat", "giá cả", "m"),
            ("सस्ता", "sastā", "rẻ tiền", None),
            ("महँगा", "mahãgā", "đắt tiền", None),
            ("खुले पैसे", "khule paise", "tiền lẻ", "m"),
            ("दुकानदार", "dukāndār", "chủ cửa hàng", "m"),
        ],
        [
            ("भैया, यह कितने का है?", "bhaiyā, yah kitne kā hai?", "Anh ơi, cái này giá bao nhiêu tiền?", "Hỏi giá đồ vật giống đực (dùng कितने की cho vật giống cái như साड़ी)."),
            ("इसका सही दाम क्या है?", "iskā sahī dām kyā hai?", "Giá chuẩn của món này là bao nhiêu?", "Hỏi giá trực diện, lịch sự."),
            ("यह तो बहुत महँगा है, थोड़ा कम कीजिए।", "yah to bahut mahãgā hai, thoṛā kam kījie.", "Cái này đắt quá, bớt giá xuống một chút đi ạ.", "Câu mặc cả chuẩn mực và hiệu quả nhất."),
            ("क्या आपके पास दूसरा रंग है?", "kyā āpke pās dūsrā raṅg hai?", "Cửa hàng có màu khác không?", "Hỏi thêm màu sắc khi mua vải/áo kurta."),
            ("कृपया एक किलो ताज़े आम दीजिए।", "kṛpayā ek kilo tāze ām dījie.", "Làm ơn cho tôi một ký xoài tươi.", "Mua trái cây và thực phẩm theo cân ký."),
            ("केले तुम कैसे दे रहे हो?", "kele tum kaise de rahe ho?", "Chuối bạn đang bán giá thế nào đấy?", "Câu khẩu ngữ kinh điển từ Rupert Snell Appendix 2."),
            ("मैं सिर्फ़ देख रहा हूँ, धन्यवाद।", "maĩ sirf dekh rahā hū̃, dhanyavād.", "Tôi chỉ xem qua thôi, cảm ơn.", "Từ chối khéo khi chưa muốn mua."),
            ("कुल मिलाकर कितना हुआ?", "kul milākar kitnā huā?", "Tính tổng cộng tất cả là bao nhiêu tiền?", "Chốt hóa đơn khi mua nhiều món."),
            ("मेरे पास खुले पैसे नहीं हैं।", "mere pās khule paise nahī̃ haĩ.", "Tôi không có tiền lẻ.", "Báo trước khi đưa tờ tiền mệnh giá lớn."),
            ("क्या यहाँ कार्ड या यूपीआई चलता है?", "kyā yahā̃ kārḍ yā yūpīāī caltā hai?", "Ở đây có nhận thẻ hoặc thanh toán UPI không?", "Rất thực tế tại Ấn Độ hiện đại."),
        ],
        "Mặc cả mua áo Kurta tại chợ Janpath",
        "Khách hàng Lan (nữ) hỏi mua áo và mặc cả với chủ tiệm Ramesh (nam).",
        [
            ("Lan", "female", "भैया, यह नीला कुरता कितने का है?", "bhaiyā, yah nīlā kurtā kitne kā hai?", "Anh ơi, chiếc áo kurta màu xanh này bao nhiêu tiền?"),
            ("Ramesh", "male", "मैडम, यह बहुत बढ़िया सूती कपड़ा है — आठ सौ रुपये का है।", "maiḍam, yah bahut baṛhiyā sūtī kapṛā hai — āṭh sau rupaye kā hai.", "Thưa cô, đây là vải cotton cực đẹp — tám trăm rupee ạ."),
            ("Lan", "female", "आठ सौ तो बहुत महँगा है! भाव कुछ कम कर दीजिए।", "āṭh sau to bahut mahãgā hai! bhāv kuch kam kar dījie.", "Tám trăm đắt quá! Anh bớt giá xuống một chút đi."),
            ("Ramesh", "male", "चलिए, आपके लिए छह सौ रुपये लगा दूँगा।", "calie, āpke lie chah sau rupaye lagā dū̃gā.", "Thôi được, để riêng cho cô giá sáu trăm rupee nhé."),
            ("Lan", "female", "पाँच सौ पचास ठीक रहेगा? मैं दो कुरते लूँगी।", "pā̃c sau pacās ṭhīk rahegā? maĩ do kurte lū̃gī.", "Năm trăm rưỡi có được không? Tôi sẽ lấy hai chiếc."),
            ("Ramesh", "male", "अच्छा जी, ठीक है! कुल मिलाकर ग्यारह सौ रुपये हुए।", "acchā jī, ṭhīk hai! kul milākar gyārah sau rupaye hue.", "Vâng được luôn! Tổng cộng là một nghìn một trăm rupee ạ."),
        ],
        [
            ("Nghe mẫu câu mua sắm và chọn ý nghĩa đúng:", 8, ["Tính tổng cộng tất cả là bao nhiêu?", "Cái này có màu khác không?", "Tôi chỉ xem thôi.", "Cho tôi một ký xoài."], 0, "कुल मिलाकर (kul milākar) = tính gộp / tổng cộng."),
            ("Nghe câu về tiền thanh toán và chọn bản Devanagari đúng:", 9, ["मेरे पास खुले पैसे नहीं हैं।", "यह तो बहुत महँगा है।", "भैया, यह कितने का है?", "कुल मिलाकर कितना हुआ?"], 0, "खुले पैसे (khule paise) = tiền lẻ."),
            ("Từ nào có nghĩa là 'đắt tiền' đối lập với सस्ता (rẻ)?", 3, ["महँगा (mahãgā)", "ताज़ा (tāzā)", "साफ़ (sāf)", "छोटा (choṭā)"], 0, "सस्ता (rẻ) đối lập trực tiếp với महँगा (đắt)."),
        ],
    ),

    # 4. AT SCHOOL & UNIVERSITY
    build_scenario(
        4, "school",
        "Trong trường học, Lớp học & Học thuật",
        "स्कूल और कक्षा में बातचीत",
        "A1 – A2",
        "10 mẫu câu trao đổi với giáo sư, bạn học, hỏi nghĩa từ mới, xin phép phát biểu và thảo luận bài tập trong môi trường học đường.",
        "Trong trường học Ấn Độ, sinh viên gọi giáo viên là अध्यापक जी (thầy), अध्यापिका जी (cô), hoặc सर / मैडम đi kèm đại từ kính trọng आप.",
        [
            ("कक्षा", "kakṣā", "lớp học", "f"),
            ("परीक्षा", "parīkṣā", "kỳ thi, bài kiểm tra", "f"),
            ("पुस्तकालय", "pustakālay", "thư viện", "m"),
            ("सवाल", "savāl", "câu hỏi", "m"),
            ("अर्थ / मतलब", "arth / matlab", "ý nghĩa", "m"),
        ],
        [
            ("अध्यापक जी, क्या मैं अंदर आ सकता हूँ?", "adhyāpak jī, kyā maĩ andar ā saktā hū̃?", "Thưa thầy, em có thể vào lớp không ạ?", "Xin phép lịch sự trước khi bước vào lớp."),
            ("मुझे यह व्याकरण समझ में नहीं आया।", "mujhe yah vyākaraṇ samajh mẽ nahī̃ āyā.", "Em chưa hiểu rõ phần ngữ pháp này.", "Cấu trúc 'समझ में आना' (đi vào sự hiểu biết — Rupert Snell)."),
            ("कृपया इस शब्द का अर्थ बताइए।", "kṛpayā is śabd kā arth batāie.", "Xin thầy/cô giải thích nghĩa của từ này ạ.", "Hỏi nghĩa từ vựng trong giờ học."),
            ("इसे हिन्दी में क्या कहते हैं?", "ise hindī mẽ kyā kahte haĩ?", "Cái này trong tiếng Hindi gọi là gì?", "Câu hỏi vàng mở rộng từ vựng trực tiếp bằng tiếng Hindi (Snell 6.1)."),
            ("कृपया बोर्ड पर लिख दीजिए।", "kṛpayā borḍ par likh dījie.", "Xin vui lòng viết lên bảng giúp em ạ.", "Nhờ ghi chính tả Devanagari lên bảng."),
            ("आज का गृहकार्य क्या है?", "āj kā gṛhkāry kyā hai?", "Bài tập về nhà hôm nay là gì vậy?", "Hỏi bài tập cuối buổi học."),
            ("मेरा एक छोटा-सा सवाल है।", "merā ek choṭā-sā savāl hai.", "Em có một câu hỏi nho nhỏ ạ.", "Xin phát biểu trong giảng đường."),
            ("पुस्तकालय कितने बजे तक खुला रहता है?", "pustakālay kitne baje tak khulā rahtā hai?", "Thư viện mở cửa đến mấy giờ vậy?", "Hỏi giờ hoạt động của thư viện đại học."),
            ("हमारी परीक्षा अगले सोमवार को है।", "hamārī parīkṣā agle somvār ko hai.", "Kỳ thi của chúng ta diễn ra vào thứ Hai tuần tới.", "Trao đổi lịch thi với bạn học."),
            ("चलो, साथ मिलकर अभ्यास करते हैं।", "calo, sāth milkar abhyās karte haĩ.", "Nào, chúng ta hãy cùng nhau ôn tập nhé.", "Rủ bạn cùng học nhóm."),
        ],
        "Hỏi bài thầy giáo sau giờ ngữ pháp",
        "Sinh viên Minh trao đổi với cô giáo Sharma về quy tắc tiểu từ ने.",
        [
            ("Minh", "male", "अध्यापिका जी, मेरा एक सवाल है। क्या आपके पास दो मिनट हैं?", "adhyāpikā jī, merā ek savāl hai. kyā āpke pās do minaṭ haĩ?", "Thưa cô, em có một câu hỏi. Cô có rảnh hai phút không ạ?"),
            ("Sharma", "female", "हाँ मिन्ह, ज़रूर पूछो। किस पाठ में समस्या है?", "hā̃ minh, zarūr pūcho. kis pāṭh mẽ samasyā hai?", "Ừ Minh, cứ hỏi đi em. Em vướng ở bài nào?"),
            ("Minh", "male", "मुझे पाठ उन्नीस में 'ने' का नियम पूरा समझ में नहीं आया।", "mujhe pāṭh unnīs mẽ 'ne' kā niyam pūrā samajh mẽ nahī̃ āyā.", "Em chưa hiểu trọn vẹn quy tắc 'ne' ở Bài 19 ạ."),
            ("Sharma", "female", "देखो, जब क्रिया भूतकाल में सकर्मक हो, तो कर्ता के साथ 'ने' लगता है।", "dekho, jab kriyā bhūtkāl mẽ sakarmak ho, to kartā ke sāth 'ne' lagtā hai.", "Xem này, khi ngoại động từ ở thì quá khứ hoàn thành thì chủ ngữ đi với 'ne'."),
            ("Minh", "male", "अब समझ गया! कृपया एक उदाहरण बोर्ड पर लिख दीजिए।", "ab samajh gayā! kṛpayā ek udāharaṇ borḍ par likh dījie.", "Giờ em hiểu rồi ạ! Cô viết giúp em một ví dụ lên bảng nhé."),
            ("Sharma", "female", "बहुत बढ़िया! कल कक्षा में हम इसका और अभ्यास करेंगे।", "bahut baṛhiyā! kal kakṣā mẽ ham iskā aur abhyās karẽge.", "Tốt lắm! Ngày mai trên lớp chúng ta sẽ luyện thêm phần này."),
        ],
        [
            ("Nghe mẫu câu học thuật và chọn nghĩa tiếng Việt đúng:", 4, ["Cái này trong tiếng Hindi gọi là gì?", "Thư viện ở tầng mấy?", "Khi nào có kỳ thi?", "Bài tập hôm nay rất khó."], 0, "इसे हिन्दी में क्या कहते हैं? = Người ta gọi cái này là gì trong tiếng Hindi?"),
            ("Nghe câu sinh viên hỏi giáo viên và chọn đúng bản Devanagari:", 2, ["मुझे यह व्याकरण समझ में नहीं आया।", "आज का गृहकार्य क्या है?", "कृपया बोर्ड पर लिख दीजिए।", "हमारी परीक्षा सोमवार को है।"], 0, "व्याकरण (vyākaraṇ) = ngữ pháp."),
            ("Từ 'पुस्तकालय' (पुस्तक + आलय) có nghĩa là gì?", 8, ["Thư viện (nhà của sách)", "Hiệu thuốc", "Phòng thi", "Ký túc xá"], 0, "पुस्तक (sách) + आलय (nơi chứa) → thư viện."),
        ],
    ),

    # 5. RESTAURANT & CHAI STALL
    build_scenario(
        5, "restaurant",
        "Nhà hàng, Quán trà & Gọi món ăn",
        "रेस्तराँ और चाय की दुकान पर",
        "A1",
        "10 mẫu câu đặt bàn, gọi món chay/mặn, chỉnh độ cay, gọi trà masala và tính tiền tại nhà hàng hay quán trà Ấn Độ.",
        "Ẩm thực Ấn Độ phân biệt rất rõ đồ chay (शाकाहारी — śākāhārī) và đồ mặn (मांसाहारी — mā̃sāhārī). Luôn dặn 'मिर्च कम डालिए' nếu bạn không ăn cay được.",
        [
            ("शाकाहारी", "śākāhārī", "đồ ăn chay", None),
            ("मिर्च", "mirc", "ớt, vị cay", "f"),
            ("बिल", "bil", "hóa đơn tính tiền", "m"),
            ("स्वादिष्ट", "svādiṣṭ", "ngon miệng", None),
            ("नाश्ता", "nāśtā", "bữa sáng / ăn nhẹ", "m"),
        ],
        [
            ("दो लोगों के लिए एक मेज़ चाहिए।", "do logõ ke lie ek mez cāhie.", "Cho chúng tôi một bàn cho hai người.", "Đặt chỗ khi bước vào nhà hàng."),
            ("कृपया मेन्यू दिखाइए, आज क्या ख़ास है?", "kṛpayā menyū dikhāie, āj kyā ḵẖās hai?", "Làm ơn cho xem thực đơn, hôm nay có món gì đặc biệt?", "Hỏi món đặc sản trong ngày."),
            ("मैं शाकाहारी खाना पसंद करता हूँ।", "maĩ śākāhārī khānā pasand kartā hū̃.", "Tôi thích dùng đồ ăn chay.", "Báo rõ chế độ ăn với phục vụ."),
            ("कृपया खाने में मिर्च कम डालिए।", "kṛpayā khāne mẽ mirc kam ḍālie.", "Làm ơn cho ít ớt vào món ăn giúp tôi.", "Rất quan trọng khi ăn tại Bắc Ấn."),
            ("हमें एक थाली, दाल और दो नान दीजिए।", "hamẽ ek thālī, dāl aur do nān dījie.", "Cho chúng tôi một mâm thali, đậu lăng và hai bánh naan.", "Gọi các món kinh điển nhất của Ấn Độ."),
            ("पीने के लिए एक बोतल साफ़ पानी लाइए।", "pīne ke lie ek botal sāf pānī lāie.", "Mang giúp một chai nước sạch để uống nhé.", "Gọi nước đóng chai an toàn."),
            ("भैया, दो कप गरम मसाला चाय देना।", "bhaiyā, do kap garam masālā cāy denā.", "Anh ơi, cho hai tách trà masala nóng nhé.", "Gọi trà tại quán trà vỉa hè (chaiwala)."),
            ("खाना बहुत स्वादिष्ट था, धन्यवाद!", "khānā bahut svādiṣṭ thā, dhanyavād!", "Bữa ăn rất ngon miệng, cảm ơn nhiều!", "Khen món ăn sau khi dùng bữa."),
            ("कृपया बिल ले आइए।", "kṛpayā bil le āie.", "Làm ơn mang hóa đơn tính tiền ra giúp tôi.", "Yêu cầu thanh toán lịch sự."),
            ("क्या इसे पैक कर सकते हैं?", "kyā ise paik kar sakte haĩ?", "Nhà hàng có thể gói phần này mang về không?", "Xin gói đồ ăn thừa mang về."),
        ],
        "Gọi bữa trưa tại nhà hàng truyền thống",
        "Thực khách Minh và phục vụ Sunita trao đổi về món ăn và độ cay.",
        [
            ("Sunita", "female", "नमस्ते सर, स्वागत है! आप क्या लेना पसंद करेंगे?", "namaste sar, svāgat hai! āp kyā lenā pasand karẽge?", "Xin chào anh, chào mừng đến quán! Anh muốn dùng món gì ạ?"),
            ("Minh", "male", "नमस्ते। मुझे एक शाकाहारी थाली और एक गिलास लस्सी चाहिए।", "namaste. mujhe ek śākāhārī thālī aur ek gilās lassī cāhie.", "Chào chị. Cho tôi một phần thali chay và một ly lassi."),
            ("Sunita", "female", "जी ज़रूर। क्या आप ज़्यादा मसाला खाते हैं या कम?", "jī zarūr. kyā āp zyādā masālā khāte haĩ yā kam?", "Vâng ạ. Anh ăn nhiều gia vị cay hay ăn ít ạ?"),
            ("Minh", "male", "कृपया मिर्च बहुत कम डालिए। और एक बोतल पानी भी लाइए।", "kṛpayā mirc bahut kam ḍālie. aur ek botal pānī bhī lāie.", "Làm ơn cho thật ít ớt thôi. Và mang thêm một chai nước nhé."),
            ("Sunita", "female", "ठीक है सर, दस मिनट में गरम खाना आ जाएगा।", "ṭhīk hai sar, das minaṭ mẽ garam khānā ā jāegā.", "Vâng ạ, mười phút nữa đồ ăn nóng sẽ lên ngay."),
            ("Minh", "male", "धन्यवाद, खाना बहुत स्वादिष्ट लग रहा है!", "dhanyavād, khānā bahut svādiṣṭ lag rahā hai!", "Cảm ơn, đồ ăn trông ngon quá!"),
        ],
        [
            ("Nghe câu yêu cầu điều chỉnh món ăn và chọn nghĩa đúng:", 4, ["Làm ơn cho ít ớt vào món ăn.", "Cho tôi thêm đường vào trà.", "Món này hơi nguội.", "Cho tôi hóa đơn."], 0, "मिर्च कम डालिए = cho ít ớt."),
            ("Nghe câu gọi tính tiền và chọn bản Devanagari đúng:", 9, ["कृपया बिल ले आइए।", "खाना बहुत स्वादिष्ट था।", "कृपया मेन्यू दिखाइए।", "दो लोगों के लिए मेज़ चाहिए।"], 0, "बिल ले आइए = mang hóa đơn ra."),
            ("Từ 'शाकाहारी' dùng để chỉ loại thực phẩm nào?", 3, ["Đồ ăn chay", "Đồ ăn cay", "Đồ uống lạnh", "Món tráng miệng"], 0, "शाक (rau củ) + आहारी → người/món ăn chay."),
        ],
    ),

    # 6. DIRECTIONS, TRAIN & AUTO-RICKSHAW
    build_scenario(
        6, "transport",
        "Hỏi đường, Tàu hỏa & Xe Auto-Rickshaw",
        "रास्ता पूछना और यातायात",
        "A1 – A2",
        "10 mẫu câu hỏi đường trái/phải/thẳng, thương lượng giá xe auto-rickshaw, mua vé tàu hỏa và hỏi trạm dừng.",
        "Khi đi xe auto-rickshaw ở Ấn Độ, hãy thống nhất giá trước ('कितने रुपये लेंगे?') hoặc yêu cầu bật đồng hồ ('मीटर से चलिए').",
        [
            ("सीधे", "sīdhe", "đi thẳng", None),
            ("दाहिने", "dāhine", "bên phải", None),
            ("बाएँ", "bāẽ", "bên trái", None),
            ("स्टेशन", "sṭeśan", "nhà ga", "m"),
            ("किराया", "kirāyā", "tiền vé / giá cước", "m"),
        ],
        [
            ("माफ़ कीजिए, रेलवे स्टेशन किस तरफ़ है?", "māf kījie, relve sṭeśan kis taraf hai?", "Xin lỗi, nhà ga tàu hỏa nằm về phía nào ạ?", "Hỏi phương hướng chung."),
            ("यहाँ से ताज महल कितनी दूर है?", "yahā̃ se tāj mahal kitnī dūr hai?", "Từ đây đến Taj Mahal bao xa?", "Hỏi khoảng cách (दूर thường đi với कितनी)."),
            ("सीधे जाइए और फिर बाएँ मुड़ जाइए।", "sīdhe jāie aur phir bāẽ muṛ jāie.", "Hãy đi thẳng rồi sau đó rẽ trái.", "Chỉ đường cơ bản với động từ ghép मुड़ जाना."),
            ("क्या मैं पैदल जा सकता हूँ?", "kyā maĩ paidal jā saktā hū̃?", "Tôi có thể đi bộ tới đó được không?", "पैदल (paidal) = đi bộ."),
            ("भैया, नई दिल्ली स्टेशन चलेंगे? किराया कितना होगा?", "bhaiyā, naī dillī sṭeśan calẽge? kirāyā kitnā hogā?", "Anh ơi có chạy tới ga New Delhi không? Giá cước bao nhiêu?", "Gọi xe auto-rickshaw và hỏi giá trước."),
            ("कृपया मीटर से चलिए।", "kṛpayā mīṭar se calie.", "Làm ơn chạy tính tiền theo đồng hồ ạ.", "Câu nói chuẩn khi đi taxi/auto tại Mumbai hoặc Delhi."),
            ("यहीं पर रोक दीजिए, धन्यवाद।", "yahī̃ par rok dījie, dhanyavād.", "Xin dừng ngay tại đây nhé, cảm ơn.", "Yêu cầu tài xế dừng xe đúng điểm."),
            ("वाराणसी के लिए अगली ट्रेन कब छूटेगी?", "vārāṇasī ke lie aglī ṭren kab chūṭegī?", "Chuyến tàu tiếp theo đi Varanasi mấy giờ khởi hành?", "छूटना dùng cho tàu/xe khởi hành (Rupert Snell 12.2)."),
            ("यह ट्रेन किस प्लेटफ़ॉर्म पर आएगी?", "yah ṭren kis pleṭfŏrm par āegī?", "Chuyến tàu này sẽ vào sân ga số mấy?", "Hỏi số platform tại ga tàu Ấn Độ."),
            ("मुझे जयपुर के लिए दो टिकट चाहिए।", "mujhe jaypur ke lie do ṭikaṭ cāhie.", "Tôi muốn mua hai vé đi Jaipur.", "Mua vé tại quầy."),
        ],
        "Bắt xe Auto-Rickshaw ra ga tàu",
        "Du khách Lan gọi xe auto của tài xế Vikram để kịp chuyến tàu đi Agra.",
        [
            ("Lan", "female", "भैया, क्या आप रेलवे स्टेशन चलेंगे?", "bhaiyā, kyā āp relve sṭeśan calẽge?", "Anh ơi, anh có chạy ra nhà ga tàu hỏa không?"),
            ("Vikram", "male", "जी मैडम, बैठिए। डेढ़ सौ रुपये लगेंगे।", "jī maiḍam, baiṭhie. ḍeṛh sau rupaye lagẽge.", "Có ạ thưa cô, mời lên xe. Hết một trăm rưỡi rupee nhé."),
            ("Lan", "female", "एक सौ बीस ठीक है? स्टेशन यहाँ से ज़्यादा दूर नहीं है।", "ek sau bīs ṭhīk hai? sṭeśan yahā̃ se zyādā dūr nahī̃ hai.", "Một trăm hai mươi được không? Nhà ga cách đây đâu có xa."),
            ("Vikram", "male", "चलिए ठीक है, जल्दी बैठिए। आपकी ट्रेन कितने बजे है?", "calie ṭhīk hai, jaldī baiṭhie. āpkī ṭren kitne baje hai?", "Thôi được, mời cô lên nhanh. Tàu của cô mấy giờ chạy?"),
            ("Lan", "female", "साढ़े चार बजे छूटेगी। कृपया थोड़ा जल्दी चलिए।", "sāṛhe cār baje chūṭegī. kṛpayā thoṛā jaldī calie.", "Bốn giờ rưỡi tàu chạy. Nhờ anh đi nhanh một chút nhé."),
            ("Vikram", "male", "चिंता मत कीजिए, हम दस मिनट में पहुँच जाएँगे।", "cintā mat kījie, ham das minaṭ mẽ pahũc jāẽge.", "Cô đừng lo, mười phút nữa chúng ta sẽ tới nơi."),
        ],
        [
            ("Nghe chỉ dẫn đường và chọn đúng hướng rẽ:", 3, ["Đi thẳng rồi rẽ trái", "Đi thẳng rồi rẽ phải", "Quay ngược lại", "Đi qua cầu rồi dừng"], 0, "सीधे (thẳng) + बाएँ मुड़ जाइए (rẽ trái)."),
            ("Nghe câu yêu cầu tài xế dừng xe và chọn bản Devanagari đúng:", 7, ["यहीं पर रोक दीजिए, धन्यवाद।", "कृपया मीटर से चलिए।", "क्या मैं पैदल जा सकता हूँ?", "किराया कितना होगा?"], 0, "रोक दीजिए = xin hãy dừng lại."),
            ("Từ 'किराया' (kirāyā) có nghĩa là gì?", 5, ["Tiền vé / cước xe / tiền thuê", "Đường cao tốc", "Bản đồ thành phố", "Hành lý xách tay"], 0, "किराया dùng cho cả giá cước xe lẫn tiền thuê phòng."),
        ],
    ),

    # 7. HOTEL & ACCOMMODATION
    build_scenario(
        7, "hotel",
        "Khách sạn & Lưu trú",
        "होटल में ठहरना",
        "A1 – A2",
        "10 mẫu câu đặt phòng, hỏi giá theo đêm, kiểm tra tiện nghi (nước nóng, Wi-Fi, bữa sáng), báo sự cố phòng và trả phòng.",
        "Khi thuê phòng tại Ấn Độ, từ 'ठहरना' (ṭhaharnā) dùng riêng cho 'ở trọ/lưu trú tạm thời tại khách sạn', khác với 'रहना' (sống lâu dài).",
        [
            ("कमरा", "kamrā", "phòng nghỉ", "m"),
            ("चाबी", "cābī", "chìa khóa", "f"),
            ("आरक्षण", "ārakṣaṇ", "đặt trước (booking)", "m"),
            ("बिजली", "bijlī", "điện", "f"),
            ("तौलिया", "tauliyā", "khăn tắm", "m"),
        ],
        [
            ("नमस्ते, मैंने तीन रातों के लिए कमरा बुक किया है।", "namaste, maĩne tīn rātõ ke lie kamrā buk kiyā hai.", "Xin chào, tôi đã đặt phòng cho ba đêm.", "Nhận phòng khi đã đặt trước."),
            ("क्या आज रात के लिए कोई साफ़ कमरा ख़ाली है?", "kyā āj rāt ke lie koī sāf kamrā ḵẖālī hai?", "Tối nay khách sạn còn phòng sạch nào trống không?", "Hỏi phòng trực tiếp không đặt trước."),
            ("एक रात का किराया कितना है?", "ek rāt kā kirāyā kitnā hai?", "Giá thuê phòng một đêm là bao nhiêu?", "Hỏi giá theo đêm."),
            ("क्या किराए में सुबह का नाश्ता शामिल है?", "kyā kirāe mẽ subah kā nāśtā śāmil hai?", "Giá phòng đã bao gồm bữa sáng chưa?", "शामिल होना = được bao gồm."),
            ("क्या कमरे में गरम पानी और वाई-फ़ाई है?", "kyā kamre mẽ garam pānī aur vāī-fāī hai?", "Trong phòng có nước nóng và Wi-Fi không?", "Kiểm tra tiện nghi cơ bản trước khi nhận phòng."),
            ("कृपया एक साफ़ तौलिया और कंबल भेज दीजिए।", "kṛpayā ek sāf tauliyā aur kambal bhej dījie.", "Làm ơn gửi giúp một khăn tắm sạch và một chiếc chăn.", "Yêu cầu dịch vụ buồng phòng."),
            ("मेरे कमरे का एसी ठीक से काम नहीं कर रहा है।", "mere kamre kā esī ṭhīk se kām nahī̃ kar rahā hai.", "Điều hòa trong phòng tôi không hoạt động bình thường.", "Báo sự cố kỹ thuật lịch sự."),
            ("कृपया कमरे की चाबी यहाँ रख लीजिए।", "kṛpayā kamre kī cābī yahā̃ rakh lījie.", "Nhờ lễ tân giữ giúp chìa khóa phòng ở đây nhé.", "Gửi chìa khóa khi ra ngoài."),
            ("चेक-आउट का समय कितने बजे है?", "cek-āuṭ kā samay kitne baje hai?", "Mấy giờ là giờ trả phòng?", "Hỏi giờ check-out."),
            ("मैं कल सुबह आठ बजे चेक-आउट करूँगा।", "maĩ kal subah āṭh baje cek-āuṭ karū̃gā.", "Sáng mai tám giờ tôi sẽ làm thủ tục trả phòng.", "Báo trước giờ rời khách sạn."),
        ],
        "Nhận phòng tại khách sạn ở Jaipur",
        "Du khách Minh trao đổi với lễ tân Neha về tiện nghi và giờ ăn sáng.",
        [
            ("Neha", "female", "नमस्ते सर, होटल जयपुर में आपका स्वागत है।", "namaste sar, hoṭal jaypur mẽ āpkā svāgat hai.", "Xin chào anh, chào mừng đến khách sạn Jaipur ạ."),
            ("Minh", "male", "धन्यवाद। मैंने दो रातों के लिए कमरा बुक किया है, नाम मिन्ह है।", "dhanyavād. maĩne do rātõ ke lie kamrā buk kiyā hai, nām minh hai.", "Cảm ơn. Tôi đã đặt phòng hai đêm dưới tên Minh."),
            ("Neha", "female", "जी मिल गया! आपका कमरा दूसरी मंज़िल पर है, नंबर दो सौ पाँच।", "jī mil gayā! āpkā kamrā dūsrī mãzil par hai, nambar do sau pā̃c.", "Dạ thấy rồi ạ! Phòng của anh ở tầng hai, số 205."),
            ("Minh", "male", "क्या किराए में सुबह का नाश्ता शामिल है?", "kyā kirāe mẽ subah kā nāśtā śāmil hai?", "Giá phòng đã bao gồm bữa sáng chưa chị?"),
            ("Neha", "female", "जी हाँ, नाश्ता सुबह सात से दस बजे तक मिलता है। यह लीजिए चाबी।", "jī hā̃, nāśtā subah sāt se das baje tak miltā hai. yah lījie cābī.", "Dạ có, bữa sáng phục vụ từ 7 đến 10 giờ sáng. Đây là chìa khóa ạ."),
            ("Minh", "male", "बहुत अच्छा, कृपया वाई-फ़ाई का पासवर्ड भी बता दीजिए।", "bahut acchā, kṛpayā vāī-fāī kā pāsvaṛḍ bhī batā dījie.", "Tuyệt quá, nhờ chị cho biết mật khẩu Wi-Fi luôn nhé."),
        ],
        [
            ("Nghe câu hỏi tại khách sạn và chọn ý nghĩa đúng:", 4, ["Giá phòng đã bao gồm bữa sáng chưa?", "Mấy giờ là giờ trả phòng?", "Phòng có ban công không?", "Tôi muốn đổi phòng khác."], 0, "सुबह का नाश्ता (bữa sáng) + शामिल है (có bao gồm)."),
            ("Nghe câu báo sự cố phòng và chọn đúng bản Devanagari:", 7, ["मेरे कमरे का एसी ठीक से काम नहीं कर रहा है।", "एक रात का किराया कितना है?", "कृपया चाबी यहाँ रख लीजिए।", "क्या कोई कमरा ख़ाली है?"], 0, "ठीक से काम नहीं कर रहा है = không hoạt động bình thường."),
            ("Trong khách sạn, danh từ 'चाबी' (chìa khóa) mang giống nào?", 8, ["Giống cái [f.] (कमरे की चाबी)", "Giống đực [m.]", "Không có giống", "Chỉ dùng ở số nhiều"], 0, "चाबी kết thúc bằng -ई và là danh từ giống cái chuẩn."),
        ],
    ),

    # 8. HEALTH, PHARMACY & EMERGENCIES
    build_scenario(
        8, "health",
        "Y tế, Hiệu thuốc & Tình huống khẩn cấp",
        "स्वास्थ्य, दवाई और आपातकाल",
        "A1 – A2",
        "10 mẫu câu mô tả triệu chứng bệnh (đau đầu, sốt, đau bụng, dị ứng), mua thuốc tại hiệu thuốc và gọi hỗ trợ khẩn cấp.",
        "Theo Appendix 5 của Rupert Snell (*Body and Health*), mô tả đau ốm trong tiếng Hindi dùng cấu trúc chủ ngữ gián tiếp को / में: 'मेरे सिर में दर्द है' (đầu tôi đau), 'मुझे बुख़ार है' (tôi bị sốt).",
        [
            ("अस्पताल", "aspatāl", "bệnh viện", "m"),
            ("दवा / दवाई", "davā / davāī", "thuốc chữa bệnh", "f"),
            ("दर्द", "dard", "cơn đau", "m"),
            ("सिर", "sir", "cái đầu", "m"),
            ("पेट", "peṭ", "bụng, dạ dày", "m"),
        ],
        [
            ("मेरी तबियत ठीक नहीं लग रही है।", "merī tabiyat ṭhīk nahī̃ lag rahī hai.", "Tôi cảm thấy trong người không được khỏe.", "Mở đầu mô tả tình trạng sức khỏe."),
            ("मुझे कल रात से तेज़ बुख़ार है।", "mujhe kal rāt se tez bukhār hai.", "Tôi bị sốt cao từ tối hôm qua.", "Sử dụng से cho mốc thời gian kéo dài tới hiện tại (Rupert Snell 15.3)."),
            ("मेरे सिर और पेट में दर्द है।", "mere sir aur peṭ mẽ dard hai.", "Đầu và bụng của tôi đang bị đau.", "Cấu trúc 'X में दर्द है' (có cơn đau ở bộ phận X)."),
            ("पास में कोई अच्छा डॉक्टर या अस्पताल कहाँ है?", "pās mẽ koī acchā ḍŏkṭar yā aspatāl kahā̃ hai?", "Gần đây có bác sĩ giỏi hoặc bệnh viện nào không?", "Tìm cơ sở y tế gần nhất."),
            ("कृपया खाँसी और ज़ुकाम की दवा दीजिए।", "kṛpayā khā̃sī aur zukām kī davā dījie.", "Làm ơn bán cho tôi thuốc trị ho và cảm lạnh.", "Mua thuốc thông thường tại hiệu thuốc (दवा की दुकान)."),
            ("यह दवा दिन में कितनी बार लेनी है?", "yah davā din mẽ kitnī bār lenī hai?", "Thuốc này phải uống mấy lần một ngày?", "Dùng nguyên mẫu + है diễn đạt bổn phận/chỉ dẫn (Snell 13.3)."),
            ("मुझे इस चीज़ से एलर्जी है।", "mujhe is cīz se elarjī hai.", "Tôi bị dị ứng với thứ này.", "Cảnh báo dị ứng thuốc hoặc thực phẩm."),
            ("कृपया जल्दी मदद कीजिए, यह ज़रूरी है!", "kṛpayā jaldī madad kījie, yah zarūrī hai!", "Làm ơn giúp tôi nhanh với, chuyện này rất khẩn cấp!", "Kêu gọi giúp đỡ trong tình huống cấp bách."),
            ("मेरा बैग और फ़ोन खो गया है।", "merā baig aur fon kho gayā hai.", "Túi xách và điện thoại của tôi đã bị mất rồi.", "Trình báo mất đồ với cảnh sát/lễ tân."),
            ("कृपया पुलिस या एम्बुलेंस को फ़ोन कीजिए।", "kṛpayā pulis yā embulens ko fon kījie.", "Làm ơn gọi cảnh sát hoặc xe cứu thương giúp tôi.", "Gọi số khẩn cấp tại Ấn Độ (112)."),
        ],
        "Mua thuốc cảm và hỏi liều dùng tại hiệu thuốc",
        "Du khách Lan mô tả triệu chứng với dược sĩ Ajay.",
        [
            ("Ajay", "male", "नमस्ते, बताइए आपको क्या तकलीफ़ है?", "namaste, batāie āpko kyā taklīf hai?", "Xin chào, xin hỏi chị bị khó chịu ở đâu ạ?"),
            ("Lan", "female", "नमस्ते। मुझे कल शाम से ज़ुकाम और हल्का बुख़ार है।", "namaste. mujhe kal śām se zukām aur halkā bukhār hai.", "Xin chào. Tôi bị cảm lạnh và sốt nhẹ từ chiều qua."),
            ("Ajay", "male", "क्या सिर में दर्द या खाँसी भी है?", "kyā sir mẽ dard yā khā̃sī bhī hai?", "Chị có bị đau đầu hay ho nữa không?"),
            ("Lan", "female", "जी हाँ, थोड़ा सिर दर्द है। कृपया कोई अच्छी दवा दीजिए।", "jī hā̃, thoṛā sir dard hai. kṛpayā koī acchī davā dījie.", "Vâng có, hơi đau đầu. Làm ơn cho tôi loại thuốc tốt nhé."),
            ("Ajay", "male", "यह गोली लीजिए। इसे दिन में दो बार खाना खाने के बाद लेना है।", "yah golī lījie. ise din mẽ do bār khānā khāne ke bād lenā hai.", "Chị dùng viên thuốc này. Uống ngày hai lần sau khi ăn nhé."),
            ("Lan", "female", "बहुत धन्यवाद। कुल कितने रुपये हुए?", "bahut dhanyavād. kul kitne rupaye hue?", "Cảm ơn anh nhiều. Tổng cộng hết bao nhiêu tiền ạ?"),
        ],
        [
            ("Nghe câu mô tả triệu chứng và chọn nghĩa tiếng Việt đúng:", 2, ["Tôi bị sốt cao từ tối hôm qua.", "Tôi bị dị ứng thức ăn.", "Tôi cần gọi xe cứu thương.", "Tôi uống thuốc sau bữa ăn."], 0, "कल रात से (từ tối hôm qua) + तेज़ बुख़ार (sốt cao)."),
            ("Nghe câu hỏi liều dùng thuốc và chọn bản Devanagari đúng:", 6, ["यह दवा दिन में कितनी बार लेनी है?", "मेरा बैग खो गया है।", "मेरे सिर में दर्द है।", "पास में अस्पताल कहाँ है?"], 0, "कितनी बार (bao nhiêu lần) + लेनी है (phải uống — hợp với दवा [f.])."),
            ("Danh từ 'दवा' (thuốc) và 'तबियत' (sức khỏe) đều thuộc giống nào?", 1, ["Giống cái [f.]", "Giống đực [m.]", "Một đực một cái", "Danh từ bất biến"], 0, "Cả दवा [f.] và तबियत [f.] đều là giống cái (मेरी तबियत, अच्छी दवा)."),
        ],
    ),
]


# =============================================================================
# 120 ADDITIONAL CURATED CORE VOCABULARY WORDS (Bringing total to 240 words!)
# Covers: Numbers, Days/Months, Kinship, Airport, Market, School, Food, Transport, Hotel, Health
# =============================================================================
EXTRA_VOCAB = [
    # Phase 1 additions: Numbers, Colors, Basic Conversational (20)
    (1, "Số đếm cơ bản", "एक", "ek", "số một", "số từ", None, False, "मेरे पास एक किताब है।", "mere pās ek kitāb hai.", "Tôi có một quyển sách."),
    (1, "Số đếm cơ bản", "दो", "do", "số hai", "số từ", None, False, "दो कप चाय दीजिए।", "do kap cāy dījie.", "Cho hai tách trà."),
    (1, "Số đếm cơ bản", "तीन", "tīn", "số ba", "số từ", None, False, "हम तीन दिन यहाँ रहेंगे।", "ham tīn din yahā̃ rahẽge.", "Chúng tôi sẽ ở đây ba ngày."),
    (1, "Số đếm cơ bản", "चार", "cār", "số bốn", "số từ", None, False, "कमरे में चार कुर्सियाँ हैं।", "kamre mẽ cār kursiyā̃ haĩ.", "Trong phòng có bốn cái ghế."),
    (1, "Số đếm cơ bản", "पाँच", "pā̃c", "số năm", "số từ", None, False, "मैं पाँच बजे आऊँगा।", "maĩ pā̃c baje āū̃gā.", "Tôi sẽ đến lúc năm giờ."),
    (1, "Số đếm cơ bản", "दस", "das", "số mười", "số từ", None, False, "स्टेशन दस मिनट दूर है।", "sṭeśan das minaṭ dūr hai.", "Nhà ga cách mười phút."),
    (1, "Số đếm cơ bản", "सौ", "sau", "một trăm", "số từ", None, False, "यह किताब सौ रुपये की है।", "yah kitāb sau rupaye kī hai.", "Quyển sách này giá một trăm rupee."),
    (1, "Số đếm cơ bản", "हज़ार", "hazār", "một nghìn", "số từ", "m", False, "एक रात का किराया दो हज़ार है।", "ek rāt kā kirāyā do hazār hai.", "Tiền phòng một đêm là hai nghìn."),
    (1, "Màu sắc & Mô tả", "लाल", "lāl", "màu đỏ", "tính từ", None, False, "वह लाल गाड़ी नई है।", "vah lāl gāṛī naī hai.", "Chiếc xe màu đỏ kia mới tinh."),
    (1, "Màu sắc & Mô tả", "सफ़ेद", "safed", "màu trắng", "tính từ", None, False, "ताज महल सफ़ेद पत्थर का है।", "tāj mahal safed patthar kā hai.", "Taj Mahal được xây bằng đá trắng."),
    (1, "Màu sắc & Mô tả", "काला", "kālā", "màu đen", "tính từ", None, False, "मेरा बैग काला है।", "merā baig kālā hai.", "Cái túi của tôi màu đen."),
    (1, "Màu sắc & Mô tả", "नीला", "nīlā", "màu xanh dương", "tính từ", None, False, "आसमान आज बिलकुल नीला है।", "āsmān āj bilkul nīlā hai.", "Hôm nay bầu trời xanh ngắt."),
    (1, "Màu sắc & Mô tả", "हरा", "harā", "màu xanh lá cây", "tính từ", None, False, "बगीचे में हरे पेड़ हैं।", "bagīce mẽ hare peṛ haĩ.", "Trong vườn có nhiều cây xanh."),
    (1, "Màu sắc & Mô tả", "गरम", "garam", "nóng, ấm áp", "tính từ", None, False, "कृपया गरम पानी लाइए।", "kṛpayā garam pānī lāie.", "Làm ơn mang nước nóng."),
    (1, "Màu sắc & Mô tả", "ठंडा", "ṭhaṇḍā", "lạnh, mát mẻ", "tính từ", None, False, "सुबह की हवा ठंडी है।", "subah kī havā ṭhaṇḍī hai.", "Gió buổi sáng thật mát mẻ."),
    (1, "Màu sắc & Mô tả", "मीठा", "mīṭhā", "ngọt ngào", "tính từ", None, False, "यह आम बहुत मीठा है।", "yah ām bahut mīṭhā hai.", "Quả xoài này rất ngọt."),
    (1, "Màu sắc & Mô tả", "ताज़ा", "tāzā", "tươi mới", "tính từ", None, False, "बाज़ार में ताज़ी सब्ज़ियाँ मिलती हैं।", "bāzār mẽ tāzī sabziyā̃ miltī haĩ.", "Ngoài chợ có bán rau củ tươi."),
    (1, "Màu sắc & Mô tả", "सुंदर", "sundar", "xinh đẹp, mỹ lệ", "tính từ", None, False, "यह मंदिर बहुत सुंदर है।", "yah mandir bahut sundar hai.", "Ngôi đền này rất đẹp."),
    (1, "Màu sắc & Mô tả", "आसान", "āsān", "dễ dàng", "tính từ", None, False, "यह सवाल बहुत आसान है।", "yah savāl bahut āsān hai.", "Câu hỏi này rất dễ."),
    (1, "Màu sắc & Mô tả", "कठिन", "kaṭhin", "khó khăn, phức tạp", "tính từ", None, False, "शुरू में अभ्यास कठिन लगता है।", "śurū mẽ abhyās kaṭhin lagtā hai.", "Ban đầu việc luyện tập có vẻ khó."),

    # Phase 2 additions: Kinship, School & Classroom (20)
    (2, "Gia đình & Thân tộc", "भाई", "bhāī", "anh / em trai", "danh từ", "m", False, "मेरा बड़ा भाई डॉक्टर है।", "merā baṛā bhāī ḍŏkṭar hai.", "Anh trai tôi là bác sĩ."),
    (2, "Gia đình & Thân tộc", "बहन", "bahan", "chị / em gái", "danh từ", "f", False, "मेरी बहन कॉलेज में पढ़ती है।", "merī bahan kŏlej mẽ paṛhtī hai.", "Em gái tôi học đại học."),
    (2, "Gia đình & Thân tộc", "दादा", "dādā", "ông nội", "danh từ", "m", False, "दादा जी सुबह अख़बार पढ़ते हैं।", "dādā jī subah aḵẖbār paṛhte haĩ.", "Ông nội đọc báo mỗi sáng."),
    (2, "Gia đình & Thân tộc", "दादी", "dādī", "bà nội", "danh từ", "f", False, "दादी जी बहुत अच्छी कहानियाँ सुनाती हैं।", "dādī jī bahut acchī kahāniyā̃ sunātī haĩ.", "Bà nội kể những câu chuyện rất hay."),
    (2, "Gia đình & Thân tộc", "बेटा", "beṭā", "con trai", "danh từ", "m", False, "उनका बेटा लंदन में रहता है।", "unkā beṭā landan mẽ rahtā hai.", "Con trai họ sống ở London."),
    (2, "Gia đình & Thân tộc", "बेटी", "beṭī", "con gái", "danh từ", "f", False, "उनकी बेटी बहुत होशियार है।", "unkī beṭī bahut hośiyār hai.", "Con gái họ rất thông minh."),
    (2, "Gia đình & Thân tộc", "पति", "pati", "người chồng", "danh từ", "m", False, "उनके पति बैंक में काम करते हैं।", "unke pati baĩk mẽ kām karte haĩ.", "Chồng chị ấy làm việc ở ngân hàng."),
    (2, "Gia đình & Thân tộc", "पत्नी", "patnī", "người vợ", "danh từ", "f", False, "मेरी पत्नी हिन्दी पढ़ाती हैं।", "merī patnī hindī paṛhātī haĩ.", "Vợ tôi dạy tiếng Hindi."),
    (2, "Gia đình & Thân tộc", "परिवार", "parivār", "gia đình", "danh từ", "m", False, "मेरा परिवार हनोई में रहता है।", "merā parivār hanoī mẽ rahtā hai.", "Gia đình tôi sống ở Hà Nội."),
    (2, "Gia đình & Thân tộc", "पड़ोसी", "paṛosī", "hàng xóm", "danh từ", "m", False, "हमारे पड़ोसी बहुत मिलनसार हैं।", "hamāre paṛosī bahut milansār haĩ.", "Hàng xóm của chúng tôi rất thân thiện."),
    (2, "Trường học & Học thuật", "कक्षा", "kakṣā", "lớp học", "danh từ", "f", False, "हमारी कक्षा नौ बजे शुरू होती है।", "hamārī kakṣā nau baje śurū hotī hai.", "Lớp học của chúng tôi bắt đầu lúc chín giờ."),
    (2, "Trường học & Học thuật", "पाठ", "pāṭh", "bài học, chương sách", "danh từ", "m", False, "आज हम चौथा पाठ पढ़ेंगे।", "āj ham cauthā pāṭh paṛhẽge.", "Hôm nay chúng ta sẽ học bài số bốn."),
    (2, "Trường học & Học thuật", "परीक्षा", "parīkṣā", "kỳ thi, bài kiểm tra", "danh từ", "f", False, "परीक्षा अगले हफ़्ते होगी।", "parīkṣā agle hafte hogī.", "Kỳ thi sẽ diễn ra vào tuần tới."),
    (2, "Trường học & Học thuật", "पुस्तकालय", "pustakālay", "thư viện", "danh từ", "m", False, "पुस्तकालय में शांति रहती है।", "pustakālay mẽ śānti rahtī hai.", "Trong thư viện luôn giữ yên tĩnh."),
    (2, "Trường học & Học thuật", "व्याकरण", "vyākaraṇ", "ngữ pháp", "danh từ", "m", False, "हिन्दी का व्याकरण बहुत तर्कसंगत है।", "hindī kā vyākaraṇ bahut tarksangat hai.", "Ngữ pháp tiếng Hindi rất có quy luật."),
    (2, "Trường học & Học thuật", "अर्थ", "arth", "ý nghĩa (học thuật)", "danh từ", "m", False, "इस शब्द का अर्थ क्या है?", "is śabd kā arth kyā hai?", "Ý nghĩa của từ này là gì?"),
    (2, "Trường học & Học thuật", "उदाहरण", "udāharaṇ", "ví dụ minh họa", "danh từ", "m", False, "कृपया एक सरल उदाहरण दीजिए।", "kṛpayā ek saral udāharaṇ dījie.", "Xin hãy cho một ví dụ đơn giản."),
    (2, "Trường học & Học thuật", "कागज़", "kāgaz", "tờ giấy", "danh từ", "m", False, "मुझे लिखने के लिए कागज़ चाहिए।", "mujhe likhne ke lie kāgaz cāhie.", "Tôi cần giấy để viết."),
    (2, "Trường học & Học thuật", "गृहकार्य", "gṛhkāry", "bài tập về nhà", "danh từ", "m", False, "मैंने सारा गृहकार्य पूरा कर लिया।", "maĩne sārā gṛhkāry pūrā kar liyā.", "Tôi đã làm xong toàn bộ bài tập về nhà."),
    (2, "Trường học & Học thuật", "नियम", "niyam", "quy tắc, luật lệ", "danh từ", "m", False, "यह नियम याद रखना ज़रूरी है।", "yah niyam yād rakhnā zarūrī hai.", "Ghi nhớ quy tắc này rất quan trọng."),

    # Phase 3 additions: Days, Time & Everyday Market/Restaurant (20)
    (3, "Thời gian & Lịch", "सोमवार", "somvār", "thứ Hai", "danh từ", "m", False, "सोमवार को नई कक्षा शुरू होगी।", "somvār ko naī kakṣā śurū hogī.", "Thứ Hai lớp mới sẽ bắt đầu."),
    (3, "Thời gian & Lịch", "रविवार", "ravivār", "chủ Nhật", "danh từ", "m", False, "रविवार को दफ़्तर बंद रहता है।", "ravivār ko daftar band rahtā hai.", "Chủ Nhật văn phòng đóng cửa."),
    (3, "Thời gian & Lịch", "हफ़्ता", "haftā", "tuần lễ", "danh từ", "m", False, "मैं एक हफ़्ते में लौटूँगा।", "maĩ ek hafte mẽ lauṭū̃gā.", "Tôi sẽ quay lại trong một tuần."),
    (3, "Thời gian & Lịch", "महीना", "mahīnā", "tháng", "danh từ", "m", False, "अगले महीने हम भारत जाएँगे।", "agle mahīne ham bhārat jāẽge.", "Tháng sau chúng tôi sẽ sang Ấn Độ."),
    (3, "Thời gian & Lịch", "साल", "sāl", "năm", "danh từ", "m", False, "नया साल मुबारक हो!", "nayā sāl mubārak ho!", "Chúc mừng năm mới!"),
    (3, "Thời gian & Lịch", "घंटा", "ghaṇṭā", "giờ đồng hồ", "danh từ", "m", False, "मैं रोज़ एक घंटा हिन्दी पढ़ता हूँ।", "maĩ roz ek ghaṇṭā hindī paṛhtā hū̃.", "Mỗi ngày tôi học tiếng Hindi một giờ."),
    (3, "Thời gian & Lịch", "रात", "rāt", "ban đêm", "danh từ", "f", False, "कल रात बहुत अच्छी नींद आई।", "kal rāt bahut acchī nī̃d āī.", "Đêm qua ngủ rất ngon giấc."),
    (3, "Thời gian & Lịch", "दोपहर", "dopahar", "buổi trưa", "danh từ", "f", False, "हम दोपहर में साथ खाना खाएँगे।", "ham dopahar mẽ sāth khānā khāẽge.", "Buổi trưa chúng ta sẽ ăn cùng nhau."),
    (3, "Chợ & Mua sắm", "दाम", "dām", "giá cả", "danh từ", "m", False, "इसका दाम बहुत ज़्यादा है।", "iskā dām bahut zyādā hai.", "Giá của món này cao quá."),
    (3, "Chợ & Mua sắm", "सस्ता", "sastā", "rẻ tiền", "tính từ", None, False, "इस बाज़ार में कपड़े सस्ते हैं।", "is bāzār mẽ kapṛe saste haĩ.", "Ở khu chợ này quần áo rất rẻ."),
    (3, "Chợ & Mua sắm", "महँगा", "mahãgā", "đắt tiền", "tính từ", None, False, "हवाई अड्डे पर खाना महँगा होता है।", "havāī aḍḍe par khānā mahãgā hotā hai.", "Đồ ăn ở sân bay thường đắt."),
    (3, "Chợ & Mua sắm", "कपड़ा", "kapṛā", "vải, quần áo", "danh từ", "m", False, "यह सूती कपड़ा बहुत मुलायम है।", "yah sūtī kapṛā bahut mulāyam hai.", "Loại vải cotton này rất mềm mại."),
    (3, "Chợ & Mua sắm", "दुकानदार", "dukāndār", "người bán hàng", "danh từ", "m", False, "दुकानदार ने सही दाम बताया।", "dukāndār ne sahī dām batāyā.", "Chủ cửa hàng đã báo đúng giá."),
    (3, "Chợ & Mua sắm", "रुपया", "rupayā", "đồng Rupee", "danh từ", "m", False, "यह चाय बीस रुपये की है।", "yah cāy bīs rupaye kī hai.", "Ly trà này giá hai mươi rupee."),
    (3, "Chợ & Mua sắm", "थैला", "thailā", "túi vải, giỏ xách", "danh từ", "m", False, "सामान इस थैले में रख दीजिए।", "sāmān is thaile mẽ rakh dījie.", "Xin đặt đồ vào trong túi này."),
    (3, "Nhà hàng & Ẩm thực", "सब्ज़ी", "sabzī", "rau củ, món rau xào", "danh từ", "f", False, "आज सब्ज़ी बहुत स्वादिष्ट बनी है।", "āj sabzī bahut svādiṣṭ banī hai.", "Hôm nay món rau nấu rất ngon."),
    (3, "Nhà hàng & Ẩm thực", "नमक", "namak", "muối", "danh từ", "m", False, "दाल में थोड़ा नमक कम है।", "dāl mẽ thoṛā namak kam hai.", "Món đậu lăng hơi nhạt muối."),
    (3, "Nhà hàng & Ẩm thực", "चीनी", "cīnī", "đường ăn", "danh từ", "f", False, "मेरी चाय में चीनी मत डालिए।", "merī cāy mẽ cīnī mat ḍālie.", "Đừng cho đường vào trà của tôi nhé."),
    (3, "Nhà hàng & Ẩm thực", "मिर्च", "mirc", "ớt, vị cay", "danh từ", "f", False, "कृपया मिर्च कम रखिए।", "kṛpayā mirc kam rakhie.", "Xin vui lòng làm ít cay thôi."),
    (3, "Nhà hàng & Ẩm thực", "स्वादिष्ट", "svādiṣṭ", "ngon miệng", "tính từ", None, False, "भारतीय मिठाइयाँ बहुत स्वादिष्ट हैं।", "bhārtīy miṭhāiyā̃ bahut svādiṣṭ haĩ.", "Bánh ngọt Ấn Độ rất ngon."),

    # Phase 4 additions: Airport, Hotel & Transport (20)
    (4, "Sân bay & Du lịch", "हवाई अड्डा", "havāī aḍḍā", "sân bay", "danh từ", "m", False, "हवाई अड्डा शहर से दूर है।", "havāī aḍḍā śahar se dūr hai.", "Sân bay ở xa trung tâm thành phố."),
    (4, "Sân bay & Du lịch", "हवाई जहाज़", "havāī jahāz", "máy bay", "danh từ", "m", False, "हवाई जहाज़ ठीक समय पर उड़ा।", "havāī jahāz ṭhīk samay par uṛā.", "Máy bay đã cất cánh đúng giờ."),
    (4, "Sân bay & Du lịch", "उड़ान", "uṛān", "chuyến bay", "danh từ", "f", False, "मेरी उड़ान शाम छह बजे की है।", "merī uṛān śām chah baje kī hai.", "Chuyến bay của tôi lúc sáu giờ tối."),
    (4, "Sân bay & Du lịch", "सामान", "sāmān", "hành lý, đồ đạc", "danh từ", "m", False, "अपना सामान ध्यान से रखिए।", "apnā sāmān dhyān se rakhie.", "Xin hãy giữ gìn hành lý cẩn thận."),
    (4, "Sân bay & Du lịch", "टिकट", "ṭikaṭ", "vé (tàu, xe, máy bay)", "danh từ", "m", False, "मैंने ऑनलाइन टिकट ख़रीद लिया है।", "maĩne ŏnlāin ṭikaṭ ḵẖarīd liyā hai.", "Tôi đã mua vé trực tuyến rồi."),
    (4, "Sân bay & Du lịch", "विदेश", "videś", "nước ngoài", "danh từ", "m", False, "वह विदेश में पढ़ाई करता है।", "vah videś mẽ paṛhāī kartā hai.", "Anh ấy du học ở nước ngoài."),
    (4, "Sân bay & Du lịch", "यात्री", "yātrī", "hành khách, lữ khách", "danh từ", "m", False, "सभी यात्री गेट पर इंतज़ार कर रहे हैं।", "sabhī yātrī geṭ par intazār kar rahe haĩ.", "Tất cả hành khách đang đợi ở cổng."),
    (4, "Giao thông & Đường sá", "किराया", "kirāyā", "giá cước, tiền thuê", "danh từ", "m", False, "स्टेशन तक किराया कितना होगा?", "sṭeśan tak kirāyā kitnā hogā?", "Tiền xe tới nhà ga là bao nhiêu?"),
    (4, "Giao thông & Đường sá", "रास्ता", "rāstā", "con đường, lối đi", "danh từ", "m", False, "क्या आप बाज़ार का रास्ता जानते हैं?", "kyā āp bāzār kā rāstā jānte haĩ?", "Ngài có biết đường ra chợ không?"),
    (4, "Giao thông & Đường sá", "सीधे", "sīdhe", "đi thẳng", "trạng từ", None, False, "दो सौ मीटर सीधे चलिए।", "do sau mīṭar sīdhe calie.", "Hãy đi thẳng hai trăm mét."),
    (4, "Giao thông & Đường sá", "दाहिने", "dāhine", "bên phải", "trạng từ", None, False, "चौराहे से दाहिने मुड़ जाइए।", "caurāhe se dāhine muṛ jāie.", "Đến ngã tư thì rẽ phải."),
    (4, "Giao thông & Đường sá", "बाएँ", "bāẽ", "bên trái", "trạng từ", None, False, "दुकान आपके बाएँ हाथ पर है।", "dukān āpke bāẽ hāth par hai.", "Cửa hàng nằm bên tay trái của anh."),
    (4, "Giao thông & Đường sá", "पैदल", "paidal", "đi bộ", "trạng từ", None, False, "मंदिर यहाँ से पैदल पाँच मिनट है।", "mandir yahā̃ se paidal pā̃c minaṭ hai.", "Ngôi đền cách đây năm phút đi bộ."),
    (4, "Giao thông & Đường sá", "मुड़ना", "muṛnā", "rẽ, quẹo", "động từ", None, False, "आगे जाकर बाएँ मुड़िए।", "āge jākar bāẽ muṛie.", "Đi lên phía trước rồi rẽ trái."),
    (4, "Khách sạn & Lưu trú", "होटल", "hoṭal", "khách sạn", "danh từ", "m", False, "यह होटल बहुत साफ़ और शांत है।", "yah hoṭal bahut sāf aur śānt hai.", "Khách sạn này rất sạch và yên tĩnh."),
    (4, "Khách sạn & Lưu trú", "चाबी", "cābī", "chìa khóa", "danh từ", "f", False, "कमरे की चाबी मेरे पास है।", "kamre kī cābī mere pās hai.", "Chìa khóa phòng đang ở chỗ tôi."),
    (4, "Khách sạn & Lưu trú", "मंज़िल", "mãzil", "tầng lầu, đích đến", "danh từ", "f", False, "मेरा कमरा तीसरी मंज़िल पर है।", "merā kamrā tīsrī mãzil par hai.", "Phòng tôi ở tầng ba."),
    (4, "Khách sạn & Lưu trú", "तौलिया", "tauliyā", "khăn tắm", "danh từ", "m", False, "कृपया एक नया तौलिया दे दीजिए।", "kṛpayā ek nayā tauliyā de dījie.", "Làm ơn đưa cho tôi một chiếc khăn mới."),
    (4, "Khách sạn & Lưu trú", "कंबल", "kambal", "cái chăn, mền", "danh từ", "m", False, "रात को ठंड है, कंबल चाहिए।", "rāt ko ṭhaṇḍ hai, kambal cāhie.", "Ban đêm trời lạnh, cần một chiếc chăn."),
    (4, "Khách sạn & Lưu trú", "ठहरना", "ṭhaharnā", "lưu trú, dừng lại", "động từ", None, False, "आप दिल्ली में कहाँ ठहरे हैं?", "āp dillī mẽ kahā̃ ṭhahre haĩ?", "Ngài đang lưu trú ở đâu tại Delhi?"),

    # Phase 5 additions: Health, Body, Essential Transitives (20)
    (5, "Y tế & Cơ thể", "अस्पताल", "aspatāl", "bệnh viện", "danh từ", "m", False, "अस्पताल यहाँ से दस मिनट दूर है।", "aspatāl yahā̃ se das minaṭ dūr hai.", "Bệnh viện cách đây mười phút."),
    (5, "Y tế & Cơ thể", "दवा", "davā", "thuốc chữa bệnh", "danh từ", "f", False, "समय पर दवा लेना ज़रूरी है।", "samay par davā lenā zarūrī hai.", "Uống thuốc đúng giờ rất quan trọng."),
    (5, "Y tế & Cơ thể", "दर्द", "dard", "cơn đau", "danh từ", "m", False, "मेरे सिर में हल्का दर्द है।", "mere sir mẽ halkā dard hai.", "Đầu tôi hơi đau nhẹ."),
    (5, "Y tế & Cơ thể", "तबियत", "tabiyat", "tình trạng sức khỏe", "danh từ", "f", False, "अब आपकी तबियत कैसी है?", "ab āpkī tabiyat kaisī hai?", "Bây giờ sức khỏe của ngài thế nào rồi?"),
    (5, "Y tế & Cơ thể", "खाँसी", "khā̃sī", "cơn ho", "danh từ", "f", False, "मुझे दो दिन से खाँसी है।", "mujhe do din se khā̃sī hai.", "Tôi bị ho từ hai ngày nay."),
    (5, "Y tế & Cơ thể", "सिर", "sir", "cái đầu", "danh từ", "m", False, "तेज़ धूप से सिर दुख रहा है।", "tez dhūp se sir dukh rahā hai.", "Nắng gắt làm đầu tôi đau nhức."),
    (5, "Y tế & Cơ thể", "पेट", "peṭ", "bụng, dạ dày", "danh từ", "m", False, "साफ़ पानी पीजिए ताकि पेट ठीक रहे।", "sāf pānī pījie tāki peṭ ṭhīk rahe.", "Hãy uống nước sạch để bụng dạ khỏe mạnh."),
    (5, "Y tế & Cơ thể", "हाथ", "hāth", "bàn tay, cánh tay", "danh từ", "m", False, "खाने से पहले हाथ धो लीजिए।", "khāne se pahle hāth dho lījie.", "Hãy rửa tay trước khi ăn."),
    (5, "Y tế & Cơ thể", "आँख", "ā̃kh", "đôi mắt", "danh từ", "f", False, "उसकी आँखें बहुत चमकदार हैं।", "uskī ā̃khẽ bahut camakdār haĩ.", "Đôi mắt cô ấy rất sáng."),
    (5, "Y tế & Cơ thể", "दिल", "dil", "trái tim, tấm lòng", "danh từ", "m", False, "उनका दिल बहुत बड़ा है।", "unkā dil bahut baṛā hai.", "Tấm lòng của ông ấy rất rộng lượng."),
    (5, "Ngoại động từ [N] mở rộng", "धोना", "dhonā", "rửa, giặt [N]", "động từ", None, True, "मैंने फल अच्छी तरह धो लिए।", "maĩne phal acchī tarah dho lie.", "Tôi đã rửa trái cây rất kỹ."),
    (5, "Ngoại động từ [N] mở rộng", "पहनना", "pahannā", "mặc, đeo [N]", "động từ", None, True, "उसने नया सफ़ेद कुरता पहना।", "usne nayā safed kurtā pahnā.", "Anh ấy đã mặc chiếc áo kurta trắng mới."),
    (5, "Ngoại động từ [N] mở rộng", "दिखाना", "dikhānā", "cho xem, trình bày [N]", "động từ", None, True, "कृपया अपना टिकट दिखाइए।", "kṛpayā apnā ṭikaṭ dikhāie.", "Xin vui lòng xuất trình vé."),
    (5, "Ngoại động từ [N] mở rộng", "पकाना", "pakānā", "nấu nướng [N]", "động từ", None, True, "माँ ने स्वादिष्ट दाल पकाई।", "mā̃ ne svādiṣṭ dāl pakāī.", "Mẹ đã nấu món đậu lăng rất ngon."),
    (5, "Ngoại động từ [N] mở rộng", "काटना", "kāṭnā", "cắt, chặt [N]", "động từ", None, True, "उसने सब्ज़ी बारीक काटी।", "usne sabzī bārīk kāṭī.", "Cô ấy thái rau rất nhỏ."),
    (5, "Ngoại động từ [N] mở rộng", "ढूँढ़ना", "ḍhū̃ṛhnā", "tìm kiếm [N]", "động từ", None, True, "मैं एक अच्छा शब्दकोश ढूँढ़ रहा हूँ।", "maĩ ek acchā śabdkoś ḍhū̃ṛh rahā hū̃.", "Tôi đang tìm một cuốn từ điển tốt."),
    (5, "Ngoại động từ [N] mở rộng", "बुलाना", "bulānā", "gọi, mời đến [N]", "động từ", None, True, "हमने सभी दोस्तों को बुलाया।", "hamne sabhī dostõ ko bulāyā.", "Chúng tôi đã mời tất cả bạn bè."),
    (5, "Ngoại động từ [N] mở rộng", "बचाना", "bacānā", "tiết kiệm, cứu [N]", "động từ", None, True, "इस तरीके से बहुत समय बचा।", "is tarīke se bahut samay bacā.", "Cách này đã tiết kiệm được rất nhiều thời gian."),
    (5, "Ngoại động từ [N] mở rộng", "पकड़ना", "pakaṛnā", "bắt lấy, nắm giữ [N]", "động từ", None, True, "हमें सुबह की ट्रेन पकड़नी है।", "hamẽ subah kī ṭren pakaṛnī hai.", "Chúng ta phải bắt chuyến tàu buổi sáng."),
    (5, "Ngoại động từ [N] mở rộng", "छोड़ना", "choṛnā", "rời bỏ, để lại [N]", "động từ", None, True, "मैंने बुरी आदतें छोड़ दीं।", "maĩne burī ādatẽ choṛ dī̃.", "Tôi đã từ bỏ những thói quen xấu."),

    # Phase 6 additions: Everyday Discourse, Emotions, Nature & Society (20)
    (6, "Giao tiếp & Cảm xúc", "विश्वास", "viśvās", "niềm tin, sự tin tưởng", "danh từ", "m", False, "मुझे अपनी मेहनत पर पूरा विश्वास है।", "mujhe apnī mehnat par pūrā viśvās hai.", "Tôi hoàn toàn tin vào nỗ lực của mình."),
    (6, "Giao tiếp & Cảm xúc", "चिंता", "cintā", "sự lo lắng", "danh từ", "f", False, "चिंता मत कीजिए, सब ठीक होगा।", "cintā mat kījie, sab ṭhīk hogā.", "Đừng lo lắng, mọi chuyện sẽ ổn thôi."),
    (6, "Giao tiếp & Cảm xúc", "शांति", "śānti", "sự bình yên, hòa bình", "danh từ", "f", False, "पहाड़ों में बहुत शांति मिलती है।", "pahāṛõ mẽ bahut śānti miltī hai.", "Ở vùng núi mang lại cảm giác rất bình yên."),
    (6, "Giao tiếp & Cảm xúc", "आदत", "ādat", "thói quen", "danh từ", "f", False, "रोज़ पढ़ना एक अच्छी आदत है।", "roz paṛhnā ek acchī ādat hai.", "Đọc sách mỗi ngày là một thói quen tốt."),
    (6, "Giao tiếp & Cảm xúc", "मेहनत", "mehnat", "sự chăm chỉ, nỗ lực", "danh từ", "f", False, "आपकी मेहनत ज़रूर रंग लाएगी।", "āpkī mehnat zarūr raṅg lāegī.", "Sự nỗ lực của bạn nhất định sẽ đơm hoa kết trái."),
    (6, "Giao tiếp & Cảm xúc", "सलाह", "salāh", "lời khuyên", "danh từ", "f", False, "आपकी सलाह मेरे बहुत काम आई।", "āpkī salāh mere bahut kām āī.", "Lời khuyên của ngài thực sự rất hữu ích."),
    (6, "Giao tiếp & Cảm xúc", "तारीफ़", "tārīf", "lời khen ngợi", "danh từ", "f", False, "सबने उसके उच्चारण की तारीफ़ की।", "sabne uske uccāraṇ kī tārīf kī.", "Mọi người đều khen ngợi cách phát âm của anh ấy."),
    (6, "Giao tiếp & Cảm xúc", "इंतज़ार", "intazār", "sự chờ đợi", "danh từ", "m", False, "मैं स्टेशन पर आपका इंतज़ार करूँगा।", "maĩ sṭeśan par āpkā intazār karū̃gā.", "Tôi sẽ đợi ngài ở nhà ga."),
    (6, "Giao tiếp & Cảm xúc", "कोशिश", "kośiś", "sự cố gắng, thử", "danh từ", "f", False, "हर दिन बोलने की कोशिश कीजिए।", "har din bolne kī kośiś kījie.", "Hãy cố gắng tập nói mỗi ngày."),
    (6, "Giao tiếp & Cảm xúc", "इरादा", "irādā", "ý định, dự tính", "danh từ", "m", False, "मेरा भारत घूमने का इरादा है।", "merā bhārat ghūmne kā irādā hai.", "Tôi có dự định đi du lịch Ấn Độ."),
    (6, "Thiên nhiên & Xã hội", "पहाड़", "pahāṛ", "ngọn núi", "danh từ", "m", False, "हिमालय के पहाड़ बर्फ़ से ढके हैं।", "himālay ke pahāṛ barf se ḍhake haĩ.", "Những dãy núi Himalaya phủ đầy tuyết."),
    (6, "Thiên nhiên & Xã hội", "नदी", "nadī", "dòng sông", "danh từ", "f", False, "गंगा भारत की पवित्र नदी है।", "gaṅgā bhārat kī pavitr nadī hai.", "Sông Hằng là dòng sông linh thiêng của Ấn Độ."),
    (6, "Thiên nhiên & Xã hội", "समुद्र", "samudr", "biển cả, đại dương", "danh từ", "m", False, "मुंबई समुद्र के किनारे बसा है।", "mumbaī samudr ke kināre basā hai.", "Mumbai nằm ven bờ biển."),
    (6, "Thiên nhiên & Xã hội", "बारिश", "bāriś", "cơn mưa", "danh từ", "f", False, "जुलाई में मानसून की बारिश होती है।", "julāī mẽ mānsūn kī bāriś hotī hai.", "Tháng Bảy thường có mưa gió mùa."),
    (6, "Thiên nhiên & Xã hội", "धूप", "dhūp", "ánh nắng mặt trời", "danh từ", "f", False, "सर्दियों में धूप बहुत अच्छी लगती है।", "sardiyõ mẽ dhūp bahut acchī lagtī hai.", "Mùa đông ánh nắng thật dễ chịu."),
    (6, "Thiên nhiên & Xã hội", "देश", "deś", "đất nước, quốc gia", "danh từ", "m", False, "वियतनाम और भारत मित्र देश हैं।", "viyatnām aur bhārat mitr deś haĩ.", "Việt Nam và Ấn Độ là hai quốc gia hữu nghị."),
    (6, "Thiên nhiên & Xã hội", "दुनिया", "duniyā", "thế giới", "danh từ", "f", False, "हिन्दी दुनिया की प्रमुख भाषाओं में है।", "hindī duniyā kī pramukh bhāṣāõ mẽ hai.", "Tiếng Hindi thuộc nhóm ngôn ngữ lớn của thế giới."),
    (6, "Thiên nhiên & Xã hội", "संगीत", "saṅgīt", "âm nhạc", "danh từ", "m", False, "मुझे भारतीय शास्त्रीय संगीत पसंद है।", "mujhe bhārtīy śāstrīy saṅgīt pasand hai.", "Tôi yêu thích âm nhạc cổ điển Ấn Độ."),
    (6, "Thiên nhiên & Xã hội", "साहित्य", "sāhity", "văn học", "danh từ", "m", False, "प्रेमचंद हिन्दी साहित्य के महान लेखक हैं।", "premcand hindī sāhity ke mahān lekhak haĩ.", "Premchand là đại văn hào của văn học Hindi."),
    (6, "Thiên nhiên & Xã hội", "भविष्य", "bhaviṣy", "tương lai", "danh từ", "m", False, "नई भाषा सीखना भविष्य के नए द्वार खोलता है।", "naī bhāṣā sīkhnā bhaviṣy ke nae dvār kholtā hai.", "Học một ngôn ngữ mới mở ra những cánh cửa tương lai."),
]


def main():
    # 1. Write communication_scenarios.json
    comm_path = CONTENT_DIR / "communication_scenarios.json"
    comm_path.write_text(json.dumps(SCENARIOS, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # 2. Merge EXTRA_VOCAB cleanly into vocab_core_1000.json (idempotent up to 240 words)
    vocab_path = CONTENT_DIR / "vocab_core_1000.json"
    existing = json.loads(vocab_path.read_text(encoding="utf-8"))
    base_120 = existing[:120]
    seen_hi = {c["hi"] for c in base_120}

    combined = list(base_120)
    next_idx = len(combined) + 1
    for (phase, cat, hi, ro, vi, pos, gender, takes_ne, ex_hi, ex_ro, ex_vi) in EXTRA_VOCAB:
        if hi in seen_hi:
            continue
        seen_hi.add(hi)
        vid = f"v{next_idx:03d}"
        combined.append({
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
        next_idx += 1

    vocab_path.write_text(json.dumps(combined, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    total_phrases = sum(len(s["phrases"]) for s in SCENARIOS)
    total_dlg_lines = sum(len(s["dialogue"]["lines"]) for s in SCENARIOS)
    total_quiz = sum(len(s["quiz"]) for s in SCENARIOS)
    print(f"Generated {len(SCENARIOS)} communication scenarios: {total_phrases} phrases, {total_dlg_lines} dialogue lines, {total_quiz} quizzes.")
    print(f"Total vocabulary cards in vocab_core_1000.json: {len(combined)}")


if __name__ == "__main__":
    main()
