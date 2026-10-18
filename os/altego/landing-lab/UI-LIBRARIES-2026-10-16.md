# UI/UX libraries for Alt. Ego: what fits, what doesn't

PRISM, 2026-10-16. Kenneth asked which UI/UX libraries would look good for Alt. Ego. ANVIL owns the shared frontend design library; this is the Alt. Ego-specific shortlist to feed into it.

## The constraint that decides most of this

- **The server's CSP blocks every CDN script.** `server/server.js` sends `script-src 'self' 'unsafe-inline'` on every root page (landing, app, privacy). A `<script src="https://cdn...">` silently fails on www.alt-ego.org.
- So any library is **vendored**: a pinned file under `assets/vendor/<lib>@<version>/`, committed, served same-origin. That keeps the CSP as is, which is the right trade.
- **No build step.** The landing and the app are single self-contained HTML files. Anything that needs React, Tailwind or a bundler is a rewrite, not an addition.
- **Standing rule:** React/TS/Tailwind/Framer are for prototypes, NOT prod Alt. Ego (feedback_vibecoding_stack).
- **Brand is set:** Fraunces display, Inter Tight text, Michroma wordmark, violet / cyan / gold accents (ratified). A library must take those tokens rather than bring its own look.

## Shortlist (vanilla JS, vendorable, MIT or free-commercial)

| Lib | What it gives Alt. Ego | Weight | License | Verdict |
|---|---|---|---|---|
| **Motion** (motion.dev, vanilla `animate` / `inView` / `scroll`) | Spring physics on reveals, the archetype reveal, card taps. `scroll()` is ~5.1 kB per motion.dev. `motion/mini` for WAAPI-only. | Small | MIT | **Best first pick.** Most premium feel for the fewest bytes; it fits the "one idea per screen" reveal in the app. |
| **GSAP + ScrollTrigger + SplitText** | Cinematic text splits and pinned scroll scenes; the same timeline grammar the reels use. All plugins are now free incl. commercial (GSAP README, after Webflow). | Heavier (core + plugins) | GSAP standard license (free, Webflow terms) | **Second.** Use it if the landing goes scroll-story (pin a phone mock and scrub through the reveal). Read the Webflow license terms before vendoring. |
| **Lenis** (darkroom.engineering) | Smooth, weighted scrolling. Respects prefers-reduced-motion by default. | Small | MIT | **Landing only, optional.** Not in the app: it fights `scroll-behavior: smooth` (MEMORY 10-15) and the Capacitor WebView. Pin the version; sources disagreed on the current release (1.3.x). |
| **Web Awesome** (Shoelace successor) | Web components (dialog, tabs, drawer, tooltip, toast), framework-free. Shoelace is sunset; Web Awesome has ~70 free components, MIT. | Medium per component | MIT (free tier) | **App, later.** Only for repeated UI (sheets, toasts, tabs) when the app's hand-built versions start to drift. It needs a full re-theme to the Alt. Ego tokens. |
| **OGL** | A real WebGL starfield or nebula behind Astra. ~17 to 29 kB gz (sources differ). | Small for WebGL | MIT | **Not now.** The hand-built canvas constellation already does this at 0 kB. Revisit only for a hero that needs depth or parallax. |

## Not recommended

- **Aceternity UI, Magic UI, shadcn/ui, Framer Motion.** They look great, but they're React plus Tailwind. That's a rewrite of the landing and the app, and it's against the standing prod rule.
- **tsParticles.** Heavy, and it duplicates the existing constellation.
- **Lottie / Rive.** The runtimes need `wasm-unsafe-eval` or eval-adjacent CSP loosening on a page that holds a session. Not worth it for decoration.
- **AOS and other scroll-reveal kits.** Hide-then-reveal produced blank sections in our own full-page captures today (removed from the landing for that reason). Native CSS `animation-timeline` covers it with 0 bytes.

## Already installed, use before adding anything

- The `apple-design-*` skills (web, motion, materials, foundations, tactics) and `frontend-design` give the design rules: spring curves, material/glass, landing formula, a11y floor. That is a design library; it needs no runtime dependency.
- Native CSS: scroll-driven animations (`animation-timeline: view()`), `@starting-style`, `backdrop-filter`, `linear()` spring easing. Most of what Motion adds on the landing, CSS can now do for 0 kB.

## Adoption rule (if any of these go in)

1. Vendor a pinned file under `assets/vendor/`. Never a CDN, never `@latest`.
2. Record the version plus the SHA-256 of the vendored file in the commit.
3. ultron supply-chain review before it reaches beta/friends, the same gate as an MCP or plugin (CLAUDE.md section 6).
4. Respect prefers-reduced-motion. Measure on the phone profiles (visibility-audit.mjs) before claiming it works.

## Recommendation

Start with **native CSS plus Motion (vendored)** for the app's reveal and card interactions. Keep the landing dependency-free as it is now. Bring in GSAP only if the landing becomes a scroll story built around a phone mock. Hand this list to ANVIL as the Alt. Ego section of the shared library, so the two don't diverge.

Sources: [GSAP README (jsDelivr)](https://cdn.jsdelivr.net/npm/gsap@3.15.0/README.md) · [motion.dev scroll](https://motion.dev/dom/scroll) · [Motion JS overview (Mintlify mirror)](https://www.mintlify.com/motiondivision/motion/javascript/overview) · [Lenis on npm](https://npmjs.com/package/lenis) · [Lenis README](https://cdn.jsdelivr.net/gh/darkroomengineering/lenis@1.3.26/README.md) · [Web Awesome vs Shoelace (Font Awesome blog)](https://blog.fontawesome.com/how-does-web-awesome-stack-up-against-shoelace/) · [Web Awesome overview (OpenReplay)](https://blog.openreplay.com/framework-agnostic-ui-web-awesome/) · [OGL on npm](https://npmjs.com/ogl) · [JS animation libraries roundup (Mantlr)](https://mantlr.com/blog/css-animation-libraries-for-developers-2026)
