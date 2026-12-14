let activeAudio: HTMLAudioElement | null = null;
let activeUrl: string | null = null;

export function stopGlobalAudio(): void {
  if (activeAudio) {
    activeAudio.pause();
    activeAudio.currentTime = 0;
    activeAudio = null;
    activeUrl = null;
  }
}

export function playAudioFile(
  url: string,
  options?: { playbackRate?: number; onEnd?: () => void; onError?: (err: string) => void }
): HTMLAudioElement {
  stopGlobalAudio();
  const audio = new Audio(url);
  audio.playbackRate = options?.playbackRate ?? 1.0;
  activeAudio = audio;
  activeUrl = url;

  audio.onended = () => {
    if (activeAudio === audio) {
      activeAudio = null;
      activeUrl = null;
    }
    options?.onEnd?.();
  };

  audio.onerror = () => {
    if (activeAudio === audio) {
      activeAudio = null;
      activeUrl = null;
    }
    options?.onError?.(`Không thể phát tệp âm thanh: ${url}`);
  };

  audio.play().catch((err) => {
    options?.onError?.(err instanceof Error ? err.message : "Trình duyệt chặn tự động phát âm thanh.");
  });

  return audio;
}

export function getActiveAudioUrl(): string | null {
  return activeUrl;
}

