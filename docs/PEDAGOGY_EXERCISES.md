# Hệ Thống Bài Tập Học Thuật Tiếng Hindi Trong Namaste 90

Hệ thống bài tập của **Namaste 90** được tổng hợp và chuẩn hóa từ 3 bộ giáo trình tiếng Hindi kinh điển được giảng dạy tại **SOAS (Đại học London)**, **UC Berkeley** và **Đại học North Carolina**:

1. **Rupert Snell & Simon Weightman — *Teach Yourself Hindi / Complete Hindi*** (SOAS, University of London)
2. **Usha R. Jain — *Introduction to Hindi Grammar* & *Intermediate Hindi*** (University of California, Berkeley)
3. **Afroz Taj — *A Door Into Hindi*** (North Carolina State University)

---

## 6 Dạng Bài Tập Cốt Lõi & Cơ Sở Sư Phạm

| Mã loại | Tên dạng bài tập | Nguồn giáo trình tham khảo | Cơ chế rèn luyện đặc thù cho tiếng Hindi |
| :--- | :--- | :--- | :--- |
| `minimal_pair` | **Phân biệt cặp âm tối thiểu (Minimal-Pair Listening)** | Rupert Snell (*Script & Sound System*, Unit 8.6) | Luyện tai phân biệt 5 cặp lỗi phổ biến nhất: Răng vs. Uốn lưỡi (`दाल / डाल`), Không bật hơi vs. Bật hơi (`पल / फल`, `सात / साथ`), Ngắn vs. Dài (`कम / काम`), Phụ âm đơn vs. Phụ âm kép (`बचा / बच्चा`), và Nukta (`ज़ / ज`). |
| `fill` | **Điền từ biến cách có bàn phím Devanagari (Guided Inflection Gap-Fill)** | Rupert Snell (Ex. 1a, 9b.3) & Usha Jain | Buộc người học chủ động chọn đúng trợ động từ (`हूँ / है / हो / हैं`), đuôi Cách xiên (`-आ → -ए`, số nhiều `-ओं`), hoặc nguyên mẫu biến cách trước giới từ sau (`पढ़ना` vs. `पढ़ने`). |
| `transform` | **Biến đổi cấu trúc câu học thuật (Structural Transformation Drill)** | Rupert Snell (Ex. 2b.2, 5a.1, 8a.1, 11c.1) & Usha Jain | Dạng bài tập "đặc sản" hiệu quả nhất cho ngữ pháp biến hình của Hindi: chuyển Số ít → Số nhiều, đổi cấp độ lịch sự `तुम ↔ आप`, đổi Thì Hiện tại đơn → Tiếp diễn, hoặc thêm/bỏ `को` sau tân ngữ trực tiếp trong câu có `ने`. |
| `scramble` | **Xây dựng trật tự câu SOV (Constituent Word-Order Assembly)** | Usha Jain & *Teach Yourself Hindi* (Unit 1.5, 8.5) | Khắc phục thói quen SVO của người Việt và tiếng Anh bằng cách sắp xếp các khối từ thành câu chuẩn Hindi: `Chủ ngữ → Trạng ngữ → Tân ngữ gián tiếp + को → Tân ngữ trực tiếp → Động từ + Trợ động từ`. |
| `dictation` | **Nghe chép & Giải mã âm thanh (Audio Dictation)** | *A Door Into Hindi* & Audio-Lingual Drills | Nghe trực tiếp file MP3 giọng bản xứ (`SwaraNeural` / `MadhurNeural`) để kết nối chữ viết Devanagari với âm thanh thực, xóa bỏ sự lệ thuộc vào phiên âm Latinh sau Ngày 21. |
| `mcq` | **Phân tích ngữ pháp & Đối chiếu sắc thái (Grammatical Analysis MCQ)** | Rupert Snell & Usha Jain | Kiểm tra các điểm ngữ pháp dễ nhầm lẫn: giống danh từ (`m/f`), chủ ngữ gián tiếp với `को` (`मुझे बुख़ार है`), quy tắc chia động từ theo tân ngữ với tiểu từ `ने`, và sắc thái động từ ghép (`लेना / देना / जाना`). |

---

## Nguyên Tắc Kỷ Luật Sư Phạm Tích Hợp

- **Nguyên tắc cắt phiên âm Latinh từ Ngày 21 (Rupert Snell Unit 5 rule):** Trong *Teach Yourself Hindi*, phiên âm Latinh chỉ xuất hiện trong 5 bài đầu tiên rồi biến mất hoàn toàn để buộc não bộ đọc trực tiếp chữ Devanagari. Namaste 90 triển khai công tắc toàn hệ thống tự động khuyến nghị tắt phiên âm khi hoàn thành Ngày 21.
- **Đánh dấu giống danh từ và ký hiệu `N` (Ergative `ने`) ngay trong từ vựng:** Mọi danh từ đều gắn nhãn `[m.]` / `[f.]` và mọi ngoại động từ lấy `ने` ở thì hoàn thành đều gắn ký hiệu `[N]` theo chuẩn từ điển học thuật của Rupert Snell & R.S. McGregor (*Oxford Hindi–English Dictionary*).

