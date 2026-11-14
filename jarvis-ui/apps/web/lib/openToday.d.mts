/** Types for lib/openToday.mjs (plain .mjs so node --test can load it directly). */
export declare const OPEN_RANK: Readonly<Record<string, number>>;
export declare const OPEN_UNKNOWN: number;
export declare const OPEN_COLOR: Readonly<Record<string, string>>;
export declare function openRank(entry: { s?: string } | null | undefined): number;
export declare function parseSpans(hours: unknown): Array<[number, number]>;
export declare function liveStatus(status: string, hours: unknown, nowMin: number): string;
export declare function fmtClock(min: number): string;
export declare function openBadgeText(status: string, hours: unknown, nowMin: number): string | null;
export declare function etMinutes(now?: Date): number;
