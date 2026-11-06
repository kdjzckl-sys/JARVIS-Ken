/** Type surface for `stDesk.mjs`: the S&T Interview Desk core (bank, topics, parsing). */
import type { DeckCard } from "./deckStore.mjs";

export type Topic = {
  key: string;
  name: string;
  desk: string;
  group: "desk" | "basics" | "fit";
  strong?: RegExp;
  concepts: string[];
  re: RegExp;
  prereqs: string[];
};
export const GROUPS: { key: "desk" | "basics" | "fit"; name: string }[];
export function cleanSubject(s: unknown): string;
export function relatedQuestions<T extends { q: string; rank: number; topic: string }>(items: T[], subject: string, n?: number): T[];
export const CATEGORY_TOPIC: Record<string, string>;
export const DESK_TOPIC: Record<string, string>;
export type BankItem = {
  id: string;
  q: string;
  desk: string;
  category: string;
  rank: number;
  concepts: string[];
  sources: number;
  reported: number;
  urls: string[];
  topic: string;
};

export const TRACK: string;
export const PASS_SCORE: number;
export const BANK_REL: string;
export const TOPICS: Topic[];
export const TOPIC_KEYS: string[];
export const GENERAL: string;
export const CATEGORIES: string[];
export const DESKS: string[];

export function isQid(s: unknown): s is string;
export function qid(text: string): string;
export function topicOf(question: string, concepts?: string[], category?: string, desk?: string): string;
export function normalizeBank(raw: unknown): BankItem[];
export function loadBank(root: string): Promise<BankItem[]>;
export function filterBank(items: BankItem[], f?: { category?: string; desk?: string; topic?: string }): BankItem[];
export function pickQuestion<T extends { id: string; rank: number }>(
  items: T[],
  opts?: { exclude?: Set<string> | string[]; rng?: () => number },
): T | null;
export function realQuestionsFor<T extends { topic: string }>(items: T[], topic: string, n?: number): T[];
export function mockCandidates(items: BankItem[], perCategory?: number, exclude?: string[]): BankItem[];
export function parseScore(text: string): number | null;
export function parseSection(text: string, label: string, cap?: number): string;
export function parseCheck(lesson: string): string;
export function dueCards(cards: DeckCard[], today: string, track?: string): DeckCard[];
export function trackDef(created: string): {
  track: string;
  title: string;
  status: string;
  created: string;
  skills: { key: string; name: string; prereqs: string[]; hardest: boolean }[];
};
