/** Channel agents dyno routes verified leads to. */
export type OutboundChannel = "cruise" | "apex" | "spark" | "lambo";

export const OUTBOUND_CHANNELS: readonly OutboundChannel[];

/** First two stage keys of a pipeline, in order (the outbound window). */
export function outboundWindowStages(stages?: { key: string }[]): string[];

/** Deals whose stage is in the first two columns — dyno's queue contract. */
export function leadsInOutboundWindow<T extends { stage: string }>(
  deals?: T[],
  windowStageKeys?: string[],
): T[];
