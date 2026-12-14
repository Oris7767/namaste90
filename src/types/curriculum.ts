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
  id: string; // "l1" .. "l24"
  phase: 1 | 2 | 3 | 4 | 5 | 6;
  number: number; // 1 .. 24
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
  phase: 1 | 2 | 3 | 4 | 5 | 6;
  category: string;
  hi: string;
  ro: string;
  vi: string;
  partOfSpeech: string;
  gender: "m" | "f" | null;
  takesNe?: boolean; // Rupert Snell glossary convention: N (always takes ने in perfective)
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

export interface UserProgressState {
  completedDays: number[]; // 1..90
  completedLessons: string[]; // "l1".."l24"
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


