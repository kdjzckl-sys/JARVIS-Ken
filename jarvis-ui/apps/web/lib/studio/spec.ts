/**
 * Edit-spec builder — the core payload.
 * Pure, framework-free module — no network, no DB, no Next.js imports.
 * Runs heuristically with zero keys; model upgrade is a server-side swap.
 */
import type { ClipPick, PlatformVariantSpec, TitleOption, ProfileMode } from './types';

// ── Timestamp utilities ───────────────────────────────────────────────────────

/**
 * Convert a VTT (.mmm) or short (MM:SS) timestamp to SRT format (HH:MM:SS,mmm).
 * Exported for offline verifier.
 */
export function normalizeSrtTimestamp(ts: string): string {
  const withComma = ts.trim().replace(/\.(\d{3})$/, ',$1');
  const colonCount = (withComma.match(/:/g) ?? []).length;
  return colonCount === 1 ? '00:' + withComma : withComma;
}

/**
 * Parse an SRT-format timestamp (HH:MM:SS,mmm or HH:MM:SS.mmm) to total seconds.
 * Exported for offline verifier.
 */
export function parseTimestampToSeconds(ts: string): number {
  const s = ts.replace(',', '.');
  const parts = s.split(':');
  if (parts.length === 3) {
    const [h, m, sec] = parts;
    return Number(h) * 3600 + Number(m) * 60 + Number(sec);
  }
  if (parts.length === 2) {
    const [m, sec] = parts;
    return Number(m) * 60 + Number(sec);
  }
  return 0;
}

/**
 * Format total seconds to SRT timestamp (HH:MM:SS,mmm).
 * Exported for offline verifier.
 */
export function formatSrtTimestamp(totalSeconds: number): string {
  const h = Math.floor(totalSeconds / 3600);
  const m = Math.floor((totalSeconds % 3600) / 60);
  const sTotal = totalSeconds % 60;
  let sInt = Math.floor(sTotal);
  let ms = Math.round((sTotal - sInt) * 1000);
  if (ms >= 1000) { ms -= 1000; sInt += 1; }
  return (
    String(h).padStart(2, '0') + ':' +
    String(m).padStart(2, '0') + ':' +
    String(sInt).padStart(2, '0') + ',' +
    String(ms).padStart(3, '0')
  );
}

// ── Transcript parsing ────────────────────────────────────────────────────────

export interface TranscriptSegment {
  index: number;
  start_ts: string;
  end_ts: string;
  text: string;
}

// Matches both SRT (HH:MM:SS,mmm) and VTT (HH:MM:SS.mmm or MM:SS.mmm) cue lines
const CUE_LINE_RE =
  /^(\d{1,2}:\d{2}(?::\d{2})?[.,]\d{3})\s+-->\s+(\d{1,2}:\d{2}(?::\d{2})?[.,]\d{3})/;

function parseSRT(text: string): TranscriptSegment[] {
  const segments: TranscriptSegment[] = [];
  let index = 0;
  for (const block of text.split(/\r?\n\r?\n+/)) {
    const lines = block.split(/\r?\n/).map(l => l.trim()).filter(Boolean);
    if (!lines.length) continue;
    let lineIdx = 0;
    if (/^\d+$/.test(lines[0] ?? '')) lineIdx = 1;
    const timeLine = lines[lineIdx] ?? '';
    const match = timeLine.match(CUE_LINE_RE);
    if (!match) continue;
    const textLines = lines.slice(lineIdx + 1).filter(l => !/^NOTE/.test(l));
    if (!textLines.length) continue;
    segments.push({
      index: index++,
      start_ts: normalizeSrtTimestamp(match[1]),
      end_ts: normalizeSrtTimestamp(match[2]),
      text: textLines.join(' '),
    });
  }
  return segments;
}

function parseVTT(text: string): TranscriptSegment[] {
  const lines = text.split(/\r?\n/);
  const segments: TranscriptSegment[] = [];
  let index = 0;
  let i = 0;
  while (i < lines.length) {
    const line = lines[i].trim();
    const match = line.match(CUE_LINE_RE);
    if (match) {
      const start_ts = normalizeSrtTimestamp(match[1]);
      const end_ts = normalizeSrtTimestamp(match[2]);
      i++;
      const textLines: string[] = [];
      while (i < lines.length && lines[i].trim() !== '') {
        const l = lines[i].trim();
        if (/^NOTE/.test(l)) { while (i < lines.length && lines[i].trim() !== '') i++; break; }
        textLines.push(l.replace(/<[^>]+>/g, '').trim());
        i++;
      }
      const clean = textLines.filter(Boolean).join(' ');
      if (clean) segments.push({ index: index++, start_ts, end_ts, text: clean });
    } else {
      if (/^(NOTE|STYLE)/.test(line)) {
        i++;
        while (i < lines.length && lines[i].trim() !== '') i++;
      } else {
        i++;
      }
    }
  }
  return segments;
}

function parseRawText(raw: string): TranscriptSegment[] {
  const words = raw.split(/\s+/).filter(Boolean);
  if (!words.length) return [];
  const CHUNK = 30;
  const WPS = 2.5; // ~2.5 words/second average speech rate
  const segments: TranscriptSegment[] = [];
  let cursor = 0;
  let timeCursor = 0;
  while (cursor < words.length) {
    const chunk = words.slice(cursor, cursor + CHUNK);
    const dur = chunk.length / WPS;
    segments.push({
      index: segments.length,
      start_ts: formatSrtTimestamp(timeCursor),
      end_ts: formatSrtTimestamp(timeCursor + dur),
      text: chunk.join(' '),
    });
    timeCursor += dur;
    cursor += CHUNK;
  }
  return segments;
}

/**
 * Parse a VTT, SRT, or raw-text transcript into segments with SRT timestamps.
 * Raw text gets synthetic timestamps at ~2.5 words/second.
 * Exported for offline verifier.
 */
/**
 * Cue-line probe for FORMAT DETECTION — same pattern as CUE_LINE_RE but
 * multiline, so `^` anchors to any line rather than the start of the document.
 *
 * BUG FIX 2026-07-28: detection used `CUE_LINE_RE.test(wholeTranscript)`. That
 * regex is `^`-anchored with no `m` flag, so it only matched when the very first
 * characters of the input were a cue line. A standard SRT begins with a cue
 * INDEX line ("1"), so the test failed and every standard SRT fell through to
 * parseRawText() — silently chunking by word count and inventing ~2.5-words/sec
 * timestamps while real ones sat one line below. Symptoms: clip picks landing at
 * the wrong moments, and title options containing raw "1 00:00:00,000 --> ..."
 * cue text. Detection must scan lines; the per-line parsers were always correct.
 */
const CUE_LINE_PROBE =
  /^(\d{1,2}:\d{2}(?::\d{2})?[.,]\d{3})\s+-->\s+(\d{1,2}:\d{2}(?::\d{2})?[.,]\d{3})/m;

export function parseTranscript(raw: string): TranscriptSegment[] {
  const text = raw.trim();
  if (!text) return [];
  if (text.startsWith('WEBVTT')) return parseVTT(text);
  if (CUE_LINE_PROBE.test(text)) return parseSRT(text);
  return parseRawText(text);
}

// ── SRT serializer ────────────────────────────────────────────────────────────

/**
 * Serialize TranscriptSegments to SRT format.
 * Pure function — no side effects. Exported for offline verifier.
 */
export function serializeToSRT(segments: TranscriptSegment[]): string {
  if (!segments.length) return '';
  return segments
    .map((seg, i) => `${i + 1}\n${seg.start_ts} --> ${seg.end_ts}\n${seg.text}`)
    .join('\n\n');
}

// ── Input / output types ──────────────────────────────────────────────────────

export interface SpecProfileInput {
  tone: string | null;
  pacing: string | null;
  caption_style: string | null;
  hook_patterns: Record<string, unknown> | null;
  dos_donts: { dos: string[]; donts: string[] } | null;
}

export interface SpecHookInput {
  id: string;
  hook_text: string;
  pattern: string;
  score: number | null;
  why_it_works: string | null;
}

export interface SpecInput {
  transcript: string;
  episode_label: string;
  style_profile?: SpecProfileInput;
  hook_library?: SpecHookInput[];
}

export interface SpecOutput {
  edl: ClipPick[];
  caption_srt: string;
  caption_styled: Record<string, unknown>;
  title_options: TitleOption[];
  platform_variants: PlatformVariantSpec[];
  thumbnail_brief: string;
  mode: ProfileMode;
  segments_count: number;
}

// ── EDL builder ───────────────────────────────────────────────────────────────

const TARGET_CLIP_S = 45;
const MIN_CLIP_S = 10;
const MAX_CLIPS = 5;

function scoreText(text: string): number {
  let s = 0;
  if (/\b(secret|real reason|most people|truth|hidden|discover|surprising|changed everything)\b/i.test(text)) s += 3;
  if (/\b(how|why|what if|do you|have you|would you)\b/i.test(text)) s += 2;
  if (/\b(stop|nobody|wrong|myth|unpopular|hot take|contrarian)\b/i.test(text)) s += 3;
  if (/\b(i was|i went|i made|i lost|i used to|the day i|when i)\b/i.test(text)) s += 2;
  if (/\d/.test(text) && /(%|\$|million|billion|people|\bk\b)/i.test(text)) s += 2;
  const wc = text.split(/\s+/).length;
  if (wc >= 20 && wc <= 80) s += 1;
  return s;
}

interface ScoredScene {
  in_ts: string;
  out_ts: string;
  duration_s: number;
  text: string;
  score: number;
  hook_id: string | null;
}

/**
 * Build an EDL of ranked clip in/out picks by hook-fit against the library.
 * Exported for offline verifier.
 */
export function buildEdl(
  segments: TranscriptSegment[],
  hookLibrary: SpecHookInput[]
): ClipPick[] {
  if (!segments.length) return [];

  // Group consecutive segments into ~TARGET_CLIP_S scenes
  const scenes: ScoredScene[] = [];
  let sceneSegs: TranscriptSegment[] = [];

  const flushScene = () => {
    if (!sceneSegs.length) return;
    const first = sceneSegs[0];
    const last = sceneSegs[sceneSegs.length - 1];
    const dur =
      parseTimestampToSeconds(last.end_ts) - parseTimestampToSeconds(first.start_ts);
    if (dur < MIN_CLIP_S) return;
    const combined = sceneSegs.map(s => s.text).join(' ');
    scenes.push({
      in_ts: first.start_ts,
      out_ts: last.end_ts,
      duration_s: dur,
      text: combined,
      score: scoreText(combined),
      hook_id: null,
    });
    sceneSegs = [];
  };

  for (const seg of segments) {
    sceneSegs.push(seg);
    const cur =
      parseTimestampToSeconds(seg.end_ts) -
      parseTimestampToSeconds(sceneSegs[0].start_ts);
    if (cur >= TARGET_CLIP_S) flushScene();
  }
  flushScene();

  // Match scenes to the highest-scoring hook they overlap with
  const sortedHooks = [...hookLibrary].sort((a, b) => (b.score ?? 0) - (a.score ?? 0));
  for (const scene of scenes) {
    for (const hook of sortedHooks) {
      const kw = hook.hook_text.toLowerCase().split(/\s+/).filter(w => w.length > 4);
      const sl = scene.text.toLowerCase();
      const overlap = kw.filter(w => sl.includes(w)).length;
      if (overlap >= 2) {
        scene.hook_id = hook.id;
        scene.score += (hook.score ?? 0) * 0.3;
        break;
      }
    }
  }

  // Rank, take top N, sort back to time order for the EDL
  return [...scenes]
    .sort((a, b) => b.score - a.score)
    .slice(0, MAX_CLIPS)
    .sort((a, b) => parseTimestampToSeconds(a.in_ts) - parseTimestampToSeconds(b.in_ts))
    .map(scene => ({
      in_ts: scene.in_ts,
      out_ts: scene.out_ts,
      rationale: buildRationale(scene, hookLibrary),
      hook_id: scene.hook_id,
    }));
}

function buildRationale(scene: ScoredScene, hooks: SpecHookInput[]): string {
  const parts: string[] = [];
  if (scene.hook_id) {
    const h = hooks.find(hk => hk.id === scene.hook_id);
    if (h) {
      const preview = h.hook_text.length > 60 ? h.hook_text.slice(0, 57) + '...' : h.hook_text;
      parts.push(`Matches library hook (${h.pattern}): "${preview}"`);
    }
  }
  if (/\b(secret|real reason|most people|truth|hidden|discover|surprising)\b/i.test(scene.text))
    parts.push('Curiosity-gap language — scroll-stopping tension');
  if (/\b(stop|nobody|wrong|myth|unpopular|hot take)\b/i.test(scene.text))
    parts.push('Contrarian signal — polarizing friction that stops scrolls');
  if (/\b(i was|i went|i made|i lost|i used to|the day i|when i)\b/i.test(scene.text))
    parts.push('Personal story moment — signals authentic revelation ahead');
  if (!parts.length)
    parts.push(`Substantive scene (${Math.round(scene.duration_s)}s) covering a complete thought`);
  return parts.join('. ');
}

// ── Caption styled JSON ───────────────────────────────────────────────────────

function buildCaptionStyled(
  segments: TranscriptSegment[],
  profile: SpecProfileInput | undefined
): Record<string, unknown> {
  const lineBreak = profile?.pacing?.includes('fast') ? 'aggressive' : 'moderate';
  const emphasisTool = profile?.caption_style?.includes('emoji-rich')
    ? 'emoji'
    : profile?.caption_style?.includes('emoji-accented')
    ? 'emoji-light'
    : 'text-caps';
  const ctaClose = profile?.dos_donts?.dos.some(d => d.includes('CTA')) ?? false;

  return {
    style: { line_break_strategy: lineBreak, emphasis_tool: emphasisTool, cta_close: ctaClose },
    segments: segments.map((seg, i) => {
      const notes: string[] = [];
      if (seg.text.split(/\s+/).length > 15 && lineBreak === 'aggressive')
        notes.push('Break after ~8 words for WOW pacing');
      if (/\b(most important|key point|remember|critical|always|never)\b/i.test(seg.text))
        notes.push(emphasisTool === 'emoji' ? 'Add emphasis emoji' : 'CAPS for emphasis');
      return {
        index: i + 1,
        start_ts: seg.start_ts,
        end_ts: seg.end_ts,
        text: seg.text,
        notes: notes.join('; '),
      };
    }),
  };
}

// ── Title options ─────────────────────────────────────────────────────────────

function buildTitleOptions(
  hooks: SpecHookInput[],
  episodeLabel: string,
  segments: TranscriptSegment[]
): TitleOption[] {
  const options: TitleOption[] = [];

  // Top hooks from library → adapted as episode titles
  for (const hook of [...hooks].sort((a, b) => (b.score ?? 0) - (a.score ?? 0)).slice(0, 3)) {
    options.push({
      text: hook.hook_text.length > 80 ? hook.hook_text.slice(0, 77) + '...' : hook.hook_text,
      hook_id: hook.id,
    });
  }

  // Heuristic: extract hook-like sentences from the transcript itself
  const allText = segments.map(s => s.text).join(' ');
  const hookySentences = allText
    .split(/[.!?]+/)
    .map(s => s.trim())
    .filter(s => {
      const wc = s.split(/\s+/).length;
      return (
        wc >= 4 &&
        wc <= 15 &&
        /\b(secret|real reason|truth|most people|stop|nobody|wrong|myth|i was|i lost|i made|how|why)\b/i.test(s)
      );
    })
    .slice(0, 2);

  for (const s of hookySentences) {
    if (!options.some(o => o.text.toLowerCase() === s.toLowerCase())) {
      options.push({ text: s, hook_id: null });
    }
  }

  // Fallback titles
  if (options.length < 2) {
    options.push({ text: `The truth about ${episodeLabel}`, hook_id: null });
    options.push({ text: `What nobody tells you about ${episodeLabel}`, hook_id: null });
  }

  return options.slice(0, 5);
}

// ── Platform variants ─────────────────────────────────────────────────────────

const PLATFORM_SPECS: Array<{
  platform: PlatformVariantSpec['platform'];
  aspect: string;
  max_duration_s: number;
}> = [
  { platform: 'ig_reel', aspect: '9:16', max_duration_s: 90 },
  { platform: 'yt_short', aspect: '9:16', max_duration_s: 60 },
  { platform: 'tiktok', aspect: '9:16', max_duration_s: 60 },
];

function buildPlatformVariants(edl: ClipPick[]): PlatformVariantSpec[] {
  return PLATFORM_SPECS.map(p => {
    const clips: ClipPick[] = [];
    let total = 0;
    for (const clip of edl) {
      const dur =
        parseTimestampToSeconds(clip.out_ts) - parseTimestampToSeconds(clip.in_ts);
      if (total + dur <= p.max_duration_s) {
        clips.push(clip);
        total += dur;
      } else if (clips.length === 0) {
        // First clip: trim to fit the platform max
        clips.push({
          ...clip,
          out_ts: formatSrtTimestamp(parseTimestampToSeconds(clip.in_ts) + p.max_duration_s),
          rationale: clip.rationale + ` [trimmed to ${p.max_duration_s}s]`,
        });
        break;
      }
    }
    return { platform: p.platform, aspect: p.aspect, max_duration_s: p.max_duration_s, clip_picks: clips };
  });
}

// ── Thumbnail brief ───────────────────────────────────────────────────────────

function buildThumbnailBrief(
  episodeLabel: string,
  titleOptions: TitleOption[],
  profile: SpecProfileInput | undefined
): string {
  const topTitle = titleOptions[0]?.text ?? episodeLabel;
  const tone = profile?.tone ?? 'conversational';
  const captionStyle = profile?.caption_style ?? '';
  const visualTone = tone.includes('motivational')
    ? 'high-energy, bold contrast'
    : tone.includes('aspirational')
    ? 'cinematic, elevated'
    : 'clean, direct';
  const emojiNote = captionStyle.includes('emoji')
    ? 'Include 1-2 on-brand emojis in text overlay if relevant.'
    : 'Text-only overlay — no emoji.';
  return [
    `Episode: "${episodeLabel}"`,
    `Recommended text overlay: "${topTitle.slice(0, 50)}${topTitle.length > 50 ? '...' : ''}"`,
    `Visual tone: ${tone} — ${visualTone}.`,
    emojiNote,
    'Dark background preferred (WOW default). Bold sans-serif headline font. Face or action shot if available.',
    'Avoid generic stock-photo energy.',
  ].join('\n');
}

// ── Public API ────────────────────────────────────────────────────────────────

export function buildSpec(input: SpecInput): SpecOutput {
  const segments = parseTranscript(input.transcript);
  const hooks = input.hook_library ?? [];
  const profile = input.style_profile;

  const edl = buildEdl(segments, hooks);
  const caption_srt = serializeToSRT(segments);
  const caption_styled = buildCaptionStyled(segments, profile);
  const title_options = buildTitleOptions(hooks, input.episode_label, segments);
  const platform_variants = buildPlatformVariants(edl);
  const thumbnail_brief = buildThumbnailBrief(input.episode_label, title_options, profile);

  return {
    edl,
    caption_srt,
    caption_styled,
    title_options,
    platform_variants,
    thumbnail_brief,
    mode: 'heuristic',
    segments_count: segments.length,
  };
}
