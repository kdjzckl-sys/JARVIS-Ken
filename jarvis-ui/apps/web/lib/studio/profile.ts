/**
 * WOW Brand style-profile aggregator.
 * Pure, framework-free module — no network, no DB, no Next.js imports.
 * Runs heuristically with zero keys; model upgrade is a server-side swap.
 */
import type { StudioReference, ProfileMode } from './types';

export interface ProfileResult {
  tone: string;
  pacing: string;
  caption_style: string;
  hook_patterns: Record<string, unknown>;
  dos_donts: { dos: string[]; donts: string[] };
  mode: ProfileMode;
}

// ── Tone ──────────────────────────────────────────────────────────────────────

const TONE_KEYWORDS: Record<string, string[]> = {
  motivational: [
    'grind', 'hustle', 'build', 'win', 'success', 'mindset', 'push',
    'achieve', 'goal', 'grow', 'level', 'rise', 'discipline', 'work',
  ],
  conversational: [
    'you', 'your', 'we', 'let', 'tell', 'ask', 'share', 'know',
    'think', 'feel', 'right', 'honest',
  ],
  educational: [
    'tips', 'steps', 'how', 'learn', 'key', 'ways', 'guide',
    'understand', 'explain', 'strategy', 'lesson', 'breakdown', 'mistake',
  ],
  aspirational: [
    'dream', 'vision', 'future', 'possibility', 'imagine', 'potential',
    'journey', 'transform', 'legacy', 'become', 'life', 'purpose',
  ],
};

function detectTone(texts: string[]): string {
  if (!texts.length) return 'conversational';
  const scores: Record<string, number> = Object.fromEntries(
    Object.keys(TONE_KEYWORDS).map(k => [k, 0])
  );
  const combined = texts.join(' ').toLowerCase();
  for (const [tone, words] of Object.entries(TONE_KEYWORDS)) {
    for (const word of words) {
      const hits = combined.match(new RegExp(`\\b${word}\\b`, 'g'));
      scores[tone] += hits?.length ?? 0;
    }
  }
  const sorted = Object.entries(scores).sort((a, b) => b[1] - a[1]);
  if (!sorted[0] || sorted[0][1] === 0) return 'conversational';
  // blend top two when runner-up is ≥ 70% of winner
  if (sorted[1] && sorted[1][1] >= sorted[0][1] * 0.7) {
    return `${sorted[0][0]} / ${sorted[1][0]}`;
  }
  return sorted[0][0];
}

// ── Pacing ────────────────────────────────────────────────────────────────────

function detectPacing(texts: string[]): string {
  if (!texts.length) return 'moderate';
  const perRef: number[] = [];
  for (const text of texts) {
    const sentences = text
      .split(/[.!?]+/)
      .map(s => s.trim())
      .filter(s => s.split(/\s+/).length > 2);
    if (!sentences.length) continue;
    const words = sentences.map(s => s.split(/\s+/).length);
    perRef.push(words.reduce((a, b) => a + b, 0) / words.length);
  }
  if (!perRef.length) return 'moderate';
  const avg = perRef.reduce((a, b) => a + b, 0) / perRef.length;
  if (avg < 8) return 'fast — short, punchy sentences';
  if (avg < 14) return 'moderate — balanced sentence length';
  return 'deliberate — longer, developed sentences';
}

// ── Caption style ─────────────────────────────────────────────────────────────

const EMOJI_RE = /[\u{1F300}-\u{1FFFF}\u{2600}-\u{27BF}]/gu;
const CTA_RE = /link in bio|swipe up|comment below|dm me|click|tap here/i;

function detectCaptionStyle(texts: string[]): string {
  if (!texts.length) return 'unknown';
  const n = texts.length;
  let emojiTotal = 0;
  let multiLineCount = 0;
  let ctaCount = 0;

  for (const text of texts) {
    emojiTotal += text.match(EMOJI_RE)?.length ?? 0;
    if (text.includes('\n')) multiLineCount++;
    if (CTA_RE.test(text)) ctaCount++;
  }

  const parts: string[] = [];
  const emojiPerRef = emojiTotal / n;
  if (emojiPerRef > 3) parts.push('emoji-rich (3+/post)');
  else if (emojiPerRef > 0.5) parts.push('emoji-accented (1–2/post)');
  else parts.push('emoji-minimal');
  parts.push(multiLineCount / n > 0.5 ? 'line-break structured' : 'compact block');
  if (ctaCount / n > 0.4) parts.push('CTA-closed');

  return parts.join(', ');
}

// ── Hook patterns ─────────────────────────────────────────────────────────────

type HookKey = 'question' | 'stat' | 'contrarian' | 'story' | 'open_loop';

function classifyHook(line: string): HookKey {
  const l = line.trim();
  if (l.endsWith('?')) return 'question';
  if (/\d/.test(l) && /(%|\$|\bk\b|million|billion|people|business|of\s)/i.test(l))
    return 'stat';
  if (
    /\b(stop|nobody|most people|unpopular opinion|hot take|wrong about|myth|everybody|nobody talks)\b/i.test(
      l
    )
  )
    return 'contrarian';
  if (
    /\b(i was|i am|last (year|week|month)|when i|the day i|years ago|my story|it started)\b/i.test(
      l
    )
  )
    return 'story';
  return 'open_loop';
}

function analyzeHookPatterns(texts: string[]): Record<string, unknown> {
  const counts: Record<HookKey, number> = {
    question: 0, stat: 0, contrarian: 0, story: 0, open_loop: 0,
  };
  const examples: Record<HookKey, string[]> = {
    question: [], stat: [], contrarian: [], story: [], open_loop: [],
  };

  for (const text of texts) {
    const first = text.split('\n').find(l => l.trim().length > 5) ?? '';
    if (!first.trim()) continue;
    const k = classifyHook(first);
    counts[k]++;
    if (examples[k].length < 2) examples[k].push(first.trim().slice(0, 140));
  }

  const dominant = (
    Object.entries(counts).sort((a, b) => b[1] - a[1])[0]?.[0] ?? 'open_loop'
  ) as HookKey;

  return { counts, examples, dominant, total: texts.length };
}

// ── Dos / Donts ───────────────────────────────────────────────────────────────

function deriveDosAndDonts(
  texts: string[],
  hookPatterns: Record<string, unknown>
): { dos: string[]; donts: string[] } {
  if (!texts.length) return { dos: [], donts: [] };

  const n = texts.length;
  const dos: string[] = [];
  const donts: string[] = [];
  const dominant = (hookPatterns as { dominant?: string }).dominant ?? 'open_loop';

  if (texts.filter(t => t.includes('\n')).length / n > 0.5) {
    dos.push('Use line breaks to pace the read');
  } else {
    donts.push('Avoid dense paragraphs — break the copy up');
  }

  if (texts.filter(t => EMOJI_RE.test(t)).length / n > 0.5) {
    dos.push('Anchor key ideas with 1–3 relevant emojis');
  }

  if (texts.filter(t => CTA_RE.test(t)).length / n > 0.4) {
    dos.push('Close every post with a clear CTA');
  } else {
    donts.push("Don't end without a next step — always leave a door open");
  }

  const avgLen = texts.reduce((a, t) => a + t.length, 0) / n;
  if (avgLen < 200) {
    dos.push('Keep it punchy — WOW audience responds to concise copy');
  } else {
    dos.push('Develop the idea fully — WOW audience engages with depth');
  }

  if (dominant === 'question') dos.push('Lead with a question that stops the scroll');
  if (dominant === 'open_loop')
    dos.push('Open with a curiosity-gap statement — make them need the rest of the caption');
  if (dominant === 'stat') dos.push('Lead with a counter-intuitive number to hook immediately');
  if (dominant === 'contrarian')
    dos.push('Own the contrarian angle — WOW voice is direct, not safe');
  if (dominant === 'story')
    dos.push('Lead with a personal moment — first-person story creates trust');

  donts.push('Never use filler phrases like "excited to share" or generic stock-photo energy');

  return { dos, donts };
}

// ── Public API ────────────────────────────────────────────────────────────────

/**
 * Derive the brand's style profile from its OWN posts.
 *
 * The `source` value was `'wow'` in the original engine; here it is `'own'`
 * (see lib/studio/types.ts). The filter is deliberately narrow: profiling
 * across competitor references would train the brand toward someone else's
 * voice, which is the opposite of what this is for. The API route filters to
 * `own` as well — belt and braces, since a future caller might not.
 */
export function buildProfile(references: StudioReference[]): ProfileResult {
  const ownTexts = references
    .filter(r => r.source === 'own')
    .map(r => r.content ?? '')
    .filter(t => t.length > 0);

  const hookPatterns = analyzeHookPatterns(ownTexts);

  return {
    tone: detectTone(ownTexts),
    pacing: detectPacing(ownTexts),
    caption_style: detectCaptionStyle(ownTexts),
    hook_patterns: hookPatterns,
    dos_donts: deriveDosAndDonts(ownTexts, hookPatterns),
    mode: 'heuristic',
  };
}
