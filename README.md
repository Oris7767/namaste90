# Namaste 90 — Nền Tảng Học Tiếng Hindi Học Thuật 90 Ngày (Netlify Ready)

Ứng dụng web học tiếng Hindi dành cho người Việt (từ con số 0 lên A1+/đầu A2), thiết kế theo phong cách **học thuật cổ điển đen trắng (monochrome editorial)**, không sử dụng emoji, tích hợp đầy đủ **Audio phát âm bản xứ miễn phí**, **Video bài giảng bằng Remotion**, **Bảng chữ cái Devanagari luyện viết tay**, **24 bài học ngữ pháp**, và **Flashcard lặp lại ngắt quãng SM-2**.

## Kiến Trúc Tương Thích Netlify

- **Frontend:** Vite 6 + React 19 + TypeScript + Tailwind CSS v4 + React Router v7.
- **Triển khai tĩnh CDN trên Netlify:** Cấu hình sẵn trong `netlify.toml` (`command = "npm run build"`, `publish = "dist"`, SPA rewrite `/* -> /index.html 200`, cache dài hạn cho `/media/*`).
- **Lưu trữ bền vững không cần backend:** Tiến độ 90 ngày và trạng thái SM-2 lưu tại `localStorage` (hỗ trợ xuất/nhập JSON); các bản thu âm Chốt sổ Chủ Nhật lưu tại `IndexedDB`.

## Hệ Thống Audio & Video

- **Audio tiếng Hindi bản xứ miễn phí (`scripts/generate_audio.py`):**
  - Sử dụng `edge-tts` với 2 giọng Neural chuẩn Khari Boli miễn phí 100%: `hi-IN-SwaraNeural` (Nữ) và `hi-IN-MadhurNeural` (Nam).
  - Sinh sẵn 594+ tệp MP3 tĩnh (46 chữ cái, Nukta, phụ âm ghép, cặp âm tối thiểu, 96 câu mẫu 2 tốc độ 1.0x/0.75x, 20 hội thoại 2 người, 24 track Shadowing có khoảng nghỉ kèm `timestamps.json`, 120 từ vựng + câu ví dụ).
  - Tài liệu nghiên cứu chi tiết tại `docs/HINDI_AUDIO_RESEARCH.md`.
- **Video bài giảng Remotion (`src/remotion/LessonLectureVideo.tsx`):**
  - Toàn bộ 24 bài giảng phát trực tiếp qua `@remotion/player` với 4 phân đoạn chuẩn (Intro & Công thức → Phân tích cấu trúc → 4 câu Shadowing đồng bộ audio bản xứ → Thử thách cuối bài) cùng phụ đề WebVTT 3 lớp (`Devanagari`, `Phiên âm Latinh`, `Nghĩa tiếng Việt`).
  - Hỗ trợ render xuất MP4 1080p qua Remotion CLI:
    ```bash
    npm run render:video -- l1        # Render 1 bài
    npm run render:videos:phase1      # Render 4 bài Chặng 1
    npm run render:videos:all         # Render toàn bộ 24 bài
    ```

## Hệ Thống Bài Tập Tham Khảo Giáo Trình Kinh Điển

Hệ thống 120 bài tập (6 dạng tương tác) tham khảo từ *Teach Yourself Hindi* (Rupert Snell, SOAS), *Introduction to Hindi Grammar* (Usha R. Jain, UC Berkeley) và *A Door Into Hindi* (Afroz Taj). Xem chi tiết tại `docs/PEDAGOGY_EXERCISES.md`.

## Chạy cục bộ

```bash
npm install
npm run dev
```

Sinh lại toàn bộ Audio và phụ đề VTT (nếu cập nhật giáo trình):

```bash
npm run generate:subtitles
npm run generate:audio
```

