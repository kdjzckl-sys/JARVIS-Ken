import { promises as fs } from "fs";
import path from "path";
import { getVaultPath } from "./vault";
import { etToday, shiftDay } from "./day.mjs";

export type Card = {
  id: string;
  track: string;
  skill?: string; // sub-skill key within the track (lights up the skill-tree node)
  q: string;
  a: string;
  due: string; // YYYY-MM-DD
  reps: number;
  misses: number;
  ease: number;
  added: string;
};

export type SkillDef = {
  key: string;
  name: string;
  prereqs: string[];
  hardest?: boolean;
};

export type TrackDef = {
  track: string;
  title: string;
  status: "active" | "seeding" | "parked";
  created?: string;
  skills: SkillDef[];
  request?: string; // raw subject text for a seeding track
};

export type SkillNodeState = "mastered" | "drilling" | "available" | "locked";

export type SkillNode = SkillDef & {
  mastery: number; // 0..1
  cardCount: number;
  due: number;
  state: SkillNodeState;
  current: boolean; // the one node the tree points you at right now
  hasLesson: boolean; // a taught lesson exists for this skill (teach before test)
  taught: boolean; // you've started drilling it (at least one rep)
};

export type TrackSummary = {
  track: string;
  title: string;
  status: TrackDef["status"];
};

export type PlaygroundState = {
  // back-compat: the active track's key (drives the overnight loop too)
  currentTrack: string | null;
  tracks: TrackSummary[];
  active: {
    track: string;
    title: string;
    status: TrackDef["status"];
    skills: SkillNode[];
    currentSkillKey: string | null;
  } | null;
  stats: {
    total: number;
    due: number;
    learned: number; // cards with reps >= 2
    retention: number; // 0..1, share of reps'd cards that aren't weak
  };
  dueCards: Card[]; // active track, due today; each carries its skill
  weakSpots: string[];
  recentSessions: string[];
  streak: { current: number; longest: number };
};

// Mastery tuning. Three clean reps with no misses = mastered; a prereq is
// "cleared" enough to unlock the next node at half mastery.
const REPS_TO_MASTER = 3;
const MASTERED_AT = 0.8;
const UNLOCK_AT = 0.5;

function playgroundDir(): string {
  return path.join(getVaultPath(), "areas", "learning", "playground");
}

function goalFile(): string {
  return path.join(getVaultPath(), "goals", "ultralearning.md");
}

/** ET, not UTC: a card graded at 21:00 ET was dated tomorrow, and the streak
 *  logic below compares these strings directly. See lib/day.mjs. */
function todayStr(): string {
  return etToday();
}

// shiftDay now comes from lib/day.mjs - same calendar arithmetic, anchored at
// UTC noon instead of midnight so it cannot be dragged across a date boundary.

export function slugify(s: string): string {
  return s
    .toLowerCase()
    .trim()
    .replace(/[^a-z0-9]+/g, "-")
    .replace(/^-+|-+$/g, "")
    .slice(0, 48);
}

export async function readDeck(): Promise<Card[]> {
  try {
    const raw = await fs.readFile(path.join(playgroundDir(), "deck.jsonl"), "utf8");
    const cards: Card[] = [];
    for (const line of raw.split(/\r?\n/)) {
      const t = line.trim();
      if (!t) continue;
      try {
        cards.push(JSON.parse(t) as Card);
      } catch {
        /* skip malformed line */
      }
    }
    return cards;
  } catch {
    return [];
  }
}

export async function readTracks(): Promise<TrackDef[]> {
  try {
    const raw = await fs.readFile(path.join(playgroundDir(), "tracks.json"), "utf8");
    const parsed = JSON.parse(raw) as TrackDef[];
    if (!Array.isArray(parsed)) return [];
    return parsed.map((t) => ({
      ...t,
      status: t.status ?? "active",
      skills: Array.isArray(t.skills) ? t.skills : [],
    }));
  } catch {
    return [];
  }
}

async function writeTracks(tracks: TrackDef[]): Promise<void> {
  await fs.writeFile(
    path.join(playgroundDir(), "tracks.json"),
    JSON.stringify(tracks, null, 2) + "\n",
    "utf8",
  );
}

export async function readCurrentTrack(): Promise<string | null> {
  try {
    const raw = await fs.readFile(goalFile(), "utf8");
    const m = /^current_track:\s*(.+?)\s*$/m.exec(raw);
    return m ? m[1].trim() : null;
  } catch {
    return null;
  }
}

/** Repoint the overnight loop (and the HUD default) at a track. */
export async function setCurrentTrack(track: string): Promise<boolean> {
  try {
    const raw = await fs.readFile(goalFile(), "utf8");
    let next: string;
    if (/^current_track:\s*.+$/m.test(raw)) {
      next = raw.replace(/^current_track:\s*.+$/m, `current_track: ${track}`);
    } else {
      // Insert after the front-matter-ish header block if the key is missing.
      next = raw.replace(/(^review:\s*.+$)/m, `$1\ncurrent_track: ${track}`);
      if (next === raw) next = `current_track: ${track}\n` + raw;
    }
    await fs.writeFile(goalFile(), next, "utf8");
    return true;
  } catch {
    return false;
  }
}

/**
 * Queue a brand-new subject. Appends a `seeding` track to tracks.json and points
 * the overnight loop at it, so the deck + skill map are built by morning. If the
 * subject already exists, this just makes it active. Returns the track key.
 */
export async function requestNewTrack(subject: string): Promise<string | null> {
  const title = subject.trim();
  if (!title) return null;
  const key = slugify(title);
  if (!key) return null;

  const tracks = await readTracks();
  if (!tracks.some((t) => t.track === key)) {
    tracks.push({
      track: key,
      title,
      status: "seeding",
      created: todayStr(),
      skills: [],
      request: title,
    });
    await writeTracks(tracks);
  }
  await setCurrentTrack(key);
  return key;
}

/** Which skills in a track have a taught lesson file on disk. */
async function lessonKeys(track: string): Promise<Set<string>> {
  try {
    const dir = path.join(playgroundDir(), "lessons", track);
    const files = await fs.readdir(dir);
    return new Set(
      files.filter((f) => f.endsWith(".md")).map((f) => f.replace(/\.md$/, "")),
    );
  } catch {
    return new Set();
  }
}

/**
 * Read a single taught lesson, sandboxed to the lessons dir. `track`/`skill` are
 * slugs — strip anything that isn't slug-safe so neither can traverse out.
 */
export async function getLesson(
  track: string,
  skill: string,
): Promise<string | null> {
  const t = slugify(track);
  const s = slugify(skill);
  if (!t || !s) return null;
  try {
    return await fs.readFile(
      path.join(playgroundDir(), "lessons", t, `${s}.md`),
      "utf8",
    );
  } catch {
    return null;
  }
}

async function readLines(file: string, max: number, prefix: RegExp): Promise<string[]> {
  try {
    const raw = await fs.readFile(path.join(playgroundDir(), file), "utf8");
    return raw
      .split(/\r?\n/)
      .map((l) => l.trim())
      .filter((l) => prefix.test(l))
      .slice(-max)
      .reverse();
  } catch {
    return [];
  }
}

// --- streak ---------------------------------------------------------------

type StreakFile = { current: number; longest: number; lastActive: string };

async function readStreakFile(): Promise<StreakFile> {
  try {
    const raw = await fs.readFile(path.join(playgroundDir(), "streak.json"), "utf8");
    const s = JSON.parse(raw) as Partial<StreakFile>;
    return {
      current: s.current ?? 0,
      longest: s.longest ?? 0,
      lastActive: s.lastActive ?? "",
    };
  } catch {
    return { current: 0, longest: 0, lastActive: "" };
  }
}

/** Display streak: zero it out if the last active day is older than yesterday. */
function liveStreak(s: StreakFile, today: string): { current: number; longest: number } {
  const broken = s.lastActive !== today && s.lastActive !== shiftDay(today, -1);
  return { current: broken ? 0 : s.current, longest: s.longest };
}

async function bumpStreak(): Promise<void> {
  const today = todayStr();
  const s = await readStreakFile();
  if (s.lastActive === today) return; // already counted today
  if (s.lastActive === shiftDay(today, -1)) s.current += 1;
  else s.current = 1;
  s.lastActive = today;
  s.longest = Math.max(s.longest, s.current);
  await fs.writeFile(
    path.join(playgroundDir(), "streak.json"),
    JSON.stringify(s, null, 2) + "\n",
    "utf8",
  );
}

// --- mastery / skill-tree -------------------------------------------------

/** One card's contribution to mastery: clean reps build it, misses set it back. */
function cardScore(c: Card): number {
  const v = (c.reps - c.misses * 0.5) / REPS_TO_MASTER;
  return Math.max(0, Math.min(1, v));
}

function buildSkillTree(
  def: TrackDef,
  deck: Card[],
  today: string,
  lessons: Set<string>,
): {
  skills: SkillNode[];
  currentSkillKey: string | null;
} {
  const trackCards = deck.filter((c) => c.track === def.track);
  const byKey = new Map<string, Card[]>();
  for (const c of trackCards) {
    const k = c.skill ?? "_unsorted";
    if (!byKey.has(k)) byKey.set(k, []);
    byKey.get(k)!.push(c);
  }

  // First pass: mastery + whether each node has been started.
  const mastery = new Map<string, number>();
  const started = new Map<string, boolean>();
  for (const s of def.skills) {
    const cards = byKey.get(s.key) ?? [];
    const m = cards.length ? cards.reduce((a, c) => a + cardScore(c), 0) / cards.length : 0;
    mastery.set(s.key, m);
    started.set(s.key, cards.some((c) => c.reps > 0));
  }

  // Second pass: unlock state. A node unlocks when its prereqs are cleared OR
  // you've already started drilling it (the seed deck isn't always in order).
  const nodes: SkillNode[] = def.skills.map((s) => {
    const cards = byKey.get(s.key) ?? [];
    const m = mastery.get(s.key) ?? 0;
    const prereqsMet = s.prereqs.every((p) => (mastery.get(p) ?? 0) >= UNLOCK_AT);
    const unlocked = prereqsMet || started.get(s.key) || s.prereqs.length === 0;

    let state: SkillNodeState;
    if (!unlocked) state = "locked";
    else if (m >= MASTERED_AT) state = "mastered";
    else if (m > 0) state = "drilling";
    else state = "available";

    return {
      ...s,
      mastery: m,
      cardCount: cards.length,
      due: cards.filter((c) => c.due <= today).length,
      state,
      current: false,
      hasLesson: lessons.has(s.key),
      taught: cards.some((c) => c.reps > 0),
    };
  });

  // Teach-first: the tree points at the earliest unlocked, not-yet-mastered node
  // that has SOMETHING TO DO — a lesson to learn or cards to drill. For a beginner
  // with lessons written, that's lesson 1; it never points at an empty node.
  const actionable = (n: SkillNode) =>
    n.state !== "locked" && n.state !== "mastered" && (n.hasLesson || n.cardCount > 0);
  const current = nodes.find(actionable) ?? nodes.find((n) => n.state !== "locked" && n.state !== "mastered");
  if (current) current.current = true;

  return { skills: nodes, currentSkillKey: current?.key ?? null };
}

// --- main state -----------------------------------------------------------

export async function getPlaygroundState(requestedTrack?: string): Promise<PlaygroundState> {
  const today = todayStr();
  const [deck, tracks, goalTrack, streakFile] = await Promise.all([
    readDeck(),
    readTracks(),
    readCurrentTrack(),
    readStreakFile(),
  ]);

  const summaries: TrackSummary[] = tracks.map((t) => ({
    track: t.track,
    title: t.title,
    status: t.status,
  }));

  // Resolve which track is active: explicit request → goal's current_track →
  // first track in the registry.
  const wanted = requestedTrack || goalTrack || tracks[0]?.track || null;
  const activeDef = tracks.find((t) => t.track === wanted) ?? tracks[0] ?? null;
  const activeKey = activeDef?.track ?? null;

  const trackCards = activeKey ? deck.filter((c) => c.track === activeKey) : [];
  const due = trackCards.filter((c) => c.due <= today);
  const repped = trackCards.filter((c) => c.reps > 0);
  const weak = repped.filter((c) => c.misses > 0);
  const retention = repped.length ? 1 - weak.length / repped.length : 0;

  const lessons = activeKey ? await lessonKeys(activeKey) : new Set<string>();
  const tree = activeDef ? buildSkillTree(activeDef, deck, today, lessons) : null;

  const weakSpots = await readLines("weak-spots.md", 8, /^[A-Za-z0-9]/);
  const recentSessions = await readLines("log.md", 6, /^\d{4}-\d{2}-\d{2}/);

  return {
    currentTrack: activeKey,
    tracks: summaries,
    active:
      activeDef && tree
        ? {
            track: activeDef.track,
            title: activeDef.title,
            status: activeDef.status,
            skills: tree.skills,
            currentSkillKey: tree.currentSkillKey,
          }
        : null,
    stats: {
      total: trackCards.length,
      due: due.length,
      learned: trackCards.filter((c) => c.reps >= 2).length,
      retention,
    },
    // due first, least-reviewed first (those need the reps most)
    dueCards: due.sort((a, b) => a.reps - b.reps),
    weakSpots,
    recentSessions,
    streak: liveStreak(streakFile, today),
  };
}

/**
 * Grade one card and persist the spaced-repetition update. Correct → longer
 * interval; missed → due tomorrow, lower ease. Rewrites deck.jsonl in place and
 * bumps the daily streak. This is the playground's memory — it's what makes the
 * same misses come back sooner.
 */
export async function gradeCard(id: string, correct: boolean): Promise<Card | null> {
  const deck = await readDeck();
  const card = deck.find((c) => c.id === id);
  if (!card) return null;

  // Compute the due date as CALENDAR arithmetic on the ET day, not by mutating
  // an instant. The old form read the day with local getters, shifted it, then
  // serialized with `toISOString()` - two different clocks on one value, so a
  // card graded after 20:00 ET came due a day late. Every other date in this
  // file is an ET day string, and `due` is compared against them directly.
  let days: number;
  if (correct) {
    card.reps += 1;
    card.ease = Math.min(3.0, card.ease + 0.1);
    days = Math.max(1, Math.round(card.reps * card.ease));
  } else {
    card.misses += 1;
    card.ease = Math.max(1.3, card.ease - 0.2);
    days = 1;
  }
  card.due = shiftDay(todayStr(), days);

  const out = deck.map((c) => JSON.stringify(c)).join("\n") + "\n";
  await fs.writeFile(path.join(playgroundDir(), "deck.jsonl"), out, "utf8");
  await bumpStreak();
  return card;
}
