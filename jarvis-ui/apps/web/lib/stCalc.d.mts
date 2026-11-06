/** Type surface for `stCalc.mjs`: exact finance arithmetic for the Interview Desk and /markets. */

export type Solution = { kind: string; lines: string[]; answer: unknown };

export const CALC_TOPICS: string[];
export function df(r: number, T: number, comp?: "continuous" | "annual" | "simple"): number;
export function parity(i: { S: number; K: number; T: number; r: number; C?: number; P?: number }): unknown;
export function bondMove(i: { mv?: number; modDur: number; convexity?: number; dyBp: number }): unknown;
export function expectedValue(outcomes: { p: number; x: number }[]): unknown;
export function diceSum(dice: number, total: number): unknown;
export function dieValue(n?: number, rerolls?: number): unknown;
export function parseTenor(text: string): number | null;
export function parseRate(text: string): { r: number; comp: string | null } | null;
export function parseParity(text: string): unknown;
export function parseBondMove(text: string): unknown;
export function parseEV(text: string): unknown;
/** Parse a real question and compute its exact answer; null when any needed input is missing (fails closed). */
export function solve(text: string): Solution | null;
export function keyNumbers(sol: Solution | null): { label: string; value: number; money: boolean }[];
export function numbersIn(text: string): number[];
export function checkAnswer(
  sol: Solution | null,
  answerText: string,
): { matched: { label: string; value: number }[]; missed: { label: string; value: number }[]; any: boolean };
/** Deterministic footer: the exact answer and whether his numbers hit it. Empty when sol is null. */
export function verdictLines(sol: Solution | null, answerText: string): string[];
/** The lesson's worked example for a formula topic, computed; null for other topics. */
export function workedExample(topic: string): { question: string; lines: string[] } | null;
/** A templated practice question with an exact answer; null for other topics. */
export function practiceFor(topic: string, n?: number): { question: string; solution: Solution | null } | null;
