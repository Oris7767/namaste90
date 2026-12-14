# Nghiên Cứu Giọng Đọc Audio Tiếng Hindi Miễn Phí Cho Namaste 90

## 1. Mục tiêu ngữ âm cho người Việt học tiếng Hindi

Người học tiếng Hindi (đặc biệt là người Việt) gặp 4 rào cản ngữ âm đặc thù mà giọng đọc máy thông thường (`window.speechSynthesis` hoặc TTS giá rẻ) làm sai lệch nghiêm trọng:

1. **Đối lập âm bật hơi / không bật hơi (Aspiration):** `क / ख`, `त / थ`, `द / ध`, `प / फ`, `ब / भ`. Giọng TTS kém thường đọc mờ luồng hơi bật (`mahāprāṇa`), khiến người học không phân biệt được `पल` (khoảnh khắc) với `फल` (trái cây).
2. **Đối lập âm đầu lưỡi răng / uốn lưỡi (Dental vs. Retroflex):** `त / ट`, `द / ड`, `न / ण`. Tiếng Việt không có dãy phụ âm uốn lưỡi cứng kiểu Bắc Ấn; audio mẫu bắt buộc phải rõ độ cong đầu lưỡi (`दाल` vs. `डाल`).
3. **Độ dài nguyên âm và lược Schwa (Vowel Length & Schwa Deletion):** `कम / काम`, `दिन / दीन`, và quy tắc lược nguyên âm ẩn `-a` ở cuối từ hoặc giữa từ đa âm tiết (tiếng Hindi đọc `नमस्ते` là *namaste*, `कमरा` là *kamrā* chứ không phải *kamarā*).
4. **Ngữ điệu Khari Boli (Modern Standard Hindi) 2 giới tính:** Người học cần làm quen đồng thời với cả giọng nữ và giọng nam vì tiếng Hindi biến đổi động từ và tính từ theo giống của người nói (`मैं जाता हूँ` vs. `मैं जाती हूँ`).

---

## 2. Bảng So Sánh Các Công Cụ TTS Tiếng Hindi Miễn Phí (2025–2026)

| Công cụ / Mô hình | Giọng Hindi (`hi-IN`) | Chi phí | Chất lượng ngữ âm | Hỗ trợ tốc độ chậm 0.75x | Đánh giá cho Namaste 90 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Microsoft Edge Neural TTS (`edge-tts`)** | `hi-IN-SwaraNeural` (Nữ), `hi-IN-MadhurNeural` (Nam) | **Miễn phí 100%** (không cần API key) | **Xuất sắc (Chuẩn phòng thu Bắc Ấn / Delhi Khari Boli)** — phân biệt cực rõ bật hơi, uốn lưỡi, lược schwa chuẩn xác | **Có (`rate="-25%"`)** — giữ nguyên cao độ tự nhiên, không méo tiếng | **LỰA CHỌN CHÍNH (Primary Pipeline)** |
| **Kokoro-82M (Open Weights)** | `hf_alpha`, `hf_beta`, `hm_omega`, `hm_psi` | Miễn phí (Apache 2.0, chạy offline) | Tốt, nhẹ (~82M tham số), chạy được trên CPU cục bộ | Có (qua tham số speed) | Phương án dự phòng offline hoàn toàn |
| **AI4Bharat IndicF5 / IndicParler-TTS** | Nhiều giọng vùng miền Ấn Độ | Miễn phí (mã nguồn mở) | Rất tự nhiên cho hội thoại dài, nhưng nặng GPU và cài đặt phức tạp | Cần hậu xử lý | Phù hợp nghiên cứu nâng cao / GPU server |
| **Piper TTS (ONNX)** | `hi_IN-rohan-medium`, `hi_IN-pratham-medium` | Miễn phí (MIT, chạy cực nhanh offline) | Trung bình — hơi đều giọng máy khi đọc câu dài | Có (`length_scale`) | Tốt cho thiết bị nhúng, kém hơn `edge-tts` cho dạy phát âm |
| **Google Translate TTS (`gTTS`)** | 1 giọng nữ mặc định | Miễn phí | Khá đơn điệu, chỉ có 1 giới tính, không hỗ trợ hội thoại 2 vai | Chỉ có cờ `slow=True` khá chậm (~0.6x) | Không đạt chuẩn học thuật cho luyện Shadowing |
| **Web Speech API (`window.speechSynthesis`)** | Phụ thuộc hệ điều hành | Miễn phí | Không ổn định — nhiều máy macOS/Linux/Android không có sẵn giọng `hi-IN` | Kém, hay méo tiếng | **Bị loại bỏ hoàn toàn** theo nguyên tắc đặc tả |

---

## 3. Chiến Lược Sinh Audio Chuẩn Tại Namaste 90

Namaste 90 sử dụng **pipeline sinh sẵn tĩnh (pre-generated static MP3)** bằng Python + `edge-tts` + `ffmpeg`, tương thích 100% với triển khai CDN tĩnh trên **Netlify**:

1. **Giọng nữ chuẩn (`hi-IN-SwaraNeural`):**
   - Dùng cho 46 chữ cái Devanagari, âm tiết Matra, dấu Nukta, phụ âm ghép, toàn bộ thẻ từ vựng và vai nữ trong hội thoại.
   - Ưu điểm: Phát âm chuẩn Khari Boli, âm bật hơi và âm mũi `अनुनासिक` (chandrabindu) rất trong trẻo.
2. **Giọng nam chuẩn (`hi-IN-MadhurNeural`):**
   - Dùng cho vai nam trong các bài hội thoại 2 người (Bài 5–24) và luân phiên câu mẫu để người học thích nghi với âm vực trầm.
3. **Cấu trúc câu mẫu 2 tốc độ:**
   - Bản thường (`_normal.mp3`): `rate="+0%"` (tốc độ giao tiếp chuẩn).
   - Bản chậm học thuật (`_slow.mp3`): `rate="-28%"` (tách rõ âm tiết nhưng giữ nguyên ngữ điệu tự nhiên nhờ bộ tổng hợp Neural).
4. **Track luyện Shadowing tự động kèm `timestamps.json`:**
   - Mỗi bài học ghép tự động 4 câu mẫu thành 1 track Shadowing liên hoàn bằng `ffmpeg`:
     `[Đọc chậm 0.75x] -> [Khoảng lặng 1.3x thời lượng để người học nhại] -> [Đọc chuẩn 1.0x] -> [Khoảng lặng 1.15x thời lượng]`.
   - Xuất đồng bộ tệp `public/media/audio/shadowing/l{n}_timestamps.json` để trình phát tự động tô sáng đúng câu và giai đoạn (Nghe mẫu / Nhại lại) theo thời gian thực.

