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
        // Theater base — near-black background, never pure black
        bg: {
          DEFAULT: "#0a0e14",
          raised: "#0d1218",
        },
        // Cyan/teal accent family — active state, header text, ring grid
        accent: {
          DEFAULT: "#5eead4",
          dim: "#2dd4bf",
          deep: "#0d9488",
          edge: "rgba(94, 234, 212, 0.22)",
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
        wide2: "0.22em",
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
