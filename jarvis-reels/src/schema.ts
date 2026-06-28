import { z } from "zod";

/**
 * The reel spec — the single contract between the drafting agents
 * (aston / ferrari / midas) and the renderer. An agent emits one of these as
 * JSON; Remotion renders it. Nothing else is needed to produce the MP4.
 */
export const reelSchema = z.object({
  brand: z.enum(["auctus", "altego"]).describe("Which brand palette + wordmark to use."),
  hook: z.string().min(1).describe("The opening line — the scroll-stopper."),
  cards: z
    .array(
      z.object({
        text: z.string().min(1).describe("The card's main line."),
        sub: z.string().optional().describe("Optional smaller supporting line."),
        image: z.string().optional().describe("Optional background still — a URL or a baked-in data: URI. Usually filled by the renderer from imagePrompt."),
        imagePrompt: z.string().optional().describe("Optional text prompt for a free background still; render.mjs fetches it from Pollinations and bakes it into `image`."),
      }),
    )
    .min(1)
    .max(6)
    .describe("The body cards — one idea each."),
  outro: z.string().min(1).describe("Closing line / call to action."),
  secondsPerCard: z.number().min(1.5).max(5).default(2.6).describe("Seconds each body card holds."),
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

/** Total frames for a spec — intro + each card + outro. */
export function durationInFramesFor(spec: ReelSpec): number {
  const cards = spec.cards?.length ?? 1;
  const spc = spec.secondsPerCard ?? 2.6;
  const seconds = INTRO_SECONDS + cards * spc + OUTRO_SECONDS;
  return Math.round(seconds * FPS);
}
