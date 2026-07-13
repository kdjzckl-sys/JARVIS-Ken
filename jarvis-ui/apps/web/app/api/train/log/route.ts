import { NextResponse } from "next/server";
import { appendLogEntry, readWeek, INTENSITIES, type Intensity } from "@/lib/workout";
import { requireCockpitRequest } from "@/lib/cockpitGuard";

export const dynamic = "force-dynamic";

interface LogBody {
  date?: string;
  day?: string;
  intensity?: string;
  block?: string;
}

const DAYS = new Set(["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]);

/**
 * Log today's picked session to areas/health/training-log.csv. Append-only; a
 * re-pick for the same date overrides on read (last row wins). Bolt reads this
 * file on `/dispatch bolt progress` to autoregulate the next block.
 */
export async function POST(req: Request) {
  // CSRF: writes to the vault. Guard first (see cockpitGuard.ts).
  const blocked = requireCockpitRequest(req);
  if (blocked) return blocked;

  let body: LogBody;
  try {
    body = (await req.json()) as LogBody;
  } catch {
    return NextResponse.json({ ok: false, error: "invalid JSON body" }, { status: 400 });
  }

  const { date, day, intensity, block } = body;
  if (!date || !/^\d{4}-\d{2}-\d{2}$/.test(date)) {
    return NextResponse.json({ ok: false, error: "date must be YYYY-MM-DD" }, { status: 400 });
  }
  if (!day || !DAYS.has(day)) {
    return NextResponse.json({ ok: false, error: `day must be one of ${[...DAYS].join("/")}` }, { status: 400 });
  }
  if (!intensity || !INTENSITIES.includes(intensity as Intensity)) {
    return NextResponse.json({ ok: false, error: `intensity must be one of ${INTENSITIES.join("/")}` }, { status: 400 });
  }

  await appendLogEntry({
    date,
    day,
    intensity: intensity as Intensity,
    // block is a Bolt-authored slug; cap length as defense-in-depth.
    block: (block || "unknown").slice(0, 120),
  });

  const week = await readWeek(new Date(`${date}T12:00:00`));
  return NextResponse.json({ ok: true, week });
}
