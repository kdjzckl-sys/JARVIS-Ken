// Pure functions shared by the server render and the client tickers. No data
// text here: only time arithmetic and thresholds.

export const AMBER_MS = 15 * 60 * 1000;   // 3x the 5 min heartbeat cadence
export const RED_MS = 60 * 60 * 1000;
export const FUTURE_MS = 5 * 60 * 1000;

export type Level = "calm" | "amber" | "red";

export type Signal = {
  level: Level;
  kind: "moving" | "quiet" | "down" | "holding" | "nosignal" | "clock";
  sinceIso: string | null;
};

/** The state line, from the heartbeat's own timestamp, never from fetch time. */
export function signal(now: number, hbIso: string | null, exportOk: boolean | null, snapIso: string | null): Signal {
  const ref = hbIso ?? snapIso;
  if (!ref) return { level: "red", kind: "nosignal", sinceIso: null };
  const t = Date.parse(ref);
  if (t > now + FUTURE_MS) return { level: "red", kind: "clock", sinceIso: null };
  const age = now - t;
  if (age >= RED_MS) return { level: "red", kind: "down", sinceIso: ref };
  if (age >= AMBER_MS) return { level: "amber", kind: "quiet", sinceIso: ref };
  if (hbIso && exportOk === false) return { level: "amber", kind: "holding", sinceIso: snapIso };
  return { level: "calm", kind: "moving", sinceIso: null };
}

const ET_HM = new Intl.DateTimeFormat("en-US", { timeZone: "America/New_York", hour: "2-digit", minute: "2-digit", hourCycle: "h23" });
const ET_DAY = new Intl.DateTimeFormat("en-US", { timeZone: "America/New_York", weekday: "short" });
const ET_DATE = new Intl.DateTimeFormat("en-US", { timeZone: "America/New_York", month: "short", day: "numeric" });
const ET_YMD = new Intl.DateTimeFormat("en-CA", { timeZone: "America/New_York", year: "numeric", month: "2-digit", day: "2-digit" });

export function hm(iso: string): string {
  return ET_HM.format(new Date(iso));
}

/** "14:05", or "Tue 14:05" when it is not today (ET). */
export function when(iso: string, now: number): string {
  const d = new Date(iso);
  return ET_YMD.format(d) === ET_YMD.format(new Date(now)) ? ET_HM.format(d) : `${ET_DAY.format(d)} ${ET_HM.format(d)}`;
}

export function dayLabel(iso: string): string {
  return `${ET_DAY.format(new Date(iso))} ${ET_DATE.format(new Date(iso))}`;
}

export function shortDate(ymd: string): string {
  return ET_DATE.format(new Date(`${ymd}T12:00:00Z`));
}

/** "just now", "4 min", "2 h 10 min", "3 days". */
export function age(fromIso: string, now: number): string {
  const ms = Math.max(0, now - Date.parse(fromIso));
  const m = Math.floor(ms / 60000);
  if (m < 1) return "just now";
  if (m < 60) return `${m} min`;
  const h = Math.floor(m / 60);
  if (h < 48) return m % 60 ? `${h} h ${m % 60} min` : `${h} h`;
  return `${Math.floor(h / 24)} days`;
}

/** Per-section freshness SLAs (hours). A section past its SLA is marked stale on its own. */
export const SLA_H: Record<string, number> = {
  fleet: 6, loops: 3, north_star: 24 * 8, kpis: 48, brief: 26, approvals: 1, calendar: 2, markets: 96, lanes: 1,
};

export function isStale(section: string, sourceIso: string | null, now: number): boolean {
  if (!sourceIso) return false;
  return now - Date.parse(sourceIso) > (SLA_H[section] ?? 24) * 3600 * 1000;
}

export function pct(p: number): string {
  return `${Math.round(p * 100)}%`;
}
