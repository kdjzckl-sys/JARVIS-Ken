import type { Config } from "tailwindcss";

// Tokens come from the council prototype (os/forge/ventures/keel/prototype/index.html).
// The values live as CSS variables in app/globals.css; Tailwind only names them.
const config: Config = {
  content: ["./app/**/*.{ts,tsx}", "./components/**/*.{ts,tsx}"],
  theme: {
    extend: {
      colors: {
        harbor: "var(--harbor)",
        frame: "var(--frame)",
        hull: "var(--hull)",
        deck: "var(--deck)",
        rope: "var(--rope)",
        "rope-2": "var(--rope-2)",
        foam: "var(--foam)",
        mist: "var(--mist)",
        fog: "var(--fog)",
        brass: "var(--brass)",
        "brass-ink": "var(--brass-ink)",
        sky: "var(--sky)",
        coral: "var(--coral)",
      },
      fontFamily: {
        sans: ["var(--sans)"],
        serif: ["var(--serif)"],
        display: ["var(--display)"],
      },
    },
  },
  plugins: [],
};

export default config;
