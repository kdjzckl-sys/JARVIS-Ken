// The Keel mark and app icons, from the brand kit (os/forge/ventures/keel/brand/logo/*.svg). The
// brand folder sits outside this deployable package, so the geometry is copied here once and
// tests/brand-icons.test.ts checks every path and color below against the brand files, so the two
// can't drift. Rendered to PNG by app/brand-icon/[file]/route.tsx (next/og, no dependency).

export const BRAND = {
  /** Night page: manifest background_color + theme_color, the splash, below the icon's waterline. */
  bg: "#091d1f",
  /** Night surface: above the icon's waterline. */
  surface: "#0f2628",
  /** Foam: waterline and fin on dark. */
  ink: "#e7f1ee",
  /** Brass: the ballast bulb. */
  ballast: "#e4bb65",
} as const;

/** The symbol on its 32-unit grid (keel-symbol*.svg). */
export const FIN_D = "M11 8H19L18 20.5H14Z";
export const BULB_D = "M5 23C5 21.3 6.6 20 8.5 20H19C22.6 20 25.8 21.4 28 23C25.8 24.6 22.6 26 19 26H8.5C6.6 26 5 24.7 5 23Z";
export const WATERLINE_RECT = { x: 2, y: 4, width: 28, height: 2 } as const;

/**
 * The drawn wordmark (keel-wordmark*.svg, viewBox "0 3 57 26"): a 24-unit cap height, one 3.4-unit
 * stroke, both e crossbars level (the waterline again). It is a drawing; the UI never retypes "Keel"
 * in a font. tests/brand-ui.test.ts pins every shape here to the brand file.
 */
export const WORDMARK_VIEWBOX = "0 3 57 26";
export const WORDMARK_SHAPES: ReadonlyArray<{ rect: { x: number; y: number; width: number; height: number } } | { d: string }> = [
  { rect: { x: 0, y: 4, width: 3.4, height: 24 } },
  { d: "M11.9 4H16.19L1.7 22.81V17.24Z" },
  { d: "M7.204 12.882L9.554 9.831L17.81 28H14.08Z" },
  { d: "M32.6 20A7.8 8.4 0 1 0 30.315 25.94L27.911 23.536A4.4 5 0 1 1 29.2 20Z" },
  { rect: { x: 19.8, y: 18.6, width: 12.7, height: 2.8 } },
  { d: "M50.8 20A7.8 8.4 0 1 0 48.515 25.94L46.111 23.536A4.4 5 0 1 1 47.4 20Z" },
  { rect: { x: 38, y: 18.6, width: 12.7, height: 2.8 } },
  { rect: { x: 53.6, y: 3.4, width: 3.4, height: 24.6 } },
];
/** The lockup (keel-lockup*.svg, viewBox "0 3 97 26"): the symbol scaled 1.0909, the wordmark at x 39.5. */
export const LOCKUP_VIEWBOX = "0 3 97 26";
export const LOCKUP_SYMBOL_TRANSFORM = "translate(-2.182 -0.364) scale(1.0909)";
export const LOCKUP_WORDMARK_TRANSFORM = "translate(39.5 0)";

/** The 16 px favicon, redrawn on the pixel grid (keel-favicon-16.svg). */
export const FAVICON_FIN_D = "M5.5 6H9.5L9 10.25H7Z";
export const FAVICON_BULB_D =
  "M2.5 11.5C2.5 10.65 3.3 10 4.25 10H9.5C11.3 10 12.9 10.7 14 11.5C12.9 12.3 11.3 13 9.5 13H4.25C3.3 13 2.5 12.35 2.5 11.5Z";

/** The app-icon composition on 512 units (keel-app-icon*.svg): surface above the waterline at y 146-166. */
const ICON_BODY =
  `<rect width="512" height="512" fill="${BRAND.bg}"/>` +
  `<rect width="512" height="146" fill="${BRAND.surface}"/>` +
  `<rect y="146" width="512" height="20" fill="${BRAND.ink}"/>`;
const ICON_MARK =
  `<g transform="translate(96 106) scale(10)">` +
  `<path d="${FIN_D}" fill="${BRAND.ink}"/>` +
  `<path d="${BULB_D}" fill="${BRAND.ballast}"/>` +
  `</g>`;

/** purpose "maskable": full bleed, no transparency, no corner radius; the OS cuts the shape. */
export function maskableIconSvg(): string {
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">${ICON_BODY}${ICON_MARK}</svg>`;
}

/** purpose "any": the same composition on a pre-rounded tile (radius 112 = 22%). */
export function anyIconSvg(): string {
  return (
    `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">` +
    `<defs><clipPath id="keel-tile"><rect width="512" height="512" rx="112"/></clipPath></defs>` +
    `<g clip-path="url(#keel-tile)">${ICON_BODY}</g>${ICON_MARK}</svg>`
  );
}

/** Below 24 px: the pixel-grid favicon on its tile. */
export function faviconSvg(): string {
  return (
    `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16" width="16" height="16">` +
    `<rect width="16" height="16" rx="3.5" fill="${BRAND.bg}"/>` +
    `<rect y="4" width="16" height="1" fill="${BRAND.ink}"/>` +
    `<path d="${FAVICON_FIN_D}" fill="${BRAND.ink}"/>` +
    `<path d="${FAVICON_BULB_D}" fill="${BRAND.ballast}"/></svg>`
  );
}

/**
 * Android's status-bar badge uses the alpha channel only: the mono symbol in white on transparent,
 * inset so it reads at 24 dp.
 */
export function badgeSvg(): string {
  const w = WATERLINE_RECT;
  return (
    `<svg xmlns="http://www.w3.org/2000/svg" viewBox="-2 -3 36 36" width="96" height="96">` +
    `<rect x="${w.x}" y="${w.y}" width="${w.width}" height="${w.height}" fill="#ffffff"/>` +
    `<path d="${FIN_D}" fill="#ffffff"/><path d="${BULB_D}" fill="#ffffff"/></svg>`
  );
}

export type IconVariant = "any" | "maskable" | "favicon" | "badge";

/** Every PNG the app serves: file name -> variant and pixel size. */
export const ICON_FILES = {
  "any-192.png": { variant: "any", size: 192 },
  "any-512.png": { variant: "any", size: 512 },
  "maskable-192.png": { variant: "maskable", size: 192 },
  "maskable-512.png": { variant: "maskable", size: 512 },
  // iOS masks the home-screen icon itself and shows black behind transparency: full bleed.
  "apple-180.png": { variant: "maskable", size: 180 },
  "favicon-32.png": { variant: "any", size: 32 },
  "favicon-16.png": { variant: "favicon", size: 16 },
  "badge-96.png": { variant: "badge", size: 96 },
} as const satisfies Record<string, { variant: IconVariant; size: number }>;

export type IconFile = keyof typeof ICON_FILES;

export function iconSvg(variant: IconVariant): string {
  if (variant === "maskable") return maskableIconSvg();
  if (variant === "favicon") return faviconSvg();
  if (variant === "badge") return badgeSvg();
  return anyIconSvg();
}

export const ICON_BASE = "/brand-icon";
export const iconUrl = (file: IconFile | "icon.svg") => `${ICON_BASE}/${file}`;
