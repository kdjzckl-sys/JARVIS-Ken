import type { Config } from "tailwindcss";

const config: Config = {
  content: ["./app/**/*.{ts,tsx}", "./components/**/*.{ts,tsx}"],
  theme: {
    extend: {
      colors: {
        ground: "var(--ground)",
        ink: "var(--ink)",
        mute: "var(--mute)",
        rule: "var(--rule)",
        ok: "var(--tick-ok)",
        fail: "var(--tick-fail)",
      },
      fontFamily: {
        display: ["var(--font-display)", "sans-serif"],
        text: ["var(--font-text)", "sans-serif"],
      },
    },
  },
  plugins: [],
};

export default config;
