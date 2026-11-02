import path from "node:path";
import { defineConfig } from "vitest/config";

// Offline suite: no network, no keys. Each file boots its own in-memory PGlite,
// so files run one at a time to stay inside a small RAM budget.
export default defineConfig({
  resolve: { alias: { "@": path.resolve(__dirname) } },
  // The same JSX runtime Next uses, so a test can import a .tsx module (lib/markdown.tsx).
  esbuild: { jsx: "automatic" },
  test: {
    environment: "node",
    include: ["tests/**/*.test.ts"],
    fileParallelism: false,
    maxWorkers: 1,
    testTimeout: 60_000,
    hookTimeout: 60_000,
    env: {
      // Tests must never pick up a real provider or a real flag from the shell.
      KEEL_MODEL_PROVIDER: "stub",
      KEEL_SEND_ENABLED: "false",
      ANTHROPIC_API_KEY: "",
    },
  },
});
