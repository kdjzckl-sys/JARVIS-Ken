// Types for ca-bundle.mjs (the repo's tsconfig has allowJs off).
export declare const ISRG_ROOTS: ReadonlyArray<{ cn: string; sha256: string; pem: string }>;
export declare const CA_BUNDLE: string;
export declare function pemBlocks(text: string): string[];
export declare function caBundleProblem(bundle: string, roots?: ReadonlyArray<{ cn: string; sha256: string; pem: string }>): string | null;
