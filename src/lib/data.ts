import curriculumRaw from "../../content/curriculum_24.json";
import devanagariRaw from "../../content/devanagari.json";
import vocabRaw from "../../content/vocab_core_1000.json";
import commRaw from "../../content/communication_scenarios.json";
import type {
  CommunicationScenario,
  DevanagariDataset,
  Lesson,
  VocabCard,
} from "../types/curriculum";

export const LESSONS: Lesson[] = curriculumRaw as Lesson[];
export const DEVANAGARI: DevanagariDataset = devanagariRaw as DevanagariDataset;
export const VOCAB_CARDS: VocabCard[] = vocabRaw as VocabCard[];
export const COMMUNICATION_SCENARIOS: CommunicationScenario[] =
  commRaw as CommunicationScenario[];

export const PHASES: {
  id: 1 | 2 | 3 | 4 | 5 | 6;
  roman: string;
  title: string;
  days: string;
  goal: string;
}[] = [
    {
      id: 1,
      roman: "I",
      title: "Chữ Devanagari & Ngữ âm học",
      days: "Ngày 1–14",
      goal: "Đọc viết chuẩn 13 nguyên âm, Matras, 33 phụ âm bật hơi/uốn lưỡi, quy tắc lược Schwa và Nukta.",
    },
    {
      id: 2,
      roman: "II",
      title: "Phụ âm ghép, SOV & Hệ danh từ",
      days: "Ngày 15–30",
      goal: "Giải mã phụ âm ghép, dựng câu chuẩn SOV, 3 bậc kính ngữ và giống – số danh/tính từ. Cắt phiên âm Latinh từ Ngày 21.",
    },
    {
      id: 3,
      roman: "III",
      title: "Thì Hiện tại, Cách xiên & Mệnh lệnh",
      days: "Ngày 31–45",
      goal: "Thành thạo Hiện tại đơn, Hiện tại tiếp diễn, biến đổi Cách xiên trước giới từ sau và giao tiếp mệnh lệnh lịch sự.",
    },
    {
      id: 4,
      roman: "IV",
      title: "Tương lai, Sở hữu & Chủ ngữ को",
      days: "Ngày 46–60",
      goal: "Chia thì Tương lai đơn, phân biệt 3 mẫu sở hữu, cấu trúc trải nghiệm với को và động từ khuyết thiếu.",
    },
    {
      id: 5,
      roman: "V",
      title: "Hệ Quá khứ, Tiểu từ ने & Động từ ghép",
      days: "Ngày 61–75",
      goal: "Chinh phục cửa ải Tác cách ने (chia động từ theo tân ngữ), quá khứ nội/ngoại động từ và sắc thái लेना/देना/जाना.",
    },
    {
      id: 6,
      roman: "VI",
      title: "Câu phức, Khẩu ngữ & Tốt nghiệp",
      days: "Ngày 76–90",
      goal: "Nối câu phức bằng cặp liên từ đối xứng, giao tiếp đời thường tự nhiên và hoàn thành bài nói tốt nghiệp 5 phút.",
    },
  ];

export function getLessonById(id: string): Lesson | undefined {
  return LESSONS.find((l) => l.id === id);
}

export function getScenarioById(id: string): CommunicationScenario | undefined {
  return COMMUNICATION_SCENARIOS.find((s) => s.id === id || s.slug === id);
}


