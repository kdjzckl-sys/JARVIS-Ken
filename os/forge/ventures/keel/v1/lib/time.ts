// Time-zone math with Intl only (no date library). All instants are UTC Date objects; a time
// zone is applied only to read or build a wall-clock time.

export interface ZonedParts {
  year: number;
  month: number; // 1-12
  day: number;
  hour: number;
  minute: number;
  weekday: number; // 0 = Sunday
}

const WEEKDAYS = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"];
const fmtCache = new Map<string, Intl.DateTimeFormat>();

function partsFormatter(tz: string): Intl.DateTimeFormat {
  let f = fmtCache.get(tz);
  if (!f) {
    f = new Intl.DateTimeFormat("en-US", {
      timeZone: tz,
      hourCycle: "h23",
      year: "numeric",
      month: "2-digit",
      day: "2-digit",
      hour: "2-digit",
      minute: "2-digit",
      weekday: "short",
    });
    fmtCache.set(tz, f);
  }
  return f;
}

export function zonedParts(date: Date, tz: string): ZonedParts {
  const out: Record<string, string> = {};
  for (const p of partsFormatter(tz).formatToParts(date)) out[p.type] = p.value;
  return {
    year: Number(out.year),
    month: Number(out.month),
    day: Number(out.day),
    hour: Number(out.hour) % 24,
    minute: Number(out.minute),
    weekday: WEEKDAYS.indexOf(out.weekday ?? "Sun"),
  };
}

/** The UTC instant at which the wall clock in `tz` reads y-m-d hh:mm. */
export function zonedToUtc(year: number, month: number, day: number, hour: number, minute: number, tz: string): Date {
  const target = Date.UTC(year, month - 1, day, hour, minute);
  let guess = target;
  for (let i = 0; i < 3; i++) {
    const p = zonedParts(new Date(guess), tz);
    const asUtc = Date.UTC(p.year, p.month - 1, p.day, p.hour, p.minute);
    const diff = target - asUtc;
    if (diff === 0) break;
    guess += diff;
  }
  return new Date(guess);
}

/** Add whole calendar days to a y-m-d (no time zone involved). */
export function addDays(y: number, m: number, d: number, days: number): { year: number; month: number; day: number } {
  const t = new Date(Date.UTC(y, m - 1, d + days));
  return { year: t.getUTCFullYear(), month: t.getUTCMonth() + 1, day: t.getUTCDate() };
}

/** Next wall-clock hh:mm in tz strictly after `now`. */
export function nextLocalTime(now: Date, tz: string, hour: number, minute: number): Date {
  const p = zonedParts(now, tz);
  let candidate = zonedToUtc(p.year, p.month, p.day, hour, minute, tz);
  if (candidate.getTime() <= now.getTime()) {
    const n = addDays(p.year, p.month, p.day, 1);
    candidate = zonedToUtc(n.year, n.month, n.day, hour, minute, tz);
  }
  return candidate;
}

export function formatClock(date: Date, tz: string): string {
  return new Intl.DateTimeFormat("en-US", { timeZone: tz, hour: "numeric", minute: "2-digit" })
    .format(date)
    .replace(" AM", " am")
    .replace(" PM", " pm");
}

export function formatDay(date: Date, tz: string): string {
  return new Intl.DateTimeFormat("en-US", { timeZone: tz, weekday: "long", month: "long", day: "numeric" }).format(date);
}

/** "2 days ago", "6 hours ago": used in code-written "why it's here" lines. */
export function relativeAgo(then: Date, now: Date): string {
  const mins = Math.max(0, Math.round((now.getTime() - then.getTime()) / 60_000));
  if (mins < 60) return mins <= 1 ? "a minute ago" : `${mins} minutes ago`;
  const hours = Math.round(mins / 60);
  if (hours < 36) return hours === 1 ? "an hour ago" : `${hours} hours ago`;
  const days = Math.round(hours / 24);
  return days === 1 ? "yesterday" : `${days} days ago`;
}

/** First day of the UTC month containing `now`, as YYYY-MM-DD (ledger days are UTC). */
export function utcMonthStart(now: Date): string {
  return `${now.getUTCFullYear()}-${String(now.getUTCMonth() + 1).padStart(2, "0")}-01`;
}

export function utcDay(now: Date): string {
  return now.toISOString().slice(0, 10);
}

/** Local decimal hour (10.5 = 10:30) for drawing a day grid. */
export function localDecimalHour(date: Date, tz: string): number {
  const p = zonedParts(date, tz);
  return p.hour + p.minute / 60;
}
