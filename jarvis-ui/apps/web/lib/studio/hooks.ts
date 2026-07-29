/**
 * Hook + caption mining engine.
 * Pure, framework-free module — no network, no DB, no Next.js imports.
 * Runs heuristically with zero keys; model upgrade is a server-side swap.
 * score range: 0–10 (matches studio_hooks.score numeric(4,2)).
 */
import type { StudioReference, HookPattern, ProfileMode } from './types';

// ── Public types ──────────────────────────────────────────────────────────────

export interface ExtractedHook {
  hook_text: string;
  pattern: HookPattern;
  /** 0–10, two decimal places */
  score: number;
  why_it_works: string;
  source_ref_id: string;
}

export interface CaptionCue {
  label: string;
  description: string;
  example: string | null;
}

export interface MiningResult {
  hooks: ExtractedHook[];
  caption_cues: CaptionCue[];
  refs_processed: number;
  mode: ProfileMode;
}

// ── Pattern classification ────────────────────────────────────────────────────

const QUESTION_WORDS_RE =
  /\b(how|why|what if|who else|when did|what really|could you|would you|do you|have you|can you|are you|is it possible)\b/i;

/** Exported for offline verifier. */
export function classifyPattern(line: string): HookPattern {
  const l = line.trim();
  if (l.endsWith('?')) return 'question';
  if (
    /\d/.test(l) &&
    /(%|\$|\bk\b|\bmillion\b|\bbillion\b|\bpeople\b|\bof\s)/i.test(l)
  )
    return 'stat';
  if (
    /\b(stop|nobody|unpopular opinion|hot take|wrong about|myth|everybody|nobody talks|the real reason|we've been|the truth about|everyone is wrong|most people (fail|are wrong|don't realize|get wrong|think))\b/i.test(
      l
    )
  )
    return 'contrarian';
  if (
    /\b(i was|i am|last (year|week|month|night)|when i|the day i|\d+ years? ago|my story|it started|i used to|i went from|i lost|i made)\b/i.test(
      l
    )
  )
    return 'story';
  return 'open_loop';
}

// ── Scoring ───────────────────────────────────────────────────────────────────

const NUMBER_RE = /\d+/;
const QUANTITY_RE =
  /(%|\$|\bk\b|\bmillion\b|\bbillion\b|\bpeople\b|\bbusinesses?\b|\bdays?\b|\bmonths?\b|\byears?\b)/i;
const TIME_RE =
  /\bin \d+|\bafter \d+|\bwithin \d+|last (week|month|year|night)|\b\d+ (days?|weeks?|months?|years?)\b/i;
const PROPER_NOUN_RE = /\b[A-Z][a-z]{2,}/;
const CURIOSITY_RE =
  /\b(secret|real reason|nobody told|most people don't|here'?s what|this is why|the truth|until now|changed everything|one thing|you don'?t know|you'?re missing|hidden|reveal|discover|surprising|shocking|counterintuitive)\b/i;
const TENSION_WORDS_RE =
  /\b(but|until|however|except|unless|yet|despite|although|even though)\b/i;

interface ScoreBreakdown {
  specificity: number;
  patternConf: number;
  curiosity: number;
  brevity: number;
  total: number;
  signals: string[];
}

/** Exported for offline verifier. */
export function scoreHookText(text: string, pattern: HookPattern): ScoreBreakdown {
  const signals: string[] = [];
  let specificity = 0;
  let patternConf = 0;
  let curiosity = 0;
  let brevity = 0;

  // 1. Specificity (0–2.5)
  if (NUMBER_RE.test(text)) {
    specificity += 1.0;
    signals.push('contains a specific number');
    if (QUANTITY_RE.test(text)) {
      specificity += 0.5;
      signals.push('number paired with a scale/unit signal');
    }
  }
  if (TIME_RE.test(text)) {
    specificity += 0.5;
    signals.push('anchored to a specific time frame');
  }
  if (PROPER_NOUN_RE.test(text)) {
    specificity += 0.5;
    signals.push('references a specific named entity');
  }
  specificity = Math.min(2.5, specificity);

  // 2. Pattern confidence (0–2.5)
  switch (pattern) {
    case 'question': {
      patternConf = text.trim().endsWith('?') ? 2.5 : 1.0;
      if (QUESTION_WORDS_RE.test(text)) {
        patternConf = Math.min(2.5, patternConf + 0.5);
        signals.push('opens with a direct question word');
      }
      break;
    }
    case 'stat': {
      patternConf =
        NUMBER_RE.test(text) && QUANTITY_RE.test(text) ? 2.5 : 1.5;
      break;
    }
    case 'contrarian': {
      patternConf =
        /\b(stop|nobody|unpopular opinion|wrong|myth|real reason)\b/i.test(
          text
        )
          ? 2.5
          : 1.5;
      signals.push('challenges a common assumption or belief');
      break;
    }
    case 'story': {
      patternConf =
        /\b(i was|i went|i made|i lost|i used to|the day i)\b/i.test(text)
          ? 2.5
          : 1.5;
      signals.push('personal moment signals authentic experience ahead');
      break;
    }
    case 'open_loop': {
      patternConf = 1.0;
      if (CURIOSITY_RE.test(text)) {
        patternConf = Math.min(2.5, patternConf + 1.0);
        signals.push('explicit curiosity-gap language');
      }
      if (TENSION_WORDS_RE.test(text)) {
        patternConf = Math.min(2.5, patternConf + 0.5);
      }
      break;
    }
  }

  // 3. Curiosity gap (0–2.5)
  if (CURIOSITY_RE.test(text)) {
    curiosity += 1.5;
    signals.push('curiosity-gap language creates scroll-stopping tension');
  }
  if (TENSION_WORDS_RE.test(text)) {
    curiosity += 0.5;
    signals.push('tension word creates a contrast gap');
  }
  if (QUESTION_WORDS_RE.test(text) && pattern !== 'question') {
    curiosity += 0.5;
    signals.push('embedded question inside a non-question hook adds intrigue');
  }
  curiosity = Math.min(2.5, curiosity);

  // 4. Brevity/punch (0–2.5)
  const wordCount = text.trim().split(/\s+/).length;
  if (wordCount >= 5 && wordCount <= 12) brevity = 2.5;
  else if (wordCount >= 13 && wordCount <= 20) brevity = 2.0;
  else if (wordCount >= 21 && wordCount <= 30) brevity = 1.0;
  else brevity = 0.5; // < 5 or > 30

  const total = parseFloat(
    (specificity + patternConf + curiosity + brevity).toFixed(2)
  );
  return { specificity, patternConf, curiosity, brevity, total, signals };
}

// ── Why it works ──────────────────────────────────────────────────────────────

const PATTERN_BASE: Record<HookPattern, string> = {
  question:
    'Poses a direct question that forces the viewer to answer mentally — low-friction, high-intent engagement.',
  stat:
    'Opens with a concrete number, establishing credibility and creating an expectation of evidence-backed insight.',
  contrarian:
    'Leads with a counter-intuitive position — generates polarizing friction (agree/disagree) that stops the scroll.',
  story:
    'Opens a first-person story contract: signals a personal revelation ahead, creating safe emotional investment before the insight lands.',
  open_loop:
    'Creates an information gap — opens a question without closing it, forcing the brain to demand resolution.',
};

function buildWhyItWorks(
  pattern: HookPattern,
  breakdown: ScoreBreakdown
): string {
  const base = PATTERN_BASE[pattern];
  const extras = breakdown.signals.filter(
    s =>
      s !== 'challenges a common assumption or belief' &&
      s !== 'personal moment signals authentic experience ahead'
  );
  if (!extras.length) return base;
  return `${base} Amplified by: ${extras.join('; ')}.`;
}

// ── Caption-cue extraction ────────────────────────────────────────────────────

const CAPS_WORD_RE = /\b[A-Z]{2,}\b/g;
const REPEAT_PUNCT_RE = /[!?]{2,}|\.{3,}/g;
const EMOJI_RE_CUES = /[\u{1F300}-\u{1FFFF}\u{2600}-\u{27BF}]/gu;
const CTA_RE_CUES = /link in bio|swipe up|comment below|dm me|click here|tap here/i;

/** Exported for offline verifier. */
export function extractCaptionCues(references: StudioReference[]): CaptionCue[] {
  const texts = references
    .map(r => r.content ?? '')
    .filter(t => t.length > 0);
  if (!texts.length) return [];

  const cues: CaptionCue[] = [];

  // Position: what fraction lead with a punchy hook on the first non-empty line
  const punchyFirstCount = texts.filter(t => {
    const firstLine = t.split('\n').find(l => l.trim().length > 5) ?? '';
    return firstLine.trim().split(/\s+/).length <= 15;
  }).length;
  const hookFirstPct = Math.round((punchyFirstCount / texts.length) * 100);
  const positionExample =
    texts
      .find(t => {
        const fl = t.split('\n').find(l => l.trim().length > 5) ?? '';
        return fl.trim().split(/\s+/).length <= 15;
      })
      ?.split('\n')
      .find(l => l.trim().length > 5)
      ?.trim()
      .slice(0, 120) ?? null;
  cues.push({
    label: 'hook_position',
    description: `${hookFirstPct}% of competitor captions lead with a punchy hook (≤15 words) on the first non-empty line.`,
    example: positionExample,
  });

  // Pacing: avg line-breaks-per-sentence, avg sentence word count
  const lineBreakRates = texts.map(t => {
    const sentCount = t.split(/[.!?]+/).filter(s => s.trim().length > 0).length;
    return (t.match(/\n/g) ?? []).length / Math.max(1, sentCount);
  });
  const avgLBR =
    lineBreakRates.reduce((a, b) => a + b, 0) / lineBreakRates.length;

  const sentenceWordCounts = texts.flatMap(t =>
    t
      .split(/[.!?]+/)
      .map(s => s.trim())
      .filter(s => s.split(/\s+/).length > 1)
      .map(s => s.split(/\s+/).length)
  );
  const avgSW = sentenceWordCounts.length
    ? sentenceWordCounts.reduce((a, b) => a + b, 0) / sentenceWordCounts.length
    : 0;
  const pacingLabel =
    avgSW < 10 ? 'Fast, punchy rhythm.' : avgSW < 16 ? 'Balanced pacing.' : 'Longer, developed sentences.';
  cues.push({
    label: 'pacing',
    description: `Avg ${avgLBR.toFixed(1)} line-breaks per sentence; avg sentence length ${Math.round(avgSW)} words. ${pacingLabel}`,
    example: null,
  });

  // Emphasis: caps, repeat punctuation, emoji
  let capsHits = 0;
  let repeatPunctHits = 0;
  let emojiTotal = 0;
  let ctaCount = 0;
  for (const t of texts) {
    if ((t.match(CAPS_WORD_RE) ?? []).length > 0) capsHits++;
    if ((t.match(REPEAT_PUNCT_RE) ?? []).length > 0) repeatPunctHits++;
    emojiTotal += (t.match(EMOJI_RE_CUES) ?? []).length;
    if (CTA_RE_CUES.test(t)) ctaCount++;
  }
  const emojiPerRef = emojiTotal / texts.length;
  const emphasisParts: string[] = [];
  if (capsHits / texts.length > 0.3)
    emphasisParts.push('ALL CAPS for emphasis');
  if (repeatPunctHits / texts.length > 0.3)
    emphasisParts.push('repeated punctuation (!! / ...) for energy');
  if (emojiPerRef > 0.5)
    emphasisParts.push(`${emojiPerRef.toFixed(1)} emoji/post avg`);
  cues.push({
    label: 'emphasis',
    description: emphasisParts.length
      ? `Emphasis tools used: ${emphasisParts.join(', ')}.`
      : 'Minimal special emphasis tools — clean copy approach.',
    example:
      texts.find(
        t =>
          (t.match(CAPS_WORD_RE) ?? []).length > 0 ||
          (t.match(REPEAT_PUNCT_RE) ?? []).length > 0
      )?.slice(0, 120) ?? null,
  });

  // CTA presence
  cues.push({
    label: 'cta_presence',
    description: `${Math.round((ctaCount / texts.length) * 100)}% of competitor captions close with an explicit CTA.`,
    example:
      texts.find(t => CTA_RE_CUES.test(t))?.split('\n').slice(-2).join(' ').trim().slice(0, 120) ??
      null,
  });

  return cues;
}

// ── Public API ────────────────────────────────────────────────────────────────

/**
 * Mine scored opening lines.
 *
 * CHANGED FROM THE ORIGINAL (2026-07-28): hooks come from the WHOLE corpus, not
 * competitors only. The WOW version mined competitors exclusively, which makes
 * sense when the goal is "study other shows" — but Kenneth's own high performers
 * are the hooks most likely to be on-voice and worth reusing, and a library that
 * ignores them is strictly weaker. It also removed a trap: adding only your own
 * posts produced a successful-looking mine with zero hooks.
 *
 * Caption CUES stay competitor-only on purpose — those are about learning
 * conventions from other accounts. The brand's own caption style is derived
 * separately by buildProfile(), from own posts only.
 */
export function mineHooks(references: StudioReference[]): MiningResult {
  const competitors = references.filter(r => r.source === 'competitor');
  const minable = references.filter(r => r.source === 'competitor' || r.source === 'own');

  const hooks: ExtractedHook[] = [];

  for (const ref of minable) {
    const rawText = ref.content ?? '';
    if (!rawText.trim()) continue;

    // First non-empty line with >5 chars is the hook candidate
    const hookText =
      rawText
        .split('\n')
        .find(l => l.trim().length > 5)
        ?.trim() ?? rawText.trim().slice(0, 200);
    if (!hookText) continue;

    const pattern = classifyPattern(hookText);
    const breakdown = scoreHookText(hookText, pattern);

    hooks.push({
      hook_text: hookText.slice(0, 500),
      pattern,
      score: breakdown.total,
      why_it_works: buildWhyItWorks(pattern, breakdown),
      source_ref_id: ref.id,
    });
  }

  hooks.sort((a, b) => b.score - a.score);

  return {
    hooks,
    caption_cues: extractCaptionCues(competitors),
    refs_processed: minable.length,
    mode: 'heuristic',
  };
}
