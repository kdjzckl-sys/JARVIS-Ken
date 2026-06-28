import { Config } from "@remotion/cli/config";

Config.setVideoImageFormat("jpeg");
Config.setOverwriteOutput(true);
// H.264 in an MP4 — what LinkedIn and Instagram both accept directly.
Config.setCodec("h264");
