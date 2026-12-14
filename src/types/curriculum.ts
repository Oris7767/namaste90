export type PhaseNumber = 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12;

export type ExerciseType =
  | "mcq"
  | "fill"
  | "dictation"
  | "scramble"
  | "transform"
  | "minimal_pair";

export interface ExerciseItem {
  id: string;
  type: ExerciseType;
  pedagogySource?: string; // e.g., "Rupert Snell — Transformation Drill", "Usha Jain — Agreement Drill"
  prompt: string;
  sourceSentence?: string; // For transformation drills (e.g. Singular -> Plural, Tum -> Ap)
  sourceRoman?: string;
  audioUrl?: string;
  audioPairUrls?: [string, string]; // For minimal_pair listening exercises
  options?: string[];
  tokens?: string[];
  correctAnswer: string | number;
  acceptedAnswers?: string[]; // Flexible accepted text answers for fill / transform / dictation
  explanation: string;
}

export interface LessonExample {
  id: string;
  hi: string;
  ro: string;
  vi: string;
  gloss?: string; // Word-by-word morphological gloss for academic clarity
  audioNormalUrl: string;
  audioSlowUrl: string;
}

export interface DialogueLine {
  id: string;
  speaker: string;
  voice: "female" | "male";
  hi: string;
  ro: string;
  vi: string;
  audioUrl: string;
}

export interface VideoBreakdownStep {
  label: string;
  devanagari: string;
  roman: string;
  note: string;
}

export interface Lesson {
  id: string; // "l1" .. "l48"
  phase: PhaseNumber;
  track?: 1 | 2;
  number: number; // 1 .. 48
  dayRange: string; // "Ngày 1–4"
  title: string;
  hindiTitle: string;
  summary: string;
  formula: string;
  textbookRef: string; // Cross-reference to Rupert Snell / Usha Jain units
  video: {
    url: string; // "/media/video/l1.mp4" or YouTube ID
    provider: "remotion" | "local" | "youtube";
    youtubeId?: string;
    durationSec: number;
    subtitles: {
      devanagariVtt: string;
      romanVtt: string;
      vietnameseVtt: string;
    };
    breakdown: VideoBreakdownStep[];
    challenge: {
      prompt: string;
      answerHi: string;
      answerRo: string;
      answerVi: string;
    };
  };
  shadowingAudio: {
    url: string;
    timestampsUrl: string;
  };
  dialogue?: {
    title: string;
    context: string;
    fullAudioUrl: string;
    lines: DialogueLine[];
  };
  concepts: { heading: string; body: string }[];
  culturalNote?: string;
  vietnameseContrast?: string;
  patternDrill?: {
    title: string;
    patternHi: string;
    patternVi: string;
    source: string;
    slots: {
      id: string;
      hi: string;
      ro: string;
      vi: string;
      audioUrl: string;
    }[];
  };
  examples: LessonExample[];
  exercises: ExerciseItem[];
}

export interface DevanagariVowel {
  id: string;
  char: string;
  matra: string;
  withKa: string;
  roman: string;
  ipa: string;
  viHint: string;
  length: "short" | "long" | "diphthong" | "nasal" | "visarga";
  exampleWord: string;
  exampleRoman: string;
  exampleVi: string;
  audioUrl: string;
  strokeNotes: string;
}

export interface DevanagariConsonant {
  id: string;
  char: string;
  roman: string;
  ipa: string;
  group:
    | "velar"
    | "palatal"
    | "retroflex"
    | "dental"
    | "labial"
    | "semivowel"
    | "sibilant";
  groupVi: string;
  aspirated: boolean;
  voiced: boolean;
  retroflex: boolean;
  nasal: boolean;
  viHint: string;
  exampleWord: string;
  exampleRoman: string;
  exampleVi: string;
  audioUrl: string;
  strokeNotes: string;
}

export interface MinimalPairItem {
  id: string;
  category: "aspiration" | "retroflex" | "vowel_length" | "gemination" | "nukta";
  categoryVi: string;
  a: { hi: string; ro: string; vi: string; audioUrl: string };
  b: { hi: string; ro: string; vi: string; audioUrl: string };
  note: string;
}

export interface ConjunctItem {
  id: string;
  formula: string;
  result: string;
  roman: string;
  exampleHi: string;
  exampleRo: string;
  exampleVi: string;
  audioUrl: string;
}

export interface DevanagariDataset {
  vowels: DevanagariVowel[];
  consonants: DevanagariConsonant[];
  nukta: {
    id: string;
    base: string;
    dotted: string;
    roman: string;
    ipa: string;
    origin: string;
    exampleHi: string;
    exampleRo: string;
    exampleVi: string;
    audioUrl: string;
  }[];
  conjuncts: ConjunctItem[];
  minimalPairs: MinimalPairItem[];
}

export interface VocabCard {
  id: string;
  phase: PhaseNumber;
  category: string;
  hi: string;
  ro: string;
  vi: string;
  partOfSpeech: string;
  gender: "m" | "f" | null;
  takesNe?: boolean; // Rupert Snell / UT Austin glossary convention: [N] (takes ने in perfective)
  takesKo?: boolean; // UT Austin glossary convention: [K] (dative-subject को predicate)
  isIntransitive?: boolean; // UT Austin glossary convention: [I] (intransitive verb, no ने)
  urduVariant?: string; // Stylistic Perso-Arabic / Urdu synonym (e.g. किताब / वक़्त)
  hindiVariant?: string; // Stylistic Sanskrit / Pure Hindi synonym (e.g. पुस्तक / समय)
  audioUrl: string;
  exampleHi: string;
  exampleRo: string;
  exampleVi: string;
  exampleAudioUrl: string;
}

export interface SrsState {
  vocabId: string;
  repetitions: number;
  easeFactor: number; // default 2.5
  intervalDays: number;
  nextReviewAt: string; // ISO timestamp
  lastQuality?: 1 | 2 | 3 | 4;
}

export interface ShadowingTimestamp {
  index: number;
  exampleId: string;
  hi: string;
  ro: string;
  vi: string;
  phase: "slow" | "pause_slow" | "normal" | "pause_normal";
  startSec: number;
  endSec: number;
}

export interface CheckpointRecord {
  score: number;
  total: number;
  passed: boolean;
  date: string;
}

export interface UserProgressState {
  completedDays: number[]; // 1..180
  completedLessons: string[]; // "l1".."l48"
  completedReadings: string[]; // "r1".."r16"
  completedDrills: string[]; // "fsi1".."fsi20"
  checkpointScores: Record<string, CheckpointRecord>; // "cp1".."cp12"
  exerciseScores: Record<string, { correct: number; total: number }>;
  hideRomanization: boolean;
  lastStudyDate: string | null;
  streakCount: number;
  totalMinutesStudied: number;
}

export interface CommunicationPhrase {
  id: string;
  hi: string;
  ro: string;
  vi: string;
  contextNote: string;
  audioNormalUrl: string;
  audioSlowUrl: string;
}

export interface CommunicationScenario {
  id: string; // e.g. "comm_daily"
  number: number; // 1..8
  slug: string;
  title: string;
  hindiTitle: string;
  level: string;
  summary: string;
  culturalNote: string;
  keyVocab: { hi: string; ro: string; vi: string; gender?: "m" | "f" | null }[];
  video: {
    url: string;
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
  phrases: CommunicationPhrase[];
  dialogue: {
    title: string;
    setting: string;
    fullAudioUrl: string;
    lines: DialogueLine[];
  };
  quiz: {
    id: string;
    prompt: string;
    audioUrl: string;
    options: string[];
    correctAnswer: number;
    explanation: string;
  }[];
}

export interface DailyPlanTask {
  minutes: number;
  label: string;
  linkTo: string;
}

export interface DailyPlanItem {
  day: number; // 1..180
  phase: PhaseNumber;
  week: number; // 1..26
  title: string;
  type: "lesson" | "reading" | "communication" | "drill" | "review" | "checkpoint";
  focusSummary: string;
  lessonId?: string;
  readingId?: string;
  scenarioSlug?: string;
  drillId?: string;
  checkpointId?: string;
  vocabBatch: [number, number]; // 1-based inclusive range in VOCAB_CARDS
  tasks: DailyPlanTask[];
}

export interface ReadingParagraph {
  id: string;
  hi: string;
  ro: string;
  vi: string;
  audioUrl: string;
}

export interface ReadingGlossaryItem {
  hi: string;
  ro: string;
  vi: string;
  tag: string; // e.g., "danh từ [m.]", "động từ [N]", "thành ngữ"
  note?: string;
}

export interface ReadingQuestion {
  id: string;
  prompt: string;
  options: string[];
  correctAnswer: number;
  explanation: string;
}

export interface ReadingPassage {
  id: string; // "r1".."r16"
  number: number;
  slug: string;
  level: string; // "A0+", "A1", "A1+", "A1+/A2", "A2", "A2+", "B1"
  phase: PhaseNumber;
  track?: 1 | 2;
  title: string;
  hindiTitle: string;
  source: string;
  summary: string;
  culturalNote: string;
  fullAudioUrl: string;
  paragraphs: ReadingParagraph[];
  glossary: ReadingGlossaryItem[];
  questions: ReadingQuestion[];
  video: {
    url: string;
    durationSec: number;
    subtitles: {
      devanagariVtt: string;
      romanVtt: string;
      vietnameseVtt: string;
    };
  };
}

export interface HindiNumberItem {
  value: number; // 0..100
  devanagariDigit: string;
  hi: string;
  ro: string;
  vi: string;
  patternNote?: string;
  audioUrl: string;
}

export interface BigNumberItem {
  id: string;
  valueLabel: string;
  devanagariDigit: string;
  hi: string;
  ro: string;
  vi: string;
  exampleHi: string;
  exampleVi: string;
  audioUrl: string;
}

export interface FractionItem {
  id: string;
  fractionLabel: string;
  hi: string;
  ro: string;
  vi: string;
  rule: string;
  exampleHi: string;
  exampleRo: string;
  exampleVi: string;
  audioUrl: string;
}

export interface ClockExampleItem {
  id: string;
  hour: number; // 1..12
  minute: number; // 0..59
  timeLabel: string; // e.g. "01:30"
  hi: string;
  ro: string;
  vi: string;
  ruleNote: string;
  audioUrl: string;
}

export interface DayPartItem {
  id: string;
  hi: string;
  ro: string;
  vi: string;
  postpositionRule: string;
  exampleHi: string;
  exampleVi: string;
  audioUrl: string;
}

export interface NumbersTimeDataset {
  numbers: HindiNumberItem[];
  bigNumbers: BigNumberItem[];
  fractions: FractionItem[];
  clockExamples: ClockExampleItem[];
  dayParts: DayPartItem[];
}

export interface FsiDrillUnit {
  id: string; // "fsi1".."fsi20"
  number: number;
  phase: PhaseNumber;
  fsiLessonRef: string;
  title: string;
  hindiTitle: string;
  grammarFocus: string;
  backwardsBuildup: {
    id: string;
    step: number;
    hi: string;
    ro: string;
    vi: string;
    audioUrl: string;
  }[];
  mPhasePatterns: {
    id: string;
    hi: string;
    ro: string;
    vi: string;
    slotHighlight: string;
    audioUrl: string;
  }[];
  cPhaseDialogue: {
    id: string;
    speaker: string;
    voice: "female" | "male";
    hi: string;
    ro: string;
    vi: string;
    audioUrl: string;
  }[];
}

export interface CheckpointQuestion {
  id: string;
  category: "listening" | "script" | "grammar" | "reading" | "numbers";
  prompt: string;
  hindiContext?: string;
  audioUrl?: string;
  options: string[];
  correctAnswer: number;
  explanation: string;
}

export interface CheckpointExam {
  id: string; // "cp1".."cp12"
  phase: PhaseNumber;
  day: number; // 15, 30, 45, 60, 75, 90, 105, 120, 135, 150, 165, 180
  title: string;
  hindiTitle: string;
  passScorePercent: number;
  scopeSummary: string;
  questions: CheckpointQuestion[];
}



