import fs from "node:fs";
import path from "node:path";
import { describe, expect, it } from "vitest";
import { createElement } from "react";
import { renderToStaticMarkup } from "react-dom/server";
import { LOCKUP_SYMBOL_TRANSFORM, LOCKUP_VIEWBOX, LOCKUP_WORDMARK_TRANSFORM, WORDMARK_SHAPES, WORDMARK_VIEWBOX } from "@/lib/brand/icons";
import { Lockup, Mark } from "@/components/Icons";

// The brand kit (os/forge/ventures/keel/brand/) applied to the app, pinned so the two can't drift:
// the tokens, the drawn wordmark, the two-voice type rule, brass for the decision only, the control
// order, and the voice rules on every visible string.

const ROOT = process.cwd();
const BRAND = path.join(ROOT, "..", "brand");
const read = (...p: string[]) => fs.readFileSync(path.join(...p), "utf8");
const lf = (s: string) => s.replace(/\r\n/g, "\n");
const css = read(ROOT, "app", "globals.css");

/** Every CSS rule as [selector, body], comments and at-rule wrappers stripped. */
function rules(src: string): Array<[string, string]> {
  const out: Array<[string, string]> = [];
  const clean = src.replace(/\/\*[\s\S]*?\*\//g, "");
  for (const m of clean.matchAll(/([^{}]+)\{([^{}]*)\}/g)) out.push([m[1]!.trim(), m[2]!]);
  return out;
}

function files(dir: string, ext: RegExp): string[] {
  const out: string[] = [];
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    const p = path.join(dir, e.name);
    if (e.isDirectory()) out.push(...files(p, ext));
    else if (ext.test(e.name)) out.push(p);
  }
  return out;
}

describe("tokens and logo come from the brand kit", () => {
  it("app/brand-tokens.css is a byte copy of brand/tokens.css", () => {
    expect(lf(read(ROOT, "app", "brand-tokens.css"))).toBe(lf(read(BRAND, "tokens.css")));
  });

  it("the layout loads the tokens before the app sheet", () => {
    const layout = read(ROOT, "app", "layout.tsx");
    const t = layout.indexOf('import "./brand-tokens.css"');
    expect(t).toBeGreaterThan(-1);
    expect(t).toBeLessThan(layout.indexOf('import "./globals.css"'));
  });

  it("the drawn wordmark and lockup are the brand files' shapes, element for element", () => {
    const shape = (s: { rect: { x: number; y: number; width: number; height: number } } | { d: string }) =>
      "rect" in s ? `rect ${s.rect.x} ${s.rect.y} ${s.rect.width} ${s.rect.height}` : `path ${s.d}`;
    const fromSvg = (svg: string) =>
      [...svg.matchAll(/<(rect|path)\b([^>]*)\/>/g)].map(([, tag, attrs]) => {
        const a = (k: string) => new RegExp(`\\b${k}="([^"]*)"`).exec(attrs!)?.[1] ?? "0";
        return tag === "rect" ? `rect ${Number(a("x"))} ${Number(a("y"))} ${Number(a("width"))} ${Number(a("height"))}` : `path ${a("d")}`;
      });
    const wordmark = read(BRAND, "logo", "keel-wordmark.svg");
    expect(wordmark).toContain(`viewBox="${WORDMARK_VIEWBOX}"`);
    expect(fromSvg(wordmark)).toEqual(WORDMARK_SHAPES.map(shape));
    const lockup = read(BRAND, "logo", "keel-lockup-mono.svg");
    expect(lockup).toContain(`viewBox="${LOCKUP_VIEWBOX}"`);
    expect(lockup).toContain(`transform="${LOCKUP_SYMBOL_TRANSFORM}"`);
    expect(lockup).toContain(`transform="${LOCKUP_WORDMARK_TRANSFORM}"`);
    // The rendered lockup draws the same shapes and is labelled, not typed.
    const html = renderToStaticMarkup(createElement(Lockup, { height: 24 }));
    expect(html).toContain('aria-label="Keel"');
    expect(html).toContain(`viewBox="${LOCKUP_VIEWBOX}"`);
    for (const s of WORDMARK_SHAPES) if ("d" in s) expect(html).toContain(s.d);
    expect(html).not.toMatch(/<text\b/);
  });

  it("the bulb is ballast brass; below 24 px the mark draws the favicon geometry", () => {
    expect(renderToStaticMarkup(createElement(Mark, { size: 32 }))).toContain('viewBox="0 0 32 32"');
    expect(renderToStaticMarkup(createElement(Mark, { size: 20 }))).toContain('viewBox="0 0 16 16"');
    expect(rules(css).find(([s]) => s === ".mark-bulb")?.[1]).toMatch(/fill:\s*var\(--k-ballast\)/);
  });

  it("no screen retypes the wordmark in a font, and the prototype palette is gone", () => {
    for (const f of [...files(path.join(ROOT, "components"), /\.tsx$/), ...files(path.join(ROOT, "app"), /\.(tsx|css)$/)]) {
      if (f.endsWith("brand-tokens.css")) continue;
      const src = read(f);
      expect(src, f).not.toMatch(/className="wordmark"/);
      expect(src, f).not.toMatch(/var\(--(harbor|frame|hull|deck|rope|rope-2|foam|mist|fog|brass|brass-ink|sky|coral|serif|sans|display)\)/);
    }
  });
});

describe("the sheet follows the brand's rules", () => {
  it("two voices: the serif only on drafts and quoted mail", () => {
    const serif = rules(css)
      .filter(([, body]) => /var\(--k-font-serif\)/.test(body))
      .flatMap(([sel]) => sel.split(",").map((s) => s.trim()));
    expect(serif.sort()).toEqual([".draft-body", ".excerpt-text", ".source-text"]);
  });

  it("brass fills Approve and nothing else", () => {
    const fills = rules(css)
      .filter(([, body]) => /background(-color)?:\s*var\(--k-accent(-hover)?\)/.test(body))
      .map(([sel]) => sel);
    expect(fills.length).toBeGreaterThan(0);
    for (const sel of fills) expect(sel, sel).toMatch(/^(@media[^{]*\s)?\.btn-approve(:hover:not\(:disabled\))?$/);
  });

  it("only the Read-only badge (and the switch track) is a pill", () => {
    const pills = rules(css)
      .filter(([, body]) => /border-radius:\s*var\(--k-radius-pill\)/.test(body))
      .map(([sel]) => sel);
    expect(pills.sort()).toEqual([".perm-badge", ".switch"]);
  });

  it("every bottom-anchored or top-inset rule says what happens when env() reads 0", () => {
    const raw = css;
    for (const m of raw.matchAll(/env\(safe-area-inset-(top|bottom)/g)) {
      const before = raw.slice(Math.max(0, m.index - 900), m.index);
      expect(before, `env() at ${m.index}`).toMatch(/0px|reads 0|inset reading/);
    }
  });

  it("disabled buttons keep a written reason, never a faded fill", () => {
    const d = rules(css).find(([s]) => s === ".btn:disabled")?.[1] ?? "";
    expect(d).toMatch(/dashed var\(--k-line-strong\)/);
    expect(d).not.toMatch(/opacity/);
  });
});

describe("the console's controls", () => {
  const src = read(ROOT, "components", "Console.tsx");
  it("Kill, Hold, then Approve (on the right, where the thumb lands)", () => {
    const bar = src.slice(src.indexOf('className="actions actions-decide"'));
    const k = bar.indexOf("btn btn-kill");
    const h = bar.indexOf("btn btn-hold");
    const a = bar.indexOf("btn btn-approve");
    expect(k).toBeGreaterThan(-1);
    expect(k).toBeLessThan(h);
    expect(h).toBeLessThan(a);
  });
  it("Approve says its consequence; the reason for a locked Approve is written beside it", () => {
    // Mail's consequence is per hand-off path (computer: Gmail; phone: the Gmail app or the mail app),
    // written once in lib/copy.ts and picked by the console from the device's own path.
    const copy = read(ROOT, "lib", "copy.ts");
    expect(copy).toContain('"gmail-web": "Opens Gmail. You press send."');
    expect(copy).toContain('"gmail-app": "Opens the Gmail app. You press send."');
    expect(copy).toContain('"mail-app": "Opens your mail app. You press send."');
    expect(src).toMatch(/: APPROVE_SUB_BY_PATH\[path\];/);
    expect(src).toContain("Opens the event in Google Calendar. You save it.");
    expect(src).toContain("Approve is ready a moment after a card opens.");
    expect(src).toMatch(/aria-describedby="decide-status"/);
  });
  // BRAND.md 2026-11-06 defect: the third tab was cut off at 390 px with its count hidden. Measured
  // fix (BUILDLOG): under 520 px the age chip drops out of sight and three tabs fit; more tabs scroll
  // and the strip fades the edge that has more.
  it("at phone width the tabs fit: the age chip is hidden but still read out; overflow shows a fade", () => {
    const phone = lf(css).match(/@media \(max-width: 519px\) \{\n([\s\S]*?)\n\}/);
    expect(phone, "a multi-rule max-width: 519px block").not.toBeNull();
    expect(phone![1]).toMatch(/\.tab-age \{ display: none; \}/);
    expect(phone![1]).toMatch(/\.tab \{ padding: 0 10px; gap: 6px; \}/);
    expect(src).toMatch(/aria-label=\{`\$\{t\.label\}: \$\{t\.count\} open\$\{age \? `, oldest/);
    const masked = rules(css).filter(([sel]) => sel.startsWith(".tabstrip[data-more-"));
    expect(masked.map(([s]) => s).sort()).toEqual([
      ".tabstrip[data-more-left]",
      ".tabstrip[data-more-left][data-more-right]",
      ".tabstrip[data-more-right]",
    ]);
    for (const [, body] of masked) expect(body).toMatch(/(^|\s)mask-image: linear-gradient/);
    expect(src).toContain('el.toggleAttribute("data-more-left", el.scrollLeft > 1);');
    expect(src).toContain('el.toggleAttribute("data-more-right", el.scrollLeft < max - 1);');
    expect(src).toMatch(/className="tabstrip"[^>]*ref=\{stripRef\}/);
  });
});

describe("voice: every visible string", () => {
  // brand/BRAND.md section 3, rules 5 and 6.
  const visible = [
    ...files(path.join(ROOT, "components"), /\.tsx$/),
    ...files(path.join(ROOT, "app"), /\.tsx$/),
    path.join(ROOT, "lib", "copy.ts"),
    path.join(ROOT, "lib", "grant-copy.ts"),
    path.join(ROOT, "lib", "push", "notify.ts"),
    path.join(ROOT, "lib", "push", "sender.ts"),
  ];
  const strip = (s: string) => s.replace(/\/\*[\s\S]*?\*\//g, "").replace(/(^|[^:"'`])\/\/.*$/gm, "$1");

  it("no hype words, no apologies, no exclamation marks, no emoji", () => {
    for (const f of visible) {
      const src = strip(read(f));
      expect(src, f).not.toMatch(/\bOops\b|Something went wrong|supercharge|effortless|seamless|\bmagic\b|\bunlock|\b10x\b|inbox zero|crushing it|\bsorry\b/i);
      expect(src, f).not.toMatch(/\bAI\b/);
      expect(src, f).not.toMatch(/[A-Za-z]!(?=["'`\s<])/);
      expect(src, f).not.toMatch(/[\u{1F300}-\u{1FAFF}\u{2600}-\u{27BF}]/u);
    }
  });

  it("Keel never says it handled, cleared or replied to anything", () => {
    for (const f of visible) {
      expect(strip(read(f)), f).not.toMatch(/Keel (handled|handles|cleared|clears|replied|takes care)/);
    }
  });
});
