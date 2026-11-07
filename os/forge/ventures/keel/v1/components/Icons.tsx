import {
  BULB_D,
  FAVICON_BULB_D,
  FAVICON_FIN_D,
  FIN_D,
  LOCKUP_SYMBOL_TRANSFORM,
  LOCKUP_VIEWBOX,
  LOCKUP_WORDMARK_TRANSFORM,
  WATERLINE_RECT,
  WORDMARK_SHAPES,
} from "@/lib/brand/icons";

// UI glyphs, and the Keel mark from the brand kit (os/forge/ventures/keel/brand/logo). The mark's
// geometry lives in lib/brand/icons.ts, pinned to the brand files by tests. Colors come from the
// tokens: waterline, fin and wordmark in currentColor (ink), the bulb in --k-ballast. The bulb is
// brass or it is the mono color, nothing else (BRAND.md section 5).

export type IconName = "check" | "clock" | "x" | "dot" | "pen" | "bell" | "download" | "out" | "play" | "mail" | "link" | "prev" | "next" | "phone";

export function Icon({ name, size = 16 }: { name: IconName; size?: number }) {
  const p = {
    width: size,
    height: size,
    viewBox: "0 0 16 16",
    fill: "none",
    stroke: "currentColor",
    strokeWidth: 1.75,
    strokeLinecap: "round" as const,
    strokeLinejoin: "round" as const,
    "aria-hidden": true,
    focusable: "false" as const,
  };
  switch (name) {
    case "check":
      return <svg {...p}><path d="M3.5 8.5l3 3 6-7" /></svg>;
    case "clock":
      return <svg {...p}><circle cx="8" cy="8" r="5.75" /><path d="M8 5v3.25l2 1.25" /></svg>;
    case "x":
      return <svg {...p}><path d="M4.5 4.5l7 7M11.5 4.5l-7 7" /></svg>;
    case "pen":
      return <svg {...p}><path d="M10.5 3.25l2.25 2.25-7 7H3.5v-2.25z" /></svg>;
    case "bell":
      return <svg {...p}><path d="M4.25 11.5V7.25a3.75 3.75 0 017.5 0v4.25l1 1H3.25z" /><path d="M6.75 13.75a1.25 1.25 0 002.5 0" /></svg>;
    case "download":
      return <svg {...p}><path d="M8 2.75v7.5M5 7.5l3 3 3-3M3.25 13.25h9.5" /></svg>;
    case "out":
      return <svg {...p}><path d="M6.5 3.25H3.75v9.5H6.5M9.5 5.25L12.25 8 9.5 10.75M12 8H6.25" /></svg>;
    case "play":
      return <svg {...p}><path d="M5.25 3.75v8.5l7-4.25z" /></svg>;
    case "mail":
      return <svg {...p}><rect x="2.25" y="3.75" width="11.5" height="8.5" rx="1.5" /><path d="M2.75 4.75L8 8.75l5.25-4" /></svg>;
    case "link":
      return <svg {...p}><path d="M9.25 3.25h3.5v3.5M12.5 3.5L7.5 8.5M11.25 9.5v3.25h-8v-8H6.5" /></svg>;
    case "prev":
      return <svg {...p}><path d="M10 3.5L5.5 8l4.5 4.5" /></svg>;
    case "next":
      return <svg {...p}><path d="M6 3.5L10.5 8 6 12.5" /></svg>;
    case "phone":
      return <svg {...p}><rect x="4.25" y="1.75" width="7.5" height="12.5" rx="1.75" /><path d="M7 11.75h2" /></svg>;
    default:
      return <svg {...p}><circle cx="8" cy="8" r="4.25" /></svg>;
  }
}

/**
 * The symbol: a waterline, the raked fin, the brass ballast bulb. 24 px and up draws the 32-unit
 * geometry; below 24 px it draws the favicon's pixel-grid redraw (BRAND.md: minimum symbol 24 px).
 */
export function Mark({ size = 24 }: { size?: number }) {
  const small = size < 24;
  return (
    <svg
      className="mark"
      width={size}
      height={size}
      viewBox={small ? "0 0 16 16" : "0 0 32 32"}
      aria-hidden="true"
      focusable="false"
    >
      {small ? (
        <>
          <rect x="0" y="4" width="16" height="1" fill="currentColor" />
          <path d={FAVICON_FIN_D} fill="currentColor" />
          <path d={FAVICON_BULB_D} className="mark-bulb" />
        </>
      ) : (
        <>
          <rect {...WATERLINE_RECT} fill="currentColor" />
          <path d={FIN_D} fill="currentColor" />
          <path d={BULB_D} className="mark-bulb" />
        </>
      )}
    </svg>
  );
}

/** Symbol plus the drawn wordmark. Labelled "Keel" for assistive tech; never retyped in a font. */
export function Lockup({ height = 24, label = "Keel" }: { height?: number; label?: string | null }) {
  const width = Math.round((height * 97) / 26);
  return (
    <svg
      className="lockup"
      width={width}
      height={height}
      viewBox={LOCKUP_VIEWBOX}
      role={label ? "img" : undefined}
      aria-label={label ?? undefined}
      aria-hidden={label ? undefined : true}
      focusable="false"
    >
      <g transform={LOCKUP_SYMBOL_TRANSFORM}>
        <rect {...WATERLINE_RECT} fill="currentColor" />
        <path d={FIN_D} fill="currentColor" />
        <path d={BULB_D} className="mark-bulb" />
      </g>
      <g transform={LOCKUP_WORDMARK_TRANSFORM} fill="currentColor">
        {WORDMARK_SHAPES.map((s, i) => ("rect" in s ? <rect key={i} {...s.rect} /> : <path key={i} d={s.d} />))}
      </g>
    </svg>
  );
}
