import { registerRoot } from "remotion";
import { ChannelRoot } from "./ChannelRoot";

// Entry for the AI Job Security channel composition:
//   remotion render src/channelIndex.ts ChannelEpisode <out.mp4> --props=<props.json> --public-dir=<renders/epNN>
registerRoot(ChannelRoot);
