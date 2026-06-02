import type { NextConfig } from "next";
import CopyPlugin from "copy-webpack-plugin";
import path from "node:path";

const nextConfig: NextConfig = {
  reactStrictMode: true,
  // Pin file-tracing root to the jarvis-ui workspace so Next doesn't latch
  // onto a stray package-lock.json higher up (e.g. C:\Users\<you>\).
  outputFileTracingRoot: path.resolve(__dirname, "../.."),
  webpack(config, { isServer }) {
    // onnxruntime-web (used by @ricky0123/vad-web) dynamically imports its
    // ort-wasm-*.mjs loaders at runtime. Webpack resolves those imports to
    // /_next/static/chunks/, which doesn't contain them — so they 404 and
    // VAD fails to initialize. CopyPlugin lifts them from node_modules into
    // the chunks dir at build/dev time so the dynamic imports resolve.
    // Skip on server-side builds — onnxruntime-web isn't loaded there.
    if (!isServer) {
      config.plugins.push(
        new CopyPlugin({
          patterns: [
            {
              from: path.resolve(
                __dirname,
                "../../node_modules/onnxruntime-web/dist",
              ),
              to: path.resolve(__dirname, ".next/static/chunks"),
              globOptions: { ignore: ["**/*.map", "**/*.d.ts"] },
              filter: (resource) =>
                /ort-wasm-.*\.(mjs|wasm)$/.test(resource),
            },
          ],
        }),
      );
    }
    return config;
  },
};

export default nextConfig;
