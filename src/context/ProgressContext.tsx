import React, {
  createContext,
  useCallback,
  useContext,
  useEffect,
  useMemo,
  useRef,
  useState,
} from "react";
import type { SrsState, UserProgressState } from "../types/curriculum";
import { reviewSrsCard } from "../lib/sm2";
import { getTodayKey, isLocalStorageAvailable, writeJsonStorage } from "../lib/storage";

export const PROGRESS_KEY = "namaste90_progress_v1";
export const SRS_KEY = "namaste90_srs_v1";

const DEFAULT_PROGRESS: UserProgressState = {
  completedDays: [],
  completedLessons: [],
  completedReadings: [],
  completedDrills: [],
  checkpointScores: {},
  exerciseScores: {},
  hideRomanization: false,
  lastStudyDate: null,
  streakCount: 0,
  totalMinutesStudied: 0,
};

function sanitizeProgress(raw: unknown): UserProgressState {
  if (!raw || typeof raw !== "object") return DEFAULT_PROGRESS;
  const obj = raw as Partial<UserProgressState>;
  const completedDays = Array.isArray(obj.completedDays)
    ? Array.from(
        new Set(
          obj.completedDays
            .map(Number)
            .filter((n) => Number.isInteger(n) && n >= 1 && n <= 180)
        )
      ).sort((a, b) => a - b)
    : [];
  return {
    completedDays,
    completedLessons: Array.isArray(obj.completedLessons)
      ? obj.completedLessons.filter((v): v is string => typeof v === "string")
      : [],
    completedReadings: Array.isArray(obj.completedReadings)
      ? obj.completedReadings.filter((v): v is string => typeof v === "string")
      : [],
    completedDrills: Array.isArray(obj.completedDrills)
      ? obj.completedDrills.filter((v): v is string => typeof v === "string")
      : [],
    checkpointScores:
      obj.checkpointScores && typeof obj.checkpointScores === "object"
        ? obj.checkpointScores
        : {},
    exerciseScores:
      obj.exerciseScores && typeof obj.exerciseScores === "object" ? obj.exerciseScores : {},
    hideRomanization: Boolean(obj.hideRomanization),
    lastStudyDate: typeof obj.lastStudyDate === "string" ? obj.lastStudyDate : null,
    streakCount: computeStreak(completedDays),
    totalMinutesStudied:
      typeof obj.totalMinutesStudied === "number" && Number.isFinite(obj.totalMinutesStudied)
        ? obj.totalMinutesStudied
        : 0,
  };
}

function loadInitialProgress(): UserProgressState {
  try {
    const saved = window.localStorage.getItem(PROGRESS_KEY);
    if (!saved) return DEFAULT_PROGRESS;
    return sanitizeProgress(JSON.parse(saved));
  } catch {
    return DEFAULT_PROGRESS;
  }
}

function loadInitialSrs(): Record<string, SrsState> {
  try {
    const saved = window.localStorage.getItem(SRS_KEY);
    if (!saved) return {};
    const parsed = JSON.parse(saved);
    return parsed && typeof parsed === "object" ? (parsed as Record<string, SrsState>) : {};
  } catch {
    return {};
  }
}

function computeStreak(days: number[]): number {
  if (days.length === 0) return 0;
  const sorted = [...new Set(days)].sort((a, b) => a - b);
  let maxStreak = 1;
  let current = 1;
  for (let i = 1; i < sorted.length; i++) {
    if (sorted[i] === sorted[i - 1] + 1) {
      current += 1;
      if (current > maxStreak) maxStreak = current;
    } else {
      current = 1;
    }
  }
  return maxStreak;
}

interface ProgressContextValue {
  progress: UserProgressState;
  srsMap: Record<string, SrsState>;
  storageAvailable: boolean;
  toggleDay: (day: number) => void;
  markNextDayComplete: (minutesAdded?: number) => number;
  toggleLessonComplete: (lessonId: string) => void;
  toggleReadingComplete: (readingId: string) => void;
  toggleDrillComplete: (drillId: string) => void;
  recordCheckpointScore: (
    checkpointId: string,
    score: number,
    total: number,
    passPercent: number
  ) => void;
  recordExerciseScore: (lessonId: string, correct: number, total: number) => void;
  setHideRomanization: (hide: boolean) => void;
  reviewVocab: (vocabId: string, quality: 1 | 2 | 3 | 4) => void;
  exportBackupJson: () => string;
  importBackupJson: (raw: string) => boolean;
  resetAllProgress: () => void;
  currentDayNumber: number;
  isPastDay21: boolean;
}

const ProgressContext = createContext<ProgressContextValue | null>(null);

export const ProgressProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [storageAvailable] = useState<boolean>(() => isLocalStorageAvailable());
  const [progress, setProgress] = useState<UserProgressState>(() => loadInitialProgress());
  const [srsMap, setSrsMap] = useState<Record<string, SrsState>>(() => loadInitialSrs());

  const progressRef = useRef(progress);
  progressRef.current = progress;

  const srsRef = useRef(srsMap);
  srsRef.current = srsMap;

  // Synchronous state + localStorage update so even an immediate reload never loses data
  const updateProgress = useCallback(
    (updater: (prev: UserProgressState) => UserProgressState): UserProgressState => {
      const next = updater(progressRef.current);
      progressRef.current = next;
      writeJsonStorage(PROGRESS_KEY, next);
      setProgress(next);
      return next;
    },
    []
  );

  const updateSrs = useCallback(
    (
      updater: (prev: Record<string, SrsState>) => Record<string, SrsState>
    ): Record<string, SrsState> => {
      const next = updater(srsRef.current);
      srsRef.current = next;
      writeJsonStorage(SRS_KEY, next);
      setSrsMap(next);
      return next;
    },
    []
  );

  // Keep multiple browser tabs synchronized automatically
  useEffect(() => {
    const onStorage = (e: StorageEvent) => {
      if (e.key === PROGRESS_KEY && e.newValue) {
        try {
          const next = sanitizeProgress(JSON.parse(e.newValue));
          progressRef.current = next;
          setProgress(next);
        } catch {
          // ignore
        }
      } else if (e.key === SRS_KEY && e.newValue) {
        try {
          const parsed = JSON.parse(e.newValue);
          if (parsed && typeof parsed === "object") {
            srsRef.current = parsed as Record<string, SrsState>;
            setSrsMap(parsed as Record<string, SrsState>);
          }
        } catch {
          // ignore
        }
      }
    };
    window.addEventListener("storage", onStorage);
    return () => window.removeEventListener("storage", onStorage);
  }, []);

  const toggleDay = useCallback(
    (day: number) => {
      updateProgress((prev) => {
        const exists = prev.completedDays.includes(day);
        const nextDays = exists
          ? prev.completedDays.filter((d) => d !== day)
          : [...prev.completedDays, day].sort((a, b) => a - b);
        return {
          ...prev,
          completedDays: nextDays,
          streakCount: computeStreak(nextDays),
          lastStudyDate: getTodayKey(),
        };
      });
    },
    [updateProgress]
  );

  const markNextDayComplete = useCallback(
    (minutesAdded = 60) => {
      const set = new Set(progressRef.current.completedDays);
      let nextDay = 1;
      while (nextDay <= 180 && set.has(nextDay)) nextDay++;
      if (nextDay > 180) nextDay = 180;

      updateProgress((prev) => {
        const updatedSet = new Set(prev.completedDays);
        updatedSet.add(nextDay);
        const nextDays = Array.from(updatedSet).sort((a, b) => a - b);
        return {
          ...prev,
          completedDays: nextDays,
          streakCount: computeStreak(nextDays),
          totalMinutesStudied: prev.totalMinutesStudied + minutesAdded,
          lastStudyDate: getTodayKey(),
        };
      });

      return nextDay;
    },
    [updateProgress]
  );

  const toggleLessonComplete = useCallback(
    (lessonId: string) => {
      updateProgress((prev) => {
        const exists = prev.completedLessons.includes(lessonId);
        const nextLessons = exists
          ? prev.completedLessons.filter((id) => id !== lessonId)
          : [...prev.completedLessons, lessonId];
        return { ...prev, completedLessons: nextLessons, lastStudyDate: getTodayKey() };
      });
    },
    [updateProgress]
  );

  const toggleReadingComplete = useCallback(
    (readingId: string) => {
      updateProgress((prev) => {
        const list = prev.completedReadings ?? [];
        const exists = list.includes(readingId);
        const next = exists ? list.filter((id) => id !== readingId) : [...list, readingId];
        return { ...prev, completedReadings: next, lastStudyDate: getTodayKey() };
      });
    },
    [updateProgress]
  );

  const toggleDrillComplete = useCallback(
    (drillId: string) => {
      updateProgress((prev) => {
        const list = prev.completedDrills ?? [];
        const exists = list.includes(drillId);
        const next = exists ? list.filter((id) => id !== drillId) : [...list, drillId];
        return { ...prev, completedDrills: next, lastStudyDate: getTodayKey() };
      });
    },
    [updateProgress]
  );

  const recordCheckpointScore = useCallback(
    (checkpointId: string, score: number, total: number, passPercent: number) => {
      const pct = total > 0 ? Math.round((score / total) * 100) : 0;
      const passed = pct >= passPercent;
      updateProgress((prev) => ({
        ...prev,
        lastStudyDate: getTodayKey(),
        checkpointScores: {
          ...(prev.checkpointScores ?? {}),
          [checkpointId]: {
            score,
            total,
            passed,
            date: getTodayKey(),
          },
        },
      }));
    },
    [updateProgress]
  );

  const recordExerciseScore = useCallback(
    (lessonId: string, correct: number, total: number) => {
      updateProgress((prev) => {
        const existing = prev.exerciseScores[lessonId];
        if (existing && existing.correct === correct && existing.total === total) {
          return prev;
        }
        return {
          ...prev,
          lastStudyDate: getTodayKey(),
          exerciseScores: {
            ...prev.exerciseScores,
            [lessonId]: { correct, total },
          },
        };
      });
    },
    [updateProgress]
  );

  const setHideRomanization = useCallback(
    (hide: boolean) => {
      updateProgress((prev) => ({ ...prev, hideRomanization: hide }));
    },
    [updateProgress]
  );

  const reviewVocab = useCallback(
    (vocabId: string, quality: 1 | 2 | 3 | 4) => {
      updateSrs((prev) => ({
        ...prev,
        [vocabId]: reviewSrsCard(prev[vocabId], vocabId, quality),
      }));
    },
    [updateSrs]
  );

  const exportBackupJson = useCallback(() => {
    return JSON.stringify(
      {
        progress: progressRef.current,
        srsMap: srsRef.current,
        exportedAt: new Date().toISOString(),
      },
      null,
      2
    );
  }, []);

  const importBackupJson = useCallback(
    (raw: string) => {
      try {
        const parsed = JSON.parse(raw);
        if (parsed.progress && Array.isArray(parsed.progress.completedDays)) {
          updateProgress(() => sanitizeProgress(parsed.progress));
        }
        if (parsed.srsMap && typeof parsed.srsMap === "object") {
          updateSrs(() => parsed.srsMap as Record<string, SrsState>);
        }
        return true;
      } catch {
        return false;
      }
    },
    [updateProgress, updateSrs]
  );

  const resetAllProgress = useCallback(() => {
    updateProgress(() => DEFAULT_PROGRESS);
    updateSrs(() => ({}));
  }, [updateProgress, updateSrs]);

  const currentDayNumber = useMemo(() => {
    if (progress.completedDays.length === 0) return 1;
    const maxDay = Math.max(...progress.completedDays);
    return Math.min(180, maxDay + 1);
  }, [progress.completedDays]);

  const isPastDay21 = progress.completedDays.length >= 21 || currentDayNumber >= 21;

  const value = useMemo<ProgressContextValue>(
    () => ({
      progress,
      srsMap,
      storageAvailable,
      toggleDay,
      markNextDayComplete,
      toggleLessonComplete,
      toggleReadingComplete,
      toggleDrillComplete,
      recordCheckpointScore,
      recordExerciseScore,
      setHideRomanization,
      reviewVocab,
      exportBackupJson,
      importBackupJson,
      resetAllProgress,
      currentDayNumber,
      isPastDay21,
    }),
    [
      progress,
      srsMap,
      storageAvailable,
      toggleDay,
      markNextDayComplete,
      toggleLessonComplete,
      toggleReadingComplete,
      toggleDrillComplete,
      recordCheckpointScore,
      recordExerciseScore,
      setHideRomanization,
      reviewVocab,
      exportBackupJson,
      importBackupJson,
      resetAllProgress,
      currentDayNumber,
      isPastDay21,
    ]
  );

  return <ProgressContext.Provider value={value}>{children}</ProgressContext.Provider>;
};

export function useProgress(): ProgressContextValue {
  const ctx = useContext(ProgressContext);
  if (!ctx) throw new Error("useProgress must be used within ProgressProvider");
  return ctx;
}
