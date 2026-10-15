// Alt. Ego brand-system proposal: hand-authored mark geometry.
// Every mark is a 0 0 100 100 viewBox (lockups excepted). Foreground = currentColor,
// accent = class "ae-accent" (default gold). Source paths for the v1 mark and the outlined
// Michroma / Inter Tight wordmark are READ from Alt.-Ego-/assets/brand (never written).
import { readFileSync } from 'node:fs';

export const BRAND_DIR = 'C:/Users/lionelke/Downloads/Alt.-Ego-/assets/brand';

export const C = {
  ink: '#0B0A12',
  paper: '#F2EFFA',
  violet: '#9D7FFF',
  violetDeep: '#6B4FE8',
  cyan: '#6FE2FF',
  gold: '#E8B84B',
  goldDeep: '#7E5E17', // gold for text/marks on paper (see README contrast table)
};

const ds = (file) => [...readFileSync(`${BRAND_DIR}/${file}`, 'utf8').matchAll(/ d="([^"]+)"/g)].map((m) => m[1]);
const [TAG_MARK, TAG_WORD, TAG_LINE] = ds('logo-tagline.svg');
export const MARK_D = ds('logo-mark.svg')[0];
export const WORD_D = TAG_WORD; // ALT. EGO, Michroma outlines, font units (cap = 75)
export const LINE_D = TAG_LINE; // CHASING GREATNESS, Inter Tight outlines

// Split the wordmark into letters so the period can carry the accent.
const sub = WORD_D.split(/(?=M)/);
const isPeriod = (s) => s.startsWith('M325.55 0');
export const WORD_NO_PERIOD = sub.filter((s) => !isPeriod(s)).join('');
export const WORD_PERIOD = sub.find(isPeriod);
export const A_D = sub.slice(0, 2).join(''); // Michroma A outer + counter, x 3.13..103.13, y -75..0

// ---------- base set: Simplified figure ----------
// ~20 nodes vs ~190 in v1. Arms thickened at the hands, two legs merged into one swept
// taper, head enlarged and kept floating (gap ~2.4u). Built for 16-48px and photo overlays.
export const SIMPLIFIED_BODY =
  'M3.6 6.4L9.4 7.4Q26.4 14.4 41.8 20.2Q50 18.9 58.2 20.2Q73.6 14.4 90.6 7.4L96.4 6.4' +
  'L94.8 11.2Q77.6 18.9 61.2 27.2Q57.4 35.6 57.3 41.4Q59.9 45.2 60 49.6' +
  'Q60.6 72.4 62.6 94.4L59.2 93.4Q47.2 74.6 41.4 49.6Q42.7 45.2 42.7 41.4' +
  'Q42.6 35.6 38.8 27.2Q22.4 18.9 5.2 11.2Z';
export const SIMPLIFIED_HEAD = 'M43.6 11.2a6.4 6.4 0 1 0 12.8 0a6.4 6.4 0 1 0 -12.8 0Z';

// ---------- base set: Sub-mark "The Reach" ----------
// The figure reduced to its one gesture: floating head, rising arms, and the torso
// finishing in the swept leg-flick (the asymmetry that keeps it off the crucifix).
export const REACH_BODY =
  'M3 30.4L9.8 31Q27.6 38.6 42.2 45.4Q50 44 57.8 45.4Q72.4 38.6 90.2 31L97 30.4' +
  'L95.2 35.6Q77.4 43.6 60.8 52.4Q57.6 63 59.8 72.4Q62.6 81.6 70.6 89.2' +
  'Q56.6 84.6 50.6 73.6Q45 63 39.2 52.4Q22.6 43.6 4.8 35.6Z';
export const REACH_HEAD = 'M42.8 33.6a7.2 7.2 0 1 0 14.4 0a7.2 7.2 0 1 0 -14.4 0Z';

// ---------- Alt A: AE ligature monogram (Michroma geometry) ----------
// Stem 9.38u, bars 7.81u, cap 75u: the same numbers Michroma uses for L and E, so the
// monogram sits in the wordmark's family. Left diagonal = the A; the A's right leg becomes
// the E's stem. Font units, y up = negative. Width 3.13..122.
const AE_FU = [
  // every polygon is clockwise on screen, so overlaps union under nonzero fill
  'M3.13 0L46.88 -75L57.81 -75L14.06 0Z', // A diagonal
  'M48.43 -75L57.81 -75L57.81 0L48.43 0Z', // shared stem (A right leg = E stem)
  'M46.88 -75L121.1 -75L121.1 -67.19L46.88 -67.19Z', // E top bar
  'M57.81 -42.19L118.4 -42.19L118.4 -34.38L57.81 -34.38Z', // E middle bar
  'M57.81 -7.81L122.5 -7.81L122.5 0L57.81 0Z', // E bottom bar
  'M24 -25L48.43 -25L48.43 -17.19L20 -17.19Z', // A crossbar, starts inside the diagonal
].join('');
export const AE_D = AE_FU; // used with transform

// ---------- Alt C: Prism (three worlds) ----------
// One triangle, three facets split at an off-centre point: Astra (left facet, Know Yourself),
// Brotherhood (right facet, Prove Yourself), Higher-Self (base, Build Yourself: the ground
// the other two stand on). The apex sits right of centre so the glyph leans forward
// instead of sitting as a static pyramid; the facets are exploded by unequal gaps.
function tri(p) { return `M${p[0][0]} ${p[0][1]}L${p[1][0]} ${p[1][1]}L${p[2][0]} ${p[2][1]}Z`; }
const T = { a: [60, 7], l: [5, 91], r: [95, 91] };
const G = [(T.a[0] + T.l[0] + T.r[0]) / 3, (T.a[1] + T.l[1] + T.r[1]) / 3 + 6];
const mv = (p, dx, dy) => p.map(([x, y]) => [+(x + dx).toFixed(2), +(y + dy).toFixed(2)]);
export const PRISM = {
  astra: tri(mv([T.a, T.l, G], -2.4, -1.6)),
  brotherhood: tri(mv([T.a, G, T.r], 3.4, -3.2)),
  higher: tri(mv([T.l, T.r, G], 0, 2.6)),
};
