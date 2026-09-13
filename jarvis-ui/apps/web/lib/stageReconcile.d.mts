/**
 * Types for the stage-reconcile rule. The implementation is .mjs so the plain
 * node test runner can load it directly (see stageReconcile.test.mjs); this file
 * is what lets deals.ts consume it without an implicit `any`.
 */
export declare const TERMINAL_STAGES: Set<string>;
export declare const STAGE_LOG_EVENTS: Set<string>;
export declare function isStageRow(event: string | null | undefined): boolean;
export declare function shouldApplyLoggedStage(
  currentStage: string | null | undefined,
  loggedStage: string | null | undefined,
  indexOf: (stage: string) => number,
): boolean;
