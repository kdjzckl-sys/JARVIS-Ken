import type { Config } from "tailwindcss";

const config: Config = {
  content: [
    "./app/**/*.{ts,tsx}",
    "./components/**/*.{ts,tsx}",
    "./hooks/**/*.{ts,tsx}",
    "./config/**/*.{ts,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        // Cinematic Minimal base — deeper near-black, never pure black
        bg: {
          DEFAULT: "#08090c",
          raised: "#0e1014",
        },
        // Cool accent, used sparingly; edge is a neutral hairline, not tinted
        accent: {
          DEFAULT: "#6ee7ff",
          dim: "#38bdf8",
          deep: "#0e7490",
          edge: "rgba(255, 255, 255, 0.07)",
        },
        // Agent brand colors — restrained saturation (kept in sync with config/agents.ts)
        agent: {
          mercedes: "#d4d4d8",
          bmw: "#4a8cff",
          aston: "#0a7a3f",
          ferrari: "#ff2a2a",
          bugatti: "#2a5cd1",
        },
      },
      fontFamily: {
        mono: ["ui-monospace", "SFMono-Regular", "Menlo", "monospace"],
      },
      letterSpacing: {
        // Calmer than the old 0.22em terminal tracking — minimal, not shouty
        wide2: "0.12em",
      },
      keyframes: {
        "ring-spin": {
          "0%": { transform: "rotate(0deg)" },
          "100%": { transform: "rotate(360deg)" },
        },
        "ring-spin-rev": {
          "0%": { transform: "rotate(0deg)" },
          "100%": { transform: "rotate(-360deg)" },
        },
      },
      animation: {
        "ring-spin": "ring-spin 120s linear infinite",
        "ring-spin-rev": "ring-spin-rev 90s linear infinite",
      },
    },
  },
  plugins: [],
};

export default config;
