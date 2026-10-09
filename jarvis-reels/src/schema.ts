import { z } from "zod";

/**
 * The reel spec — the single contract between the drafting agents
 * (aston / ferrari / midas) and the renderer. An agent emits one of these as
 * JSON; Remotion renders it. Nothing else is needed to produce the MP4.
 *
 * Three templates share this one schema (`template` picks the layout):
 *   - "points" → numbered listicle cards (the original format)
 *   - "stat"   → one big number / punch stat  (uses `stat`)
 *   - "quote"  → a quote / POV line           (uses `quote`)
 * Per-template payload fields are optional here; render.mjs enforces that the
 * chosen template's payload is present before it spends time rendering frames.
 */

/**
 * Fields every scene shares — background and cut behaviour.
 *
 * `video` was added 2026-08-25. Before it, a scene could only take a still, and
 * that single omission made an entire content pillar unbuildable: no screen
 * recording, no b-roll, no founder clip could enter the composition no matter
 * what anyone authored. ffmpeg detected ZERO visual cuts across the rendered
 * corpus, because every "scene change" was a cross-blend between two text cards
 * over the same treatment — a slideshow, not an edit.
 */
const sceneFields = {
  image: z
    .string()
    .optional()
    .describe("Optional background still — a URL or baked-in data: URI. Usually filled by the renderer from imagePrompt."),
  imagePrompt: z
    .string()
    .optional()
    .describe("Optional text prompt for a free background still; render.mjs generates it on Cloudflare Workers AI FLUX.1-schnell (commercial-safe) and bakes it into `image`."),
  video: z
    .string()
    .optional()
    .describe(
      "Optional background CLIP — a path under public/ or a data URI. Takes precedence " +
      "over `image`. This is how a screen recording, b-roll, or a founder clip enters " +
      "the reel; it is the only route to real motion in the composition.",
    ),
  videoStartFrom: z
    .number()
    .min(0)
    .optional()
    .describe("Seconds into `video` to start from — trims a long screen recording without re-encoding it."),
  scrim: z
    .number()
    .min(0)
    .max(1)
    .optional()
    .describe(
      "How strongly to darken the background, 0-1, default 1 (the full scrim). " +
      "The default is tuned for a GENERATED STILL, which is texture behind the type " +
      "and is meant to sit back. A screen recording is the opposite case: the footage " +
      "IS the content, and at full scrim it is erased. Use ~0.3 for a demo clip, and " +
      "keep the copy short — light scrim means less contrast headroom for type.",
    ),
  hardCut: z
    .boolean()
    .optional()
    .describe(
      "Enter this scene on a HARD CUT instead of the default 8-frame cross-blend. " +
      "A blend is invisible to a viewer and to scene detection; a hard cut is what a " +
      "pattern interrupt actually is. Aim for at least one per 12s of runtime.",
    ),
};

export const reelSchema = z.object({
  brand: z.enum(["auctus", "altego"]).describe("Which brand palette + wordmark + display font to use."),
  template: z
    .enum(["points", "stat", "quote"])
    .default("points")
    .describe("Layout: 'points' listicle cards, 'stat' big-number punch, or 'quote' POV line."),
  hook: z.string().min(1).describe("The opening line — the scroll-stopper."),

  // ── points template ─────────────────────────────────────────────────────
  cards: z
    .array(
      z.object({
        text: z.string().min(1).describe("The card's main line."),
        sub: z.string().optional().describe("Optional smaller supporting line."),
        ...sceneFields,
      }),
    )
    .max(6)
    .default([])
    .describe("Body cards for the 'points' template — one idea each."),

  // ── stat template ───────────────────────────────────────────────────────
  stat: z
    .object({
      value: z.string().min(1).describe("The big number / phrase, e.g. '9 hours' or '3x'."),
      label: z.string().min(1).describe("What the number means — the line under it."),
      source: z.string().optional().describe("Optional small attribution beneath the label."),
      ...sceneFields,
    })
    .optional()
    .describe("Payload for the 'stat' template."),

  // ── quote template ──────────────────────────────────────────────────────
  quote: z
    .object({
      text: z.string().min(1).describe("The quote / POV line — the hero of the frame."),
      attribution: z.string().optional().describe("Who said it, or the byline."),
      ...sceneFields,
    })
    .optional()
    .describe("Payload for the 'quote' template."),

  outro: z.string().min(1).describe("Closing line / call to action."),
  kicker: z
    .string()
    .optional()
    .describe("Optional persistent bottom tag line (a handle, category, or CTA) shown on every scene."),
  secondsPerCard: z.number().min(1.5).max(5).default(2.6).describe("Seconds each 'points' body card holds."),
  music: z
    .enum(["brand", "none"])
    .default("brand")
    .describe("Ambient audio bed: 'brand' = the brand-mood pad + transition risers, 'none' = silent."),

  // Carried for the posting step; ignored by the renderer.
  caption: z.string().optional(),
  hashtags: z.array(z.string()).optional(),
});

export type ReelSpec = z.infer<typeof reelSchema>;

export const FPS = 30;
export const WIDTH = 1080;
export const HEIGHT = 1920;
/**
 * Scene durations, in seconds.
 *
 * These are reading budgets, not pacing preferences. A scene's duration is not
 * its reading time: subtract the text entrance (12f = 0.40s, capped in
 * RisingText) and the exit blend (TRANSITION 8f = 0.27s) and ~0.67s of every
 * scene is unavailable. At 250 wpm — comfortable on-screen reading while a
 * video plays — the remaining window buys:
 *
 *     2.2s ->  6 words     3.0s ->  9 words     4.0s -> 13 words
 *     2.6s ->  8 words     3.5s -> 11 words     4.8s -> 17 words
 *
 * INTRO was 2.2s, a 6-word budget, while the format spec's hook rule is
 * "<=9 words". The spec and the renderer were never reconciled: the rule was
 * unachievable at the duration the renderer gave it. 3.0s is the duration that
 * makes the written rule true. Measured 2026-08-25, before this change: 100%
 * of Auctus hooks and 76% of Alt. Ego hooks were over budget, and **0 of 209
 * reels were fully readable**.
 *
 * STAT was 3.8s (13 words) against a median stat label of 17 words. 4.8s buys
 * the 17 the template is actually authored to.
 *
 * Changing these changes total reel length. That is the intended trade: a reel
 * nobody can read is not shorter, it is wasted.
 */
export const INTRO_SECONDS = 3.0;
export const OUTRO_SECONDS = 2.4;
export const STAT_SECONDS = 4.8;
export const QUOTE_SECONDS = 4.4;

export type Brand = { bg: string; bgSoft: string; accent: string; text: string; muted: string; wordmark: string };

export const BRANDS: Record<ReelSpec["brand"], Brand> = {
  auctus: {
    bg: "#0A0E14",
    bgSoft: "#121823",
    accent: "#C8A45C", // muted gold
    text: "#F5F3EE",
    muted: "#8A93A3",
    wordmark: "AUCTUS",
  },
  altego: {
    bg: "#07070A",
    bgSoft: "#13101F",
    accent: "#7C5CFF", // electric violet
    text: "#F4F4F8",
    muted: "#7E7A92",
    wordmark: "ALT. EGO",
  },
};

/** Seconds of body content for a spec, before intro/outro are added. */
/** Comfortable on-screen reading speed while a video plays. A ceiling, not a target. */
export const READ_WPM = 250;
/**
 * Seconds of every scene that are NOT reading time: the text entrance
 * (RisingText.maxEntranceFrames, 12f) plus the scene exit blend (TRANSITION, 8f).
 * Duplicated as literals rather than imported — shared.tsx imports from this
 * module, so importing back would be circular. Keep the three in sync.
 */
export const DEAD_SECONDS = (12 + 8) / FPS;
/** Longest a single card may stretch to fit its text before we stop compensating. */
export const MAX_CARD_SECONDS = 8;

/**
 * The seconds a block of text actually needs, floored at the authored duration.
 *
 * Author-set durations were being trusted absolutely, and they were wrong: on
 * 2026-08-25 the median Alt. Ego card carried 16 words in a 3.2s scene, whose
 * real reading window (3.2 - 0.67) buys 9 words. 97% of Alt. Ego scenes and 92%
 * of Auctus scenes demanded faster-than-comfortable reading, and **0 of 209
 * reels were fully readable**.
 *
 * Growing the scene to fit the text makes that class of bug unauthorable: a
 * long card yields a longer scene instead of an unreadable one. Capped at
 * MAX_CARD_SECONDS so one runaway card cannot produce a two-minute reel — the
 * audit flags anything that hits the cap, because that card needs cutting, not
 * more time.
 */
export function readableSeconds(text: string | undefined, authored: number): number {
  const wordCount = (text ?? "").trim().split(/\s+/).filter(Boolean).length;
  if (!wordCount) return authored;
  const needed = (wordCount / READ_WPM) * 60 + DEAD_SECONDS;
  return Math.min(Math.max(authored, needed), MAX_CARD_SECONDS);
}

/** Seconds for one points card, including its optional sub-line. */
export function cardSeconds(spec: ReelSpec, card: { text?: string; sub?: string }): number {
  const text = [card.text, card.sub].filter(Boolean).join(" ");
  return readableSeconds(text, spec.secondsPerCard ?? 2.6);
}

function bodySeconds(spec: ReelSpec): number {
  if (spec.template === "stat") {
    return readableSeconds(spec.stat?.label, STAT_SECONDS);
  }
  if (spec.template === "quote") return QUOTE_SECONDS;
  const cards = spec.cards ?? [];
  if (!cards.length) return Math.max(1, 1) * (spec.secondsPerCard ?? 2.6);
  return cards.reduce((sum, c) => sum + cardSeconds(spec, c), 0);
}

/**
 * The outro's seconds, floored at the time its text actually needs.
 *
 * OUTRO_SECONDS was the last fixed scene left after the 2026-08-25 readability
 * pass — body cards and the stat label were floored by readableSeconds(), the
 * hook got INTRO_SECONDS 2.2 -> 3.0, and the outro was never touched. It did
 * not matter while the outro was the 8-word save-only line. On 2026-08-06 the
 * IG format spec replaced that with the send-first two-verb CTA
 * ("Send this to the one you'd build with. Save it for the night you're doing
 * it alone. Waitlist in bio." = 21 words), which needs ~5.7s. At a fixed 2.4s
 * that outro demands ~730 wpm against a 250 wpm ceiling — the mandated CTA was
 * literally unrenderable, and no amount of authoring could fix it.
 */
export function outroSeconds(spec: ReelSpec): number {
  return readableSeconds(spec.outro, OUTRO_SECONDS);
}

/** Total frames for a spec — intro + body + outro. */
export function durationInFramesFor(spec: ReelSpec): number {
  const seconds = INTRO_SECONDS + bodySeconds(spec) + outroSeconds(spec);
  return Math.round(seconds * FPS);
}
