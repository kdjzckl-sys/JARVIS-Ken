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
        // Command Bridge - Bruce Wayne: matte black + gunmetal
        bg: {
          DEFAULT: "#0a0a0d",
          raised: "rgba(22, 23, 28, 0.55)",
        },
        // Bat-gold accent + cold-steel secondary; edge glows gold
        accent: {
          DEFAULT: "#e8b34a",
          glow: "#5c7185",
          dim: "#c9962f",
          deep: "#8a6a1e",
          edge: "rgba(232, 179, 74, 0.18)",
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
