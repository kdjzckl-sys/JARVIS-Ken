// Types for worker.js (the repo's tsconfig has allowJs off). Not read by wrangler.

export interface KeelCronEnv {
  CRON_SECRET?: string;
  KEEL_WORKER_URL?: string;
}

export declare const TIMEOUT_MS: number;
export declare const MIN_SECRET_LENGTH: number;

export declare function trigger(
  env: KeelCronEnv,
  fetchImpl?: (input: string, init: RequestInit) => Promise<Response>,
  log?: (line: string) => void,
): Promise<number>;

declare const worker: {
  scheduled(controller: unknown, env: KeelCronEnv): Promise<void>;
};
export default worker;
