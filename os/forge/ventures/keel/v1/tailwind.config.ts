import type { Config } from "tailwindcss";

// The brand kit's tokens (app/brand-tokens.css, a copy of os/forge/ventures/keel/brand/tokens.css).
// The values live as CSS variables, so light and dark switch with the system; Tailwind only names them.
const config: Config = {
  content: ["./app/**/*.{ts,tsx}", "./components/**/*.{ts,tsx}"],
  theme: {
    extend: {
      colors: {
        bg: "var(--k-bg)",
        "bg-sunk": "var(--k-bg-sunk)",
        surface: "var(--k-surface)",
        "surface-raised": "var(--k-surface-raised)",
        line: "var(--k-line)",
        "line-strong": "var(--k-line-strong)",
        ink: "var(--k-ink)",
        "ink-2": "var(--k-ink-2)",
        "ink-3": "var(--k-ink-3)",
        accent: "var(--k-accent)",
        "accent-hover": "var(--k-accent-hover)",
        "on-accent": "var(--k-on-accent)",
        "accent-text": "var(--k-accent-text)",
        hold: "var(--k-hold)",
        "hold-tint": "var(--k-hold-tint)",
        kill: "var(--k-kill)",
        "kill-tint": "var(--k-kill-tint)",
        "fill-in": "var(--k-fill-in)",
        "fill-in-ink": "var(--k-fill-in-ink)",
        focus: "var(--k-focus)",
        ballast: "var(--k-ballast)",
      },
      fontFamily: {
        sans: ["var(--k-font-sans)"],
        serif: ["var(--k-font-serif)"],
      },
      borderRadius: {
        mark: "var(--k-radius-mark)",
        control: "var(--k-radius-control)",
        button: "var(--k-radius-button)",
        card: "var(--k-radius-card)",
        sheet: "var(--k-radius-sheet)",
      },
      transitionDuration: {
        press: "var(--k-dur-press)",
        state: "var(--k-dur-state)",
        settle: "var(--k-dur-settle)",
        tide: "var(--k-dur-tide)",
      },
    },
  },
  plugins: [],
};

export default config;
