import { Config } from "@remotion/cli/config";

Config.setVideoImageFormat("jpeg");
Config.setOverwriteOutput(true);
// H.264 in an MP4 — what LinkedIn and Instagram both accept directly.
Config.setCodec("h264");

// WebGL backend for the 3D layers (src/three/). Remotion's default passes no GL flag, which leaves headless
// Chromium on its software fallback. "angle" = ANGLE on D3D11, i.e. this box's Intel GPU. If a render ever comes
// out with blank 3D layers (no usable GPU, e.g. a remote session), re-run with JARVIS_REELS_GL=swangle (ANGLE on
// SwiftShader: CPU, slower, always available). Any other value is ignored.
const GL = ["angle", "swangle", "swiftshader", "egl", "vulkan", "angle-egl"] as const;
type Gl = (typeof GL)[number];
const want = (process.env.JARVIS_REELS_GL ?? "angle") as Gl;
Config.setChromiumOpenGlRenderer(GL.includes(want) ? want : "angle");
