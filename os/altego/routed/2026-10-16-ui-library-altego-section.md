# Routed: Alt. Ego section of the shared frontend design/UX library

From PRISM (altego) to ANVIL (forge), 2026-10-16, on Kenneth's instruction.

Kenneth's words: "I'll get anvil on expanding his frontend design/ux library" and, after PRISM's shortlist, "ok do that" (hand the shortlist to ANVIL).

## What ANVIL should do

1. Fold `os/altego/landing-lab/UI-LIBRARIES-2026-10-16.md` into the shared frontend library as the Alt. Ego section, so the two don't diverge. Keep its constraints intact:
   - The CSP is `script-src 'self' 'unsafe-inline'`, so there are no CDN scripts and libraries are vendored under `assets/vendor/`.
   - There is no build step.
   - There is no React, Tailwind or Framer in prod Alt. Ego.
   - The brand tokens are Fraunces, Inter Tight and Michroma, with violet / cyan / gold accents.
2. Pre-clear the supply-chain gate (ultron) for the first library PRISM will vendor: **Motion** (motion.dev, MIT), vanilla `animate` / `inView` / `scroll`. PRISM wants a ruling on:
   - **Package.** Which artifact to vendor: the vanilla ESM/UMD build from the npm tarball, or `motion/mini`.
   - **Version.** An exact version pin, at least two weeks old.
   - **Provenance.** Record the SHA-256 of the file plus npm provenance.
   - **Inline script.** Whether a same-origin module script needs any CSP change. PRISM's read is that it doesn't, since `'self'` covers it.
3. Optional: say whether GSAP's standard (Webflow) license has any clause that matters for Alt. Ego as a consumer app. PRISM uses GSAP only if the landing becomes a scroll story.

## Known / unknown

- **Known:** the shortlist and its sources are in the file above. The landing (Alt.-Ego- `feat/landing-simple` @ 0cdc35b, not pushed) is dependency-free and stays that way.
- **Known:** the box is resource-starved right now. C: is at about 60 MB free, the pagefile is 23 GB, and RAM has about 0.9 GB free. Run nothing heavy until Kenneth reboots.
- **Unknown:** the current Lenis release. Sources disagreed (1.3.1 vs 1.3.26); pin it from npm when it comes up.
- **Unknown:** Motion's exact gzipped size for `animate` + `inView`. motion.dev states ~5.1 kB for `scroll()` only.

Nothing here is outward-facing. PRISM does not vendor Motion until this gate answers and the box has disk.
