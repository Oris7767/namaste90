import type { SrsState } from "../types/curriculum";

/**
 * Standard Anki / SuperMemo SM-2 algorithm
 * Quality mapping:
 *  1 = Quên (Again — relearn in 1 min, resets repetitions)
 *  2 = Khó  (Hard — 1 day or 1.2x interval, slight ease drop)
 *  3 = Tốt  (Good — 1 -> 3 -> interval * EF)
 *  4 = Dễ   (Easy — 4/7 -> interval * EF * 1.3, ease boost)
 */
export function createInitialSrsState(vocabId: string): SrsState {
  return {
    vocabId,
    repetitions: 0,
    easeFactor: 2.5,
    intervalDays: 0,
    nextReviewAt: new Date(0).toISOString(),
  };
}

export function reviewSrsCard(
  prev: SrsState | undefined,
  vocabId: string,
  quality: 1 | 2 | 3 | 4,
  now = new Date()
): SrsState {
  const current = prev ?? createInitialSrsState(vocabId);
  let repetitions = current.repetitions;
  let easeFactor = current.easeFactor;
  let intervalDays = current.intervalDays;
  let nextDate: Date;

  if (quality === 1) {
    // Again: reset streak, review again in 1 minute
    repetitions = 0;
    intervalDays = 0;
    easeFactor = Math.max(1.3, Number((easeFactor - 0.2).toFixed(2)));
    nextDate = new Date(now.getTime() + 60 * 1000);
  } else {
    // Map UI 2,3,4 -> SM-2 q = 3,4,5
    const q = quality === 2 ? 3 : quality === 3 ? 4 : 5;
    easeFactor = Math.max(
      1.3,
      Number((easeFactor + (0.1 - (5 - q) * (0.08 + (5 - q) * 0.02))).toFixed(2))
    );

    if (quality === 2) {
      repetitions = Math.max(1, repetitions);
      intervalDays = current.intervalDays <= 1 ? 1 : Math.max(1, Math.round(current.intervalDays * 1.2));
    } else if (quality === 3) {
      repetitions += 1;
      if (repetitions === 1) intervalDays = 1;
      else if (repetitions === 2) intervalDays = 3;
      else intervalDays = Math.max(4, Math.round(current.intervalDays * easeFactor));
    } else {
      // Easy (4)
      repetitions += 1;
      if (repetitions === 1) intervalDays = 7;
      else intervalDays = Math.max(7, Math.round(current.intervalDays * easeFactor * 1.3));
    }

    nextDate = new Date(now.getTime() + intervalDays * 24 * 60 * 60 * 1000);
  }

  return {
    vocabId,
    repetitions,
    easeFactor,
    intervalDays,
    nextReviewAt: nextDate.toISOString(),
    lastQuality: quality,
  };
}

export function isCardDue(state: SrsState | undefined, now = new Date()): boolean {
  if (!state) return true;
  return new Date(state.nextReviewAt).getTime() <= now.getTime();
}

export function isCardMastered(state: SrsState | undefined): boolean {
  return Boolean(state && state.repetitions >= 2 && state.intervalDays >= 3);
}

export function previewIntervalLabel(
  prev: SrsState | undefined,
  vocabId: string,
  quality: 1 | 2 | 3 | 4
): string {
  if (quality === 1) return "1 phút";
  const next = reviewSrsCard(prev, vocabId, quality);
  return `${next.intervalDays} ngày`;
}

