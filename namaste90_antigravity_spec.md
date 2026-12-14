# SPEC: Namaste 90 — Ứng Dụng Web Học Tiếng Hindi 90 Ngày (Full Audio & Video)

Tài liệu đặc tả kỹ thuật và giáo trình dành cho **Antigravity** để xây dựng hoàn chỉnh nền tảng học tiếng Hindi 90 ngày từ con số 0 lên trình độ **A1+ / đầu A2**, tích hợp đầy đủ **Audio phát âm bản xứ (Shadowing)**, **Video bài giảng có phụ đề tương tác**, **Bảng chữ cái Devanagari + Luyện viết tay**, **24 bài học ngữ pháp**, và **Flashcard lặp lại ngắt quãng (SM-2)**.

## 1. Tổng Quan Sản Phẩm & Mục Tiêu Sư Phạm

- **Tên sản phẩm:** Namaste 90
- **Ngôn ngữ giao diện:** Tiếng Việt (kèm chữ Hindi **Devanagari** và phiên âm Latinh có thể bật/tắt).
- **Nhịp học thiết kế:** 60 phút/ngày × 90 ngày = 90 giờ học tập trung, chia thành **6 chặng × 4 bài học = 24 bài học cốt lõi**.
- **Đầu ra sau 90 ngày:** Đọc viết thành thạo Devanagari không cần phiên âm Latinh (cắt phiên âm từ Ngày 21), nắm trọn trục ngữ pháp Hindi (SOV, giống đực/cái, Cách xiên, 3 thì cơ bản, tiểu từ `ने`, câu phức), tích lũy 800–1.000 từ vựng và tự tin giao tiếp 5–10 phút.

## 2. Kiến Trúc & Công Nghệ Khuyến Nghị

Thiết kế theo mô hình **Monorepo** gọn nhẹ, dễ triển khai cho solo builder và tối ưu hóa pipeline sinh media (Audio/Video):

| Tầng hệ thống | Công nghệ đề xuất | Vai trò chính |
| :--- | :--- | :--- |
| **Frontend** | Next.js 15 (App Router, TypeScript), Tailwind CSS, shadcn/ui, Lucide Icons | Giao diện 6 phân hệ học tập, Video/Audio Player, Canvas luyện viết tay |
| **Backend API** | FastAPI (Python 3.11+) + SQLAlchemy / Pydantic | Quản lý tiến độ học, thuật toán SRS (SM-2), API sinh/quản lý media |
| **Database** | PostgreSQL (Supabase hoặc Docker local) / SQLite cho bản MVP | Lưu tiến độ 90 ngày, trạng thái thẻ SRS, điểm bài tập, bản thu âm tuần |
| **Audio Pipeline** | Python + `edge-tts` (`hi-IN-SwaraNeural`, `hi-IN-MadhurNeural`) hoặc Google Cloud TTS (`hi-IN-Chirp3-HD`) + `pydub` | Sinh sẵn file `.mp3` giọng Ấn Độ bản xứ (tốc độ thường & chậm 0.75x + khoảng nghỉ Shadowing) |
| **Video Pipeline** | Remotion (React-to-MP4) hoặc Python `moviepy` / `ffmpeg` + WebVTT (`.vtt`) | Tự động render 24 video bài giảng 1080p (slide Devanagari + audio bản xứ + phụ đề 3 lớp) |
| **Media Storage** | Cloudflare R2 / Supabase Storage (hoặc `public/media/` khi chạy local) | Phục vụ file `.mp3`, `.mp4`, `.vtt` tốc độ cao |

### Cấu trúc thư mục dự án

```text
namaste90/
├── apps/
│   ├── web/                      # Next.js 15 Frontend
│   │   ├── app/                  # App Router: /dashboard, /lessons/[id], /devanagari, /flashcards, /timer
│   │   ├── components/           # LessonVideoPlayer, ShadowingAudioPlayer, WritingCanvas, Flashcard3D
│   │   └── lib/                  # API client, SM-2 algorithm, Audio/Recorder hooks
│   └── api/                      # FastAPI Backend
│       ├── main.py
│       ├── models.py             # UserProgress, LessonCompletion, VocabReview, WeeklyRecording
│       └── routers/              # progress.py, lessons.py, srs.py, media.py
├── content/
│   ├── curriculum_24.json        # Toàn bộ nội dung 6 chặng, 24 bài học, 96+ mẫu câu, 72+ bài tập
│   ├── devanagari.json           # 13 nguyên âm + Matras, 33 phụ âm + tọa độ nét viết SVG
│   └── vocab_core_1000.json      # Bộ từ vựng nền tảng kèm giống (m/f), chủ đề, câu ví dụ
├── scripts/
│   ├── generate_audio.py         # Sinh hàng loạt file MP3 (từ đơn, câu mẫu, hội thoại 2 người, Shadowing)
│   └── generate_videos.py        # Render 24 video bài giảng MP4 + file phụ đề .vtt 3 lớp
└── public/media/                 # Output audio/, video/, subtitles/
```

## 3. Pipeline Audio & Video Chuẩn (Trọng Tâm Hệ Thống)

**Nguyên tắc bắt buộc:** KHÔNG phụ thuộc vào `window.speechSynthesis` của trình duyệt (giọng máy, thiếu giọng `hi-IN` trên nhiều thiết bị). Mọi bài học, chữ cái, từ vựng và hội thoại phải dùng **file Audio/Video sinh sẵn có kiểm soát chất lượng**.

### 3.1. Audio Pipeline (`scripts/generate_audio.py`)

Sinh 4 loại tài nguyên âm thanh từ `content/*.json`:

1. **Âm đơn & Từ vựng:** `audio/chars/{char_id}.mp3` và `audio/vocab/{vocab_id}.mp3` — giọng nữ chuẩn `hi-IN-SwaraNeural` (hoặc `hi-IN-Chirp3-HD`).
2. **Câu mẫu (2 tốc độ):** `audio/examples/{ex_id}_normal.mp3` (1.0x) và `audio/examples/{ex_id}_slow.mp3` (0.75x).
3. **Track luyện Shadowing (15 phút/chặng):** Ghép tự động bằng `pydub` theo cấu trúc: `[Đọc câu Hindi 0.8x] → [Khoảng lặng = 1.3x độ dài câu để người học nhại] → [Đọc lại 1.0x] → [Khoảng lặng]`, xuất kèm file `timestamps.json` để giao diện tự động highlight đúng dòng đang đọc.
4. **Hội thoại 2 người (Bài 5–24):** Phân vai tự động giữa giọng nữ (`hi-IN-SwaraNeural`) và giọng nam (`hi-IN-MadhurNeural`), chèn khoảng nghỉ 400ms giữa các lượt lời.

### 3.2. Video Pipeline (`scripts/generate_videos.py` hoặc Remotion)

Mỗi bài học trong 24 bài có **1 Video bài giảng ngắn (3–5 phút, chuẩn 16:9 1080p)** theo kịch bản 4 phân đoạn cố định:

1. **Intro & Mục tiêu (20 giây):** Hiện tên bài, khung công thức ngữ pháp trọng tâm.
2. **Giảng giải trực quan (90 giây):** Animation tách gốc động từ, đổi màu đuôi biến cách (Cách xiên `-आ → -ए`, tiểu từ `ने`, giống đực xanh / giống cái hồng) đồng bộ giọng đọc giải thích.
3. **Luyện nghe – nhại 4 câu mẫu (90 giây):** Hiện chữ Devanagari cỡ lớn kèm thanh tiến trình đếm ngược khoảng nghỉ để người học đọc theo.
4. **Thử thách nhanh cuối video (30 giây):** Hiện 1 câu hỏi tình huống, đếm ngược 5 giây rồi hiện đáp án.

**Yêu cầu kỹ thuật của `<LessonVideoPlayer />`:**
- Hỗ trợ phát MP4 nội bộ **và** nhúng YouTube IFrame API (dành cho Chặng 6 luyện nghe vlog thực tế).
- Hỗ trợ **3 lớp phụ đề `.vtt` bật/tắt độc lập**: `Devanagari` (mặc định bật), `Phiên âm Latinh` (tự động nhắc tắt sau Ngày 21), `Nghĩa tiếng Việt`.
- Hỗ trợ chỉnh tốc độ `0.75x / 1.0x / 1.25x`, lặp đoạn `A–B Loop`, và click vào từng dòng transcript để tua ngay tới mốc thời gian đó.

## 4. Khung Giáo Trình 24 Bài Học (Seed Data Bắt Buộc)

Antigravity phải khởi tạo đầy đủ **24 bài học** trong `content/curriculum_24.json`, khớp 1-1 với bảng sau (mỗi bài gồm: 3 thẻ lý thuyết, 1 công thức ghi nhớ, 4+ câu mẫu có audio, 1 video bài giảng, và ít nhất 4 bài tập tương tác):

| Chặng | Bài | Chủ đề trọng tâm | Sản phẩm Audio / Video đi kèm |
| :--- | :--- | :--- | :--- |
| **Chặng 1** (Ngày 1–14) | Bài 1 | 13 Nguyên âm (Swar) & Thanh ngang Shirorekha | Audio 13 nguyên âm + Video cách viết nét |
| Chặng 1 | Bài 2 | Dấu phụ nguyên âm (Matras) & Ghép vần cơ bản | Audio ghép vần họ क + Video phân biệt ि / ी |
| Chặng 1 | Bài 3 | 4 nhóm Âm bật hơi (ख, थ, फ, भ) & Âm uốn lưỡi (ट, ड) | Audio đối chiếu cặp âm tối thiểu (पल/फल) + Video vị trí lưỡi |
| Chặng 1 | Bài 4 | Quy tắc lược Schwa cuối từ & Dấu Nukta (क़, फ़, ज़) | Audio Shadowing 20 từ đa âm tiết + Video luyện đọc biển hiệu |
| **Chặng 2** (Ngày 15–30) | Bài 5 | Phụ âm ghép (Samyuktakshar) & Dấu Halant (्) | Audio từ có phụ âm ghép + Video giải mã क्ष, त्र, ज्ञ, प्र, र्म |
| Chặng 2 | Bài 6 | Trật tự câu SOV & Động từ होना (हूँ, है, हो, हैं) | Audio 10 câu SOV + Video so sánh SVO vs. SOV |
| Chặng 2 | Bài 7 | 3 cấp độ lịch sự (तू/तुम/आप) & Câu hỏi với क्या | Audio hội thoại 2 người chào hỏi + Video đặt câu hỏi |
| Chặng 2 | Bài 8 | Giống đực/cái (Pulling/Striling), Số nhiều & Tính từ | Audio cặp danh–tính từ + Video mẹo đoán giống 80% |
| **Chặng 3** (Ngày 31–45) | Bài 9 | Thì Hiện tại đơn (Present Habitual: -ता/ती/ते) | Audio lịch trình 1 ngày + Video chia động từ theo giới tính |
| Chặng 3 | Bài 10 | Thì Hiện tại tiếp diễn (रहा/रही/रहे + होना) | Audio hội thoại đang làm gì + Video phân biệt Đơn vs. Tiếp diễn |
| Chặng 3 | Bài 11 | Giới từ sau (में, पर, से, को, का/के/की) & Cách xiên | Audio cụm danh từ biến cách + Video sơ đồ Cách xiên |
| Chặng 3 | Bài 12 | Câu mệnh lệnh lịch sự (-इए, कीजिए, दीजिए) & मत | Audio hội thoại gọi món & hỏi đường + Video thực hành |
| **Chặng 4** (Ngày 46–60) | Bài 13 | Thì Tương lai đơn (-ऊँगा/ऊँगी, -एगा, -एँगे) | Audio lập kế hoạch chuyến đi + Video bảng đuôi tương lai |
| Chặng 4 | Bài 14 | Sở hữu: के पास (đồ vật) vs. का/के/की (gia đình) vs. को | Audio đối chiếu 3 mẫu sở hữu + Video tình huống |
| Chặng 4 | Bài 15 | Mong muốn, Sở thích & Cảm giác (को + चाहिए/पसंद/पता) | Audio hội thoại sở thích + Video chủ ngữ gián tiếp को |
| Chặng 4 | Bài 16 | Động từ khuyết thiếu: सकना (có thể) & चाहना (muốn làm) | Audio luyện phản xạ + Video phân biệt चाहिए vs. चाहना |
| **Chặng 5** (Ngày 61–75) | Bài 17 | Quá khứ của होना (था/थी/थे/थीं) & Quá khứ tiếp diễn | Audio kể chuyện hôm qua + Video đối chiếu thì |
| Chặng 5 | Bài 18 | Quá khứ đơn Nội động từ (không ने) & जाना (गया/गई) | Audio kể chuyến đi + Video nhóm nội động từ |
| Chặng 5 | Bài 19 | Cửa ải tiểu từ ने (Ergative) — Chia động từ theo Tân ngữ | Audio đối chiếu ने (đực vs. cái) + Video sơ đồ tư duy ने |
| Chặng 5 | Bài 20 | Động từ ghép bản xứ (लेना, देना, जाना) | Audio hội thoại tự nhiên + Video sắc thái động từ ghép |
| **Chặng 6** (Ngày 76–90) | Bài 21 | Liên từ nguyên nhân & tương phản (क्योंकि, लेकिन, इसलिए, कि) | Audio đoạn văn ngắn + Video nối câu phức |
| Chặng 6 | Bài 22 | Cặp liên từ đối xứng (अगर... तो..., जब... तब..., जो... वह...) | Audio phản xạ điều kiện + Video cấu trúc đối xứng |
| Chặng 6 | Bài 23 | Hội thoại thực chiến tại quán trà & Từ đệm khẩu ngữ | Audio hội thoại 2 người tốc độ tự nhiên + Video phân tích |
| Chặng 6 | Bài 24 | Tổng ôn 3 thì & Thử thách bài nói tốt nghiệp 5 phút | Audio bài mẫu 5 phút + Video tổng kết 90 ngày |

## 5. Đặc Tả Chi Tiết 6 Phân Hệ (Modules)

### 5.1. Dashboard Lộ Trình 90 Ngày (`/dashboard`)
- Hiển thị Chặng hiện tại, % hoàn thành 24 bài học, chuỗi ngày liên tiếp (Streak), số từ vựng đã thuộc (SRS), và **Lưới kỷ luật 90 ngày** (click đánh dấu/bỏ đánh dấu).
- **Chế độ Kỷ luật Ngày 21+:** Tự động gợi ý bật công tắc "Ẩn phiên âm Latinh toàn app" khi người dùng vượt qua Ngày 21.
- **Chốt sổ Chủ Nhật:** Nhắc thu âm bài nói 2 phút vào mỗi cuối tuần và lưu lịch sử bản thu để người học tự nghe lại sự tiến bộ.

### 5.2. Đồng Hồ 60 Phút Chia 4 Khung (`/timer`)
- 4 khung cố định: **15p Chữ viết & Ngữ âm → 20p Bài học & Ngữ pháp → 15p Nghe & Shadowing → 10p Flashcard SRS**.
- Đồng hồ vòng tròn SVG, nút Bắt đầu/Tạm dừng/Xong khung, chuông chuyển khung (Web Audio API, có nút tắt tiếng), tự chuyển khung, và nút **Chốt buổi học hôm nay** tự động cộng +1 ngày trên lưới 90 ngày.

### 5.3. Phòng Học Tương Tác 24 Bài (`/lessons/[id]`)
- Sidebar liệt kê 24 bài kèm bộ lọc nhanh `Tất cả / C1–C6` và dấu tick trạng thái hoàn thành.
- Nội dung mỗi bài gồm 4 tab/khối liền mạch: **Video bài giảng** (có phụ đề 3 lớp) → **Lý thuyết & Công thức** → **Mẫu câu & Shadowing Player** (tốc độ 0.75x/1x, lặp câu) → **Bài tập thực hành**.
- **4 dạng bài tập tương tác bắt buộc:**
  1. Trắc nghiệm chọn đáp án đúng (MCQ) kèm giải thích.
  2. Điền từ vào chỗ trống (Fill-in-the-blank — có bàn phím ảo Devanagari chọn nhanh).
  3. Nghe Audio và chọn/gõ lại từ (Audio Dictation).
  4. Sắp xếp từ thành câu chuẩn SOV (Word-order tap/drag).

### 5.4. Phòng Thí Nghiệm Chữ Devanagari & Luyện Viết (`/devanagari`)
- Tab **Nguyên âm (13)** hiện rõ chữ độc lập + Matra ghép với `क`.
- Tab **Phụ âm (33)** chia đúng 5 hàng theo vị trí phát âm (Vòm mềm, Ngạc cứng, Uốn lưỡi, Răng, Môi) + Bán nguyên âm/Âm xát; gắn thẻ màu nổi bật cho **Bật hơi** và **Uốn lưỡi**.
- **Bảng tập viết tay HTML5 `<canvas>`:** Hiện chữ mẫu mờ (tracing guide), hỗ trợ vẽ bằng chuột/bút cảm ứng, nút Xóa/Hoàn tác và nút phát Audio bản xứ của chữ đang tập.
- **Trắc nghiệm nhận mặt chữ & luyện nghe phân biệt cặp âm** (ví dụ nghe audio rồi phân biệt là `प` hay `फ`, `त` hay `ट`).

### 5.5. Hệ Thống Flashcard Lặp Lại Ngắt Quãng SM-2 (`/flashcards`)
- Cài đặt thuật toán **SM-2** chuẩn (giống Anki) với 4 nút đánh giá sau khi lật thẻ: `Quên (1p)` / `Khó (1 ngày)` / `Tốt (3 ngày)` / `Dễ (7 ngày)` — tự động tính `easeFactor`, `interval`, `nextReviewAt`.
- Mỗi thẻ danh từ **bắt buộc hiển thị nhãn giống** (`Giống đực (m)` màu xanh dương / `Giống cái (f)` màu hồng san hô) và câu ví dụ có nút nghe Audio.
- Công tắc **Ẩn phiên âm mặt trước**, bộ lọc theo Chủ đề / Chặng / Trạng thái đến hạn ôn, phím tắt `Space` (lật), `1-4` (chấm điểm).

### 5.6. Phòng Thu Âm Luyện Nói & So Sánh Giọng (`/speaking`)
- Dùng `MediaRecorder` API cho phép người học nghe câu mẫu bản xứ → bấm ghi âm giọng mình → phát lại nối tiếp nhau (Bản xứ → Của tôi) kèm hiển thị sóng âm (Waveform) để tự sửa độ bật hơi và ngữ điệu.
- Lưu các bản thu "Chốt sổ Chủ Nhật" (2 phút) theo từng tuần (Tuần 1 → Tuần 12).

## 6. Schema Dữ Liệu Cốt Lõi (TypeScript Interfaces)

```ts
export interface Lesson {
  id: string;                 // "l1" .. "l24"
  phase: 1 | 2 | 3 | 4 | 5 | 6;
  number: number;             // 1 .. 24
  dayRange: string;           // "Ngày 1–4"
  title: string;
  summary: string;
  formula: string;
  video: {
    url: string;              // "/media/video/l1.mp4" hoặc YouTube ID
    provider: "local" | "youtube";
    durationSec: number;
    subtitles: {
      devanagariVtt: string;
      romanVtt: string;
      vietnameseVtt: string;
    };
  };
  shadowingAudio: {
    url: string;
    timestampsUrl: string;
  };
  concepts: { heading: string; body: string }[];
  examples: {
    id: string;
    hi: string;
    ro: string;
    vi: string;
    audioNormalUrl: string;
    audioSlowUrl: string;
  }[];
  exercises: {
    id: string;
    type: "mcq" | "fill" | "dictation" | "scramble";
    prompt: string;
    audioUrl?: string;
    options?: string[];
    tokens?: string[];
    correctAnswer: string | number;
    explanation: string;
  }[];
}

export interface VocabCard {
  id: string;
  phase: number;
  category: string;
  hi: string;
  ro: string;
  vi: string;
  partOfSpeech: string;
  gender: "m" | "f" | null;
  audioUrl: string;
  exampleHi: string;
  exampleRo: string;
  exampleVi: string;
  exampleAudioUrl: string;
}

export interface SrsState {
  vocabId: string;
  repetitions: number;
  easeFactor: number;         // default 2.5
  intervalDays: number;
  nextReviewAt: string;       // ISO timestamp
}
```

## 7. Quy Chuẩn Thiết Kế UI/UX

- **Bảng màu (Warm Indian Minimalist):** Nền giấy cát ấm `#FAF7F2`, thẻ nội dung trắng `#FFFFFF` viền `#E7E5E4`, màu nhấn chính Chàm đậm `#1E1B4B`, màu nhấn phụ Nghệ tây `#D97706`, màu hoàn thành Xanh ngọc `#047857`, chữ chính `#1C1917`.
- **Typography:** Dùng `Inter` cho tiếng Việt/UI và `Noto Sans Devanagari` cho tiếng Hindi. Cỡ chữ Devanagari luôn lớn hơn chữ Latinh xung quanh ít nhất `1.25x` (tối thiểu `18px` cho câu ví dụ, `48px–72px` cho thẻ Flashcard/Chữ cái) để nhìn rõ dấu phụ Matra và dấu chấm Nukta.
- **Responsive:** Hoạt động mượt trên cả Desktop (layout 2 cột) lẫn Mobile (thanh điều hướng gọn, nút bấm tối thiểu `44×44px`).

## 8. Kế Hoạch Triển Khai Từng Bước Cho Antigravity

Yêu cầu Antigravity thực hiện tuần tự theo 5 mốc (kiểm thử chạy được sau từng mốc trước khi sang mốc kế tiếp):

1. **Mốc 1 — Khởi tạo dự án & Seed Data:** Tạo cấu trúc monorepo (`apps/web`, `apps/api`, `content/`, `scripts/`), tạo đủ 3 file JSON (`curriculum_24.json`, `devanagari.json`, `vocab_core_1000.json` với tối thiểu 120 từ đầu tiên cho MVP và schema sẵn sàng mở rộng lên 1.000 từ).
2. **Mốc 2 — Audio Pipeline:** Viết và chạy `scripts/generate_audio.py` dùng `edge-tts` (`hi-IN-SwaraNeural` & `hi-IN-MadhurNeural`) + `pydub` để sinh toàn bộ file `.mp3` cho 46 chữ cái, 96 câu mẫu (normal + slow), 24 track Shadowing có khoảng lặng, và 120 từ vựng.
3. **Mốc 3 — Video Pipeline:** Viết `scripts/generate_videos.py` (dùng FFmpeg/MoviePy hoặc Remotion) để tự động xuất video bài giảng `.mp4` + phụ đề `.vtt` 3 lớp cho ít nhất 4 bài Chặng 1 làm chuẩn (và chạy batch được cho cả 24 bài).
4. **Mốc 4 — Backend & Frontend:** Dựng FastAPI endpoints (`/api/progress`, `/api/lessons`, `/api/srs/review`, `/api/recordings`) kết nối SQLite/Postgres; dựng đủ 6 phân hệ UI Next.js 15 với `<LessonVideoPlayer />`, `<ShadowingAudioPlayer />`, `<WritingCanvas />`, và `<Flashcard3D />`.
5. **Mốc 5 — Kiểm thử End-to-End:** Xác minh toàn bộ audio/video phát không lỗi 404, phụ đề 3 lớp bật/tắt đúng mốc thời gian, thuật toán SM-2 cập nhật `nextReviewAt` chính xác, và tiến độ 90 ngày lưu bền vững sau khi reload trang.

## 9. Prompt Mở Đầu Để Dán Vào Antigravity

Bạn có thể đính kèm file `SPEC.md` này vào Antigravity và dán đúng lệnh sau để bắt đầu:

> Hãy đọc kỹ file `SPEC.md` đính kèm. Bắt đầu thực hiện từ **Mốc 1 và Mốc 2**: khởi tạo dự án `namaste90` (Next.js 15 + Tailwind + FastAPI + SQLite), tạo đầy đủ file seed `content/curriculum_24.json` (đủ 24 bài học theo bảng mục 4), `content/devanagari.json`, và viết script `scripts/generate_audio.py` sử dụng `edge-tts` giọng `hi-IN-SwaraNeural` & `hi-IN-MadhurNeural` để sinh toàn bộ file MP3 thật cho Chặng 1 trước. Sau khi kiểm tra chạy không lỗi, báo cáo kết quả và chuyển sang Mốc 3 (Video Pipeline).
