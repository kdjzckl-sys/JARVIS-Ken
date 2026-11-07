import React from "react";
import { AbsoluteFill, Audio, Sequence, interpolate, staticFile, useCurrentFrame } from "remotion";
import { DepthField, HugeText3D, LEVEL_RE, LevelBadge3D, Stage, TitleCard3D, clamp01, mixHex, settle, type Box3D } from "./three";

/**
 * ChannelEpisode: AI Job Security channel composition (ai-job-security-channel venture).
 * Additive: registered only by channelIndex.ts; no existing composition is touched.
 * Data-only props, produced by os/forge/ventures/ai-job-security-channel/render/make.mjs from
 * contracts/scene.schema.json. Spreadsheet and chat UIs are drawn in code (no screenshots, no brand logos).
 * Audio is resolved with staticFile() against a --public-dir that points at renders/<ep>/ (no media in this repo).
 * Pass colors: amber = Manual, blue = AI, green = Both / verified, red = error.
 */
export const CH_FPS = 30;

export type ChColor = "amber" | "blue" | "green" | "red" | "white" | "muted";
type Timing = { at?: number; until?: number };
export type ChElement = Timing &
  (
    | { kind: "title_card"; title: string; subtitle?: string; color?: ChColor }
    | { kind: "motion_text"; text: string; size?: "small" | "medium" | "huge"; color?: ChColor }
    | {
        kind: "spreadsheet";
        columns: string[];
        rows: (string | number)[][];
        formulas?: Record<string, string>;
        highlights?: { cells: string[]; color: ChColor; at?: number }[];
        selected?: string;
        formula_bar?: string;
        visible_rows?: number;
        caption?: string;
      }
    | { kind: "chat"; model_label: string; prompt: string; response?: string; code?: boolean }
    | { kind: "checklist"; title?: string; items: { text: string; state?: "todo" | "pass" | "fail"; at?: number }[] }
    | {
        kind: "compare";
        left: { label: string; value: string | number; sub?: string; color?: ChColor };
        right: { label: string; value: string | number; sub?: string; color?: ChColor };
        gap?: { label: string; color?: ChColor };
      }
    | { kind: "source_card"; claim: string; source: string; date: string; tag: "MEASURED" | "FORECAST" | "FETCHED" | "SEARCH-ONLY" }
  );
export type ChSection = {
  id: string;
  pass: "intro" | "manual" | "ai" | "both" | "outro";
  from: number; // frames
  frames: number;
  audio: string | null; // path relative to the public dir
  elements: ChElement[];
  vo?: string; // narration text, burned in as captions
  vo_frames?: number; // frames the narration audio actually runs
};
export type ChannelProps = {
  width: number;
  height: number;
  durationInFrames: number;
  title: string;
  sections: ChSection[];
  disclosure: { label: string; model_label?: string; voice_note?: string };
  synthetic: boolean;
  /**
   * Optional render mode, never written by make.mjs, so every existing props.json gets the default "3d":
   *   "3d"   = WebGL title cards / huge text / level badge + WebGL depth background + CSS-3D panel moves
   *   "hero" = same, minus the always-on WebGL background (the cheap fallback if 3D cost is too high)
   *   "2d"   = the original flat renderer, unchanged
   */
  fx?: "3d" | "hero" | "2d";
};

export const channelDuration = (p: ChannelProps) => Math.max(1, p.durationInFrames);

const C = {
  bg: "#0a0d14",
  panel: "#121826",
  panel2: "#171e2f",
  line: "#252d42",
  text: "#e9edf6",
  muted: "#8d97ae",
  amber: "#f5b84b",
  blue: "#5aa2ff",
  green: "#4ad28a",
  red: "#ff5d6c",
  white: "#e9edf6",
};
const col = (c?: ChColor, fallback: ChColor = "white") => C[c ?? fallback];
const SANS = `"Segoe UI", "Helvetica Neue", Arial, system-ui, sans-serif`;
const MONO = `Consolas, "Cascadia Mono", "Courier New", monospace`;
const PASS_COLOR: Record<ChSection["pass"], string> = { intro: C.white, manual: C.amber, ai: C.blue, both: C.green, outro: C.white };

type Ctx = { k: number; portrait: boolean; accent: string; fps: number; fx: "3d" | "hero" | "2d"; W: number; H: number };
const sec = (n: number | undefined, fps: number, d: number) => Math.round((n ?? d) * fps);

/** Fade/slide wrapper driven by the section-relative frame. Returns null outside the element's window. (2D mode) */
const Timed: React.FC<{ el: Timing; frames: number; ctx: Ctx; style?: React.CSSProperties; children: React.ReactNode }> = ({ el, frames, ctx, style, children }) => {
  const f = useCurrentFrame();
  const start = sec(el.at, ctx.fps, 0);
  const end = el.until === undefined ? frames : sec(el.until, ctx.fps, 0);
  if (f >= end) return null;
  const fin = interpolate(f, [start, start + 9], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const fout = interpolate(f, [end - 7, end], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const y = (1 - fin) * 14 * ctx.k;
  return <div style={{ opacity: Math.min(fin, fout), transform: `translateY(${y}px)`, ...style }}>{children}</div>;
};

/**
 * 3D wrapper. "panel": the element swings in from depth on a spring (tilted back, turned, pushed away), lands on an
 * exact identity rotation so text is read flat, holds with a slow camera dolly (pure push-in, no skew), and tilts
 * away on exit. "fade": opacity only (the WebGL overlays animate themselves). Not mounted outside its window.
 */
const Timed3D: React.FC<{ el: Timing; frames: number; ctx: Ctx; mode: "panel" | "fade"; idx?: number; style?: React.CSSProperties; children: React.ReactNode }> = ({ el, frames, ctx, mode, idx = 0, style, children }) => {
  const f = useCurrentFrame();
  const start = sec(el.at, ctx.fps, 0);
  const end = el.until === undefined ? frames : sec(el.until, ctx.fps, 0);
  if (f < start || f >= end) return null;
  const fin = interpolate(f, [start, start + 9], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const fout = interpolate(f, [end - 7, end], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  if (mode === "fade") return <div style={{ opacity: Math.min(fin, fout), ...style }}>{children}</div>;
  const { k } = ctx;
  const p = settle(f - start, ctx.fps, { damping: 15, stiffness: 105, mass: 0.9 });
  const q = interpolate(f, [end - 9, end], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const dir = idx % 2 === 0 ? 1 : -1;
  const rx = (1 - p) * 34 - q * 22;
  const ry = (1 - p) * -16 * dir;
  const z = (1 - p) * -560 * k - q * 320 * k + interpolate(f, [start + 30, Math.max(start + 31, end)], [0, 36 * k], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const y = (1 - p) * 60 * k;
  const flat = rx === 0 && ry === 0;
  const transform = flat && z === 0 && y === 0 ? undefined : `perspective(${1700 * k}px) translate3d(0, ${y}px, ${z}px) rotateX(${rx}deg) rotateY(${ry}deg)`;
  return <div style={{ opacity: Math.min(fin, fout, clamp01(p * 2.5)), transform, transformOrigin: "50% 65%", ...style }}>{children}</div>;
};

/** Frames elapsed since an element appeared (>= 0). */
const useLocal = (el: Timing, ctx: Ctx) => Math.max(0, useCurrentFrame() - sec(el.at, ctx.fps, 0));

const Pill: React.FC<{ color: string; children: React.ReactNode; k: number; solid?: boolean }> = ({ color, children, k, solid }) => (
  <span
    style={{
      display: "inline-block", padding: `${4 * k}px ${14 * k}px`, borderRadius: 999, fontSize: 22 * k, fontWeight: 700,
      letterSpacing: 1.2 * k, color: solid ? C.bg : color, background: solid ? color : "transparent", border: `${2 * k}px solid ${color}`,
    }}
  >
    {children}
  </span>
);

const Panel: React.FC<{ k: number; style?: React.CSSProperties; children: React.ReactNode }> = ({ k, style, children }) => (
  <div style={{ background: C.panel, border: `${2 * k}px solid ${C.line}`, borderRadius: 18 * k, ...style }}>{children}</div>
);

/* ---------------- element: title card ---------------- */
const TitleCard: React.FC<{ el: Extract<ChElement, { kind: "title_card" }>; ctx: Ctx }> = ({ el, ctx }) => {
  const { k } = ctx;
  const f = useLocal(el, ctx);
  const bar = interpolate(f, [4, 26], [0, 1], { extrapolateRight: "clamp" });
  const c = col(el.color, "white");
  return (
    <div style={{ textAlign: "center", padding: `0 ${60 * k}px` }}>
      <div style={{ height: 6 * k, width: 260 * k * bar, background: c, margin: `0 auto ${34 * k}px`, borderRadius: 4 * k }} />
      <div style={{ fontSize: (ctx.portrait ? 84 : 92) * k, fontWeight: 800, lineHeight: 1.08, color: C.text, letterSpacing: -1 * k }}>{el.title}</div>
      {el.subtitle ? <div style={{ marginTop: 28 * k, fontSize: 38 * k, color: C.muted, fontWeight: 500 }}>{el.subtitle}</div> : null}
    </div>
  );
};

/* ---------------- element: motion text ---------------- */
const MotionText: React.FC<{ el: Extract<ChElement, { kind: "motion_text" }>; ctx: Ctx }> = ({ el, ctx }) => {
  const { k } = ctx;
  const f = useLocal(el, ctx);
  const sz = el.size === "huge" ? (ctx.portrait ? 150 : 170) : el.size === "small" ? 38 : 72;
  const s = interpolate(f, [0, 14], [0.94, 1], { extrapolateRight: "clamp" });
  return (
    <div style={{ textAlign: "center", padding: `0 ${50 * k}px`, transform: `scale(${s})` }}>
      <div style={{ fontSize: sz * k, fontWeight: 800, lineHeight: 1.1, color: col(el.color), letterSpacing: -1 * k }}>{el.text}</div>
    </div>
  );
};

/* ---------------- element: spreadsheet ---------------- */
const letter = (i: number) => String.fromCharCode(65 + i);
const addr = (c: number, r: number) => `${letter(c)}${r}`;

const Spreadsheet: React.FC<{ el: Extract<ChElement, { kind: "spreadsheet" }>; ctx: Ctx }> = ({ el, ctx }) => {
  const { k, portrait } = ctx;
  const f = useLocal(el, ctx);
  const nShow = Math.min(14, el.visible_rows ?? el.rows.length, el.rows.length);
  const rowH = (portrait ? 40 : 42) * k;
  const fs = (portrait ? 24 : 26) * k;
  const hl: Record<string, string> = {};
  for (const h of el.highlights ?? []) {
    if (f >= sec(h.at, ctx.fps, 0)) for (const c of h.cells) hl[c] = col(h.color);
  }
  const sel = el.selected;
  const bar = el.formula_bar ?? (sel ? el.formulas?.[sel] ?? valueAt(el, sel) : "");
  const nCols = el.columns.length;
  const cell = (key: string, text: string, header: boolean, numeric: boolean) => {
    const c = hl[key];
    return (
      <div
        key={key}
        style={{
          flex: 1, minWidth: 0, height: rowH, display: "flex", alignItems: "center", justifyContent: numeric ? "flex-end" : "flex-start",
          padding: `0 ${10 * k}px`, boxSizing: "border-box", fontSize: fs, fontWeight: header ? 700 : 500,
          color: header ? C.muted : C.text, background: c ? `${c}2e` : header ? C.panel2 : "transparent",
          borderRight: `${1.5 * k}px solid ${C.line}`, borderBottom: `${1.5 * k}px solid ${C.line}`,
          outline: c ? `${3 * k}px solid ${c}` : sel === key ? `${3 * k}px solid ${C.blue}` : "none", outlineOffset: -3 * k,
          whiteSpace: "pre", overflow: "hidden", textOverflow: "clip", fontVariantNumeric: "tabular-nums", zIndex: c ? 2 : 0,
        }}
      >
        {text}
      </div>
    );
  };
  return (
    <Panel k={k} style={{ overflow: "hidden", width: "100%" }}>
      <div style={{ display: "flex", alignItems: "center", height: 50 * k, background: C.panel2, borderBottom: `${1.5 * k}px solid ${C.line}`, fontSize: 24 * k }}>
        <div style={{ width: 110 * k, textAlign: "center", color: C.text, fontWeight: 700, borderRight: `${1.5 * k}px solid ${C.line}`, lineHeight: `${50 * k}px` }}>{sel ?? ""}</div>
        <div style={{ width: 64 * k, textAlign: "center", color: C.muted, fontStyle: "italic", fontFamily: SANS }}>fx</div>
        <div style={{ flex: 1, minWidth: 0, color: C.text, fontFamily: MONO, whiteSpace: "pre", overflow: "hidden" }}>{bar}</div>
      </div>
      <div style={{ display: "flex" }}>
        <div style={{ width: 56 * k, flexShrink: 0 }}>
          {[...Array(nShow + 2)].map((_, i) => (
            <div key={i} style={{ height: rowH, display: "flex", alignItems: "center", justifyContent: "center", fontSize: fs * 0.85, color: C.muted, background: C.panel2, borderRight: `${1.5 * k}px solid ${C.line}`, borderBottom: `${1.5 * k}px solid ${C.line}` }}>
              {i === 0 ? "" : i}
            </div>
          ))}
        </div>
        <div style={{ flex: 1, minWidth: 0 }}>
          <div style={{ display: "flex" }}>{el.columns.map((_, c) => cell(`L${c}`, letter(c), true, false))}</div>
          <div style={{ display: "flex" }}>{el.columns.map((h, c) => cell(addr(c, 1), h, true, false))}</div>
          {el.rows.slice(0, nShow).map((row, r) => (
            <div key={r} style={{ display: "flex" }}>
              {el.columns.map((_, c) => {
                const v = row[c];
                return cell(addr(c, r + 2), v === undefined ? "" : String(v), false, typeof v === "number" || /^-?[\d,]+(\.\d+)?%?$/.test(String(v ?? "")));
              })}
            </div>
          ))}
        </div>
      </div>
      {el.rows.length > nShow ? <div style={{ fontSize: 20 * k, color: C.muted, padding: `${6 * k}px ${14 * k}px` }}>{el.rows.length - nShow} more rows not shown</div> : null}
      {el.caption ? <div style={{ fontSize: 26 * k, color: C.text, padding: `${12 * k}px ${16 * k}px`, borderTop: `${1.5 * k}px solid ${C.line}` }}>{el.caption}</div> : null}
    </Panel>
  );
};

function valueAt(el: Extract<ChElement, { kind: "spreadsheet" }>, cellAddr: string): string {
  const m = /^([A-Z]+)(\d+)$/.exec(cellAddr);
  if (!m) return "";
  const c = m[1].charCodeAt(0) - 65;
  const r = Number(m[2]);
  if (r === 1) return el.columns[c] ?? "";
  const v = el.rows[r - 2]?.[c];
  return v === undefined ? "" : String(v);
}

/* ---------------- element: chat panel ---------------- */
const Chat: React.FC<{ el: Extract<ChElement, { kind: "chat" }>; ctx: Ctx }> = ({ el, ctx }) => {
  const { k, portrait } = ctx;
  const f = useLocal(el, ctx);
  const cps = 46 / ctx.fps; // chars per frame
  const pChars = Math.min(el.prompt.length, Math.floor(f * cps * 1.3));
  const pDone = Math.ceil(el.prompt.length / (cps * 1.3));
  const resp = el.response ?? "";
  const rStart = pDone + 12;
  const rChars = Math.max(0, Math.min(resp.length, Math.floor((f - rStart) * Math.max(cps * 2, resp.length / (3.2 * ctx.fps)))));
  const fs = (portrait ? 28 : 30) * k;
  return (
    <Panel k={k} style={{ width: "100%", overflow: "hidden" }}>
      <div style={{ display: "flex", alignItems: "center", gap: 12 * k, padding: `${14 * k}px ${20 * k}px`, background: C.panel2, borderBottom: `${1.5 * k}px solid ${C.line}` }}>
        <span style={{ width: 14 * k, height: 14 * k, borderRadius: 14 * k, background: C.blue }} />
        <span style={{ fontSize: 24 * k, fontWeight: 700, color: C.text }}>{el.model_label}</span>
        <span style={{ marginLeft: "auto", fontSize: 20 * k, color: C.muted }}>chat</span>
      </div>
      <div style={{ padding: 22 * k, display: "flex", flexDirection: "column", gap: 18 * k }}>
        <div style={{ alignSelf: "flex-end", maxWidth: "88%", background: "#22407a", borderRadius: 16 * k, padding: `${14 * k}px ${18 * k}px`, fontSize: fs, lineHeight: 1.35, color: C.text }}>
          {el.prompt.slice(0, pChars)}
          {pChars < el.prompt.length ? <span style={{ opacity: f % 16 < 8 ? 1 : 0 }}>|</span> : null}
        </div>
        {resp && f >= rStart ? (
          <div style={{ alignSelf: "flex-start", maxWidth: "92%", background: C.panel2, border: `${1.5 * k}px solid ${C.line}`, borderRadius: 16 * k, padding: `${14 * k}px ${18 * k}px`, fontSize: el.code ? fs * 0.92 : fs, fontFamily: el.code ? MONO : SANS, lineHeight: 1.4, color: C.text, whiteSpace: "pre-wrap", wordBreak: "break-word" }}>
            {resp.slice(0, rChars)}
            {rChars < resp.length ? <span style={{ opacity: f % 16 < 8 ? 1 : 0 }}>|</span> : null}
          </div>
        ) : null}
      </div>
    </Panel>
  );
};

/* ---------------- element: checklist ---------------- */
const Mark: React.FC<{ state: "todo" | "pass" | "fail"; k: number; p: number }> = ({ state, k, p }) => {
  const s = 40 * k;
  const c = state === "pass" ? C.green : state === "fail" ? C.red : C.muted;
  return (
    <svg width={s} height={s} viewBox="0 0 40 40" style={{ flexShrink: 0 }}>
      <circle cx="20" cy="20" r="17" fill="none" stroke={c} strokeWidth="3" />
      {state === "pass" ? <path d="M11 21 L18 28 L30 13" fill="none" stroke={c} strokeWidth="4" strokeLinecap="round" strokeLinejoin="round" strokeDasharray="40" strokeDashoffset={40 * (1 - p)} /> : null}
      {state === "fail" ? <path d="M13 13 L27 27 M27 13 L13 27" fill="none" stroke={c} strokeWidth="4" strokeLinecap="round" strokeDasharray="42" strokeDashoffset={42 * (1 - p)} /> : null}
    </svg>
  );
};

const Checklist: React.FC<{ el: Extract<ChElement, { kind: "checklist" }>; ctx: Ctx }> = ({ el, ctx }) => {
  const { k, portrait } = ctx;
  const fAbs = useCurrentFrame();
  const base = sec(el.at, ctx.fps, 0);
  return (
    <Panel k={k} style={{ width: "100%", padding: `${22 * k}px ${28 * k}px` }}>
      {el.title ? <div style={{ fontSize: 34 * k, fontWeight: 800, color: C.text, marginBottom: 16 * k }}>{el.title}</div> : null}
      {el.items.map((it, i) => {
        const t0 = base + sec(it.at, ctx.fps, i * 0.6);
        const vis = interpolate(fAbs, [t0, t0 + 8], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
        const p = interpolate(fAbs, [t0 + 18, t0 + 30], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
        const state = fAbs >= t0 + 18 ? it.state ?? "todo" : "todo";
        return (
          <div key={i} style={{ display: "flex", alignItems: "center", gap: 18 * k, padding: `${10 * k}px 0`, opacity: vis, transform: `translateX(${(1 - vis) * -20 * k}px)` }}>
            <Mark state={state} k={k} p={state === "todo" ? 1 : p} />
            <div style={{ fontSize: (portrait ? 32 : 34) * k, color: state === "fail" ? C.red : C.text, fontWeight: 600, lineHeight: 1.2 }}>{it.text}</div>
          </div>
        );
      })}
    </Panel>
  );
};

/* ---------------- element: side-by-side compare ---------------- */
const Compare: React.FC<{ el: Extract<ChElement, { kind: "compare" }>; ctx: Ctx }> = ({ el, ctx }) => {
  const { k, portrait } = ctx;
  const f = useLocal(el, ctx);
  const gapIn = interpolate(f, [18, 30], [0, 1], { extrapolateRight: "clamp" });
  const Side: React.FC<{ s: typeof el.left; delay: number }> = ({ s, delay }) => {
    const o = interpolate(f, [delay, delay + 10], [0, 1], { extrapolateRight: "clamp" });
    return (
      <Panel k={k} style={{ flex: 1, padding: `${24 * k}px ${20 * k}px`, textAlign: "center", opacity: o, borderColor: col(s.color, "muted") }}>
        <div style={{ fontSize: 26 * k, color: C.muted, fontWeight: 700, letterSpacing: 1 * k, textTransform: "uppercase" }}>{s.label}</div>
        <div style={{ fontSize: (portrait ? 70 : 82) * k, fontWeight: 800, color: col(s.color), margin: `${10 * k}px 0`, fontVariantNumeric: "tabular-nums" }}>{String(s.value)}</div>
        {s.sub ? <div style={{ fontSize: 26 * k, color: C.muted }}>{s.sub}</div> : null}
      </Panel>
    );
  };
  return (
    <div style={{ width: "100%" }}>
      <div style={{ display: "flex", gap: 24 * k, alignItems: "stretch" }}>
        <Side s={el.left} delay={0} />
        <Side s={el.right} delay={8} />
      </div>
      {el.gap ? (
        <div style={{ textAlign: "center", marginTop: 22 * k, opacity: gapIn }}>
          <Pill color={col(el.gap.color, "red")} k={k * 1.5} solid>{el.gap.label}</Pill>
        </div>
      ) : null}
    </div>
  );
};

/**
 * Compare in 3D space: the two panels fly in from depth on opposite sides, swing round and land facing each other at
 * a shallow 5 degree V (readable: numbers keep about 99% of their width), the gap pill pops forward toward the
 * camera, and the camera drifts across the pair so the panels and the pill parallax against each other.
 */
const Compare3D: React.FC<{ el: Extract<ChElement, { kind: "compare" }>; ctx: Ctx }> = ({ el, ctx }) => {
  const { k, portrait, fps } = ctx;
  const f = useLocal(el, ctx);
  const pL = settle(f, fps, { damping: 15, stiffness: 95 });
  const pR = settle(f, fps, { damping: 15, stiffness: 95 }, 8);
  const pG = settle(f, fps, { damping: 11, stiffness: 140 }, 18);
  const drift = interpolate(f, [24, 24 + 8 * fps], [40, 60], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const ANG = 5;
  const Side: React.FC<{ s: typeof el.left; p: number; dir: 1 | -1 }> = ({ s, p, dir }) => (
    <Panel
      k={k}
      style={{
        flex: 1, padding: `${24 * k}px ${20 * k}px`, textAlign: "center", borderColor: col(s.color, "muted"),
        opacity: clamp01(p * 1.8), transformOrigin: dir === 1 ? "100% 50%" : "0% 50%",
        transform: `translate3d(${(1 - p) * -300 * k * dir}px, 0, ${(1 - p) * -760 * k}px) rotateY(${dir * (ANG + (1 - p) * 62)}deg)`,
        boxShadow: `0 ${24 * k}px ${60 * k}px rgba(0,0,0,0.45)`,
      }}
    >
      <div style={{ fontSize: 26 * k, color: C.muted, fontWeight: 700, letterSpacing: 1 * k, textTransform: "uppercase" }}>{s.label}</div>
      <div style={{ fontSize: (portrait ? 70 : 82) * k, fontWeight: 800, color: col(s.color), margin: `${10 * k}px 0`, fontVariantNumeric: "tabular-nums" }}>{String(s.value)}</div>
      {s.sub ? <div style={{ fontSize: 26 * k, color: C.muted }}>{s.sub}</div> : null}
    </Panel>
  );
  return (
    <div style={{ width: "100%", perspective: 1500 * k, perspectiveOrigin: `${drift}% 45%` }}>
      <div style={{ display: "flex", gap: 30 * k, alignItems: "stretch", transformStyle: "preserve-3d" }}>
        <Side s={el.left} p={pL} dir={1} />
        <Side s={el.right} p={pR} dir={-1} />
      </div>
      {el.gap ? (
        <div style={{ textAlign: "center", marginTop: 26 * k, opacity: clamp01(pG * 2), transform: `translate3d(0, ${(1 - pG) * 50 * k}px, ${(1 - pG) * -500 * k + pG * 90 * k}px) rotateX(${(1 - pG) * 70}deg)` }}>
          <span style={{ display: "inline-block", boxShadow: `0 ${16 * k}px ${40 * k}px rgba(0,0,0,0.5)`, borderRadius: 999 }}>
            <Pill color={col(el.gap.color, "red")} k={k * 1.5} solid>{el.gap.label}</Pill>
          </span>
        </div>
      ) : null}
    </div>
  );
};

/* ---------------- element: source card ---------------- */
const SourceCard: React.FC<{ el: Extract<ChElement, { kind: "source_card" }>; ctx: Ctx }> = ({ el, ctx }) => {
  const { k } = ctx;
  const tagColor = el.tag === "MEASURED" || el.tag === "FETCHED" ? C.green : C.amber;
  return (
    <Panel k={k} style={{ width: "100%", padding: `${22 * k}px ${28 * k}px`, borderLeft: `${8 * k}px solid ${tagColor}` }}>
      <div style={{ display: "flex", alignItems: "center", gap: 14 * k, marginBottom: 12 * k }}>
        <Pill color={tagColor} k={k}>{el.tag}</Pill>
        <span style={{ fontSize: 24 * k, color: C.muted }}>SOURCE</span>
      </div>
      <div style={{ fontSize: 40 * k, fontWeight: 700, color: C.text, lineHeight: 1.25 }}>{el.claim}</div>
      <div style={{ marginTop: 14 * k, fontSize: 26 * k, color: C.muted }}>{el.source}, {el.date}</div>
    </Panel>
  );
};

/* ---------------- section ---------------- */
const Element: React.FC<{ el: ChElement; ctx: Ctx }> = ({ el, ctx }) => {
  switch (el.kind) {
    case "title_card": return <TitleCard el={el} ctx={ctx} />;
    case "motion_text": return <MotionText el={el} ctx={ctx} />;
    case "spreadsheet": return <Spreadsheet el={el} ctx={ctx} />;
    case "chat": return <Chat el={el} ctx={ctx} />;
    case "checklist": return <Checklist el={el} ctx={ctx} />;
    case "compare": return ctx.fx === "2d" ? <Compare el={el} ctx={ctx} /> : <Compare3D el={el} ctx={ctx} />;
    case "source_card": return <SourceCard el={el} ctx={ctx} />;
  }
};

/* ---------------- burned-in captions ---------------- */
// Phrase chunks of up to 6 words, timed by character weight across the narration audio (TTS gives no word
// timings). The current word is lit in the pass color. Kenneth 2026-11-06: clips had no captions and no hook.
const chunkWords = (vo: string) => {
  const out: string[][] = [];
  let cur: string[] = [];
  for (const w of vo.split(/\s+/).filter(Boolean)) {
    cur.push(w);
    if (cur.length >= 6 || (cur.length >= 3 && /[.!?;:,]$/.test(w))) { out.push(cur); cur = []; }
  }
  if (cur.length) out.push(cur);
  return out;
};

const Captions: React.FC<{ s: ChSection; ctx: Ctx; top: number }> = ({ s, ctx, top }) => {
  const f = useCurrentFrame();
  const { k, portrait } = ctx;
  if (!s.vo) return null;
  const speak = Math.max(1, s.vo_frames || s.frames);
  if (f >= speak) return null;
  const chunks = chunkWords(s.vo);
  const w8 = (c: string[]) => c.join(" ").length + 3;
  const total = chunks.reduce((a, c) => a + w8(c), 0);
  let acc = 0;
  let idx = chunks.length - 1;
  let a0 = 0;
  let a1 = speak;
  for (let i = 0; i < chunks.length; i++) {
    const b = ((acc + w8(chunks[i])) / total) * speak;
    if (f < b) { idx = i; a0 = (acc / total) * speak; a1 = b; break; }
    acc += w8(chunks[i]);
  }
  const ch = chunks[idx];
  const len = ch.join(" ").length;
  const at = ((f - a0) / Math.max(1, a1 - a0)) * len;
  let cum = 0;
  let wi = ch.length - 1;
  for (let i = 0; i < ch.length; i++) { cum += ch[i].length + 1; if (at < cum) { wi = i; break; } }
  const fs = (portrait ? 58 : 46) * k;
  return (
    <div style={{ position: "absolute", left: (portrait ? 48 : 220) * k, right: (portrait ? 48 : 220) * k, top, display: "flex", justifyContent: "center" }}>
      <div style={{ display: "flex", flexWrap: "wrap", justifyContent: "center", gap: `${4 * k}px ${0.3 * fs}px`, padding: `${12 * k}px ${22 * k}px`, borderRadius: 16 * k, background: "rgba(5,8,14,0.78)", fontSize: fs, fontWeight: 800, lineHeight: 1.18, textAlign: "center" }}>
        {ch.map((w, i) => (
          <span key={i} style={{ color: i === wi ? (ctx.accent === C.white ? C.amber : ctx.accent) : C.text }}>{w}</span>
        ))}
      </div>
    </div>
  );
};

const isOverlay = (e: ChElement) => e.kind === "title_card" || (e.kind === "motion_text" && e.size === "huge");

const LEVEL_COLOR: Record<string, string> = { "1": C.amber, "2": C.blue, "3": C.green };
const PASS_LABEL: Record<string, string> = { "1": "By hand", "2": "With AI", "3": "AI does it" };

/** A title card or huge motion text drawn in WebGL. "Level N" / "PASS N" title cards become the 3D level badge. */
const Overlay3D: React.FC<{ el: ChElement; ctx: Ctx; box: Box3D; frames: number; pass: ChSection["pass"] }> = ({ el, ctx, box, frames, pass }) => {
  const start = sec(el.at, ctx.fps, 0);
  const end = el.until === undefined ? frames : sec(el.until, ctx.fps, 0);
  const f = useCurrentFrame() - start;
  const span = Math.max(1, end - start);
  if (el.kind === "title_card") {
    const m = LEVEL_RE.exec(el.title);
    if (m) {
      const label = m[2].trim() || PASS_LABEL[m[1]];
      return <LevelBadge3D box={box} f={f} span={span} digit={m[1]} label={label} subtitle={el.subtitle} color={LEVEL_COLOR[m[1]]} />;
    }
    const side = el.color && el.color !== "white" ? col(el.color) : PASS_COLOR[pass] === C.white ? "#6b7896" : PASS_COLOR[pass];
    return <TitleCard3D box={box} f={f} span={span} title={el.title} subtitle={el.subtitle} bar={col(el.color, "white")} side={side} />;
  }
  if (el.kind === "motion_text") return <HugeText3D box={box} f={f} span={span} text={el.text} face={col(el.color)} />;
  return null;
};

const SectionBody: React.FC<{ s: ChSection; ctx: Ctx; bodyTop: number; capTop: number }> = ({ s, ctx, bodyTop, capTop }) => {
  const { k, portrait } = ctx;
  // Vertical clips are watched on a phone: elements render about 28% larger so they fill the frame.
  const ectx: Ctx = portrait ? { ...ctx, k: k * 1.28 } : ctx;
  const overlays = s.elements.filter(isOverlay);
  const flow = s.elements.filter((e) => !isOverlay(e));
  const wide = (e: ChElement) => (e.kind === "spreadsheet" ? 2 : 1);
  // the body stops above the caption band (portrait: also clear of the Shorts/Reels UI at the bottom)
  const bodyBottom = (portrait ? 610 : 200) * k;
  if (ctx.fx !== "2d") {
    const box: Box3D = { w: ctx.W, h: ctx.H - bodyTop - bodyBottom, k: ectx.k, portrait, fps: ctx.fps, text: C.text, muted: C.muted };
    return (
      <>
        {flow.length > 0 ? (
          <div style={{ position: "absolute", left: 0, right: 0, top: bodyTop, bottom: bodyBottom, padding: `0 ${(portrait ? 36 : 72) * k}px`, display: "flex", flexDirection: portrait ? "column" : "row", gap: 28 * k, alignItems: portrait ? "stretch" : "center", justifyContent: "center" }}>
            {flow.map((e, i) => (
              <Timed3D key={i} el={e} frames={s.frames} ctx={ectx} mode="panel" idx={i} style={{ flex: portrait ? "0 0 auto" : wide(e), minWidth: 0, display: "flex", justifyContent: "center", alignItems: "center" }}>
                <Element el={e} ctx={ectx} />
              </Timed3D>
            ))}
          </div>
        ) : null}
        {overlays.map((e, i) => (
          <Timed3D key={`o${i}`} el={e} frames={s.frames} ctx={ectx} mode="fade" style={{ position: "absolute", left: 0, right: 0, top: bodyTop, bottom: bodyBottom, background: flow.length > 0 ? `linear-gradient(to bottom, ${C.bg}00 0%, ${C.bg}f2 6%, ${C.bg}f2 94%, ${C.bg}00 100%)` : "transparent" }}>
            <Overlay3D el={e} ctx={ectx} box={box} frames={s.frames} pass={s.pass} />
          </Timed3D>
        ))}
        <Captions s={s} ctx={ctx} top={capTop} />
      </>
    );
  }
  return (
    <>
      {flow.length > 0 ? (
        <div style={{ position: "absolute", left: 0, right: 0, top: bodyTop, bottom: bodyBottom, padding: `0 ${(portrait ? 36 : 72) * k}px`, display: "flex", flexDirection: portrait ? "column" : "row", gap: 28 * k, alignItems: portrait ? "stretch" : "center", justifyContent: "center" }}>
          {flow.map((e, i) => (
            <Timed key={i} el={e} frames={s.frames} ctx={ectx} style={{ flex: portrait ? "0 0 auto" : wide(e), minWidth: 0, display: "flex", justifyContent: "center", alignItems: "center" }}>
              <Element el={e} ctx={ectx} />
            </Timed>
          ))}
        </div>
      ) : null}
      {overlays.map((e, i) => (
        <Timed key={`o${i}`} el={e} frames={s.frames} ctx={ectx} style={{ position: "absolute", left: 0, right: 0, top: bodyTop, bottom: bodyBottom, display: "flex", alignItems: "center", justifyContent: "center", background: flow.length > 0 ? `${C.bg}f2` : "transparent" }}>
          <Element el={e} ctx={ectx} />
        </Timed>
      ))}
      <Captions s={s} ctx={ctx} top={capTop} />
    </>
  );
};

// Kenneth 2026-11-06: the channel teaches one skill at three levels (by hand, with AI step by step, AI does most of it).
const PASSES: { id: "manual" | "ai" | "both"; label: string; color: string }[] = [
  { id: "manual", label: "1 BY HAND", color: C.amber },
  { id: "ai", label: "2 WITH AI", color: C.blue },
  { id: "both", label: "3 AI DOES IT", color: C.green },
];

export const ChannelEpisode: React.FC<ChannelProps> = (props) => {
  const { width, height, sections, disclosure, synthetic } = props;
  const frame = useCurrentFrame();
  const portrait = height > width;
  const k = portrait ? width / 1080 : width / 1920;
  const fps = CH_FPS;
  const curIdx = Math.max(0, sections.findIndex((s) => frame >= s.from && frame < s.from + s.frames));
  const cur = sections.find((s) => frame >= s.from && frame < s.from + s.frames) ?? sections[sections.length - 1];
  const accent = PASS_COLOR[cur.pass];
  const fx = props.fx ?? "3d";
  const ctx: Ctx = { k, portrait, accent, fps, fx, W: width, H: height };
  const barH = (portrait ? 84 : 78) * k;
  const footTop = portrait; // portrait: disclosure sits under the pass bar, clear of the shorts UI at the bottom
  const bodyTop = barH + (portrait ? 64 * k : 8 * k);
  // 3D: the depth field's tint cross-fades from the previous pass color over 20 frames; the active pass pill flips in
  const prev = sections[curIdx - 1];
  const since = frame - cur.from;
  const gridTint = (c: string) => (c === C.white ? "#6b7896" : c);
  const fieldTint = prev && prev.pass !== cur.pass ? mixHex(gridTint(PASS_COLOR[prev.pass]), gridTint(accent), clamp01(since / 20)) : gridTint(accent);
  const flip = fx !== "2d" && prev && prev.pass !== cur.pass ? 1 - settle(since, fps, { damping: 12, stiffness: 140 }) : 0;
  return (
    <AbsoluteFill style={{ background: C.bg, fontFamily: SANS, color: C.text }}>
      {fx === "3d" ? (
        <Stage width={width} height={height} pose={{ yaw: Math.sin(frame / 260) * 2.2, pitch: Math.cos(frame / 330) * 1.2, dolly: 1 - 0.02 * Math.sin(frame / 400) }}>
          <DepthField width={width} height={height} frame={frame} accent={fieldTint} bg={C.bg} />
        </Stage>
      ) : null}
      <AbsoluteFill style={{ background: `radial-gradient(ellipse at 50% 0%, ${accent}1a 0%, transparent 62%)` }} />
      {/* top bar: three passes */}
      <div style={{ position: "absolute", left: 0, right: 0, top: 0, height: barH, display: "flex", alignItems: "center", gap: 14 * k, padding: `0 ${(portrait ? 36 : 64) * k}px`, borderBottom: `${2 * k}px solid ${C.line}`, background: fx === "3d" ? `${C.bg}cc` : undefined }}>
        {PASSES.map((p) => {
          const on = cur.pass === p.id;
          const tf = on && flip > 0.001 ? `perspective(${420 * k}px) rotateX(${flip * -120}deg)` : undefined;
          return (
            <span key={p.id} style={{ display: "inline-block", transform: tf, fontSize: 24 * k, fontWeight: 800, letterSpacing: 2 * k, padding: `${7 * k}px ${18 * k}px`, borderRadius: 999, color: on ? C.bg : C.muted, background: on ? p.color : "transparent", border: `${2 * k}px solid ${on ? p.color : C.line}` }}>
              {p.label}
            </span>
          );
        })}
        {!portrait ? <span style={{ marginLeft: "auto", fontSize: 24 * k, color: C.muted, fontWeight: 600, maxWidth: "50%", whiteSpace: "nowrap", overflow: "hidden", textOverflow: "ellipsis" }}>{props.title}</span> : null}
      </div>

      {sections.map((s) => (
        <Sequence key={s.id + s.from} from={s.from} durationInFrames={s.frames} layout="none">
          {s.audio ? <Audio src={staticFile(s.audio)} /> : null}
          <SectionBody s={s} ctx={ctx} bodyTop={bodyTop} capTop={portrait ? 1340 * k : height - 186 * k} />
        </Sequence>
      ))}

      {/* persistent disclosure: always on, every frame */}
      <div style={{ position: "absolute", left: (portrait ? 36 : 64) * k, right: (portrait ? 36 : 64) * k, ...(footTop ? { top: barH + 14 * k } : { bottom: 26 * k }), display: "flex", alignItems: "center", gap: 14 * k, fontSize: 22 * k, color: C.muted }}>
        <span style={{ display: "inline-flex", alignItems: "center", gap: 10 * k, padding: `${6 * k}px ${16 * k}px`, borderRadius: 999, border: `${2 * k}px solid ${C.line}`, background: `${C.panel}ee`, color: C.text, fontWeight: 700 }}>
          <span style={{ width: 12 * k, height: 12 * k, borderRadius: 12 * k, background: accent }} />
          {disclosure.label}
        </span>
        {disclosure.voice_note ? <span>{disclosure.voice_note}</span> : null}
        <span style={{ marginLeft: "auto", textAlign: "right" }}>
          {[disclosure.model_label, synthetic ? "Synthetic data" : null].filter(Boolean).join("  |  ")}
        </span>
      </div>
    </AbsoluteFill>
  );
};
