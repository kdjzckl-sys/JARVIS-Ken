/**
 * deckStore: the ONE writer for areas/learning/playground/deck.jsonl and weak-spots.md. Class C.
 *
 * Used by the /learn HUD (lib/playground.ts gradeCard) and the S&T Interview Desk (lib/stDesk.mjs,
 * /api/interview/prep). Why it exists (2026-11-06): gradeCard rewrote deck.jsonl in place with no lock
 * and no atomic rename, and silently dropped any line it couldn't parse. A second writer would race it,
 * and a torn write on this box (see the torn .next / zeroed git-ref incidents) loses the whole deck.
 *
 * Guarantees:
 *   - one mutation at a time: an O_EXCL lock file next to the target, treated as stale after 15 s
 *   - read fresh inside the lock, then write: no lost update between two writers
 *   - temp file + rename, retried on the Windows EPERM / EBUSY / EACCES a reader can cause
 *   - UTF-8 with no BOM on write; a BOM on read is tolerated (PowerShell 5.1 writes one)
 *   - a line that isn't valid JSON is kept verbatim, never dropped
 * The scheduling rule is the one in .claude/commands/playground.md and the original gradeCard, unchanged:
 *   correct -> reps+1, ease+0.1 (cap 3.0), due today + max(1, round(reps * ease)) days
 *   miss    -> misses+1, ease-0.2 (floor 1.3), due tomorrow
 */
import { promises as fs } from "node:fs";
import path from "node:path";
import crypto from "node:crypto";
import { shiftDay } from "./day.mjs";

export const EASE_DEFAULT = 2.5;
export const EASE_MIN = 1.3;
export const EASE_MAX = 3.0;
export const LOCK_STALE_MS = 15_000;
const LOCK_WAIT_MS = 20_000;
const RENAME_RETRIES = 20;
const RETRYABLE = new Set(["EPERM", "EBUSY", "EACCES"]);
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const round2 = (n) => Math.round(n * 100) / 100;

/** Apply one graded rep to a card, in place. `today` is an ET YYYY-MM-DD. Returns the card. */
export function applyGrade(card, correct, today) {
  const ease = typeof card.ease === "number" && Number.isFinite(card.ease) ? card.ease : EASE_DEFAULT;
  let days;
  if (correct) {
    card.reps = (Number(card.reps) || 0) + 1;
    card.ease = Math.min(EASE_MAX, round2(ease + 0.1));
    days = Math.max(1, Math.round(card.reps * card.ease));
  } else {
    card.misses = (Number(card.misses) || 0) + 1;
    card.ease = Math.max(EASE_MIN, round2(ease - 0.2));
    days = 1;
  }
  card.due = shiftDay(today, days);
  return card;
}

/** Parse deck text into entries; malformed lines survive as { raw }. */
export function parseDeck(text) {
  const out = [];
  for (const line of String(text || "").replace(/^﻿/, "").split(/\r?\n/)) {
    if (!line.trim()) continue;
    try {
      const card = JSON.parse(line);
      out.push(card && typeof card === "object" && !Array.isArray(card) ? { card } : { raw: line });
    } catch {
      out.push({ raw: line });
    }
  }
  return out;
}

async function readText(file) {
  try {
    return (await fs.readFile(file, "utf8")).replace(/^﻿/, "");
  } catch (e) {
    if (e && e.code === "ENOENT") return "";
    throw e;
  }
}

/** Write via temp + rename. The rename is retried because a reader can hold the target on Windows. */
export async function atomicWrite(file, text) {
  const tmp = `${file}.tmp-${process.pid}-${crypto.randomBytes(4).toString("hex")}`;
  await fs.writeFile(tmp, text, "utf8");
  try {
    for (let i = 0; ; i++) {
      try {
        await fs.rename(tmp, file);
        return;
      } catch (e) {
        if (!RETRYABLE.has(e && e.code) || i >= RENAME_RETRIES) throw e;
        await sleep(25 + i * 10);
      }
    }
  } finally {
    await fs.unlink(tmp).catch(() => {});
  }
}

const defaultOpenLock = (p) => fs.open(p, "wx");
let openLock = defaultOpenLock;
/** Test seam: replace how the lock file is created (no argument restores the real one). */
export function __setOpenLock(fn) {
  openLock = fn || defaultOpenLock;
}

/** Run `fn` while holding `${file}.lock`. A lock older than LOCK_STALE_MS is a dead writer's; take it. */
export async function withLock(file, fn) {
  const lock = `${file}.lock`;
  const started = Date.now();
  for (;;) {
    try {
      const h = await openLock(lock);
      await h.writeFile(`${process.pid} ${new Date().toISOString()}\n`);
      await h.close();
      break;
    } catch (e) {
      const code = e && e.code;
      // On Windows, creating a file whose previous holder's delete is still pending fails with EPERM (or
      // EACCES/EBUSY), not EEXIST. That's contention, not a fault: wait and retry. (Measured 2026-11-06: 1 in
      // 6 runs of 12 concurrent writers threw EPERM here before this branch existed.)
      if (code !== "EEXIST" && !RETRYABLE.has(code)) throw e;
      if (code === "EEXIST") {
        const st = await fs.stat(lock).catch(() => null);
        if (st && Date.now() - st.mtimeMs > LOCK_STALE_MS) {
          await fs.unlink(lock).catch(() => {});
          continue;
        }
      }
      if (Date.now() - started > LOCK_WAIT_MS) throw new Error(`deckStore: ${path.basename(file)} is locked`);
      await sleep(15 + Math.floor((Date.now() - started) % 20));
    }
  }
  try {
    return await fn();
  } finally {
    await fs.unlink(lock).catch(() => {});
  }
}

/**
 * Mutate the deck under the lock. `fn(cards)` gets the live card objects; mutate them in place or push
 * new ones. Return null/undefined for "no change" (nothing is written); anything else is written back
 * and returned. Malformed lines are re-emitted in place.
 */
export async function mutateDeck(dir, fn) {
  const file = path.join(dir, "deck.jsonl");
  return withLock(file, async () => {
    const entries = parseDeck(await readText(file));
    const cards = entries.filter((e) => e.card).map((e) => e.card);
    const original = new Set(cards);
    const result = await fn(cards);
    if (result === null || result === undefined) return result;
    const lines = entries.map((e) => (e.card ? JSON.stringify(e.card) : e.raw));
    for (const c of cards) if (!original.has(c)) lines.push(JSON.stringify(c));
    await atomicWrite(file, lines.join("\n") + "\n");
    return result;
  });
}

/** Read every parseable card (lock-free; readers tolerate a concurrent rename). */
export async function readCards(dir) {
  return parseDeck(await readText(path.join(dir, "deck.jsonl")))
    .filter((e) => e.card)
    .map((e) => e.card);
}

/**
 * Record one graded attempt: create the card if it's new, refresh q/a, apply the grade.
 * Returns a copy of the stored card.
 */
export async function recordResult(dir, { id, track, skill, q, a, correct, today }) {
  if (!id || !track || !skill || !q || !today) throw new Error("recordResult: id, track, skill, q, today required");
  return mutateDeck(dir, (cards) => {
    let card = cards.find((c) => c.id === id);
    if (!card) {
      card = { id, track, skill, q, a: a || "", due: today, reps: 0, misses: 0, ease: EASE_DEFAULT, added: today };
      cards.push(card);
    } else {
      card.q = q;
      if (a) card.a = a;
    }
    applyGrade(card, !!correct, today);
    return { ...card };
  });
}

const clean = (s, n) => String(s || "").replace(/\s+/g, " ").replace(/ — /g, " - ").trim().slice(0, n);

/**
 * Upsert one weak-spot line: `topic — gap — last missed YYYY-MM-DD (xN)`, the format weak-spots.md
 * documents. A repeat miss on the same topic + gap bumps N and the date instead of adding a line.
 */
export async function upsertWeakSpot(dir, topic, gap, today) {
  const file = path.join(dir, "weak-spots.md");
  const t = clean(topic, 40);
  const g = clean(gap, 110);
  if (!t || !g) return null;
  const prefix = `${t} — ${g} — last missed `;
  return withLock(file, async () => {
    const text = await readText(file);
    const lines = text.split(/\r?\n/);
    const i = lines.findIndex((l) => l.startsWith(prefix));
    let n = 1;
    if (i >= 0) {
      const m = lines[i].match(/\(x(\d+)\)\s*$/);
      n = (m ? Number(m[1]) : 1) + 1;
      lines[i] = `${prefix}${today} (x${n})`;
    } else {
      while (lines.length && lines[lines.length - 1] === "") lines.pop();
      lines.push(`${prefix}${today} (x1)`);
    }
    await atomicWrite(file, lines.join("\n").replace(/\n*$/, "\n"));
    return { topic: t, gap: g, count: n };
  });
}
