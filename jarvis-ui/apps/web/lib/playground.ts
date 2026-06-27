import { promises as fs } from "fs";
import path from "path";
import { getVaultPath } from "./vault";

export type Card = {
  id: string;
  track: string;
  q: string;
  a: string;
  due: string; // YYYY-MM-DD
  reps: number;
  misses: number;
  ease: number;
  added: string;
};

export type PlaygroundState = {
  currentTrack: string | null;
  stats: {
    total: number;
    due: number;
    learned: number; // cards with reps >= 2
    retention: number; // 0..1, share of reps'd cards that aren't weak
  };
  dueCards: Card[];
  weakSpots: string[];
  recentSessions: string[];
};

function playgroundDir(): string {
  return path.join(getVaultPath(), "areas", "learning", "playground");
}

function todayStr(): string {
  return new Date().toISOString().slice(0, 10);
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

async function readCurrentTrack(): Promise<string | null> {
  try {
    const raw = await fs.readFile(
      path.join(getVaultPath(), "goals", "ultralearning.md"),
      "utf8",
    );
    const m = /^current_track:\s*(.+?)\s*$/m.exec(raw);
    return m ? m[1].trim() : null;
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

export async function getPlaygroundState(): Promise<PlaygroundState> {
  const [deck, currentTrack] = await Promise.all([readDeck(), readCurrentTrack()]);
  const today = todayStr();

  const due = deck.filter((c) => c.due <= today);
  const repped = deck.filter((c) => c.reps > 0);
  const weak = repped.filter((c) => c.misses > 0);
  const retention = repped.length ? 1 - weak.length / repped.length : 0;

  // weak-spots.md lines look like "topic — gap — last missed ... (xN)"
  const weakSpots = await readLines("weak-spots.md", 8, /^[A-Za-z0-9]/);
  const recentSessions = await readLines("log.md", 6, /^\d{4}-\d{2}-\d{2}/);

  return {
    currentTrack,
    stats: {
      total: deck.length,
      due: due.length,
      learned: deck.filter((c) => c.reps >= 2).length,
      retention,
    },
    // due first, least-reviewed first (those need the reps most)
    dueCards: due.sort((a, b) => a.reps - b.reps),
    weakSpots,
    recentSessions,
  };
}

/**
 * Grade one card and persist the spaced-repetition update. Correct → longer
 * interval; missed → due tomorrow, lower ease. Rewrites deck.jsonl in place.
 */
export async function gradeCard(id: string, correct: boolean): Promise<Card | null> {
  const deck = await readDeck();
  const card = deck.find((c) => c.id === id);
  if (!card) return null;

  const now = new Date();
  if (correct) {
    card.reps += 1;
    card.ease = Math.min(3.0, card.ease + 0.1);
    const days = Math.max(1, Math.round(card.reps * card.ease));
    now.setDate(now.getDate() + days);
  } else {
    card.misses += 1;
    card.ease = Math.max(1.3, card.ease - 0.2);
    now.setDate(now.getDate() + 1);
  }
  card.due = now.toISOString().slice(0, 10);

  const out = deck.map((c) => JSON.stringify(c)).join("\n") + "\n";
  await fs.writeFile(path.join(playgroundDir(), "deck.jsonl"), out, "utf8");
  return card;
}
