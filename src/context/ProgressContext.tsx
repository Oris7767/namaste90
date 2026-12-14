import React, { createContext, useCallback, useContext, useEffect, useMemo, useState } from "react";
import type { SrsState, UserProgressState } from "../types/curriculum";
import { reviewSrsCard } from "../lib/sm2";

const PROGRESS_KEY = "namaste90_progress_v1";
const SRS_KEY = "namaste90_srs_v1";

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
  toggleDay: (day: number) => void;
  markNextDayComplete: (minutesAdded?: number) => number;
  toggleLessonComplete: (lessonId: string) => void;
  toggleReadingComplete: (readingId: string) => void;
  toggleDrillComplete: (drillId: string) => void;
  recordCheckpointScore: (checkpointId: string, score: number, total: number, passPercent: number) => void;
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
  const [progress, setProgress] = useState<UserProgressState>(() => {
    try {
      const saved = localStorage.getItem(PROGRESS_KEY);
      if (saved) {
        return { ...DEFAULT_PROGRESS, ...JSON.parse(saved) };
      }
    } catch {
      // ignore corrupted local storage
    }
    return DEFAULT_PROGRESS;
  });

  const [srsMap, setSrsMap] = useState<Record<string, SrsState>>(() => {
    try {
      const saved = localStorage.getItem(SRS_KEY);
      if (saved) return JSON.parse(saved);
    } catch {
      // ignore
    }
    return {};
  });

  useEffect(() => {
    try {
      localStorage.setItem(PROGRESS_KEY, JSON.stringify(progress));
    } catch {
      // ignore quota error
    }
  }, [progress]);

  useEffect(() => {
    try {
      localStorage.setItem(SRS_KEY, JSON.stringify(srsMap));
    } catch {
      // ignore
    }
  }, [srsMap]);

  const toggleDay = useCallback((day: number) => {
    setProgress((prev) => {
      const exists = prev.completedDays.includes(day);
      const nextDays = exists
        ? prev.completedDays.filter((d) => d !== day)
        : [...prev.completedDays, day].sort((a, b) => a - b);
      return {
        ...prev,
        completedDays: nextDays,
        streakCount: computeStreak(nextDays),
        lastStudyDate: new Date().toISOString().slice(0, 10),
      };
    });
  }, []);

  const markNextDayComplete = useCallback((minutesAdded = 60) => {
    let addedDay = 1;
    setProgress((prev) => {
      const set = new Set(prev.completedDays);
      let next = 1;
      while (next <= 180 && set.has(next)) next++;
      if (next > 180) next = 180;
      addedDay = next;
      set.add(next);
      const nextDays = Array.from(set).sort((a, b) => a - b);
      return {
        ...prev,
        completedDays: nextDays,
        streakCount: computeStreak(nextDays),
        totalMinutesStudied: prev.totalMinutesStudied + minutesAdded,
        lastStudyDate: new Date().toISOString().slice(0, 10),
      };
    });
    return addedDay;
  }, []);

  const toggleLessonComplete = useCallback((lessonId: string) => {
    setProgress((prev) => {
      const exists = prev.completedLessons.includes(lessonId);
      const nextLessons = exists
        ? prev.completedLessons.filter((id) => id !== lessonId)
        : [...prev.completedLessons, lessonId];
      return { ...prev, completedLessons: nextLessons };
    });
  }, []);

  const toggleReadingComplete = useCallback((readingId: string) => {
    setProgress((prev) => {
      const list = prev.completedReadings ?? [];
      const exists = list.includes(readingId);
      const next = exists ? list.filter((id) => id !== readingId) : [...list, readingId];
      return { ...prev, completedReadings: next };
    });
  }, []);

  const toggleDrillComplete = useCallback((drillId: string) => {
    setProgress((prev) => {
      const list = prev.completedDrills ?? [];
      const exists = list.includes(drillId);
      const next = exists ? list.filter((id) => id !== drillId) : [...list, drillId];
      return { ...prev, completedDrills: next };
    });
  }, []);

  const recordCheckpointScore = useCallback(
    (checkpointId: string, score: number, total: number, passPercent: number) => {
      const pct = total > 0 ? Math.round((score / total) * 100) : 0;
      const passed = pct >= passPercent;
      setProgress((prev) => ({
        ...prev,
        checkpointScores: {
          ...(prev.checkpointScores ?? {}),
          [checkpointId]: {
            score,
            total,
            passed,
            date: new Date().toISOString().slice(0, 10),
          },
        },
      }));
    },
    []
  );

  const recordExerciseScore = useCallback((lessonId: string, correct: number, total: number) => {
    setProgress((prev) => ({
      ...prev,
      exerciseScores: {
        ...prev.exerciseScores,
        [lessonId]: { correct, total },
      },
    }));
  }, []);

  const setHideRomanization = useCallback((hide: boolean) => {
    setProgress((prev) => ({ ...prev, hideRomanization: hide }));
  }, []);

  const reviewVocab = useCallback((vocabId: string, quality: 1 | 2 | 3 | 4) => {
    setSrsMap((prev) => ({
      ...prev,
      [vocabId]: reviewSrsCard(prev[vocabId], vocabId, quality),
    }));
  }, []);

  const exportBackupJson = useCallback(() => {
    return JSON.stringify({ progress, srsMap, exportedAt: new Date().toISOString() }, null, 2);
  }, [progress, srsMap]);

  const importBackupJson = useCallback((raw: string) => {
    try {
      const parsed = JSON.parse(raw);
      if (parsed.progress && Array.isArray(parsed.progress.completedDays)) {
        setProgress({ ...DEFAULT_PROGRESS, ...parsed.progress });
      }
      if (parsed.srsMap && typeof parsed.srsMap === "object") {
        setSrsMap(parsed.srsMap);
      }
      return true;
    } catch {
      return false;
    }
  }, []);

  const resetAllProgress = useCallback(() => {
    setProgress(DEFAULT_PROGRESS);
    setSrsMap({});
  }, []);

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

