import tailwindcss from "@tailwindcss/vite";
import react from "@vitejs/plugin-react";
import { defineConfig } from "vite";

/**
 * Dev serves the UI on 3041 and proxies /api to the feed server on 3040, so the
 * client uses the same relative URLs in dev and in the built app (where 3040
 * serves both). No CORS, no environment switch, no baked-in host.
 */
export default defineConfig({
  base: "/",
  plugins: [react(), tailwindcss()],
  server: {
    port: 3041,
    proxy: {
      "/api": { target: "http://localhost:3040", changeOrigin: true },
    },
  },
  build: {
    outDir: "dist",
    // WebGPU + TSL pull in a lot of three; one warning per build is just noise.
    chunkSizeWarningLimit: 4096,
  },
});
