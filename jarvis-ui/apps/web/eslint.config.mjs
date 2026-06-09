import { dirname } from "path";
import { fileURLToPath } from "url";
import { FlatCompat } from "@eslint/eslintrc";

const __filename = fileURLToPath(import.meta.url);
const __dirname = dirname(__filename);

// eslint-config-next (15.x) is still authored as a legacy (eslintrc-style)
// shareable config. FlatCompat bridges it into ESLint 9 flat config.
const compat = new FlatCompat({ baseDirectory: __dirname });

const config = [
  // Don't lint build output / vendored assets.
  {
    ignores: [
      ".next/**",
      "out/**",
      "build/**",
      "node_modules/**",
      "next-env.d.ts",
      "public/**",
    ],
  },

  // Next.js recommended rules (bundles eslint-plugin-react, so react/* rules resolve).
  ...compat.extends("next/core-web-vitals"),

  // Security tripwire: any dangerouslySetInnerHTML must fail lint and force the
  // sanitizer-port conversation at that moment. Do NOT relax to "warn".
  {
    rules: {
      "react/no-danger": "error",
    },
  },
];

export default config;
