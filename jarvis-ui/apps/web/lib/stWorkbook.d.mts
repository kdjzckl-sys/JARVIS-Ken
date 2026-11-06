/** Type surface for `stWorkbook.mjs`: the redacted interview export of Kenneth's S&T workbook. */

export type WorkbookQuestion = {
  id: string;
  q: string;
  category: string;
  difficulty: string;
  testing: string;
  hits: string;
  redFlags: string;
  mine: string;
  topic: string;
  rank: number;
  sources: number;
};
export type FirmIntel = {
  firm: string;
  target: string;
  type: string;
  hq: string;
  knownFor: string;
  unique: string;
  recent: string;
  culture: string;
  angle: string;
  smartQuestion: string;
};
export type KbEntry = { kind: string; title: string; text: string; titleTokens: Set<string>; allTokens: Set<string> };
export type Workbook = {
  exported: string | null;
  questions: WorkbookQuestion[];
  rubric: string[];
  banks: FirmIntel[];
  kb: KbEntry[];
};

export const WORKBOOK_REL: string;
export const MATCH_MIN: number;
export const EMPTY_WORKBOOK: Workbook;
export function tokens(s: unknown): Set<string>;
export function normalizeWorkbook(raw: unknown): Workbook;
export function loadWorkbook(root: string): Promise<Workbook>;
export function similarity(a: string | Set<string>, b: string | Set<string>): number;
export function answerKeyFor(wb: Workbook, questionText: string, id?: string): WorkbookQuestion | null;
export function kbNotesFor(wb: Workbook, text: string, n?: number): KbEntry[];
export function firmIntel(wb: Workbook, name: string): FirmIntel | null;
export function workbookQuestions(wb: Workbook, topic?: string): WorkbookQuestion[];
export function fmtKey(k: WorkbookQuestion): string;
export function fmtNote(e: KbEntry): string;
export function fmtFirm(b: FirmIntel): string;
