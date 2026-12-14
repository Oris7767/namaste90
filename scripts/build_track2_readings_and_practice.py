#!/usr/bin/env python3
"""
Append Track II (Phases 7-12 · A2 -> B1) datasets idempotently:
  1. 8 B1 Readings (r9..r16) -> content/readings.json (total 16)
  2. 8 FSI Active Reflex Drills (fsi13..fsi20) -> content/fsi_drills.json (total 20)
  3. 6 Phase Checkpoint Exams (cp7..cp12) -> content/checkpoints.json (total 12)

Also writes scripts/track2_checkpoint_audio.json so generate_audio.py synthesizes
the 12 Track II checkpoint listening MP3 prompts (cp7_l1..cp12_l2).
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"


def build_readings_t2() -> list:
    def mk_reading(num, slug, level, phase, title, hindi_title, source, summary, cultural_note, paras, glossary, questions):
        rid = f"r{num}"
        return {
            "id": rid,
            "number": num,
            "slug": slug,
            "level": level,
            "phase": phase,
            "track": 2,
            "title": title,
            "hindiTitle": hindi_title,
            "source": source,
            "summary": summary,
            "culturalNote": cultural_note,
            "fullAudioUrl": f"/media/audio/readings/{rid}_full.mp3",
            "video": {
                "url": f"/media/video/reading_{slug}.mp4",
                "durationSec": 64,
                "subtitles": {
                    "devanagariVtt": f"/media/subtitles/reading_{slug}_hi.vtt",
                    "romanVtt": f"/media/subtitles/reading_{slug}_ro.vtt",
                    "vietnameseVtt": f"/media/subtitles/reading_{slug}_vi.vtt",
                },
            },
            "paragraphs": [
                {
                    "id": f"{rid}_p{i+1}",
                    "hi": p[0],
                    "ro": p[1],
                    "vi": p[2],
                    "audioUrl": f"/media/audio/readings/{rid}_p{i+1}.mp3",
                }
                for i, p in enumerate(paras)
            ],
            "glossary": glossary,
            "questions": [
                {
                    "id": f"{rid}_q{i+1}",
                    "prompt": q[0],
                    "options": q[1],
                    "correctAnswer": q[2],
                    "explanation": q[3],
                }
                for i, q in enumerate(questions)
            ],
        }

    return [
        # r9: Seth ji ka Naukar (UT Austin Part 2 §42, p. 44-45)
        mk_reading(
            9, "seth_ji_ka_naukar", "A2", 7,
            "Người hầu trung thực của ông chủ giàu",
            "सेठ जी का नौकर",
            "UT Austin First Year Hindi Part 2 (§42, tr. 44–45) — biên soạn chuẩn B1",
            "Truyện cười dân gian kinh điển về anh hầu Rahim thật thà nhưng quá máy móc trước lời dặn về chiếc đĩa nhỏ (रकाबी), luyện tập thể quá khứ ने, कहना và lời khuyên चाहिए.",
            "Trầu cau (पान-सुपारी) là lễ vật hiếu khách truyền thống mời khách sau bữa ăn ở Bắc Ấn; mời khách bằng tay không thay vì đặt trên đĩa (रकाबी) bị xem là thiếu lễ nghi.",
            [
                ("एक बड़े सेठ जी के पास रहीम नाम का एक नौकर था। रहीम सीधा-सच्चा और ईमानदार नौकर था। वह अपने मालिक का काम बहुत जी लगा कर करता था।",
                 "ek baṛe seṭh jī ke pās rahīm nām kā ek naukar thā. rahīm sīdhā-saccā aur īmāndār naukar thā. vah apne mālik kā kām bahut jī lagā kar kartā thā.",
                 "Một ông chủ giàu có một người hầu tên là Rahim. Rahim là người hầu thật thà và trung thực. Anh làm việc cho chủ nhân của mình vô cùng tận tâm."),
                ("एक दिन सेठ जी का एक मित्र उनके घर आया। खाने के बाद सेठ जी ने रहीम से पान-सुपारी लाने को कहा। रहीम एक हाथ में पान और दूसरे हाथ में सुपारी ले आया।",
                 "ek din seṭh jī kā ek mitra unke ghar āyā. khāne ke bād seṭh jī ne rahīm se pān-supārī lāne ko kahā. rahīm ek hāth mẽ pān aur dūsre hāth mẽ supārī le āyā.",
                 "Một hôm người bạn của ông chủ đến thăm nhà. Sau bữa ăn, ông chủ bảo Rahim mang trầu cau ra. Rahim bèn cầm trầu ở một tay và cau ở tay kia mang lên."),
                ("मित्र के सामने सेठ जी बहुत शरमिंदा हुए। बाद में उन्होंने रहीम से कहा कि पान-सुपारी रकाबी में लाना चाहिए, हाथ में नहीं। रहीम ने क्षमा माँगी और आगे से ध्यान रखने का वायदा किया।",
                 "mitra ke sāmne seṭh jī bahut śarmindā hue. bād mẽ unhõne rahīm se kahā ki pān-supārī rakābī mẽ lānā cāhie, hāth mẽ nahī̃. rahīm ne kṣamā mā̃gī aur āge se dhyān rakhne kā vāydā kiyā.",
                 "Trước mặt bạn, ông chủ vô cùng ngượng ngùng. Sau đó ông dặn Rahim rằng trầu cau phải đặt trên đĩa mang ra, không được cầm tay không. Rahim xin lỗi và hứa từ nay sẽ chú ý."),
                ("दूसरे दिन सेठ जी को बाहर जाना था, इसलिए उन्होंने रहीम से जूते लाने को कहा। रहीम ने जूते झाड़-पोंछ कर एक रकाबी में रखे और ले आया। सेठ जी को बड़ा क्रोध आया, पर रहीम बोला कि आपने ही कहा था कि घर में रकाबी होने पर कोई चीज़ हाथ में न लानी चाहिए!",
                 "dūsre din seṭh jī ko bāhar jānā thā, islie unhõne rahīm se jūte lāne ko kahā. rahīm ne jūte jhāṛ-põch kar ek rakābī mẽ rakhe aur le āyā. seṭh jī ko baṛā krodh āyā, par rahīm bolā ki āpne hī kahā thā ki ghar mẽ rakābī hone par koī cīz hāth mẽ na lānī cāhie!",
                 "Hôm sau ông chủ cần ra ngoài nên bảo Rahim mang giày tới. Rahim phủi lau đôi giày sạch sẽ, đặt lên một chiếc đĩa rồi bưng ra. Ông chủ nổi giận đùng đùng, nhưng Rahim thưa rằng chính ông đã dặn khi nhà có đĩa thì không được mang bất cứ thứ gì bằng tay không!"),
            ],
            [
                {"hi": "सेठ", "ro": "seṭh", "vi": "ông chủ giàu, thương nhân lớn", "tag": "danh từ [m.]"},
                {"hi": "ईमानदार", "ro": "īmāndār", "vi": "trung thực, lương thiện", "tag": "tính từ"},
                {"hi": "जी लगा कर", "ro": "jī lagā kar", "vi": "hết lòng, tận tụy", "tag": "thành ngữ"},
                {"hi": "रकाबी", "ro": "rakābī", "vi": "đĩa nhỏ, khay nhỏ", "tag": "danh từ [f.]"},
                {"hi": "शरमिंदा होना", "ro": "śarmindā honā", "vi": "ngượng ngùng, xấu hổ", "tag": "động từ [I]"},
                {"hi": "झाड़-पोंछ कर", "ro": "jhāṛ-põch kar", "vi": "phủi lau sạch sẽ rồi", "tag": "phân từ -कर"},
            ],
            [
                ("Vì sao ông chủ (सेठ जी) cảm thấy ngượng ngùng trước mặt bạn?",
                 ["Vì Rahim quên không mua trầu cau", "Vì Rahim cầm trầu cau bằng tay không thay vì đặt lên đĩa", "Vì Rahim làm vỡ đĩa", "Vì Rahim đi vắng"], 1,
                 "Đoạn 2–3 ghi rõ: रहीम एक हाथ में पान और दूसरे हाथ में सुपारी ले आया -> सेठ जी शरमिंदा हुए."),
                ("Hôm sau Rahim đã làm gì khi được bảo mang đôi giày ra?",
                 ["Đem đi đánh bóng ngoài chợ", "Phủi lau sạch rồi đặt đôi giày lên đĩa mang ra", "Quên không nghe lời chủ", "Đưa nhầm giày của người bạn"], 1,
                 "Đoạn 4: रहीम ने जूते झाड़-पोंछ कर एक रकाबी में रखे और ले आया."),
                ("Cấu trúc 'रहीम से जूते लाने को कहा' dùng mẫu ngữ pháp nào?",
                 ["Thể bị động", "X से [V-ने को] कहना (bảo ai làm gì)", "Thức giả định không có thật", "Động từ sai khiến gián tiếp"], 1,
                 "Mẫu chuẩn §43: X से + nguyên mẫu xiên (-ने) + को + कहना."),
                ("Từ 'कोई चीज़ हाथ में न लानी चाहिए' dùng đại từ bất định và tiểu từ phủ định nào?",
                 ["कुछ và नहीं", "कोई và न", "किसी và मत", "सब và नहीं"], 1,
                 "कोई đi với danh từ đếm được số ít (चीज़) và phủ định mang tính khuyên răn/quy tắc dùng न."),
            ],
        ),

        # r10: Agra & Taj Mahal (UT Austin Part 2 Lesson 9, p. 57-58)
        mk_reading(
            10, "agra_taj_mahal", "A2", 7,
            "Agra, Đền Taj Mahal và Cuộc mặc cả Xe kéo",
            "आगरा और ताज महल",
            "UT Austin First Year Hindi Part 2 (Lesson 9, tr. 57–61)",
            "Khám phá cố đô Mughal tại Agra, câu chuyện kiến trúc đá cẩm thạch trắng của Hoàng đế Shah Jahan và đoạn hội thoại thực tế thương lượng thuê xe kéo (रिक्शा).",
            "Taj Mahal hoàn thành vào thế kỷ 17 bên bờ sông Yamuna. Khi thuê xe kéo hay xe auto-rickshaw ở các thành phố du lịch Ấn Độ, du khách luôn thỏa thuận rõ giá theo giờ (घंटे का रेट) trước khi lên xe.",
            [
                ("यह आगरा है। आगरा उत्तर प्रदेश का एक मशहूर ऐतिहासिक शहर है। आज नई दिल्ली हिंदुस्तान की राजधानी है, लेकिन पहले आगरा मुग़लों की राजधानी थी।",
                 "yah āgrā hai. āgrā uttar pradeś kā ek maśhūr aitihāsik śahar hai. āj naī dillī hindustān kī rājdhānī hai, lekin pahle āgrā mugalõ kī rājdhānī thī.",
                 "Đây là Agra. Agra là một thành phố lịch sử nổi tiếng của bang Uttar Pradesh. Ngày nay New Delhi là thủ đô Ấn Độ, nhưng trước đây Agra từng là kinh đô của triều đại Mughal."),
                ("आगरे में विश्व-प्रसिद्ध ताज महल है। ताज महल सफ़ेद संगमरमर का बना है और अत्यंत सुंदर है। इसे बादशाह शाहजहाँ ने अपनी बेगम मुमताज़ महल की याद में बनवाया था। आज ताज महल में शाहजहाँ और मुमताज़ महल की क़ब्रें हैं।",
                 "āgre mẽ viśva-prasiddh tāj mahal hai. tāj mahal safed saṅgmarmar kā banā hai aur atyant sundar hai. ise bādśāh śāhjahā̃ ne apnī begam mumtāz mahal kī yād mẽ banvāyā thā. āj tāj mahal mẽ śāhjahā̃ aur mumtāz mahal kī qabrẽ haĩ.",
                 "Ở Agra có đền Taj Mahal trứ danh thế giới. Taj Mahal được xây bằng đá cẩm thạch trắng và vô cùng tráng lệ. Hoàng đế Shah Jahan đã cho xây công trình này để tưởng nhớ hoàng hậu Mumtaz Mahal. Ngày nay bên trong đặt lăng mộ của Shah Jahan và Mumtaz Mahal."),
                ("आगरे में अकबर का लाल क़िला भी है। यात्री स्टेशन से बाहर निकल कर रिक्शेवाले से पूछते हैं— 'भैया, पहले क़िले से शुरू करेंगे। घंटे का क्या रेट होगा?'",
                 "āgre mẽ akbar kā lāl qilā bhī hai. yātrī sṭeśan se bāhar nikal kar rikśevāle se pūchte haĩ— 'bhaiyā, pahle qile se śurū karẽge. ghaṇṭe kā kyā reṭ hogā?'",
                 "Ở Agra còn có Pháo đài Đỏ của Hoàng đế Akbar. Rời khỏi nhà ga, du khách hỏi bác xe kéo: 'Anh ơi, ta sẽ bắt đầu từ pháo đài trước. Giá thuê mỗi tiếng là bao nhiêu?'"),
                ("रिक्शेवाला मुस्करा कर कहता है— 'साहब, जो ठीक लगे दे दीजिएगा।' यात्री बोलते हैं— 'ठीक है, धीरे चलो, कोई जल्दी नहीं। अभी धूप तेज़ है और हमें प्यास लगी है, पहले थोड़ा पानी पी कर आते हैं।'",
                 "rikśevālā muskarā kar kahtā hai— 'sāhab, jo ṭhīk lage de dījiegā.' yātrī bolte haĩ— 'ṭhīk hai, dhīre calo, koī jaldī nahī̃. abhī dhūp tez hai aur hamẽ pyās lagī hai, pahle thoṛā pānī pī kar āte haĩ.'",
                 "Bác xe kéo mỉm cười đáp: 'Thưa ông, thấy bao nhiêu hợp lý thì ông trả giúp nhé.' Du khách nói: 'Được rồi, cứ đi chậm thôi, không vội gì cả. Giờ nắng gắt và chúng tôi thấy khát, trước hết đi uống chút nước rồi quay lại ngay.'"),
            ],
            [
                {"hi": "राजधानी", "ro": "rājdhānī", "vi": "thủ đô, kinh đô", "tag": "danh từ [f.]"},
                {"hi": "संगमरमर", "ro": "saṅgmarmar", "vi": "đá cẩm thạch", "tag": "danh từ [m.]"},
                {"hi": "क़ब्र", "ro": "qabr", "vi": "ngôi mộ, lăng mộ", "tag": "danh từ [f.]"},
                {"hi": "क़िला", "ro": "qilā", "vi": "pháo đài, thành lũy", "tag": "danh từ [m.]"},
                {"hi": "धूप", "ro": "dhūp", "vi": "ánh nắng mặt trời", "tag": "danh từ [f.]"},
                {"hi": "प्यास लगना", "ro": "pyās lagnā", "vi": "cảm thấy khát nước", "tag": "động từ [K]"},
            ],
            [
                ("Theo bài đọc, Taj Mahal được xây dựng bằng chất liệu gì?",
                 ["Đá sa thạch hồng", "Đá cẩm thạch trắng (सफ़ेद संगमरमर)", "Gỗ tếch cổ", "Gạch nung đỏ"], 1,
                 "Đoạn 2: ताज महल सफ़ेद संगमरमर का बना है।"),
                ("Hoàng đế Shah Jahan cho xây Taj Mahal nhằm tưởng nhớ ai?",
                 ["Hoàng đế Akbar", "Hoàng hậu Mumtaz Mahal", "Nhà thơ Kalidasa", "Vua Babur"], 1,
                 "Đoạn 2: अपनी बेगम मुमताज़ महल की याद में बनवाया था।"),
                ("Câu 'जो ठीक लगे दे दीजिएगा' của bác xe kéo sử dụng hai dạng ngữ pháp Tập II nào?",
                 ["Giả định (लगे) + Mệnh lệnh siêu lịch sự (दीजिएगा)", "Bị động + Sai khiến", "Phỏng đoán + Tái diễn", "Giả định không có thật + Bất lực"], 0,
                 "लगे là thức giả định (tùy thấy hợp lý), còn दीजिएगा là mệnh lệnh tương lai siêu lịch sự (§45)."),
                ("Vì sao du khách nói 'हमें प्यास लगी है' dùng लगी (giống cái)?",
                 ["Vì प्यास (cơn khát) là danh từ giống cái đi với लगना", "Vì người nói là nữ", "Vì हमें là số ít", "Vì đó là thì tương lai"], 0,
                 "Trong cấu trúc KO + लगना (§44), động từ hợp giống với danh từ cảm giác प्यास [f.]."),
            ],
        ),

        # r11: Delhi Station Coolie & Haridwar (UT Austin Part 2 Lesson 10, p. 112-113)
        mk_reading(
            11, "delhi_station_haridwar", "A2+", 8,
            "Người phu khuân vác Ga Delhi và Thánh địa Haridwar",
            "दिल्ली स्टेशन का कुली और हरिद्वार",
            "UT Austin First Year Hindi Part 2 (Lesson 10, tr. 112–115)",
            "Cảnh nhộn nhịp tại sân ga số 7 ga Delhi đón tàu Doon Express cùng miêu tả thánh địa Haridwar linh thiêng bên dòng sông Hằng (गंगा नदी).",
            "Haridwar (nghĩa đen 'Cánh cửa dẫn tới Thần linh') thuộc bang Uttarakhand là nơi dòng sông Hằng chảy từ dãy Himalaya xuống đồng bằng Bắc Ấn, thu hút hàng triệu tín đồ hành hương mỗi năm.",
            [
                ("दिल्ली स्टेशन पर बहुत भीड़ थी। हरिद्वार जानेवाली दून एक्सप्रेस सात नंबर के प्लेटफ़ॉर्म पर खड़ी थी। एक यात्री ने लाल कमीज़ पहने हुए कुली को बुलाया और कहा— 'भैया, यह सामान गाड़ी में रख दो।'",
                 "dillī sṭeśan par bahut bhīṛ thī. haridvār jānevālī dūn ekspres sāt nambar ke pleṭfŏrm par khaṛī thī. ek yātrī ne lāl kamīz pahne hue kulī ko bulāyā aur kahā— 'bhaiyā, yah sāmān gāṛī mẽ rakh do.'",
                 "Tại nhà ga Delhi người đông nghịt. Chuyến tàu Doon Express đi Haridwar đang đỗ ở sân ga số 7. Một hành khách gọi người phu khuân vác mặc áo sơ mi đỏ và nói: 'Anh ơi, đặt giúp chỗ hành lý này lên tàu nhé.'"),
                ("कुली ने पूछा— 'साहब, किस क्लास में ले चलूँ? अगर आपको ज़रूरत हो, तो मैं खिड़की भी खोल दूँ।' यात्री ने मुस्करा कर कहा— 'दूसरी श्रेणी में ले चलो और सामान ऊपर की सीट पर रख देना।'",
                 "kulī ne pūchā— 'sāhab, kis klās mẽ le calū̃? agar āpko zarūrat ho, to maĩ khiṛkī bhī khol dū̃.' yātrī ne muskarā kar kahā— 'dūsrī śreṇī mẽ le calo aur sāmān ūpar kī sīṭ par rakh denā.'",
                 "Người phu hỏi: 'Thưa ông, tôi mang vào toa hạng nào ạ? Nếu ông cần thì tôi mở luôn cửa sổ nhé.' Hành khách mỉm cười bảo: 'Mang vào toa hạng hai và đặt hành lý lên giá trên nhé.'"),
                ("जब पैसे देने का समय आया तो कुली बोला— 'जो भी आपकी मर्ज़ी हो, साहब, दे दीजिए।' रेलगाड़ी बिना रुके रात भर चलती रही और सवेरे यात्री हरिद्वार पहुँच गए।",
                 "jab paise dene kā samay āyā to kulī bolā— 'jo bhī āpkī marzī ho, sāhab, de dījie.' relgāṛī binā ruke rāt bhar caltī rahī aur savere yātrī haridvār pahũc gae.",
                 "Khi tới lúc trả tiền, người phu nói: 'Tùy lòng hảo tâm của ông thôi, thưa ông.' Đoàn tàu chạy suốt đêm không dừng nghỉ và sáng sớm các hành khách đã tới Haridwar."),
                ("हरिद्वार हिंदुओं का एक प्रसिद्ध तीर्थ-स्थान है। यहाँ पवित्र गंगा नदी बहती है। गंगा नदी के किनारे बहुत से घाट और पुराने मंदिर बने हैं। लोगों का विश्वास है कि गंगा में नहाने से सारे पाप धुल जाएँगे।",
                 "haridvār hinduõ kā ek prasiddh tīrth-sthān hai. yahā̃ pavitra gaṅgā nadī bahtī hai. gaṅgā nadī ke kināre bahut se ghāṭ aur purāne mandir bane haĩ. logõ kā viśvās hai ki gaṅgā mẽ nahāne se sāre pāp dhul jāẽge.",
                 "Haridwar là một thánh địa hành hương lừng danh của người Ấn Độ giáo. Nơi đây có dòng sông Hằng linh thiêng chảy qua. Dọc hai bờ sông Hằng có rất nhiều bến bậc đá (ghat) và đền thờ cổ. Người dân tin rằng tắm gội dưới sông Hằng sẽ gột rửa sạch mọi tội lỗi."),
            ],
            [
                {"hi": "कुली", "ro": "kulī", "vi": "phu khuân vác hành lý nhà ga", "tag": "danh từ [m.]"},
                {"hi": "श्रेणी", "ro": "śreṇī", "vi": "hạng (toa tàu), cấp bậc", "tag": "danh từ [f.]"},
                {"hi": "मर्ज़ी", "ro": "marzī", "vi": "ý muốn, sự tùy chọn", "tag": "danh từ [f.]"},
                {"hi": "तीर्थ-स्थान", "ro": "tīrth-sthān", "vi": "thánh địa hành hương", "tag": "danh từ [m.]"},
                {"hi": "पवित्र", "ro": "pavitra", "vi": "linh thiêng, thanh khiết", "tag": "tính từ"},
                {"hi": "घाट", "ro": "ghāṭ", "vi": "bến bậc đá dẫn xuống sông", "tag": "danh từ [m.]"},
            ],
            [
                ("Tàu Doon Express đỗ ở sân ga số mấy tại ga Delhi?",
                 ["Sân ga số 2", "Sân ga số 5", "Sân ga số 7", "Sân ga số 10"], 2,
                 "Đoạn 1: दून एक्सप्रेस सात नंबर के प्लेटफ़ॉर्म पर खड़ी थी।"),
                ("Cụm từ 'बिना रुके' trong đoạn 3 có nghĩa và cấu tạo là gì?",
                 ["Đang dừng lại (hiện tại tiếp diễn)", "Không dừng lại (बिना + phân từ quá khứ đuôi -ए)", "Đã dừng xong (động từ ghép)", "Sắp dừng (trợ động từ वाला)"], 1,
                 "बिना + phân từ quá khứ đuôi -ए (रुके) mang nghĩa 'mà không dừng lại' (§49.7)."),
                ("Theo niềm tin truyền thống được nhắc ở đoạn 4, việc tắm trên sông Hằng ở Haridwar mang ý nghĩa gì?",
                 ["Giúp trở nên giàu có ngay lập tức", "Gột rửa sạch mọi tội lỗi (सारे पाप धुल जाएँगे)", "Tìm thấy đá quý", "Học thuộc kinh sách nhanh hơn"], 1,
                 "Đoạn 4: लोगों का विश्वास है कि गंगा में नहाने से सारे पाप धुल जाएँगे।"),
                ("Động từ 'धुल जाएँगे' ở cuối bài thuộc nhóm nào?",
                 ["Nội động từ (धुलना — tự được rửa sạch)", "Ngoại động từ (धोना)", "Sai khiến gián tiếp (धुलवाना)", "Mệnh lệnh lịch sự"], 0,
                 "धुलना là nội động từ tương ứng với धोना: पाप धुल जाएँगे (tội lỗi sẽ tự được gột sạch)."),
            ],
        ),

        # r12: Bhoot aur Mahabhoot (UT Austin Part 2 Lesson 11, p. 172-173)
        mk_reading(
            12, "bhoot_aur_mahabhoot", "A2+", 9,
            "Truyện dân gian: Hồn ma và Đại ma",
            "भूत और महाभूत",
            "UT Austin First Year Hindi Part 2 (Lesson 11, tr. 172–175)",
            "Truyện dân gian trí tuệ Bắc Ấn về vị Bà-la-môn và chú khỉ mưu trí đánh lừa cả bầy ma chỉ bằng niêu sữa chua và sợi dây thừng — dày đặc phân từ, động từ sắc thái và -कर.",
            "Mô-típ nhân vật nhỏ bé dùng mưu trí đánh bại ma quỷ khổng lồ (như trong *Panchatantra* và truyện kể Bắc Ấn) đề cao trí tuệ bình tĩnh (बुद्धि) hơn sức mạnh cơ bắp.",
            [
                ("एक ब्राह्मण अपनी पत्नी से नाराज़ हो कर धन कमाने परदेश चला। रास्ते में उसे एक चतुर बंदर मिला। बंदर ने कहा कि वह ब्राह्मण की सेवा करेगा और उसके साथ चल पड़ा। आगे चल कर बंदर ने एक अहीर के सामने ख़ूब नाच दिखाया और पुरस्कार में दही की एक हाँडी जीत ली। फिर कुएँ के पास से उसने एक लंबी रस्सी भी उठा ली।",
                 "ek brāhmaṇ apnī patnī se nārāz ho kar dhan kamāne pardeś calā. rāste mẽ use ek catur bandar milā. bandar ne kahā ki vah brāhmaṇ kī sevā karegā aur uske sāth cal paṛā. āge cal kar bandar ne ek ahīr ke sāmne khūb nāc dikhāyā aur puraskār mẽ dahī kī ek hā̃ḍī jīt lī. phir kuẽ ke pās se usne ek lambī rassī bhī uṭhā lī.",
                 "Một vị Bà-la-môn giận vợ nên bỏ đi xứ khác kiếm tiền. Dọc đường ông gặp một chú khỉ thông minh. Chú khỉ hứa sẽ hầu hạ ông và đi theo. Đi một quãng, chú khỉ múa thật hay trước mặt một anh chăn bò và thắng được một niêu sữa chua làm phần thưởng. Rồi gần một cái giếng, chú còn nhặt thêm một sợi dây thừng dài."),
                ("रात होने पर दोनों एक सुनसान मकान की ऊपरी मंज़िल पर सो गए। दरअसल वह भूतों का मकान था। आधी रात को भूतों का सरदार आया और ज़ोर से चिल्लाया— 'ऊपर कौन सोया हुआ है?' आवाज़ सुन कर ब्राह्मण डर के मारे घबराने लगा, लेकिन बंदर बिलकुल नहीं डरा।",
                 "rāt hone par donõ ek sunsān makān kī ūprī mañzil par so gae. darasal vah bhūtõ kā makān thā. ādhī rāt ko bhūtõ kā sardār āyā aur zor se cillāyā— 'ūpar kaun soyā huā hai?' āvāz sun kar brāhmaṇ ḍar ke māre ghabrāne lagā, lekin bandar bilkul nahī̃ ḍarā.",
                 "Khi màn đêm buông xuống, cả hai lên tầng trên của một ngôi nhà hoang ngủ. Hóa ra đó là ngôi nhà của bầy ma. Nửa đêm, thủ lĩnh bầy ma tới và gầm lên: 'Ai đang ngủ trên kia?' Nghe tiếng, vị Bà-la-môn sợ hãi bắt đầu hoảng loạn, nhưng chú khỉ chẳng hề nao núng."),
                ("चतुर बंदर ने गंभीर आवाज़ में जवाब दिया— 'मैं महाभूत हूँ! आज मैं तुम्हारी नाक काटने आया हूँ!' भूतों के सरदार ने पहचान माँगी। तब बंदर ने दही की हाँडी नीचे पटक दी और बोला— 'देख, यह मेरा थूक है!' फिर उसने लंबी रस्सी नीचे लटका कर कहा— 'और यह मेरी चोटी है!'",
                 "catur bandar ne gambhīr āvāz mẽ javāb diyā— 'maĩ mahābhūt hū̃! āj maĩ tumhārī nāk kāṭne āyā hū̃!' bhūtõ ke sardār ne pahcān mā̃gī. tab bandar ne dahī kī hā̃ḍī nīce paṭak dī aur bolā— 'dekh, yah merā thūk hai!' phir usne lambī rassī nīce laṭkā kar kahā— 'aur yah merī coṭī hai!'",
                 "Chú khỉ khôn ngoan đáp bằng giọng trầm vang: 'Ta là Đại Ma đây! Hôm nay ta đến để cắt mũi ngươi!' Thủ lĩnh bầy ma đòi bằng chứng. Chú khỉ lập tức đập vỡ niêu sữa chua xuống dưới và hô: 'Nhìn xem, đây là nước bọt của ta!' Rồi chú thả sợi dây thừng dài xuống và nói: 'Còn đây là bím tóc của ta!'"),
                ("यह देख कर सारे भूत घबरा उठे और चिल्लाते हुए भाग गए— 'भागो, महाभूत आ गया है!' सवेरे नीचे उतर कर ब्राह्मण और बंदर ने देखा कि वहाँ हीरे-पन्ने और बहुत-से जवाहरात रखे हुए हैं। दोनों ने सारा खज़ाना एक पोटली में बाँधा, घर लौट आए और सुख से रहने लगे।",
                 "yah dekh kar sāre bhūt ghabrā uṭhe aur cillāte hue bhāg gae— 'bhāgo, mahābhūt ā gayā hai!' savere nīce utar kar brāhmaṇ aur bandar ne dekhā ki vahā̃ hīre-panne aur bahut-se javāharāt rakhe hue haĩ. donõ ne sārā khazānā ek poṭlī mẽ bā̃dhā, ghar lauṭ āe aur sukh se rahne lage.",
                 "Thấy vậy cả bầy ma hoảng hồn, vừa la hét vừa bỏ chạy tán loạn: 'Chạy mau, Đại Ma đến rồi!' Sáng ra xuống tầng dưới, vị Bà-la-môn và chú khỉ thấy chất đầy kim cương, ngọc lục bảo và châu báu. Cả hai gói sạch kho báu vào một tay nải, trở về nhà và sống hạnh phúc."),
            ],
            [
                {"hi": "चतुर", "ro": "catur", "vi": "khôn ngoan, mưu trí", "tag": "tính từ"},
                {"hi": "हाँडी", "ro": "hā̃ḍī", "vi": "niêu đất, nồi đất", "tag": "danh từ [f.]"},
                {"hi": "सुनसान", "ro": "sunsān", "vi": "hoang vắng, vắng tanh", "tag": "tính từ"},
                {"hi": "सरदार", "ro": "sardār", "vi": "thủ lĩnh, kẻ cầm đầu", "tag": "danh từ [m.]"},
                {"hi": "पोटली", "ro": "poṭlī", "vi": "tay nải, bọc vải buộc lại", "tag": "danh từ [f.]"},
                {"hi": "जवाहरात", "ro": "javāharāt", "vi": "châu báu, đá quý", "tag": "danh từ [m.pl.]"},
            ],
            [
                ("Chú khỉ đã dùng hai vật gì để giả làm bằng chứng chứng minh mình là 'Đại Ma'?",
                 ["Gương và đèn lồng", "Niêu sữa chua (नước bọt) và sợi dây thừng dài (bím tóc)", "Gậy gỗ và túi vàng", "Áo choàng đỏ và trống"], 1,
                 "Đoạn 3: बंदर ने दही की हाँडी (मेरा थूक) và लंबी रस्सी (मेरी चोटी) để dọa bầy ma."),
                ("Cụm động từ 'घबरा उठे' ở đoạn 4 dùng động từ sắc thái उठना để diễn tả điều gì?",
                 ["Sự hoảng loạn bùng phát đột ngột", "Hành động diễn ra chậm rãi", "Thói quen lặp đi lặp lại", "Sự cho phép"], 0,
                 "Động từ sắc thái उठना (§53) diễn tả cảm xúc hoặc hành động bùng lên đột ngột."),
                ("Trong câu 'चिल्लाते हुए भाग गए', cụm 'चिल्लाते हुए' là cấu trúc ngữ pháp nào?",
                 ["Phân từ quá khứ bị động", "Phân từ hiện tại trạng ngữ đồng thời ('vừa la hét vừa chạy')", "Động từ sai khiến", "Thức giả định"], 1,
                 "-ते हुए (§51.2) bất biến làm trạng ngữ diễn tả hai hành động song song."),
                ("Câu 'ऊपर कौन सोया हुआ है?' vì sao dùng 'सोया हुआ है' thay vì 'सोता हुआ है'?",
                 ["Vì động từ tư thế/trạng thái सोना dùng phân từ quá khứ để chỉ trạng thái đang ngủ yên", "Vì câu ở thì tương lai", "Vì đó là thể bị động", "Vì chủ ngữ là số nhiều"], 0,
                 "Với động từ tư thế/trạng thái (बैठना, खड़ा होना, सोना), 'đang ở trạng thái' dùng phân từ quá khứ + हुआ (§51.4)."),
            ],
        ),

        # r13: Jaipur - Gulabi Shahar (UT Austin Part 2 Lesson 12, p. 203-204)
        mk_reading(
            13, "jaipur_gulabi_shahar", "A2+", 9,
            "Jaipur — Thành phố Hồng, Cung điện Gió và Nghề Đồng thau",
            "जयपुर — गुलाबी शहर",
            "UT Austin First Year Hindi Part 2 (Lesson 12, tr. 203–206)",
            "Dạo bước qua thủ phủ Rajasthan nổi tiếng với kiến trúc đá hồng, kiệt tác Hawa Mahal và khu chợ đồ đồng thau thủ công truyền thống.",
            "Năm 1876, Maharaja Ram Singh đã cho sơn toàn bộ phố cổ Jaipur màu hồng đất nung (màu biểu trưng cho lòng hiếu khách trong văn hóa Rajput) để đón chuyến thăm hoàng gia, tạo nên danh xưng 'Thành phố Hồng' (गुलाबी शहर).",
            [
                ("जयपुर राजस्थान की राजधानी है। इसको 'गुलाबी शहर' कहते हैं क्योंकि इसकी बहुत-सी ऐतिहासिक इमारतें गुलाबी पत्थर की बनी हुई हैं। जयपुर की सड़कें चौड़ी और सीधी हैं तथा पूरा शहर बड़ी योजना से बसाया गया था।",
                 "jaypur rājasthān kī rājdhānī hai. isko 'gulābī śahar' kahte haĩ kyõki iskī bahut-sī aitihāsik imāratẽ gulābī patthar kī banī huī haĩ. jaypur kī saṛkẽ cauṛī aur sīdhī haĩ tathā pūrā śahar baṛī yojnā se basāyā gayā thā.",
                 "Jaipur là thủ phủ của bang Rajasthan. Người ta gọi nơi đây là 'Thành phố Hồng' vì rất nhiều công trình lịch sử của nó được xây bằng đá màu hồng. Đường phố Jaipur rộng rãi, thẳng tắp và cả thành phố được quy hoạch rất bài bản."),
                ("शहर के बीचोंबीच एक अनोखी इमारत खड़ी है, जिसे 'हवा महल' कहते हैं। इसमें सैकड़ों छोटी-छोटी खिड़कियाँ और जालीदार झरोखे बने हैं। पुराने ज़माने में इसमें रानियाँ रहती थीं और पर्दे में रह कर सड़क के त्योहार देखती थीं, लेकिन अब तो यह ख़ाली पड़ा है।",
                 "śahar ke bīcõbīc ek anokhī imārat khaṛī hai, jise 'havā mahal' kahte haĩ. ismẽ saikaṛõ choṭī-choṭī khiṛkiyā̃ aur jālīdār jharokhe bane haĩ. purāne zamāne mẽ ismẽ rāniyā̃ rahtī thī̃ aur parde mẽ rah kar saṛak ke tyohār dekhtī thī̃, lekin ab to yah khālī paṛā hai.",
                 "Ngay giữa lòng thành phố sừng sững một tòa kiến trúc độc đáo gọi là 'Hawa Mahal' (Cung điện Gió). Tòa nhà có hàng trăm ô cửa sổ nhỏ và ban công chạm lưới. Thời xưa các hoàng hậu sống trong này và từ sau tấm rèm nhìn ra lễ hội ngoài phố, nhưng nay nơi đây đã bỏ trống làm di tích."),
                ("जयपुर के पुराने बाज़ारों में घूमते हुए यात्रियों को तरह-तरह की हस्तकला दिखाई देती है। वहाँ पीतल के सुंदर बर्तन और नक्काशीदार थालियाँ खूब बिकती हैं। हिंदू और मुसलमान दोनों कारीगर मिल कर ये कलात्मक चीज़ें बनाते हैं।",
                 "jaypur ke purāne bāzārõ mẽ ghūmte hue yātriyõ ko tarah-tarah kī hastkalā dikhāī detī hai. vahā̃ pītal ke sundar bartan aur nakkāśīdār thāliyā̃ khūb biktī haĩ. hindū aur musalmān donõ kārīgar mil kar ye kalātmak cīzẽ banāte haĩ.",
                 "Dạo bước qua các khu chợ cổ Jaipur, du khách bắt gặp đủ loại đồ thủ công mỹ nghệ. Ở đó đồ gia dụng bằng đồng thau và mâm chạm khắc tinh xảo bán rất chạy. Cả nghệ nhân Ấn Độ giáo lẫn Hồi giáo cùng nhau tạo tác nên những tác phẩm nghệ thuật ấy."),
                ("इसके अलावा जयपुर अपने रंगीन कपड़ों, रत्नों और आभूषणों के लिए भी दुनिया भर में मशहूर है। हर सर्दी में देश-विदेश से हज़ारों पर्यटक इस गुलाबी नगरी की सुंदरता देखने आते हैं।",
                 "iske alāvā jaypur apne raṅgīn kapṛõ, ratnõ aur ābhūṣaṇõ ke lie bhī duniyā bhar mẽ maśhūr hai. har sardī mẽ deś-videś se hazārõ paryaṭak is gulābī nagrī kī sundartā dekhne āte haĩ.",
                 "Ngoài ra Jaipur còn nổi tiếng khắp thế giới về vải nhuộm rực rỡ, đá quý và trang sức. Mỗi mùa đông, hàng nghìn du khách trong và ngoài nước đổ về chiêm ngưỡng vẻ đẹp của thành phố hồng này."),
            ],
            [
                {"hi": "इमारत", "ro": "imārat", "vi": "tòa nhà, công trình kiến trúc", "tag": "danh từ [f.]"},
                {"hi": "झरोखा", "ro": "jharokhā", "vi": "ô cửa sổ nhô ra, ban công chạm lưới", "tag": "danh từ [m.]"},
                {"hi": "पीतल", "ro": "pītal", "vi": "đồng thau", "tag": "danh từ [m.]"},
                {"hi": "कारीगर", "ro": "kārīgar", "vi": "nghệ nhân, thợ thủ công", "tag": "danh từ [m.]"},
                {"hi": "हस्तकला", "ro": "hastkalā", "vi": "nghề thủ công mỹ nghệ", "tag": "danh từ [f.]"},
                {"hi": "पर्यटक", "ro": "paryaṭak", "vi": "khách du lịch", "tag": "danh từ [m.]"},
            ],
            [
                ("Vì sao Jaipur được mệnh danh là 'गुलाबी शहर' (Thành phố Hồng)?",
                 ["Vì trồng nhiều hoa hồng nhất Ấn Độ", "Vì nhiều công trình lịch sử được xây từ đá màu hồng", "Vì sông ở đó có nước màu hồng", "Vì mọi người chỉ mặc áo hồng"], 1,
                 "Đoạn 1: इसकी बहुत-सी ऐतिहासिक इमारतें गुलाबी पत्थर की बनी हुई हैं।"),
                ("Thời xưa, các hoàng hậu dùng những ô cửa lưới ở Hawa Mahal để làm gì?",
                 ["Để quan sát các lễ hội trên đường phố mà vẫn giữ kín đáo sau bức rèm", "Để bán đồ đồng thau", "Để đỗ xe kéo", "Để họp nghị viện"], 0,
                 "Đoạn 2: पर्दे में रह कर सड़क के त्योहार देखती थीं।"),
                ("Động từ 'बिकती हैं' ở đoạn 3 thuộc cặp đối xứng Nội/Ngoại động nào?",
                 ["बिकना (được bán — nội động) ↔ बेचना (bán — ngoại động)", "खुलना ↔ खोलना", "बनना ↔ बनाना", "रुकना ↔ रोकना"], 0,
                 "बिकना là nội động từ diễn tả sản phẩm được bày bán tự nhiên (§54)."),
                ("Từ nối 'इसके अलावा' đầu đoạn 4 có nghĩa là gì?",
                 ["Mặc dù vậy", "Ngoài điều đó ra", "Vì lý do đó", "Thay vì điều đó"], 1,
                 "के अलावा = ngoài ra / bên cạnh đó (§49)."),
            ],
        ),

        # r14: Fatehpur Sikri (UT Austin Part 2 Lesson 13, p. 246-247)
        mk_reading(
            14, "fatehpur_sikri", "B1", 10,
            "Fatehpur Sikri — Kinh đô Bỏ hoang của Hoàng đế Akbar",
            "फ़तहपुर सीकरी — अकबर की राजधानी",
            "UT Austin First Year Hindi Part 2 (Lesson 13, tr. 246–249)",
            "Hành trình lịch sử về kinh đô đá đỏ Fatehpur Sikri, Cổng Chiến thắng Buland Darwaza và bàn cờ Pachisi khổng lồ — thực hành đậm đặc động từ sai khiến (-वाना) và mệnh đề quan hệ.",
            "Fatehpur Sikri được UNESCO công nhận là Di sản Thế giới. Cổng Buland Darwaza cao 54 mét do Akbar cho xây dựng sau chiến thắng Gujarat, đến nay vẫn là một trong những cổng vòm lớn nhất thế giới.",
            [
                ("फ़तहपुर सीकरी आगरे से लगभग पच्चीस मील दूर है। यह सन् १५६९ से ले कर सन् १५८४ तक मुग़ल साम्राज्य की राजधानी रही। महान बादशाह अकबर ने बड़े उत्साह से इसे अपनी नई राजधानी के रूप में बसवाया था।",
                 "fatehpur sīkrī āgre se lagbhag paccīs mīl dūr hai. yah san 1569 se le kar san 1584 tak mugal sāmrājya kī rājdhānī rahī. mahān bādśāh akbar ne baṛe utsāh se ise apnī naī rājdhānī ke rūp mẽ basvāyā thā.",
                 "Fatehpur Sikri nằm cách Agra khoảng 25 dặm. Nơi đây từng là kinh đô của đế chế Mughal từ năm 1569 đến năm 1584. Vị hoàng đế vĩ đại Akbar đã đầy tâm huyết cho xây dựng thành phố này làm kinh đô mới của mình."),
                ("लेकिन पंद्रह साल बाद ही यहाँ पीने के पानी की भारी कमी हो गई। इस कारण अकबर को न चाहते हुए भी यह सुंदर नगर छोड़ कर वापस आगरे जाना पड़ा। तब से यह ऐतिहासिक नगरी शांत और निर्जन पड़ी है।",
                 "lekin pandrah sāl bād hī yahā̃ pīne ke pānī kī bhārī kamī ho gaī. is kāraṇ akbar ko na cāhte hue bhī yah sundar nagar choṛ kar vāpas āgre jānā paṛā. tab se yah aitihāsik nagrī śānt aur nirjan paṛī hai.",
                 "Thế nhưng chỉ sau mười lăm năm, nơi đây đã xảy ra tình trạng thiếu nước uống trầm trọng. Vì lý do đó, dù không muốn, Akbar vẫn buộc phải rời bỏ thành phố tráng lệ này quay về Agra. Từ đó đến nay cố đô lịch sử này nằm lặng lẽ không bóng người ở."),
                ("यहाँ का सबसे भव्य द्वार 'बुलंद दरवाज़ा' कहलाता है, जिसे अकबर ने गुजरात की विजय की याद में बनवाया था। अंदर जाने पर 'दीवान-ए-ख़ास' मिलता है, जहाँ बादशाह अलग-अलग धर्मों के विद्वानों से विचार-विमर्श किया करते थे।",
                 "yahā̃ kā sabse bhavya dvār 'buland darvāzā' kahlātā hai, jise akbar ne gujarāt kī vijay kī yād mẽ banvāyā thā. andar jāne par 'dīvān-e-khās' miltā hai, jahā̃ bādśāh alag-alag dharmõ ke vidvānõ se vicār-vimarś kiyā karte the.",
                 "Cánh cổng nguy nga nhất nơi đây gọi là 'Buland Darwaza', do Akbar cho xây dựng để kỷ niệm chiến thắng Gujarat. Bước vào trong là điện 'Diwan-e-Khas', nơi Hoàng đế vẫn thường đàm đạo tư tưởng với các học giả thuộc nhiều tôn giáo khác nhau."),
                ("आँगन के फ़र्श पर जो चौकोर निशान बने हुए हैं, उन्हें अकबर ने 'पच्चीसी' खेलने के लिए बनवाया था। कहा जाता है कि वे बड़े मैदान को ही शतरंज की तरह खेल का बोर्ड बना लेते थे। आज भी यह स्थान मुग़ल वास्तुकला की अद्भुत मिसाल है।",
                 "ā̃gan ke farś par jo caukor niśān bane hue haĩ, unhẽ akbar ne 'paccīsī' khelne ke lie banvāyā thā. kahā jātā hai ki ve baṛe maidān ko hī śatranj kī tarah khel kā borḍ banā lete the. āj bhī yah sthān mugal vāstukalā kī adbhut misāl hai.",
                 "Những ô vuông kẻ trên nền sân kia là do Akbar cho tạo nên để chơi trò 'Pachisi'. Tương truyền rằng nhà vua biến cả khoảng sân rộng thành bàn cờ giống như cờ vua. Cho đến tận ngày nay, nơi đây vẫn là kiệt tác tuyệt vời của kiến trúc Mughal."),
            ],
            [
                {"hi": "साम्राज्य", "ro": "sāmrājya", "vi": "đế chế, đế quốc", "tag": "danh từ [m.]"},
                {"hi": "बसवाना", "ro": "basvānā", "vi": "cho lập nên, cho xây dựng (đô thị)", "tag": "động từ [N · sai khiến]"},
                {"hi": "निर्जन", "ro": "nirjan", "vi": "hoang vắng, không người sinh sống", "tag": "tính từ"},
                {"hi": "विद्वान", "ro": "vidvān", "vi": "học giả, bậc uyên bác", "tag": "danh từ [m.]"},
                {"hi": "विचार-विमर्श", "ro": "vicār-vimarś", "vi": "thảo luận, đàm đạo", "tag": "danh từ [m.]"},
                {"hi": "वास्तुकला", "ro": "vāstukalā", "vi": "nghệ thuật kiến trúc", "tag": "danh từ [f.]"},
            ],
            [
                ("Vì lý do gì Hoàng đế Akbar buộc phải rời bỏ Fatehpur Sikri sau 15 năm?",
                 ["Vì chiến tranh tàn phá", "Vì xảy ra tình trạng thiếu nước uống trầm trọng (पानी की भारी कमी हो गई)", "Vì động đất", "Vì quá xa sông Hằng"], 1,
                 "Đoạn 2: यहाँ पीने के पानी की भारी कमी हो गई। इस कारण अकबर को... वापस आगरे जाना पड़ा।"),
                ("Tại điện Diwan-e-Khas, Hoàng đế Akbar vẫn thường làm gì?",
                 ["Đàm đạo tư tưởng với các học giả thuộc nhiều tôn giáo khác nhau", "Chơi cờ Pachisi", "Bán đồ đồng thau", "Tổ chức lễ hội Eid"], 0,
                 "Đoạn 3: अलग-अलग धर्मों के विद्वानों से विचार-विमर्श किया करते थे।"),
                ("Động từ 'बनवाया था' và 'बसवाया था' thuộc tầng ngữ pháp nào?",
                 ["Động từ sai khiến gián tiếp (-वाना)", "Nội động từ tự nhiên", "Thức giả định", "Cấu trúc bất lực"], 0,
                 "Cả hai đều là sai khiến gián tiếp (-वाना): nhà vua ra lệnh cho kiến trúc sư và dân thợ thực hiện (§55.3)."),
                ("Cấu trúc 'किया करते थे' ở đoạn 3 mang sắc thái thời gian nào?",
                 ["Thể tái diễn quá khứ ('vẫn thường xuyên làm')", "Hành động vừa xảy ra một lần", "Sắp sửa làm", "Không làm nổi"], 0,
                 "-आ करना (§61) diễn tả thói quen lặp lại đều đặn trong quá khứ."),
            ],
        ),

        # r15: Lucknow & Eid (UT Austin Part 2 Lesson 14, p. 275-277)
        mk_reading(
            15, "lucknow_eid", "B1", 11,
            "Lucknow — Thủ phủ Văn hóa Awadh và Lễ hội Eid",
            "लखनऊ और ईद का त्योहार",
            "UT Austin First Year Hindi Part 2 (Lesson 14, tr. 275–278)",
            "Tìm hiểu nét thanh lịch (तहज़ीब) của Lucknow, quần thể Imambara, thánh đường Asafi cùng nghi thức chào hỏi 'आदाब अर्ज़' và truyền thống 'ईद मिलना' (Thể Bị động & Giao thoa Hindi–Urdu).",
            "Lucknow nổi tiếng khắp Ấn Độ về phong cách ứng xử nhã nhặn (लखनवी तहज़ीब): ngay cả khi nói chuyện thường nhật, người Lucknow thích dùng ngôi हम thay cho मैं và lời chào trang nhã 'आदाब अर्ज़'.",
            [
                ("लखनऊ उत्तर प्रदेश की राजधानी है और अपनी सुंदर तहज़ीब तथा मधुर भाषा के लिए पूरे भारत में प्रसिद्ध है। यहाँ हिंदी के साथ-साथ उर्दू भी बड़े चाव से बोली और लिखी जाती है।",
                 "lakhnaū uttar pradeś kī rājdhānī hai aur apnī sundar tahzīb tathā madhur bhāṣā ke lie pūre bhārat mẽ prasiddh hai. yahā̃ hindī ke sāth-sāth urdū bhī baṛe cāv se bolī aur likhī jātī hai.",
                 "Lucknow là thủ phủ của bang Uttar Pradesh, nổi tiếng khắp Ấn Độ nhờ văn hóa ứng xử thanh lịch và ngôn ngữ ngọt ngào. Ở đây tiếng Urdu cũng được nói và viết đầy say mê song hành cùng tiếng Hindi."),
                ("शहर के प्राचीन हिस्से में विशाल 'बड़ा इमामबाड़ा' स्थित है, जिसे अवध के नवाब आसफ़ुद्दौला ने बनवाया था। इसकी भूलभुलैया दुनिया भर के यात्रियों को चकित कर देती है। इमामबाड़े के पास ही भव्य आसफ़ी मस्जिद बनी हुई है।",
                 "śahar ke prācīn hisse mẽ viśāl 'baṛā imāmbāṛā' sthit hai, jise avadh ke navāb āsafuddaulā ne banvāyā thā. iskī bhūlbhulaiyā duniyā bhar ke yātriyõ ko cakit kar detī hai. imāmbāṛe ke pās hī bhavya āsafī masjid banī huī hai.",
                 "Ở khu cổ thành sừng sững quần thể 'Bara Imambara' đồ sộ do Nawab Asaf-ud-Daula xứ Awadh cho xây dựng. Khu mê cung (Bhulbhulaiya) của nó khiến du khách khắp thế giới kinh ngạc. Ngay sát Imambara là thánh đường Asafi nguy nga."),
                ("ईद के अवसर पर पूरा शहर रोशनी और उत्साह से भर उठता है। बाज़ारों के द्वार पर सुंदर अक्षरों में 'ईद मुबारक' लिखा जाता है। सुबह मस्जिद में नमाज़ अदा की जाती है और फिर मित्र एक-दूसरे से 'आदाब अर्ज़' कह कर मिलते हैं।",
                 "īd ke avsar par pūrā śahar rośnī aur utsāh se bhar uṭhtā hai. bāzārõ ke dvār par sundar akṣarõ mẽ 'īd mubārak' likhā jātā hai. subah masjid mẽ namāz adā kī jātī hai aur phir mitra ek-dūsre se 'ādāb arz' kah kar milte haĩ.",
                 "Vào dịp lễ Eid, cả thành phố rực rỡ ánh đèn và ngập tràn niềm vui. Trên cổng các khu chợ dòng chữ 'Eid Mubarak' được viết thật đẹp. Buổi sáng nghi lễ cầu nguyện Namaz được cử hành ở thánh đường, rồi bạn bè chào nhau bằng câu 'Adaab Arz'."),
                ("नमाज़ के बाद सब लोग ख़ुशी से गले मिलते हैं— इसे 'ईद मिलना' कहा जाता है। घरों में मीठी सेवइयाँ पकाई जाती हैं और बच्चों के लिए जगह-जगह झूले लगाए जाते हैं। सचमुच, भारत के त्योहार विविधता में एकता का संदेश देते हैं।",
                 "namāz ke bād sab log khuśī se gale milte haĩ— ise 'īd milnā' kahā jātā hai. gharõ mẽ mīṭhī sevaiyā̃ pakāī jātī haĩ aur baccõ ke lie jagah-jagah jhūle lagāe jāte haĩ. sacmuc, bhārat ke tyohār vividhtā mẽ ektā kā sandeś dete haĩ.",
                 "Sau buổi cầu nguyện, mọi người hân hoan ôm lấy nhau — nghi thức đó được gọi là 'Eid Milna'. Trong các gia đình món chè miến ngọt (Sevaiyan) được nấu đãi khách và khắp nơi dựng xích đu cho trẻ em. Quả thực, lễ hội Ấn Độ gửi gắm thông điệp đoàn kết trong đa dạng."),
            ],
            [
                {"hi": "तहज़ीब", "ro": "tahzīb", "vi": "văn hóa ứng xử thanh lịch, phép lịch sự", "tag": "danh từ [f.]"},
                {"hi": "भूलभुलैया", "ro": "bhūlbhulaiyā", "vi": "mê cung", "tag": "danh từ [f.]"},
                {"hi": "आदाब अर्ज़", "ro": "ādāb arz", "vi": "xin kính chào (lối chào thanh nhã Bắc Ấn)", "tag": "lời chào"},
                {"hi": "गले मिलना", "ro": "gale milnā", "vi": "ôm chầm lấy nhau chúc mừng", "tag": "thành ngữ [I]"},
                {"hi": "सेवइयाँ", "ro": "sevaiyā̃", "vi": "món chè miến ngọt truyền thống dịp Eid", "tag": "danh từ [f.pl.]"},
                {"hi": "विविधता में एकता", "ro": "vividhtā mẽ ektā", "vi": "đoàn kết trong đa dạng", "tag": "khẩu hiệu"},
            ],
            [
                ("Quần thể 'Bara Imambara' nổi tiếng với khu vực đặc biệt nào khiến du khách kinh ngạc?",
                 ["Mê cung Bhulbhulaiya (भूलभुलैया)", "Hồ đá cẩm thạch trắng", "Bàn cờ Pachisi", "Thác nước nhân tạo"], 0,
                 "Đoạn 2: इसकी भूलभुलैया दुनिया भर के यात्रियों को चकित कर देती है।"),
                ("Nghi thức 'ईद मिलना' được mô tả trong đoạn 4 là gì?",
                 ["Mọi người ôm chầm lấy nhau chúc mừng sau lễ cầu nguyện", "Thi chạy bộ quanh thành phố", "Thả đèn hoa đăng trên sông", "Mua đồ đồng thau"], 0,
                 "Đoạn 4: नमाज़ के बाद सब लोग ख़ुशी से गले मिलते हैं— इसे 'ईद मिलना' कहा जाता है।"),
                ("Chuỗi động từ 'बोली जाती है', 'लिखा जाता है', 'पकाई जाती हैं', 'लगाए जाते हैं' trong bài thuộc cấu trúc nào?",
                 ["Thể Bị động hiện tại (Phân từ quá khứ + जाना)", "Thể Sai khiến gián tiếp", "Thì Phỏng đoán", "Thức Giả định"], 0,
                 "Toàn bộ bài đọc là mẫu mực dùng Thể Bị động (§60) để mô tả phong tục văn hóa."),
                ("Món ngọt truyền thống được nấu trong các gia đình dịp lễ Eid là gì?",
                 ["सेवइयाँ (chè miến ngọt)", "समोसा", "रोटी", "दाल"], 0,
                 "Đoạn 4: घरों में मीठी सेवइयाँ पकाई जाती हैं।"),
            ],
        ),

        # r16: Akashvani Samachar & Weather (UT Austin Part 2 News Broadcasts p. 32, 149, 192, 201)
        mk_reading(
            16, "akashvani_samachar", "B1", 12,
            "Đài Phát thanh Akashvani Delhi — Bản tin Thời sự & Thời tiết",
            "आकाशवाणी दिल्ली — विश्व समाचार व मौसम",
            "UT Austin First Year Hindi Part 2 (News & Weather Broadcasts, tr. 32, 149, 192, 201)",
            "Bài đọc tốt nghiệp chuẩn B1 mô phỏng trọn vẹn bản tin phát thanh chính thống (शुद्ध हिंदी): thời sự đối ngoại, thể thao, văn hóa và dự báo thời tiết bằng văn phong báo chí तत्सम.",
            "Tên gọi 'आकाशवाणी' (Akashvani — Tiếng nói từ bầu trời) do đại thi hào Rabindranath Tagore đặt cho Đài Phát thanh Toàn Ấn vào năm 1939. Nghe bản tin 5 phút của Akashvani là thước đo chuẩn mực của trình độ B1.",
            [
                ("नमस्कार! यह आकाशवाणी का दिल्ली केंद्र है। अब आप हिंदी में मुख्य समाचार सुनिए। आज नई दिल्ली में भारत और वियतनाम के प्रतिनिधियों के बीच शिक्षा तथा सांस्कृतिक सहयोग पर एक महत्वपूर्ण बैठक हुई।",
                 "namaskār! yah ākāśvāṇī kā dillī kendra hai. ab āp hindī mẽ mukhya samācār sunie. āj naī dillī mẽ bhārat aur viyatnām ke pratinidhiyõ ke bīc śikṣā tathā sāṃskṛtik sahyog par ek mahatvapūrṇa baiṭhak huī.",
                 "Kính chào quý vị! Đây là trung tâm Delhi của đài phát thanh Akashvani. Bây giờ mời quý vị nghe bản tin chính bằng tiếng Hindi. Hôm nay tại New Delhi đã diễn ra cuộc họp quan trọng giữa đại diện Ấn Độ và Việt Nam về hợp tác giáo dục và văn hóa."),
                ("बैठक के दौरान दोनों देशों के विश्वविद्यालयों के बीच छात्र-विनिमय कार्यक्रम बढ़ाने का प्रस्ताव स्वीकार किया गया। अधिकारियों के अनुसार इस पहल से दोनों देशों के युवाओं को एक-दूसरे की भाषा और इतिहास समझने का अवसर मिलेगा।",
                 "baiṭhak ke daurān donõ deśõ ke viśvavidyālayõ ke bīc chātra-vinimay kāryakram baṛhāne kā prastāv svīkār kiyā gayā. adhikāriyõ ke anusār is pahal se donõ deśõ ke yuvāõ ko ek-dūsre kī bhāṣā aur itihās samajhne kā avsar milegā.",
                 "Trong khuôn khổ cuộc họp, đề xuất mở rộng chương trình trao đổi sinh viên giữa các trường đại học hai nước đã được thông qua. Theo giới chức, sáng kiến này sẽ mang lại cho thanh niên hai nước cơ hội tìm hiểu ngôn ngữ và lịch sử của nhau."),
                ("खेल समाचारों में, भारतीय टीम शानदार जीत दर्ज करके आज सुबह स्वदेश लौट आई। हवाई अड्डे पर सैकड़ों खेल-प्रेमियों ने खिलाड़ियों का भव्य स्वागत किया। कप्तान ने कहा कि यदि टीम इसी तरह मेहनत करती रहे, तो आनेवाली प्रतियोगिताओं में भी सफलता अवश्य मिलेगी।",
                 "khel samācārõ mẽ, bhārtīya ṭīm śāndār jīt darj karke āj subah svadeś lauṭ āī. havāī aḍḍe par saikaṛõ khel-premiyõ ne khilāṛiyõ kā bhavya svāgat kiyā. kaptān ne kahā ki yadi ṭīm isī tarah mehnat kartī rahe, to ānevālī pratiyogitāõ mẽ bhī saphaltā avaśya milegī.",
                 "Trong bản tin thể thao, đội tuyển Ấn Độ sau khi ghi dấu chiến thắng ấn tượng đã trở về nước vào sáng nay. Tại sân bay, hàng trăm người hâm mộ đã đón tiếp nồng nhiệt các vận động viên. Đội trưởng phát biểu rằng nếu toàn đội tiếp tục nỗ lực như vậy thì chắc chắn sẽ thành công ở các giải đấu sắp tới."),
                ("अंत में मौसम का हाल। मौसम विभाग के अनुसार अगले चौबीस घंटों में उत्तर भारत के कई भागों में हल्की वर्षा होने की संभावना है। दिल्ली में अधिकतम तापमान बत्तीस डिग्री और न्यूनतम बाईस डिग्री सेल्सियस रहने का अनुमान है। समाचार समाप्त हुए। धन्यवाद!",
                 "ant mẽ mausam kā hāl. mausam vibhāg ke anusār agle caubīs ghaṇṭõ mẽ uttar bhārat ke kaī bhāgõ mẽ halkī varṣā hone kī sambhāvnā hai. dillī mẽ adhiktam tāpmān battīs ḍigrī aur nyūntam bāīs ḍigrī selsiyas rahne kā anumān hai. samācār samāpt hue. dhanyavād!",
                 "Cuối cùng là bản tin thời tiết. Theo cơ quan khí tượng, trong 24 giờ tới nhiều khu vực miền Bắc Ấn Độ có khả năng xảy ra mưa nhẹ. Tại Delhi, nhiệt độ cao nhất dự báo ở mức 32 độ C và thấp nhất là 22 độ C. Bản tin xin kết thúc tại đây. Xin cảm ơn!"),
            ],
            [
                {"hi": "आकाशवाणी", "ro": "ākāśvāṇī", "vi": "Đài Phát thanh Toàn Ấn (All India Radio)", "tag": "danh từ [f.]"},
                {"hi": "प्रतिनिधि", "ro": "pratinidhi", "vi": "đại diện, phái đoàn", "tag": "danh từ [m.]"},
                {"hi": "प्रस्ताव", "ro": "prastāv", "vi": "đề xuất, kiến nghị", "tag": "danh từ [m.]"},
                {"hi": "स्वदेश", "ro": "svadeś", "vi": "quê hương, đất nước mình", "tag": "danh từ [m.]"},
                {"hi": "संभावना", "ro": "sambhāvnā", "vi": "khả năng, xác suất", "tag": "danh từ [f.]"},
                {"hi": "तापमान", "ro": "tāpmān", "vi": "nhiệt độ", "tag": "danh từ [m.]"},
            ],
            [
                ("Cuộc họp giữa đại diện Ấn Độ và Việt Nam tại New Delhi tập trung vào lĩnh vực nào?",
                 ["Hợp tác giáo dục và văn hóa (chương trình trao đổi sinh viên)", "Khai thác dầu khí", "Đua xe thể thao", "Xây dựng cảng biển"], 0,
                 "Đoạn 1–2: शिक्षा तथा सांस्कृतिक सहयोग và छात्र-विनिमय कार्यक्रम (trao đổi sinh viên)."),
                ("Theo cơ quan khí tượng ở đoạn 4, nhiệt độ tối đa và tối thiểu dự báo tại Delhi là bao nhiêu?",
                 ["Cao nhất 40°C, thấp nhất 30°C", "Cao nhất 32°C (बत्तीस), thấp nhất 22°C (बाईस)", "Cao nhất 25°C, thấp nhất 15°C", "Cao nhất 38°C, thấp nhất 28°C"], 1,
                 "Đoạn 4: अधिकतम तापमान बत्तीस डिग्री (32) और न्यूनतम बाईस डिग्री (22)."),
                ("Câu phát biểu của đội trưởng 'यदि टीम मेहनत करती रहे, तो सफलता अवश्य मिलेगी' kết hợp hai cấu trúc Tập II nào?",
                 ["Thể liên tục (-ती रहना) chia ở Thức Giả định (रहे) trong mệnh đề điều kiện यदि...तो", "Thể bị động + Tái diễn", "Giả định không có thật + Bất lực", "Sai khiến trực tiếp + बिना"], 0,
                 "मेहनत करती रहे = liên tục (-ती रहना) ở thức giả định (रहे) sau यदि."),
                ("Cụm từ báo chí 'प्रस्ताव स्वीकार किया गया' sử dụng thể ngữ pháp nào?",
                 ["Thể Bị động quá khứ hoàn thành (đề xuất đã được thông qua)", "Thì Phỏng đoán hiện tại", "Mệnh lệnh siêu lịch sự", "Cấu trúc cho phép"], 0,
                 "स्वीकार किया गया là bị động quá khứ điển hình của ngôn ngữ báo chí–hành chính."),
            ],
        ),
    ]


def build_fsi_t2() -> list:
    def mk_fsi(num, phase, ref, title, hi_title, focus, bb, mp, cp):
        fid = f"fsi{num}"
        return {
            "id": fid,
            "number": num,
            "phase": phase,
            "fsiLessonRef": ref,
            "title": title,
            "hindiTitle": hi_title,
            "grammarFocus": focus,
            "backwardsBuildup": [
                {"id": f"{fid}_bb{i+1}", "step": i + 1, "hi": r[0], "ro": r[1], "vi": r[2], "audioUrl": f"/media/audio/fsi/{fid}_bb{i+1}.mp3"}
                for i, r in enumerate(bb)
            ],
            "mPhasePatterns": [
                {"id": f"{fid}_m{i+1}", "hi": r[0], "ro": r[1], "vi": r[2], "slotHighlight": r[3], "audioUrl": f"/media/audio/fsi/{fid}_m{i+1}.mp3"}
                for i, r in enumerate(mp)
            ],
            "cPhaseDialogue": [
                {"id": f"{fid}_c{i+1}", "speaker": r[0], "voice": r[1], "hi": r[2], "ro": r[3], "vi": r[4], "audioUrl": f"/media/audio/fsi/{fid}_c{i+1}.mp3"}
                for i, r in enumerate(cp)
            ],
        }

    return [
        # fsi13 (Phase 7 — FSI 41 Subjunctive)
        mk_fsi(
            13, 7, "FSI Lesson 41 & UT Austin §47 — Subjunctive Mood Drills",
            "Phản xạ Thức Giả định, Lời đề nghị & Phủ định न",
            "संभावनार्थ अभ्यास (FSI ४१)",
            "Chuyển nhanh từ câu trần thuật sang lời đề nghị (आओ...करें), xin phép ngôi 1 (क्या मैं...लूँ?) và câu ước muốn sau चाहना कि + Thức Giả định.",
            [
                ("बात करें।", "bāt karẽ.", "...nói chuyện nhé."),
                ("हिंदी में बात करें।", "hindī mẽ bāt karẽ.", "...nói chuyện bằng tiếng Hindi."),
                ("कि हम हिंदी में बात करें।", "ki ham hindī mẽ bāt karẽ.", "...rằng chúng ta nói tiếng Hindi."),
                ("मैं चाहता हूँ कि हम हिंदी में बात करें।", "maĩ cāhtā hū̃ ki ham hindī mẽ bāt karẽ.", "Tôi muốn chúng ta trò chuyện bằng tiếng Hindi."),
            ],
            [
                ("क्या मैं खिड़की खोल दूँ?", "kyā maĩ khiṛkī khol dū̃?", "Tôi mở cửa sổ ra nhé?", "खोल दूँ (xin phép ngôi 1)"),
                ("आओ, पहले कुछ चाय पी लें।", "āo, pahle kuch cāy pī lẽ.", "Nào, trước tiên uống chút trà nhé.", "पी लें (rủ rê ngôi हम)"),
                ("कृपया आज शाम देर से न आएँ।", "kṛpayā āj śām der se na āẽ.", "Chiều nay xin đừng đến muộn nhé.", "न आएँ (phủ định न)"),
                ("अगर समय मिले, तो ज़रूर फ़ोन करें।", "agar samay mile, to zarūr fon karẽ.", "Nếu có thời gian, xin nhất định gọi điện nhé.", "मिले... करें (điều kiện)"),
            ],
            [
                ("Khách", "male", "क्या मैं आपका सामान ऊपर रख दूँ?", "kyā maĩ āpkā sāmān ūpar rakh dū̃?", "Tôi đặt hành lý của ngài lên trên nhé?"),
                ("Chủ nhà", "female", "जी, धन्यवाद! और आप यहीं बैठ कर थोड़ा आराम करें।", "jī, dhanyavād! aur āp yahī̃ baiṭh kar thoṛā ārām karẽ.", "Vâng, cảm ơn! Và ngài hãy ngồi ngay đây nghỉ một lát nhé."),
                ("Khách", "male", "मैं चाहता हूँ कि शाम को हम बाज़ार चलें।", "maĩ cāhtā hū̃ ki śām ko ham bāzār calẽ.", "Tôi muốn chiều nay chúng ta cùng đi dạo chợ."),
                ("Chủ nhà", "female", "बिलकुल! शायद शाम तक मौसम भी ठंडा हो जाए।", "bilkul! śāyad śām tak mausam bhī ṭhaṇḍā ho jāe.", "Chắc chắn rồi! Có lẽ tới chiều trời cũng sẽ mát mẻ hơn."),
            ],
        ),

        # fsi14 (Phase 8 — FSI 47 Presumptive)
        mk_fsi(
            14, 8, "FSI Lesson 47 & UT Austin §48 — Presumptive Mood Drills",
            "Phản xạ Thì Phỏng đoán (होगा / -ता होगा / -रहा होगा / -आ होगा)",
            "संदिग्ध काल अभ्यास (FSI ४७)",
            "Bật phản xạ suy đoán logic ở cả 4 trục: phỏng đoán hiện tại, thói quen, tiếp diễn và hoàn thành quá khứ.",
            [
                ("पहुँच गई होगी।", "pahũc gaī hogī.", "...chắc đã tới rồi."),
                ("स्टेशन पहुँच गई होगी।", "sṭeśan pahũc gaī hogī.", "...chắc đã tới nhà ga rồi."),
                ("अब तक स्टेशन पहुँच गई होगी।", "ab tak sṭeśan pahũc gaī hogī.", "...đến giờ chắc đã tới ga rồi."),
                ("गाड़ी अब तक स्टेशन पहुँच गई होगी।", "gāṛī ab tak sṭeśan pahũc gaī hogī.", "Đến giờ chắc hẳn tàu đã tới nhà ga rồi."),
            ],
            [
                ("दुकान इस समय खुली होगी।", "dukān is samay khulī hogī.", "Giờ này chắc hẳn cửa hàng đang mở.", "खुली होगी (đơn)"),
                ("वे रोज़ सुबह योग करते होंगे।", "ve roz subah yog karte hõge.", "Chắc hẳn họ tập yoga mỗi sáng.", "करते होंगे (thói quen)"),
                ("माँ अभी रसोई में खाना बना रही होंगी।", "mā̃ abhī rasoī mẽ khānā banā rahī hõgī.", "Lúc này chắc mẹ đang nấu ăn trong bếp.", "बना रही होंगी (tiếp diễn)"),
                ("आपने यह प्रसिद्ध कहानी पढ़ी होगी।", "āpne yah prasiddh kahānī paṛhī hogī.", "Chắc hẳn ngài đã từng đọc câu chuyện nổi tiếng này.", "पढ़ी होगी (hoàn thành)"),
            ],
            [
                ("Bạn A", "female", "इतनी रात हो गई, क्या होटल खुला होगा?", "itnī rāt ho gaī, kyā hoṭal khulā hogā?", "Khuya thế này rồi, liệu khách sạn có còn mở cửa không?"),
                ("Bạn B", "male", "हाँ, बड़ा होटल है, रिसेप्शन पर कोई न कोई बैठा होगा।", "hā̃, baṛā hoṭal hai, risepśan par koī na koī baiṭhā hogā.", "Có chứ, khách sạn lớn mà, chắc chắn có ai đó đang trực ở lễ tân."),
                ("Bạn A", "female", "और हमारे मित्र क्या कर रहे होंगे?", "aur hamāre mitra kyā kar rahe hõge?", "Còn các bạn của chúng ta giờ này chắc đang làm gì nhỉ?"),
                ("Bạn B", "male", "वे स्टेशन पर हमारा इंतज़ार कर रहे होंगे, चलो जल्दी चलें!", "ve sṭeśan par hamārā intazār kar rahe hõge, calo jaldī calẽ!", "Chắc hẳn họ đang đợi chúng ta ở nhà ga đấy, đi nhanh thôi!"),
            ],
        ),

        # fsi15 (Phase 12 — FSI 48 Hypothetical / Contrafactual)
        mk_fsi(
            15, 12, "FSI Lesson 48 & UT Austin §65 — Contrafactual / Hypothetical",
            "Phản xạ Điều kiện Không có thật (अगर V-ता, तो...) & काश कि",
            "काल्पनिक शर्त अभ्यास (FSI ४८)",
            "Rèn phản xạ bỏ hoàn toàn trợ động từ है/था trong câu điều kiện trái thực tế và dùng -आ होता cho tiếc nuối quá khứ.",
            [
                ("फ़ेल न होता।", "fel na hotā.", "...thì đã không trượt."),
                ("परीक्षा में फ़ेल न होता।", "parīkṣā mẽ fel na hotā.", "...thì đã không trượt kỳ thi."),
                ("तो मैं परीक्षा में फ़ेल न होता।", "to maĩ parīkṣā mẽ fel na hotā.", "...thì tôi đã không trượt kỳ thi."),
                ("अगर मैं ख़ूब पढ़ता, तो मैं परीक्षा में फ़ेल न होता।", "agar maĩ khūb paṛhtā, to maĩ parīkṣā mẽ fel na hotā.", "Nếu tôi học chăm chỉ thì tôi đã không trượt kỳ thi."),
            ],
            [
                ("अगर मेरे पास समय होता, तो मैं लखनऊ जाता।", "agar mere pās samay hotā, to maĩ lakhnaū jātā.", "Nếu tôi có thời gian thì tôi đã đi Lucknow.", "होता... जाता (đơn)"),
                ("अगर बारिश न होती, तो हम पैदल चलते।", "agar bāriś na hotī, to ham paidal calte.", "Nếu trời không mưa thì chúng tôi đã đi bộ.", "न होती... चलते (phủ định न)"),
                ("अगर आपने पहले बताया होता, तो मैं आ गया होता।", "agar āpne pahle batāyā hotā, to maĩ ā gayā hotā.", "Giá như ngài báo sớm hơn thì tôi đã tới rồi.", "बताया होता (hoàn thành)"),
                ("काश कि मैं भी वह नाटक देख पाता!", "kāś ki maĩ bhī vah nāṭak dekh pātā!", "Ước gì tôi cũng xem được vở kịch đó!", "काश कि... पाता (nuối tiếc)"),
            ],
            [
                ("Sinh viên A", "male", "क्या तुम कल शाम की गोष्ठी में गए थे?", "kyā tum kal śām kī goṣṭhī mẽ gae the?", "Chiều qua bạn có đi dự buổi tọa đàm không?"),
                ("Sinh viên B", "female", "नहीं, अगर मुझे बुख़ार न होता, तो मैं ज़रूर जाती।", "nahī̃, agar mujhe bukhār na hotā, to maĩ zarūr jātī.", "Không, giá như không bị sốt thì chắc chắn tôi đã đi rồi."),
                ("Sinh viên A", "male", "बहुत अच्छा भाषण था! अगर तुम आई होतीं, तो तुम्हें बहुत पसंद आता।", "bahut acchā bhāṣaṇ thā! agar tum āī hotī̃, to tumhẽ bahut pasand ātā.", "Bài diễn thuyết hay lắm! Giá như bạn đến thì hẳn bạn sẽ rất thích."),
                ("Sinh viên B", "female", "काश कि मैंने उसकी रिकॉर्डिंग मँगवा ली होती!", "kāś ki maĩne uskī rikŏrḍiṅg mãgvā lī hotī!", "Ước gì tôi đã nhờ xin bản ghi âm buổi đó!"),
            ],
        ),

        # fsi16 (Phase 10 — FSI 49 Causatives)
        mk_fsi(
            16, 10, "FSI Lesson 49 & UT Austin §54–§55 — Three-Tier Causative Drills",
            "Phản xạ Hệ 3 tầng Nội động – Ngoại động – Sai khiến (-वाना)",
            "प्रेरणार्थक क्रिया अभ्यास (FSI ४९)",
            "Chuyển đổi tốc độ cao giữa 3 tầng tác động (बनना→बनाना→बनवाना; धुलना→धोना→धुलवाना) và đặt đúng giới từ से cho tác nhân trung gian.",
            [
                ("बनवाया था।", "banvāyā thā.", "...đã cho xây dựng."),
                ("बुलंद दरवाज़ा बनवाया था।", "buland darvāzā banvāyā thā.", "...đã cho xây cổng Buland Darwaza."),
                ("अकबर ने बुलंद दरवाज़ा बनवाया था।", "akbar ne buland darvāzā banvāyā thā.", "...vua Akbar đã cho xây cổng Buland Darwaza."),
                ("फ़तहपुर सीकरी में अकबर ने बुलंद दरवाज़ा बनवाया था।", "fatehpur sīkrī mẽ akbar ne buland darvāzā banvāyā thā.", "Tại Fatehpur Sikri, Hoàng đế Akbar đã cho xây cổng Buland Darwaza."),
            ],
            [
                ("कपड़े धुल गए — धोबी ने धोए — मैंने धोबी से धुलवाए।", "kapṛe dhul gae — dhobī ne dhoe — maĩne dhobī se dhulvāe.", "Quần áo sạch — Thợ giặt đã giặt — Tôi nhờ thợ giặt giặt.", "धुलना → धोना → धुलवाना"),
                ("अध्यापक ने छात्रों को यह नियम समझाया।", "adhyāpak ne chātrõ ko yah niyam samjhāyā.", "Thầy giáo đã giải thích quy tắc này cho sinh viên.", "समझाना (sai khiến bậc 1)"),
                ("यात्रियों ने कुली से भारी बक्से उठवाए।", "yātriyõ ne kulī se bhārī bakse uṭhvāe.", "Hành khách đã thuê phu khuân những chiếc rương nặng.", "कुली से उठवाना (bậc 2)"),
                ("मैंने दरज़ी से एक नया कुर्ता सिलवाया है।", "maĩne darzī se ek nayā kurtā silvāyā hai.", "Tôi đã đặt thợ may may một chiếc áo kurta mới.", "दरज़ी से सिलवाना (bậc 2)"),
            ],
            [
                ("Du khách", "female", "यह शानदार महल किसने बनवाया था?", "yah śāndār mahal kisne banvāyā thā?", "Cung điện lộng lẫy này do ai cho xây dựng thế?"),
                ("Hướng dẫn viên", "male", "इसे राजा सवाई प्रताप सिंह ने प्रसिद्ध कारीगरों से बनवाया था।", "ise rājā savāī pratāp siṃh ne prasiddh kārīgarõ se banvāyā thā.", "Nó được vua Sawai Pratap Singh giao cho các nghệ nhân lừng danh xây dựng."),
                ("Du khách", "female", "क्या आप हमें अंदर के झरोखे भी दिखाएँगे?", "kyā āp hamẽ andar ke jharokhe bhī dikhāẽge?", "Anh có thể cho chúng tôi xem cả những ô cửa lưới bên trong không?"),
                ("Hướng dẫn viên", "male", "जी ज़रूर! पहले मैं गाइड बुक से सारा इतिहास समझाता हूँ।", "jī zarūr! pahle maĩ gāiḍ buk se sārā itihās samjhātā hū̃.", "Vâng chắc chắn rồi! Trước hết tôi xin giảng giải toàn bộ lịch sử từ sách hướng dẫn."),
            ],
        ),

        # fsi17 (Phase 11 — FSI 50 Passive & Inability)
        mk_fsi(
            17, 11, "FSI Lesson 50 & UT Austin §60 — Passive Voice & Physical Inability",
            "Phản xạ Thể Bị động (V-आ जाना) & Bất lực Thể chất (मुझसे नहीं...)",
            "कर्मवाच्य और असमर्थता अभ्यास (FSI ५०)",
            "Luyện nhanh chuyển đổi Chủ động → Bị động, khóa nam số ít khi có को và phản xạ mẫu bất lực मुझसे नहीं चला/खाया जाता.",
            [
                ("नहीं चला जाता।", "nahī̃ calā jātā.", "...không đi bộ nổi."),
                ("इतनी दूर नहीं चला जाता।", "itnī dūr nahī̃ calā jātā.", "...không đi bộ xa thế nổi."),
                ("अब मुझसे इतनी दूर नहीं चला जाता।", "ab mujhse itnī dūr nahī̃ calā jātā.", "...giờ tôi không đi xa thế nổi."),
                ("इस तेज़ धूप में अब मुझसे इतनी दूर नहीं चला जाता।", "is tez dhūp mẽ ab mujhse itnī dūr nahī̃ calā jātā.", "Dưới nắng gắt thế này giờ tôi không thể đi bộ xa đến thế nổi."),
            ],
            [
                ("यहाँ हिंदी और उर्दू दोनों बोली जाती हैं।", "yahā̃ hindī aur urdū donõ bolī jātī haĩ.", "Ở đây cả tiếng Hindi lẫn Urdu đều được nói.", "बोली जाती हैं (bị động hiện tại)"),
                ("मेहमानों को मुख्य हॉल में बुलाया गया।", "mehmānõ ko mukhya hŏl mẽ bulāyā gayā.", "Các vị khách đã được mời vào đại sảnh.", "बुलाया गया (khóa को)"),
                ("मुझसे इतना तीखा खाना नहीं खाया जाता।", "mujhse itnā tīkhā khānā nahī̃ khāyā jātā.", "Tôi không ăn nổi thức ăn cay đến thế này.", "मुझसे... नहीं खाया जाता (bất lực)"),
                ("थकान के मारे उससे और नहीं बैठा गया।", "thakān ke māre usse aur nahī̃ baiṭhā gayā.", "Vì mệt quá nên anh ấy không ngồi thêm nổi nữa.", "नहीं बैठा गया (nội động bất lực)"),
            ],
            [
                ("Chủ nhà", "female", "अरे, एक लड्डू और लीजिए न!", "are, ek laḍḍū aur lījie na!", "Ôi, ngài dùng thêm một chiếc bánh laddu nữa đi!"),
                ("Khách", "male", "माफ़ कीजिए, बहुत स्वादिष्ट है पर अब मुझसे और नहीं खाया जाएगा।", "māf kījie, bahut svādiṣṭ hai par ab mujhse aur nahī̃ khāyā jāegā.", "Xin thứ lỗi, ngon tuyệt nhưng giờ tôi thực sự không ăn nổi thêm nữa ạ."),
                ("Chủ nhà", "female", "अच्छा, यह मिठाई लखनऊ के मशहूर हलवाई के यहाँ बनाई जाती है।", "acchā, yah miṭhāī lakhnaū ke maśhūr halvāī ke yahā̃ banāī jātī hai.", "Vậy à, loại bánh này được làm ở tiệm bánh lừng danh nhất Lucknow đấy."),
                ("Khách", "male", "तब तो इसे घर ले जाने के लिए पैक करवा लिया जाए!", "tab to ise ghar le jāne ke lie paik karvā liyā jāe!", "Thế thì xin gói lại để mang về nhà thưởng thức nhé!"),
            ],
        ),

        # fsi18 (Phase 9 — FSI 51 Participles)
        mk_fsi(
            18, 9, "FSI Lesson 51 & UT Austin §51 — Present & Past Participle Drills",
            "Phản xạ Phân từ Hiện tại (-ते हुए / -ते ही) & Quá khứ Trạng thái (बैठा हुआ)",
            "कृदंत अभ्यास (FSI ५१)",
            "Phân biệt tức thì trạng thái đồng thời (-ते हुए), chuỗi tức thời (-ते ही) và trạng thái tư thế/trang phục (बैठा हुआ, पहने हुए).",
            [
                ("मेरी बहन है।", "merī bahan hai.", "...là em gái tôi."),
                ("लड़की मेरी बहन है।", "laṛkī merī bahan hai.", "...cô gái là em gái tôi."),
                ("साड़ी पहने हुए लड़की मेरी बहन है।", "sāṛī pahne hue laṛkī merī bahan hai.", "...cô gái mặc sari là em gái tôi."),
                ("नीली साड़ी पहने हुए लड़की मेरी बहन है।", "nīlī sāṛī pahne hue laṛkī merī bahan hai.", "Cô gái đang mặc chiếc sari màu xanh lam là em gái tôi."),
            ],
            [
                ("वह मुस्कराते हुए कमरे से बाहर निकली।", "vah muskarāte hue kamre se bāhar niklī.", "Cô ấy vừa mỉm cười vừa bước ra khỏi phòng.", "मुस्कराते हुए (đồng thời)"),
                ("चलते-चलते हम पुराने बाज़ार पहुँच गए।", "calte-calte ham purāne bāzār pahũc gae.", "Vừa đi bộ mải miết chúng tôi đã tới khu chợ cổ.", "चलते-चलते (láy kéo dài)"),
                ("घर पहुँचते ही मुझे फ़ोन कर देना।", "ghar pahũcte hī mujhe fon kar denā.", "Vừa về đến nhà là gọi điện ngay cho tôi nhé.", "पहुँचते ही (ngay khi)"),
                ("मेज़ पर रखी हुई किताब बहुत दुर्लभ है।", "mez par rakhī huī kitāb bahut durlabh hai.", "Quyển sách đang đặt trên bàn rất quý hiếm.", "रखी हुई (quá khứ bị động)"),
            ],
            [
                ("Người hỏi", "male", "क्या आपने चश्मा पहने हुए किसी सज्जन को देखा है?", "kyā āpne caśmā pahne hue kisī sajjan ko dekhā hai?", "Anh có thấy vị quý ông nào đang đeo kính đi qua đây không?"),
                ("Nhân viên", "female", "जी हाँ, वे अभी अख़बार पढ़ते हुए पुस्तकालय की ओर गए हैं।", "jī hā̃, ve abhī akhbār paṛhte hue pustakālay kī or gae haĩ.", "Dạ có, ông ấy vừa cầm báo đọc vừa đi về phía thư viện rồi."),
                ("Người hỏi", "male", "बहुत धन्यवाद! वे खिड़की के पास बैठे हुए होंगे।", "bahut dhanyavād! ve khiṛkī ke pās baiṭhe hue hõge.", "Cảm ơn nhiều! Chắc ông ấy đang ngồi gần cửa sổ đấy."),
                ("Nhân viên", "female", "जी, उनसे मिलते ही कृपया यह संदेश दे दीजिएगा।", "jī, unse milte hī kṛpayā yah sandeś de dījiegā.", "Vâng, vừa gặp ông ấy xin hãy chuyển giúp lời nhắn này nhé."),
            ],
        ),

        # fsi19 (Phase 8 — Conjunctive -कर & बिना + Perfect Participle)
        mk_fsi(
            19, 8, "UT Austin Part 2 §49.7 & §50 — बिना + V-ए & Conjunctive -कर Drills",
            "Phản xạ Chuỗi hành động -कर / करके & Cấu trúc बिना + Phân từ Quá khứ",
            "पूर्वकालिक '-कर' और 'बिना' अभ्यास",
            "Tăng tốc nối câu dài bằng -कर/करके và đặt chuẩn dạng bất biến đuôi -ए sau बिना/बग़ैर.",
            [
                ("चला गया।", "calā gayā.", "...đã bỏ đi mất."),
                ("बात किए चला गया।", "bāt kie calā gayā.", "...không nói chuyện mà đi mất."),
                ("बिना मुझसे बात किए चला गया।", "binā mujhse bāt kie calā gayā.", "...đi mất mà không nói với tôi."),
                ("वह बिना मुझसे बात किए कमरे से चला गया।", "vah binā mujhse bāt kie kamre se calā gayā.", "Anh ấy đã rời khỏi phòng mà không nói chuyện với tôi."),
            ],
            [
                ("हाथ-मुँह धो कर नाश्ता कर लीजिए।", "hāth-mũh dho kar nāśtā kar lījie.", "Rửa mặt rửa tay xong rồi hãy ăn sáng nhé.", "धो कर (trình tự)"),
                ("अपना काम पूरा करके वह घर लौटा।", "apnā kām pūrā karke vah ghar lauṭā.", "Làm xong việc của mình, anh ấy trở về nhà.", "करके (ngoại lệ करना)"),
                ("यह ट्रेन बिना रुके सीधे आगरा जाती है।", "yah ṭren binā ruke sīdhe āgrā jātī hai.", "Chuyến tàu này chạy thẳng tới Agra không dừng.", "बिना रुके (phân từ -ए)"),
                ("बिना सोचे-समझे कोई फ़ैसला न करें।", "binā soce-samjhe koī faislā na karẽ.", "Xin đừng quyết định gì mà chưa suy nghĩ kỹ.", "बिना सोचे-समझे (thành ngữ)"),
            ],
            [
                ("Bạn A", "female", "क्या तुम बिना चाय पिए ही दफ़्तर जा रहे हो?", "kyā tum binā cāy pie hī daftar jā rahe ho?", "Anh định đến văn phòng mà chưa uống ngụm trà nào à?"),
                ("Bạn B", "male", "हाँ, आज बहुत देर हो गई, नहा-धो कर सीधे निकलना पड़ा।", "hā̃, āj bahut der ho gaī, nahā-dho kar sīdhe nikalnā paṛā.", "Ừ, hôm nay muộn quá, tắm rửa xong là phải đi thẳng luôn."),
                ("Bạn A", "female", "कम से कम थोड़ा फल खा कर जाओ!", "kam se kam thoṛā phal khā kar jāo!", "Ít nhất cũng ăn chút hoa quả rồi hãy đi chứ!"),
                ("Bạn B", "male", "अच्छा, सेब ले कर रास्ते में खा लूँगा।", "acchā, seb le kar rāste mẽ khā lū̃gā.", "Được rồi, anh cầm quả táo đi dọc đường ăn vậy."),
            ],
        ),

        # fsi20 (Phase 11 — Iterative -आ करना, Continuous -ता रहना & Permissive -ने देना)
        mk_fsi(
            20, 11, "UT Austin Part 2 §61–§63 — Iterative, Continuous & Permissive Drills",
            "Phản xạ Thể Tái diễn (जाया करना), Liên tục (-ता रहना) & Cho phép (-ने देना)",
            "अभ्यास, सातत्य और अनुमति अभ्यास",
            "Làm chủ bộ ba cấu trúc giúp lời nói tiếng Hindi đạt độ tự nhiên B1: thói quen quá khứ/hiện tại, kiên trì liên tục và xin/cho phép.",
            [
                ("आया-जाया कीजिए।", "āyā-jāyā kījie.", "...hãy thường xuyên qua lại nhé."),
                ("हमारे घर आया-जाया कीजिए।", "hamāre ghar āyā-jāyā kījie.", "...hãy hay ghé nhà chúng tôi nhé."),
                ("कभी-कभी हमारे घर आया-जाया कीजिए।", "kabhī-kabhī hamāre ghar āyā-jāyā kījie.", "...thỉnh thoảng hãy ghé nhà tôi nhé."),
                ("जब भी समय मिले, कभी-कभी हमारे घर आया-जाया कीजिए।", "jab bhī samay mile, kabhī-kabhī hamāre ghar āyā-jāyā kījie.", "Mỗi khi có thời gian, thỉnh thoảng ngài nhớ ghé nhà chúng tôi chơi nhé."),
            ],
            [
                ("पहले हम हर गर्मी में पहाड़ों पर जाया करते थे।", "pahle ham har garmī mẽ pahāṛõ par jāyā karte the.", "Trước đây mỗi mùa hè chúng tôi đều lên núi.", "जाया करते थे (जाया!)"),
                ("अभ्यास करते रहिए, हिंदी आसान होती जाएगी।", "abhyās karte rahie, hindī āsān hotī jāegī.", "Hãy cứ tiếp tục luyện tập, tiếng Hindi sẽ dần dễ lên.", "करते रहिए / होती जाएगी"),
                ("कृपया मुझे अपनी बात पूरी करने दीजिए।", "kṛpayā mujhe apnī bāt pūrī karne dījie.", "Xin hãy cho phép tôi nói hết ý của mình.", "करने दीजिए (cho phép)"),
                ("बच्चा सुबह से लगातार पढ़ता रहा।", "baccā subah se lagātār paṛhtā rahā.", "Cậu bé cứ học bài liên tục từ sáng tới giờ.", "पढ़ता रहा (0-ने)"),
            ],
            [
                ("Khách", "male", "अब काफ़ी समय हो गया, मुझे जाने की इजाज़त दीजिए।", "ab kāfī samay ho gayā, mujhe jāne kī ijāzat dījie.", "Cũng khá muộn rồi, xin cho phép tôi cáo từ."),
                ("Chủ nhà", "female", "अरे इतनी जल्दी क्या है, थोड़ी देर और बैठने दीजिए न!", "are itnī jaldī kyā hai, thoṛī der aur baiṭhne dījie na!", "Ôi vội gì thế, ở lại ngồi chơi thêm một lát nữa đi!"),
                ("Khách", "male", "मेरी आखिरी मेट्रो छूटनेवाली है, फिर कभी ज़रूर आया करूँगा।", "merī ākhirī meṭro chūṭnevālī hai, phir kabhī zarūr āyā karū̃gā.", "Chuyến tàu điện cuối cùng của tôi sắp chạy rồi, lần sau nhất định tôi sẽ thường xuyên ghé thăm."),
                ("Chủ nhà", "female", "ठीक है, सुरक्षित जाइएगा और हमसे संपर्क बनाए रखिएगा!", "ṭhīk hai, surakṣit jāiegā aur hamse sampark banāe rakhiegā!", "Được rồi, ngài về thượng lộ bình an và nhớ giữ liên lạc thường xuyên nhé!"),
            ],
        ),
    ]


def build_checkpoints_t2():
    """Return (checkpoints_list, audio_prompts_dict) for cp7..cp12."""
    audio_prompts = {
        "cp7_l1": "शायद आज शाम को बारिश हो, इसलिए छाता ले जाना न भूलें।",
        "cp7_l2": "कल हमारे घर ज़रूर आइएगा, मुझे आपसे बहुत ज़रूरी बात करनी है।",
        "cp8_l1": "ट्रेन अब तक दिल्ली स्टेशन पहुँच गई होगी, चलो जल्दी चलें।",
        "cp8_l2": "वह बिना मुझसे कुछ कहे कमरे से बाहर निकल गया।",
        "cp9_l1": "लाल साड़ी पहने हुए लड़की गीत गाते हुए मंच पर आई।",
        "cp9_l2": "जयपुर के पुराने बाज़ार में पीतल के बर्तन बहुत बिकते हैं।",
        "cp10_l1": "बुलंद दरवाज़ा बादशाह अकबर ने प्रसिद्ध कारीगरों से बनवाया था।",
        "cp10_l2": "मुझे भारत आए हुए तीन साल हो गए हैं और मैं अभी दिल्ली जानेवाला हूँ।",
        "cp11_l1": "ईद के अवसर पर घरों में सेवइयाँ पकाई जाती हैं और झूले लगाए जाते हैं।",
        "cp11_l2": "गर्मी के कारण कल रात मुझसे ठीक से सोया नहीं गया।",
        "cp12_l1": "अगर मैं ख़ूब पढ़ता, तो परीक्षा में कभी फ़ेल न होता।",
        "cp12_l2": "यह आकाशवाणी का दिल्ली केंद्र है, मौसम विभाग के अनुसार आज हल्की वर्षा होगी।",
    }

    def q(cid, idx, cat, prompt, opts, ans, expl, hi_ctx=None, audio=None):
        item = {
            "id": f"{cid}_q{idx}",
            "category": cat,
            "prompt": prompt,
            "options": opts,
            "correctAnswer": ans,
            "explanation": expl,
        }
        if hi_ctx:
            item["hindiContext"] = hi_ctx
        if audio:
            item["audioUrl"] = f"/media/audio/checkpoints/{audio}.mp3"
        return item

    cps = [
        {
            "id": "cp7", "phase": 7, "day": 105,
            "title": "Bài thi Chặng VII: Giả định, Bất định & Nghi thức Bậc cao",
            "hindiTitle": "सप्तम चरण परीक्षा (दिन १०५)",
            "passScorePercent": 75,
            "scopeSummary": "Kiểm tra đại từ bất định (कोई/किसी/कुछ), Thức Giả định (संभावनार्थ), mệnh lệnh siêu lịch sự (-इयेगा), कहना và cảm giác với लगना.",
            "questions": [
                q("cp7", 1, "grammar", "Chọn dạng đúng của đại từ bất định trước ने: '___ ने यह किताब नहीं देखी।'", ["कोई", "किसी", "कुछ", "किन्हीं"], 1, "Trước mọi giới từ kể cả ने, कोई biến sang cách xiên किसी."),
                q("cp7", 2, "grammar", "Tiểu từ phủ định chuẩn mực đi với Thức Giả định (Subjunctive) là:", ["नहीं", "न", "मत", "बिना"], 1, "Thức giả định chuẩn luôn dùng tiểu từ phủ định न (ví dụ: आप चिंता न करें)."),
                q("cp7", 3, "listening", "Nghe đoạn audio và xác định ý chính người nói muốn nhắc nhở:", ["Hôm qua trời đã mưa rất to", "Có lẽ chiều nay sẽ mưa, đừng quên mang ô", "Hãy mua một chiếc ô mới ngoài chợ", "Hôm nay trời nắng rất gắt"], 1, "Audio: शायद आज शाम को बारिश हो, इसलिए छाता ले जाना न भूलें।", audio="cp7_l1"),
                q("cp7", 4, "grammar", "Chọn câu dịch chuẩn: 'Mẹ muốn tôi học tiếng Hindi.'", ["माँ मुझे हिंदी सीखना चाहती हैं।", "माँ चाहती हैं कि मैं हिंदी सीखूँ।", "माँ चाहती हैं कि मैं हिंदी सीखता हूँ।", "माँ चाहती हैं मैं हिंदी सीखा।"], 1, "Khác chủ ngữ sau चाहना bắt buộc dùng कि + Thức Giả định (सीखूँ)."),
                q("cp7", 5, "grammar", "Dạng giả định ngôi मैं của động từ देना là:", ["देऊँ", "दूँ", "दें", "दूँगा"], 1, "देना chia giả định bất quy tắc: दूँ (मैं), दे (वह), दो (तुम), दें (हम/आप/वे)."),
                q("cp7", 6, "listening", "Nghe câu mời siêu lịch sự và chọn mục đích của người nói:", ["Mời ngày mai nhất định ghé nhà vì có chuyện rất quan trọng cần bàn", "Thông báo nhà đã đóng cửa", "Từ chối lời mời đi ăn tối", "Hỏi đường tới sân ga"], 0, "Audio: कल हमारे घर ज़रूर आइएगा, मुझे आपसे बहुत ज़रूरी बात करनी है।", audio="cp7_l2"),
                q("cp7", 7, "grammar", "Trong nhóm danh từ cảm giác đi với लगना, từ nào là GIỐNG ĐỰC (chia लगता है)?", ["भूख (đói)", "प्यास (khát)", "ठंड (lạnh)", "डर (sợ hãi)"], 3, "भूख, प्यास, ठंड, गर्मी, धूप đều là giống cái; riêng डर là giống đực (मुझे डर लगता है)."),
                q("cp7", 8, "grammar", "Giới từ đúng khi nói 'Tôi đã nói chuyện đó với anh ấy' (dùng कहना) là:", ["उसको कहा", "उससे कहा", "उस पर कहा", "उसमें कहा"], 1, "Nói VỚI ai luôn dùng से (उससे कहा); còn उसको X कहा mang nghĩa 'gọi ai là X'."),
                q("cp7", 9, "reading", "Trong truyện *सेठ जी का नौकर*, vì sao ông chủ nổi giận khi Rahim mang giày ra?", ["Vì Rahim làm mất giày", "Vì Rahim đặt cả đôi giày lên chiếc đĩa ăn (रकाबी) mang ra", "Vì giày bị rách", "Vì Rahim đi ngủ quên"], 1, "Rahim áp dụng máy móc lời dặn 'đặt mọi thứ lên रकाबी' cho cả đôi giày.", hi_ctx="रहीम ने जूते झाड़-पोंछ कर एक रकाबी में रखे और ले आया।"),
                q("cp7", 10, "grammar", "Cụm từ 'कोई आठ बजे' mang ý nghĩa nào?", ["Chính xác 8 giờ", "Khoảng chừng 8 giờ", "Không phải 8 giờ", "Sau 8 giờ"], 1, "कोई đứng trước con số mang nghĩa ước lượng 'khoảng chừng' (§41)."),
            ],
        },
        {
            "id": "cp8", "phase": 8, "day": 120,
            "title": "Bài thi Chặng VIII: Phỏng đoán, 4 thì Hoàn thành & Giới từ Phức",
            "hindiTitle": "अष्टम चरण परीक्षा (दिन १२०)",
            "passScorePercent": 75,
            "scopeSummary": "Kiểm tra Thì Phỏng đoán (होगा), 4 thì Hoàn thành & ngoại lệ 0-ने, Giới từ Phức (संयुक्त परसर्ग), बिना + V-ए và -कर/करके.",
            "questions": [
                q("cp8", 1, "grammar", "Câu 'वे अभी सो रहे होंगे' thuộc thì nào?", ["Tương lai đơn", "Phỏng đoán tiếp diễn ('Chắc hẳn giờ họ đang ngủ')", "Quá khứ hoàn thành", "Thức giả định"], 1, "Gốc V + रहे होंगे là Progressive Presumptive (§48.3)."),
                q("cp8", 2, "grammar", "Động từ nào sau đây KHÔNG BAO GIỜ nhận tiểu từ tác cách ने ở thì quá khứ?", ["पढ़ना", "लिखना", "लाना (mang đến)", "ख़रीदना"], 2, "लाना, बोलना, भूलना, ले जाना là các ngoại lệ 0-ने kinh điển (§40)."),
                q("cp8", 3, "listening", "Nghe đoạn audio và chọn suy luận đúng của người nói:", ["Chắc hẳn đến giờ tàu đã tới ga Delhi rồi, đi nhanh thôi", "Tàu đã bị hủy do mưa lớn", "Hôm qua tàu tới muộn 2 tiếng", "Họ đang ngồi trên tàu đi Agra"], 0, "Audio: ट्रेन अब तक दिल्ली स्टेशन पहुँच गई होगी, चलो जल्दी चलें।", audio="cp8_l1"),
                q("cp8", 4, "grammar", "Động từ phức 'इंतज़ार करना' chia quá khứ chuẩn với chủ ngữ 'हमने' là:", ["हमने आपका इंतज़ार की।", "हमने आपका इंतज़ार किया।", "हम आपका इंतज़ार किया।", "हमने आपका इंतज़ार किए।"], 1, "इंतज़ार là danh từ giống đực số ít → इंतज़ार किया."),
                q("cp8", 5, "grammar", "Cụm giới từ nào sau đây nối bằng की (nhóm giống cái) thay vì के?", ["के अनुसार", "की वजह से", "के बावजूद", "के दौरान"], 1, "वजह, तरफ़, ओर, तरह, जगह thuộc nhóm giống cái đi với की (मेरी वजह से)."),
                q("cp8", 6, "listening", "Nghe câu audio và chọn mô tả chính xác hành động vừa xảy ra:", ["Anh ấy bước ra khỏi phòng mà không nói với tôi lời nào", "Anh ấy vào phòng trò chuyện rất lâu", "Anh ấy đang đợi ngoài cửa", "Anh ấy quên chìa khóa trong phòng"], 0, "Audio: वह बिना मुझसे कुछ कहे कमरे से बाहर निकल गया।", audio="cp8_l2"),
                q("cp8", 7, "grammar", "Dạng phân từ liên kết (-कर) ĐÚNG duy nhất của động từ करना là:", ["कर कर", "करके", "किए कर", "करने कर"], 1, "करना luôn hợp thành करके (ví dụ: काम करके, बात करके)."),
                q("cp8", 8, "grammar", "Điền dạng đúng sau बिना: 'बिना हाथ-मुँह ___ खाना मत खाओ।' (धोना):", ["धोना", "धोए", "धोता", "धो कर"], 1, "Sau बिना động từ luôn ở dạng phân từ quá khứ bất biến đuôi -ए: धोए."),
                q("cp8", 9, "reading", "Trong bài đọc *दिल्ली स्टेशन का कुली और हरिद्वार*, cụm 'सारे पाप धुल जाएँगे' có nghĩa là gì?", ["Mọi tội lỗi sẽ được gột rửa sạch", "Mọi hành lý sẽ được mang lên tàu", "Tất cả đền thờ sẽ mở cửa", "Sông Hằng sẽ cạn nước"], 0, "पाप (tội lỗi) + धुल जाएँगे (sẽ được rửa sạch — nội động từ धुलना).", hi_ctx="लोगों का विश्वास है कि गंगा में नहाने से सारे पाप धुल जाएँगे।"),
                q("cp8", 10, "grammar", "Trong câu có trợ động từ सकना ở quá khứ ('Anh ấy đã có thể đọc sách'), viết đúng là:", ["उसने किताब पढ़ सका।", "वह किताब पढ़ सका।", "उसको किताब पढ़ सका।", "वह किताब पढ़ा सका।"], 1, "सकना, पाना, चुकना luôn loại bỏ tiểu từ ने → वह किताब पढ़ सका."),
            ],
        },
        {
            "id": "cp9", "phase": 9, "day": 135,
            "title": "Bài thi Chặng IX: Phân từ, Động từ Sắc thái & Nội/Ngoại động",
            "hindiTitle": "नवम चरण परीक्षा (दिन १३५)",
            "passScorePercent": 75,
            "scopeSummary": "Kiểm tra Phân từ Hiện tại (-ता हुआ, -ते हुए, -ते ही), Phân từ Quá khứ trạng thái (बैठा हुआ), Động từ sắc thái (उठना, पड़ना, बैठना, डालना) và cặp Nội/Ngoại động.",
            "questions": [
                q("cp9", 1, "grammar", "Dịch chuẩn: 'Cô ấy vừa cười vừa nói' (phân từ trạng ngữ đồng thời):", ["वह हँसती हुई बोली।", "वह हँसते हुए बोली।", "वह हँसी हुई बोली।", "वह हँसनेवाली बोली।"], 1, "Phân từ hiện tại làm trạng ngữ bổ nghĩa cho động từ luôn cố định ở dạng -ते हुए (bất biến)."),
                q("cp9", 2, "grammar", "Cấu trúc 'घर पहुँचते ही' có nghĩa là:", ["Trước khi về đến nhà", "Ngay khi vừa về đến nhà", "Đang đi bộ về nhà", "Không muốn về nhà"], 1, "Gốc V + ते ही diễn tả hành động kế tiếp ngay lập tức."),
                q("cp9", 3, "listening", "Nghe đoạn audio và chọn chi tiết đúng về cô gái:", ["Cô gái mặc sari đỏ vừa hát vừa bước lên sân khấu", "Cô gái mặc váy trắng đang ngồi đọc sách", "Cô gái đang khóc ngoài cửa", "Cô gái đang mua sari đỏ ngoài chợ"], 0, "Audio: लाल साड़ी पहने हुए लड़की गीत गाते हुए मंच पर आई।", audio="cp9_l1"),
                q("cp9", 4, "grammar", "Vì sao 'वह कुर्सी पर बैठा हुआ है' dùng phân từ quá khứ बैठा thay vì बैठता?", ["Vì động từ tư thế (बैठना, सोना, पहनना) dùng phân từ quá khứ để chỉ trạng thái đang duy trì", "Vì là thì quá khứ xa", "Vì là câu bị động", "Vì कुर्सी là giống cái"], 0, "बैठ रहा है = đang hạ người ngồi xuống; बैठा हुआ है = đang ở trạng thái ngồi yên (§51.4)."),
                q("cp9", 5, "grammar", "Động từ sắc thái (Explicator) nào diễn tả hành động lỡ dại, nông nổi đáng tiếc?", ["पड़ना", "बैठना", "डालना", "रखना"], 1, "कर बैठना, बोल बैठना, छोड़ बैठना mang sắc thái lỡ dại, hối tiếc (§53)."),
                q("cp9", 6, "listening", "Nghe câu audio về Jaipur và xác định mặt hàng được nhắc đến:", ["Đồ đồng thau (पीतल के बर्तन)", "Trà đen Darjeeling", "Đá cẩm thạch trắng", "Sách cổ Sanskrit"], 0, "Audio: जयपुर के पुराने बाज़ार में पीतल के बर्तन बहुत बिकते हैं।", audio="cp9_l2"),
                q("cp9", 7, "grammar", "Vì sao câu 'वह ग़लत काम कर बैठा' KHÔNG dùng tiểu từ ने?", ["Vì động từ sắc thái đứng cuối (बैठना) là nội động từ (I)", "Vì काम là giống cái", "Vì là câu phủ định", "Vì là thì hiện tại"], 0, "Động từ ghép chỉ nhận ने khi cả hai động từ đều thuộc nhóm NE."),
                q("cp9", 8, "grammar", "Cặp Nội động (I) → Ngoại động (NE) nào sau đây chính xác?", ["खुलना → खोलना", "बिकना → बिकवाना", "तोड़ना → टूटना", "काटना → कटना"], 0, "खुलना (tự mở/được mở) → खोलना (mở). Các cặp 3 và 4 bị đảo ngược chiều."),
                q("cp9", 9, "reading", "Trong truyện *भूत और महाभूत*, chú khỉ đã hét gì khiến cả bầy ma bỏ chạy?", ["Chú khỉ tự xưng là Đại Ma (महाभूत) đến cắt mũi bầy ma", "Chú khỉ gọi cảnh sát tới", "Chú khỉ đốt lửa đốt ngôi nhà", "Chú khỉ mời bầy ma ăn sữa chua"], 0, "Đoạn 3: मैं महाभूत हूँ! आज मैं तुम्हारी नाक काटने आया हूँ!", hi_ctx="यह देख कर सारे भूत घबरा उठे और चिल्लाते हुए भाग गए— 'भागो, महाभूत आ गया है!'"),
                q("cp9", 10, "grammar", "Khi phủ định câu động từ ghép 'उसने दरवाज़ा खोल दिया', tiếng Hindi tự nhiên nhất là:", ["उसने दरवाज़ा नहीं खोल दिया।", "उसने दरवाज़ा नहीं खोला।", "वह दरवाज़ा नहीं खोला।", "उसने दरवाज़ा न खोला गया।"], 1, "Trong câu phủ định thông thường, tiếng Hindi lược bỏ động từ sắc thái và giữ động từ đơn खोला."),
            ],
        },
        {
            "id": "cp10", "phase": 10, "day": 150,
            "title": "Bài thi Chặng X: Sai khiến 2 tầng, वाला & होना Tĩnh–Động",
            "hindiTitle": "दशम चरण परीक्षा (दिन १५०)",
            "passScorePercent": 75,
            "scopeSummary": "Kiểm tra động từ sai khiến trực tiếp (-आना/-लाना), gián tiếp (-वाना + से), trợ động từ वाला ('sắp sửa'), khung से/हुए và đối lập होना tĩnh–động.",
            "questions": [
                q("cp10", 1, "grammar", "Dạng sai khiến trực tiếp của 'खाना' (ăn → mời/đút ăn) là:", ["खाआना", "खिलाना", "खुलवाना", "खवाना"], 1, "खाना rút ngắn nguyên âm và chèn -ल- tạo thành खिलाना."),
                q("cp10", 2, "grammar", "Trong cấu trúc sai khiến gián tiếp (-वाना), giới từ đánh dấu người trực tiếp làm việc là:", ["को", "से", "पर", "में"], 1, "Tác nhân trung gian đi với से (ví dụ: धोबी से कपड़े धुलवाना, कुली से सामान उठवाना)."),
                q("cp10", 3, "listening", "Nghe câu lịch sử về Buland Darwaza và chọn cách hiểu chuẩn xác nhất:", ["Vua Akbar đã thuê/giao các nghệ nhân lừng danh xây dựng cổng Buland Darwaza", "Vua Akbar tự tay xếp từng viên gạch xây cổng", "Cổng Buland Darwaza nằm ở Lucknow", "Cổng Buland Darwaza sắp được xây vào năm tới"], 0, "Audio: बुलंद दरवाज़ा बादशाह अकबर ने प्रसिद्ध कारीगरों से बनवाया था।", audio="cp10_l1"),
                q("cp10", 4, "grammar", "Bộ ba 3 tầng Nội động → Ngoại động → Sai khiến Gián tiếp nào ĐÚNG?", ["बनना → बनाना → बनवाना", "बनाना → बनना → बनवाना", "धोना → धुलना → धुलवाना", "पढ़ाना → पढ़ना → पढ़वाना"], 0, "बनना (tự hình thành) → बनाना (tự làm) → बनवाना (nhờ/thuê làm)."),
                q("cp10", 5, "grammar", "Dịch chuẩn câu 'Chuyến tàu sắp rời bến rồi' (गाड़ी [f.], छूटना):", ["गाड़ी छूटनेवाला है।", "गाड़ी छूटनेवाली है।", "गाड़ी छूटता वाला है।", "गाड़ी छूटी वाली है।"], 1, "Nguyên mẫu xiên छूटने + वाली hợp giống cái số ít với गाड़ी."),
                q("cp10", 6, "listening", "Nghe đoạn audio và xác định hai thông tin về thời gian và dự định của người nói:", ["Đã tới Ấn Độ được 3 năm và hiện sắp sửa đi Delhi", "Đã rời Ấn Độ 3 tháng trước và đang ở Jaipur", "Sắp tới Ấn Độ trong 3 ngày nữa", "Đã sống ở Delhi 13 năm"], 0, "Audio: मुझे भारत आए हुए तीन साल हो गए हैं और मैं अभी दिल्ली जानेवाला हूँ।", audio="cp10_l2"),
                q("cp10", 7, "grammar", "Câu nào dùng đúng thì để diễn tả 'Tôi đã học tiếng Hindi từ năm ngoái đến giờ'?", ["मैं पिछले साल से हिंदी पढ़ रहा हूँ।", "मैंने पिछले साल से हिंदी पढ़ा है।", "मैं पिछले साल से हिंदी पढ़ूँगा।", "मैं पिछले साल से हिंदी पढ़ा था।"], 0, "Tiếng Hindi dùng Hiện tại tiếp diễn + से cho hành động kéo dài từ quá khứ đến hiện tại (§57)."),
                q("cp10", 8, "grammar", "Chọn câu diễn đạt đúng chân lý chung 'Ở sa mạc luôn thiếu nước':", ["रेगिस्तान में पानी की कमी है।", "रेगिस्तान में पानी की कमी होती है।", "रेगिस्तान में पानी की कमी हुई थी।", "रेगिस्तान में पानी की कमी होगी।"], 1, "Quy luật phổ quát đúng mọi lúc dùng होता है / होती है (§58)."),
                q("cp10", 9, "reading", "Trong bài đọc *फ़तहपुर सीकरी*, vì sao Akbar phải rời bỏ kinh đô này sau 15 năm?", ["Vì thiếu nước uống trầm trọng", "Vì bị lũ lụt sông Hằng", "Vì quá lạnh vào mùa đông", "Vì không xây xong cung điện"], 0, "Đoạn 2: यहाँ पीने के पानी की भारी कमी हो गई।", hi_ctx="लेकिन पंद्रह साल बाद ही यहाँ पीने के पानी की भारी कमी हो गई।"),
                q("cp10", 10, "grammar", "Phân biệt 'मुझे उसका नाम मालूम था' và 'मुझे उसका नाम मालूम हुआ':", ["था: tôi vốn đã biết sẵn; हुआ: tôi vừa mới biết ra", "था là tương lai, हुआ là hiện tại", "Hai câu hoàn toàn giống nghĩa", "मालूम हुआ sai ngữ pháp"], 0, "होना tĩnh (था) tả trạng thái sẵn có; होना động (हुआ) tả sự chuyển biến nhận thức."),
            ],
        },
        {
            "id": "cp11", "phase": 11, "day": 165,
            "title": "Bài thi Chặng XI: Quan hệ, Bị động, Bất lực & Thể Tái diễn",
            "hindiTitle": "एकादश चरण परीक्षा (दिन १६५)",
            "passScorePercent": 75,
            "scopeSummary": "Kiểm tra đại từ quan hệ जो/जिस/जिन्होंने, Thể Bị động (कर्मवाच्य), Bất lực thể chất (मुझसे नहीं...), Tái diễn (-आ करना) và Liên tục (-ता रहना/जाना/आना).",
            "questions": [
                q("cp11", 1, "grammar", "Dạng tác cách số nhiều / kính trọng của đại từ quan hệ जो (+ ने) là:", ["जिसने", "जिन्होंने", "जिनको", "जोने"], 1, "जो (số nhiều/kính trọng) + ने → जिन्होंने."),
                q("cp11", 2, "grammar", "Rút gọn mệnh đề 'जो छात्र हिंदी सीखते हैं' thành cụm định ngữ gọn bằng -नेवाले:", ["हिंदी सीखनेवाले छात्र", "हिंदी सीखते वाले छात्र", "हिंदी सीखे वाले छात्र", "छात्र सीखनेवाले हिंदी"], 0, "Nguyên mẫu xiên सीखने + वाले đặt trước danh từ छात्र."),
                q("cp11", 3, "listening", "Nghe đoạn audio về lễ Eid và chọn hai hoạt động được nhắc đến:", ["Nấu chè miến ngọt (सेवइयाँ) và dựng xích đu (झूले)", "Thả diều và đốt pháo", "Chơi cờ Pachisi và đi tàu hỏa", "Tắm sông Hằng và mua đồng thau"], 0, "Audio: ईद के अवसर पर घरों में सेवइयाँ पकाई जाती हैं और झूले लगाए जाते हैं।", audio="cp11_l1"),
                q("cp11", 4, "grammar", "Khi đối tượng trong câu bị động mang को ('मेम साहब को...'), động từ chia thế nào?", ["Luôn khóa ở giống đực số ít (बुलाया गया)", "Chia theo giống cái (बुलाई गई)", "Chia số nhiều (बुलाए गए)", "Bỏ trợ động từ जाना"], 0, "Luật khóa को trong bị động: मेम साहब को बुलाया गया (§60.1)."),
                q("cp11", 5, "grammar", "Tác nhân trang trọng trong câu bị động báo chí ('bởi Thủ tướng') dùng giới từ nào?", ["के द्वारा", "के बिना", "के मारे", "के अलावा"], 0, "प्रधानमंत्री के द्वारा là chuẩn mực nêu tác nhân bị động trang trọng."),
                q("cp11", 6, "listening", "Nghe câu audio và cho biết vì sao đêm qua người nói không ngủ được:", ["Vì trời nóng nên không tài nào ngủ nổi (गर्मी के कारण)", "Vì phải đi tàu suốt đêm", "Vì hàng xóm mở nhạc to", "Vì uống quá nhiều cà phê"], 0, "Audio: गर्मी के कारण कल रात मुझसे ठीक से सोया नहीं गया।", audio="cp11_l2"),
                q("cp11", 7, "grammar", "Trong cấu trúc Tái diễn (-आ करना), động từ जाना biến đổi thành dạng nào?", ["गया करना", "जाया करना", "जाता करना", "गए करना"], 1, "Ngoại lệ vàng: cả bị động lẫn tái diễn đều dùng जाया (आया-जाया करते थे)."),
                q("cp11", 8, "grammar", "Chọn câu đúng cho chủ ngữ nữ nói 'Tôi vẫn thường nói tiếng Hindi':", ["मैं हिंदी बोली करती हूँ।", "मैं हिंदी बोला करती हूँ।", "मैं हिंदी बोलती करती हूँ।", "मैंने हिंदी बोला करती हूँ।"], 1, "Phân từ đầu tiên trong -आ करना luôn cố định ở dạng nam số ít (बोला); chỉ करना chia thành करती हूँ."),
                q("cp11", 9, "reading", "Trong bài đọc *लखनऊ और ईद*, nghi thức 'ईद मिलना' là hành động nào?", ["Mọi người ôm chầm lấy nhau chúc mừng sau lễ cầu nguyện", "Đọc báo buổi sáng", "Xây dựng cung điện mới", "Mặc cả xe kéo ở ga"], 0, "Đoạn 4: नमाज़ के बाद सब लोग ख़ुशी से गले मिलते हैं— इसे 'ईद मिलना' कहा जाता है।", hi_ctx="नमाज़ के बाद सब लोग ख़ुशी से गले मिलते हैं— इसे 'ईद मिलना' कहा जाता है।"),
                q("cp11", 10, "grammar", "Cấu trúc 'हम दस साल से इसी घर में रहते आए हैं' (-ता आना) nhấn mạnh điều gì?", ["Sự việc đã kéo dài liên tục từ quá khứ cho tới tận hiện tại", "Hành động sắp sửa bắt đầu", "Sự bất lực thể chất", "Điều kiện không có thật"], 0, "V-ता आना (§62.3) diễn tả truyền thống hoặc hành động duy trì liên tục suốt thời gian dài tới nay."),
            ],
        },
        {
            "id": "cp12", "phase": 12, "day": 180,
            "title": "Kỳ thi Tốt nghiệp Chặng XII (Ngày 180): Đánh giá Toàn diện B1",
            "hindiTitle": "द्वादश चरण — बी-१ स्नातक परीक्षा (दिन १८०)",
            "passScorePercent": 75,
            "scopeSummary": "Tổng kết toàn bộ lộ trình 180 ngày (Tập I + II): -ने देना / -ने लगना, 5 nghĩa của लगना, Giả định Không có thật (अगर पढ़ता), Ma trận 17 dạng động từ & Báo chí B1.",
            "questions": [
                q("cp12", 1, "grammar", "Cặp câu quá khứ nào ĐÚNG cả về tiểu từ ने với -ने देना và -ने लगना?", ["उसने मुझे जाने दिया / वह काम करने लगा", "वह मुझे जाने दिया / उसने काम करने लगा", "उसने मुझे जाने दिया / उसने काम करने लगा", "वह मुझे जाने दिया / वह काम करने लगा"], 0, "देना là ngoại động từ (cần ने); लगना là nội động từ (không dùng ने)."),
                q("cp12", 2, "grammar", "Cấu trúc đúng để nói 'Đi từ Delhi đến Agra mất 3 tiếng' là:", ["दिल्ली से आगरा जाने में तीन घंटे लगते हैं।", "दिल्ली से आगरा जाने को तीन घंटे लगते हैं।", "दिल्ली से आगरा जाने पर तीन घंटे लगते हैं।", "दिल्ली से आगरा जा कर तीन घंटे लगते हैं।"], 0, "Nghĩa 4 của लगना (tiêu tốn thời gian/tiền bạc) luôn đi với [V-ने में]."),
                q("cp12", 3, "listening", "Nghe câu điều kiện không có thật và chọn ý nghĩa chính xác:", ["Nếu tôi học hành chăm chỉ thì đã không bao giờ trượt kỳ thi", "Ngày mai tôi sẽ học chăm để thi đỗ", "Tôi đang học bài cho kỳ thi tuần tới", "Tôi đã thi đỗ điểm cao nhất lớp"], 0, "Audio: अगर मैं ख़ूब पढ़ता, तो परीक्षा में कभी फ़ेल न होता।", audio="cp12_l1"),
                q("cp12", 4, "grammar", "Trong câu điều kiện không có thật đơn ('अगर समय मिलता, तो मैं आता'), lỗi sai phổ biến nhất của người học là gì?", ["Thêm thừa trợ động từ 'था' vào cuối câu", "Dùng tiểu từ phủ định न", "Chia phân từ theo giống chủ ngữ", "Dùng liên từ अगर... तो"], 0, "Giả định không có thật đơn TUYỆT ĐỐI bỏ trợ động từ है/था ở cả hai vế (§65)."),
                q("cp12", 5, "grammar", "Câu 'काश कि मुझे और समय मिला होता!' thể hiện sắc thái nào?", ["Nỗi tiếc nuối sâu sắc về một điều không xảy ra trong quá khứ ('Giá như tôi đã có thêm thời gian!')", "Lời mời lịch sự tương lai", "Mệnh lệnh khẩn cấp", "Chân lý khoa học"], 0, "काश कि + Phân từ quá khứ + होता diễn tả sự nuối tiếc trái thực tế quá khứ."),
                q("cp12", 6, "listening", "Nghe đoạn mở đầu bản tin Akashvani Delhi và chọn dự báo thời tiết đúng:", ["Hôm nay có khả năng xảy ra mưa nhẹ (हल्की वर्षा)", "Hôm nay có tuyết rơi dày", "Nhiệt độ lên tới 50 độ C", "Trời nắng gắt không một gợn mây"], 0, "Audio: यह आकाशवाणी का दिल्ली केंद्र है, मौसम विभाग के अनुसार आज हल्की वर्षा होगी।", audio="cp12_l2"),
                q("cp12", 7, "grammar", "Dạng 'वह किताब पढ़ रहा होगा' nằm ở ô nào trong Ma trận 17 dạng động từ Hindi?", ["Thể Tiếp diễn × Cột Phỏng đoán (Progressive Presumptive)", "Thể Hoàn thành × Cột Giả định", "Thể Thường xuyên × Cột Quá khứ", "Thể Bị động × Cột Hiện tại"], 0, "रहा là phân từ tiếp diễn, होगा là trợ động từ phỏng đoán."),
                q("cp12", 8, "grammar", "Cặp từ đồng nghĩa [Đời sống / Urdu ↔ Báo chí / Sanskrit] nào sau đây ĐÚNG?", ["इजाज़त ↔ आज्ञा (sự cho phép)", "किताब ↔ समाचार", "वक़्त ↔ तापमान", "ख़िलाफ़ ↔ अनुसार"], 0, "इजाज़त (Urdu) tương đương với आज्ञा (Sanskrit) — cả hai đều giống cái."),
                q("cp12", 9, "reading", "Trong bài đọc *आकाशवाणी दिल्ली*, cụm 'छात्र-विनिमय कार्यक्रम' có nghĩa là gì?", ["Chương trình trao đổi sinh viên", "Kỳ thi thể thao toàn quốc", "Bản tin dự báo thời tiết", "Lễ hội ẩm thực đường phố"], 0, "छात्र (sinh viên) + विनिमय (trao đổi) + कार्यक्रम (chương trình).", hi_ctx="दोनों देशों के विश्वविद्यालयों के बीच छात्र-विनिमय कार्यक्रम बढ़ाने का प्रस्ताव स्वीकार किया गया।"),
                q("cp12", 10, "grammar", "Trong 5 nghĩa của लगना, câu 'यह पुरानी हवेली महल-सी लगती है' dùng nghĩa nào?", ["Nghĩa 3: Có vẻ như / Trông giống như", "Nghĩa 1: Cảm giác đói khát", "Nghĩa 4: Tốn thời gian", "Nghĩa 5: Bắt đầu làm gì"], 0, "महल-सी लगती है = trông có vẻ như một cung điện (§64.3)."),
            ],
        },
    ]

    return cps, audio_prompts


def main():
    # 1. Readings (preserve r1..r8, append/replace r9..r16)
    r_path = CONTENT / "readings.json"
    existing_r = [x for x in json.loads(r_path.read_text(encoding="utf-8")) if x["number"] <= 8]
    new_r = build_readings_t2()
    all_r = existing_r + new_r
    assert len(all_r) == 16
    r_path.write_text(json.dumps(all_r, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Updated {r_path}: {len(existing_r)} Track I + {len(new_r)} Track II = {len(all_r)} readings")

    # 2. FSI Drills (preserve fsi1..fsi12, append/replace fsi13..fsi20)
    f_path = CONTENT / "fsi_drills.json"
    existing_f = [x for x in json.loads(f_path.read_text(encoding="utf-8")) if x["number"] <= 12]
    new_f = build_fsi_t2()
    all_f = existing_f + new_f
    assert len(all_f) == 20
    f_path.write_text(json.dumps(all_f, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Updated {f_path}: {len(existing_f)} Track I + {len(new_f)} Track II = {len(all_f)} FSI units")

    # 3. Checkpoints (preserve cp1..cp6, append/replace cp7..cp12)
    c_path = CONTENT / "checkpoints.json"
    existing_c = [x for x in json.loads(c_path.read_text(encoding="utf-8")) if x["phase"] <= 6]
    new_c, audio_prompts = build_checkpoints_t2()
    all_c = existing_c + new_c
    assert len(all_c) == 12
    c_path.write_text(json.dumps(all_c, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Updated {c_path}: {len(existing_c)} Track I + {len(new_c)} Track II = {len(all_c)} checkpoints")

    # Save Track II checkpoint listening scripts for generate_audio.py
    ap_path = ROOT / "scripts" / "track2_checkpoint_audio.json"
    ap_path.write_text(json.dumps(audio_prompts, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Wrote {len(audio_prompts)} checkpoint listening prompts -> {ap_path}")


if __name__ == "__main__":
    main()

