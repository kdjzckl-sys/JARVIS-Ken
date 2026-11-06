/** Type surface for `deckStore.mjs`: the single writer for the playground deck + weak spots. */

export type DeckCard = {
  id: string;
  track: string;
  skill: string;
  q: string;
  a: string;
  due: string; // ET YYYY-MM-DD
  reps: number;
  misses: number;
  ease: number;
  added?: string;
  [extra: string]: unknown;
};

export const EASE_DEFAULT: number;
export const EASE_MIN: number;
export const EASE_MAX: number;
export const LOCK_STALE_MS: number;

export function applyGrade<T extends Partial<DeckCard>>(card: T, correct: boolean, today: string): T;
export function parseDeck(text: string): Array<{ card: DeckCard; raw?: undefined } | { raw: string; card?: undefined }>;
export function atomicWrite(file: string, text: string): Promise<void>;
export function withLock<T>(file: string, fn: () => Promise<T>): Promise<T>;
/** Test seam only. */
export function __setOpenLock(fn?: (p: string) => Promise<{ writeFile(s: string): Promise<void>; close(): Promise<void> }>): void;
export function mutateDeck<T>(dir: string, fn: (cards: DeckCard[]) => T | Promise<T>): Promise<T>;
export function readCards(dir: string): Promise<DeckCard[]>;
export function recordResult(
  dir: string,
  input: { id: string; track: string; skill: string; q: string; a?: string; correct: boolean; today: string },
): Promise<DeckCard>;
export function upsertWeakSpot(
  dir: string,
  topic: string,
  gap: string,
  today: string,
): Promise<{ topic: string; gap: string; count: number } | null>;
