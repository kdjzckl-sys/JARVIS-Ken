// Shared 3D kit for the reel renderers (@remotion/three + three + @react-three/fiber).
// Deterministic by construction: every animated value is a function of useCurrentFrame.
export { Stage, StudioLights, STAGE_FOV, type CameraPose } from "./Stage";
export { Text3D, type LineXf } from "./Text3D";
export { DepthField, softDot } from "./DepthField";
export { displayFont, sanitize, wrapText, lineWidth, sizeForCap } from "./font";
export { TitleCard3D, HugeText3D, LevelBadge3D, LEVEL_RE, type Box3D } from "./ChannelScenes3D";
export { PhotoBeat3D, CardBeat3D } from "./NapScenes3D";
export * from "./util";
