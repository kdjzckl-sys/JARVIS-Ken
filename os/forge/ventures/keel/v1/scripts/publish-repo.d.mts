// Types for publish-repo.mjs (the repo's tsconfig has allowJs off).
export declare const SUBDIR: string;
export declare const EXPECTED_REMOTE: string;
export declare const REFUSED_REMOTES: string[];
export declare const DEFAULT_TARGET: string;
export declare function secretPath(rel: string): string | null;
export declare function secretContent(text: string): string[];
export declare function parseRemote(url: string): string | null;
export declare function checkRemote(url: string): string;
export declare function checkRemotes(urls: string[]): string;
export declare function isInside(child: string, parent: string): boolean;
export declare function planFiles(tracked: string[]): { files: string[]; internal: string[] };
export declare function scanFiles(root: string, files: string[]): Array<[string, string]>;
export type GitRun = (cwd: string, args: string[]) => string;
export declare class PublishStop extends Error {}
export declare function originUrls(target: string, run?: GitRun): string[];
export declare function inspectTarget(target: string): { exists: boolean; isRepo: boolean; problem: string | null };
export declare function indexProblem(staged: string[], files: string[]): string | null;
export declare function publishTo(opts: {
  keel: string;
  files: string[];
  target: string;
  apply: boolean;
  head: string;
  run?: GitRun;
  say?: (line: string) => void;
}): { committed: boolean; pushed: boolean };
