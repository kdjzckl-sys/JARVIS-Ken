// Types for publish-repo.mjs (the repo's tsconfig has allowJs off).
export declare const SUBDIR: string;
export declare const EXPECTED_REMOTE: string;
export declare const REFUSED_REMOTES: string[];
export declare const DEFAULT_TARGET: string;
export declare function secretPath(rel: string): string | null;
export declare function secretContent(text: string): string[];
export declare function parseRemote(url: string): string | null;
export declare function checkRemote(url: string): string;
export declare function isInside(child: string, parent: string): boolean;
export declare function planFiles(tracked: string[]): { files: string[]; internal: string[] };
export declare function scanFiles(root: string, files: string[]): Array<[string, string]>;
