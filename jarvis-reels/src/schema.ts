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

const stillFields = {
  image: z
    .string()
    .optional()
    .describe("Optional background still — a URL or baked-in data: URI. Usually filled by the renderer from imagePrompt."),
  imagePrompt: z
    .string()
    .optional()
    .describe("Optional text prompt for a free background still; render.mjs fetches it from Pollinations and bakes it into `image`."),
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
        ...stillFields,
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
      ...stillFields,
    })
    .optional()
    .describe("Payload for the 'stat' template."),

  // ── quote template ──────────────────────────────────────────────────────
  quote: z
    .object({
      text: z.string().min(1).describe("The quote / POV line — the hero of the frame."),
      attribution: z.string().optional().describe("Who said it, or the byline."),
      ...stillFields,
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
export const INTRO_SECONDS = 2.2;
export const OUTRO_SECONDS = 2.4;
export const STAT_SECONDS = 3.8;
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
function bodySeconds(spec: ReelSpec): number {
  if (spec.template === "stat") return STAT_SECONDS;
  if (spec.template === "quote") return QUOTE_SECONDS;
  const cards = spec.cards?.length ?? 1;
  return Math.max(1, cards) * (spec.secondsPerCard ?? 2.6);
}

/** Total frames for a spec — intro + body + outro. */
export function durationInFramesFor(spec: ReelSpec): number {
  const seconds = INTRO_SECONDS + bodySeconds(spec) + OUTRO_SECONDS;
  return Math.round(seconds * FPS);
}
