/**
 * Safe browser localStorage helpers with availability detection.
 */

export function isLocalStorageAvailable(): boolean {
  try {
    const testKey = "__namaste90_storage_test__";
    window.localStorage.setItem(testKey, "1");
    const ok = window.localStorage.getItem(testKey) === "1";
    window.localStorage.removeItem(testKey);
    return ok;
  } catch {
    return false;
  }
}

export function readJsonStorage<T>(key: string, fallback: T): T {
  try {
    const raw = window.localStorage.getItem(key);
    if (raw === null) return fallback;
    return JSON.parse(raw) as T;
  } catch {
    return fallback;
  }
}

export function writeJsonStorage<T>(key: string, value: T): boolean {
  try {
    window.localStorage.setItem(key, JSON.stringify(value));
    return true;
  } catch {
    return false;
  }
}

export function getTodayKey(): string {
  const now = new Date();
  const y = now.getFullYear();
  const m = String(now.getMonth() + 1).padStart(2, "0");
  const d = String(now.getDate()).padStart(2, "0");
  return `${y}-${m}-${d}`;
}

