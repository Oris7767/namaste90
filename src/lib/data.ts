import curriculumRaw from "../../content/curriculum_24.json";
import curriculumTrack2Raw from "../../content/curriculum_track2.json";
import devanagariRaw from "../../content/devanagari.json";
import vocabRaw from "../../content/vocab_core_1000.json";
import commRaw from "../../content/communication_scenarios.json";
import dailyPlan180Raw from "../../content/daily_plan_180.json";
import readingsRaw from "../../content/readings.json";
import numbersTimeRaw from "../../content/numbers_time.json";
import fsiDrillsRaw from "../../content/fsi_drills.json";
import checkpointsRaw from "../../content/checkpoints.json";
import type {
  CheckpointExam,
  CommunicationScenario,
  DailyPlanItem,
  DevanagariDataset,
  FsiDrillUnit,
  Lesson,
  NumbersTimeDataset,
  PhaseNumber,
  ReadingPassage,
  VocabCard,
} from "../types/curriculum";

export const LESSONS: Lesson[] = [
  ...(curriculumRaw as Lesson[]),
  ...(curriculumTrack2Raw as Lesson[]),
];
export const DEVANAGARI: DevanagariDataset = devanagariRaw as DevanagariDataset;
export const VOCAB_CARDS: VocabCard[] = vocabRaw as VocabCard[];
export const COMMUNICATION_SCENARIOS: CommunicationScenario[] =
  commRaw as CommunicationScenario[];
export const DAILY_PLAN_180: DailyPlanItem[] = dailyPlan180Raw as DailyPlanItem[];
export const DAILY_PLAN_90: DailyPlanItem[] = DAILY_PLAN_180;
export const READINGS: ReadingPassage[] = readingsRaw as ReadingPassage[];
export const NUMBERS_TIME: NumbersTimeDataset = numbersTimeRaw as NumbersTimeDataset;
export const FSI_DRILLS: FsiDrillUnit[] = fsiDrillsRaw as FsiDrillUnit[];
export const CHECKPOINTS: CheckpointExam[] = checkpointsRaw as CheckpointExam[];

export const PHASES: {
  id: PhaseNumber;
  track: 1 | 2;
  roman: string;
  title: string;
  days: string;
  goal: string;
}[] = [
    {
      id: 1,
      track: 1,
      roman: "I",
      title: "Chữ Devanagari & Ngữ âm học",
      days: "Ngày 1–15",
      goal: "Đọc viết chuẩn 13 nguyên âm, Matras, 33 phụ âm bật hơi/uốn lưỡi, quy tắc lược Schwa, Nukta và vượt Bài thi Chặng I.",
    },
    {
      id: 2,
      track: 1,
      roman: "II",
      title: "Phụ âm ghép, SOV & Hệ danh từ",
      days: "Ngày 16–30",
      goal: "Giải mã phụ âm ghép, dựng câu chuẩn SOV, 3 bậc kính ngữ, giống–số danh/tính từ, 2 bài đọc A0+ và cắt phiên âm từ Ngày 21.",
    },
    {
      id: 3,
      track: 1,
      roman: "III",
      title: "Thì Hiện tại, Cách xiên, Mệnh lệnh & Đồng hồ",
      days: "Ngày 31–45",
      goal: "Thành thạo Hiện tại đơn/tiếp diễn, trạng thái tĩnh, Cách xiên số ít/nhiều, 4 mệnh lệnh bất quy tắc và xem giờ Ấn Độ.",
    },
    {
      id: 4,
      track: 1,
      roman: "IV",
      title: "Tương lai, Sở hữu, Chủ ngữ को & Số đếm 1–100",
      days: "Ngày 46–60",
      goal: "Chia Tương lai đơn, phân biệt 3 mẫu sở hữu + अपना, trải nghiệm को, bộ ba cưỡng bức, lễ hội Diwali và số đếm 0–100.",
    },
    {
      id: 5,
      track: 1,
      roman: "V",
      title: "Hệ Quá khứ, Tiểu từ ने & Động từ ghép",
      days: "Ngày 61–75",
      goal: "Chinh phục cửa ải Tác cách ने (chia động từ theo tân ngữ + luật khóa को), quá khứ nội/ngoại và sắc thái लेना/देना/जाना/चुकना.",
    },
    {
      id: 6,
      track: 1,
      roman: "VI",
      title: "Câu phức, Truyền thuyết Shakuntala & Tổng kết Tập I",
      days: "Ngày 76–90",
      goal: "Nối câu phức bằng cặp đối xứng J-Series, hậu tố -वाला, sắc thái Hindi–Urdu, bài đọc Shakuntala và bài nói A2 5 phút.",
    },
    {
      id: 7,
      track: 2,
      roman: "VII",
      title: "Bất định, Thức Giả định & Nghi thức Bậc cao",
      days: "Ngày 91–105",
      goal: "Làm chủ कोई/किसी/कुछ, Thức Giả định (संभावनार्थ), mệnh lệnh -इयेगा, कहना, cảm giác लगना cùng bài đọc सेठ जी का नौकर & Agra.",
    },
    {
      id: 8,
      track: 2,
      roman: "VIII",
      title: "Thì Phỏng đoán, 4 thì Hoàn thành & Giới từ Phức",
      days: "Ngày 106–120",
      goal: "Vận dụng Thì Phỏng đoán (होगा), 4 thì Hoàn thành & ngoại lệ 0-ने, 20 giới từ phức B1, बिना + phân từ quá khứ và bài đọc Haridwar.",
    },
    {
      id: 9,
      track: 2,
      roman: "IX",
      title: "Phân từ, Động từ Sắc thái & Nội/Ngoại động",
      days: "Ngày 121–135",
      goal: "Phân biệt phân từ hiện tại (-ते हुए), quá khứ trạng thái (बैठा हुआ), sắc thái उठना/पड़ना/बैठना/डालना, cặp nội–ngoại và truyện भूत और महाभूत, Jaipur.",
    },
    {
      id: 10,
      track: 2,
      roman: "X",
      title: "Sai khiến 2 tầng (-आना / -वाना), वाला & होना",
      days: "Ngày 136–150",
      goal: "Chinh phục động từ sai khiến trực tiếp & gián tiếp (-वाना + से), trợ động từ sắp sửa (-नेवाला), khung से/हुए, होना tĩnh–động và Fatehpur Sikri.",
    },
    {
      id: 11,
      track: 2,
      roman: "XI",
      title: "Quan hệ, Thể Bị động, Bất lực & Thể Tái diễn",
      days: "Ngày 151–165",
      goal: "Nắm trọn जो/जिस/जिन्होंने, Thể Bị động (कर्मवाच्य), cấu trúc bất lực thể chất (मुझसे नहीं...), tái diễn जाया करना, liên tục -ता रहना và Lucknow–Eid.",
    },
    {
      id: 12,
      track: 2,
      roman: "XII",
      title: "Cho phép, Đa nghĩa लगना, Giả định Không có thật & B1",
      days: "Ngày 166–180",
      goal: "Thành thạo -ने देना/-ने लगना, 5 nghĩa của लगना, điều kiện không có thật (अगर पढ़ता), Ma trận 17 dạng động từ, bản tin Akashvani & Kỳ thi Tốt nghiệp B1.",
    },
  ];

// Future-proof Track II (Days 91-180) Academic Preview (based on UT Austin Part 2 §40-§65 & FSI Lesson 41-51)
export const ROADMAP_180_PREVIEW: {
  roman: string;
  days: string;
  title: string;
  grammar: string;
  readings: string;
}[] = [
    {
      roman: "VII",
      days: "Ngày 91–105",
      title: "Thức Giả định (Subjunctive) & Lịch sự bậc cao",
      grammar: "Thức giả định (चाहे, शायद, ताकि), mẫu lời khuyên trang trọng và FSI Lesson 41.",
      readings: "सेठ जी का नौकर (Người hầu của ông chủ giàu — UT Austin Part 2)",
    },
    {
      roman: "VIII",
      days: "Ngày 106–120",
      title: "Động từ Sai khiến (Causatives -आना / -वाना)",
      grammar: "Hệ thống bộ ba nội động – ngoại động – sai khiến (बनना / बनाना / बनवाना) & FSI Lesson 49.",
      readings: "ताजमहल और आगरा की सैर (Hành trình Agra & Taj Mahal)",
    },
    {
      roman: "IX",
      days: "Ngày 121–135",
      title: "Thể Bị động (Passive) & Khả năng bất lực",
      grammar: "Cấu trúc V-quá khứ + जाना (बोला जाता है), mẫu bất lực 'मुझसे नहीं चला जाता' & FSI Lesson 50.",
      readings: "जयपुर और लखनऊ की संस्कृति (Văn hóa Jaipur & Lucknow)",
    },
    {
      roman: "X",
      days: "Ngày 136–150",
      title: "Phân từ Hiện tại & Quá khứ (Participles)",
      grammar: "Cấu trúc 'करते हुए', 'बैठे हुए', mệnh đề rút gọn và FSI Lesson 51.",
      readings: "भूत और महाभूत (Truyện dân gian Hồn ma & Đại ma — UT Austin Part 2)",
    },
    {
      roman: "XI",
      days: "Ngày 151–165",
      title: "Giả định Quá khứ (Presumptive & Hypothetical)",
      grammar: "Thì phỏng đoán với होगा/होगी, điều kiện không có thật 'अगर आता तो मिलता' & FSI Lesson 47–48.",
      readings: "प्रेमचंद की लघु कथा (Truyện ngắn lược biên của đại văn hào Premchand)",
    },
    {
      roman: "XII",
      days: "Ngày 166–180",
      title: "Báo chí Hindi, Diễn thuyết & Đánh giá B1",
      grammar: "Văn phong báo chí Sanskrit hóa (तत्सम), phản biện xã hội và Kỳ thi B1 (1.000+ từ vựng).",
      readings: "समाचार-पत्र एवं निबंध (Báo chí đương đại & Bài luận 10 phút)",
    },
  ];

export function getLessonById(id: string): Lesson | undefined {
  return LESSONS.find((l) => l.id === id);
}

export function getScenarioById(id: string): CommunicationScenario | undefined {
  return COMMUNICATION_SCENARIOS.find((s) => s.id === id || s.slug === id);
}

export function getReadingById(id: string): ReadingPassage | undefined {
  return READINGS.find((r) => r.id === id || r.slug === id);
}
