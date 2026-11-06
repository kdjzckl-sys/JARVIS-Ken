export const meta = {
  name: 'keel-webapp-brand-build',
  description: 'Keel: brand kit, deploy-blocker fixes, installable PWA + push + connections, the 3 angle features, brand applied, full verification, Ultron deploy gate',
  phases: [
    { title: 'Brand', detail: 'Opus designer: Keel brand kit (identity, tokens, icons, voice) + a viewable brand page' },
    { title: 'Build', detail: 'stark, one at a time: R-1/R-2/R-3 + model cost pass; PWA + push + connections; angle features; brand applied' },
    { title: 'Verify', detail: 'typecheck, tests, next build, secret scan, mutants, PWA checks' },
    { title: 'Gate', detail: 'Ultron deploy gate; one fix round if it finds P0/P1' },
  ],
}

const V1 = 'os/forge/ventures/keel/v1'
const K = 'os/forge/ventures/keel'
const ENV = 'Box (2026-11-06): C: about 8.6 GB free, RAM commit about 90%, free RAM about 2 GB; the forge preflight recommends ONE heavy process at a time. A detached render queue (os/forge/render-queue/run.mjs) shares the box. Rules: no npm/pnpm install unless a dependency is truly required (say why; prefer what is already in ' + V1 + '/node_modules or Next built-ins such as next/og ImageResponse for icons). Before any heavy command (next build, full vitest, mutants), create the file %LOCALAPPDATA%/jarvis/render-queue/PAUSE so no new render starts, run "py -3 -I os/forge/bench/preflight.py --json", run only on GO, and delete PAUSE when done (always, even on failure). Run long suites in chunks of 10 minutes or less. No git commands, no deploys, no account creation, never send email, never touch production secrets; .env.local stays local.'
const CTX = 'Keel (' + V1 + '): hosted web app for founders: the inbox chief of staff that reads, drafts and shows open loops, and structurally cannot send (Gmail read-only scopes; Approve opens Gmail; the user presses send). Stack: Next.js App Router + Supabase (Vercel at deploy), Anthropic models (Class A: user mail never leaves Anthropic). Read ' + V1 + '/DEPLOY-PLAN.md, ' + V1 + '/BRIEF.md, ' + K + '/ANGLE-2026-11-06.md and os/forge/audits/2026-11-06-keel-v11-regate.md first. Kenneth, 2026-11-06: "just build it web app ... when I tap the URL I should put it as a web app on my phone, and I should be able to get notifications, connect things, the whole spiel", plus "build a brand kit around Keel ... take some time with this."'

const OUT = { type: 'object', properties: { done: { type: 'array', items: { type: 'string' } }, verification: { type: 'string' }, open: { type: 'array', items: { type: 'string' } } }, required: ['done', 'verification', 'open'] }
const GATE = { type: 'object', properties: { verdict: { type: 'string' }, file: { type: 'string' }, findings: { type: 'array', items: { type: 'object', properties: { sev: { type: 'string' }, title: { type: 'string' } }, required: ['sev', 'title'] } } }, required: ['verdict', 'file', 'findings'] }

phase('Brand')
const brand = await agent(
  CTX + '\n\nBuild the Keel brand kit in ' + K + '/brand/. Load the frontend-design skill first. The brand has to carry the angle: calm, trustworthy, quietly premium, "cannot send" as a feature, never hype; a founder\'s instrument, not a gadget. Deliver:\n- BRAND.md: positioning line, personality, voice and tone rules with do/don\'t examples (onboarding, a push notification, an empty state, an error), and naming rules (Keel, not KEEL).\n- A logo: wordmark plus a symbol that works at 16 px, as hand-written SVG files (primary, mono, on-dark), plus a maskable app icon SVG. It must be original; no stock or traced marks.\n- tokens.json and tokens.css: color in OKLCH with light and dark, every text pair at WCAG AA or better (state the contrast ratios); type scale (one free web font served through next/font, or a system stack, with the reason); spacing, radius, elevation, motion durations and easings.\n- A component sheet covering buttons, the approve / hold / kill controls, cards, the permissions badge, notification copy, and the installed-app splash.\n- brand-kit.html: one self-contained page showing all of the above, with tokens inline and no external requests. This is what Kenneth reviews.\nDo not edit the app yet.\n\n' + ENV,
  { label: 'designer', phase: 'Brand', effort: 'high', schema: OUT })

phase('Build')
const fixes = await agent(
  CTX + '\n\nClose the deploy blockers from the 11-06 re-gate:\n- R-1: list 500 ids per page (Gmail maximum), add a bounded catch-up that tells the user what was skipped, add test T10, and update privacy.md.\n- R-2: give fingerprints their own KEEL_FINGERPRINT_SECRET, and keep the 24 h body purge running (purge-only sweep) when it is missing.\n- R-3: add **/.keel-data*/ and **/.keel-data*.lock to the repo-root .gitignore.\nThen do a model cost pass:\n- Pin full current model ids (triage and classification on Haiku, drafts on Sonnet, per docs/token-optimization.md routing law).\n- Add prompt caching on the stable system prefix.\n- Log per-user model cost per pass, so the weekly receipt can report it.\nAdd tests for each change and run the affected test files.\n\n' + ENV,
  { label: 'stark:fixes', phase: 'Build', agentType: 'stark', model: 'sonnet', effort: 'medium', schema: OUT })

const pwa = await agent(
  CTX + '\n\nMake Keel a real installable phone app with notifications and connections. Load the webview-ui and ui-libraries skills first: an installed PWA is a phone app, so safe areas, touch targets and keyboard insets apply. Extend what exists (app/manifest.ts, public/sw.js, lib/push/sender.ts, app/api/push/):\n1. Installable on iPhone and Android:\n   - A complete manifest: name, short_name, id, start_url, display standalone, theme and background colors, maskable and any-purpose icons (from the brand SVGs, rendered to PNG via next/og or app/icon and app/apple-icon routes).\n   - apple-touch-icon, apple-mobile-web-app tags and viewport-fit=cover.\n   - An install prompt: beforeinstallprompt on Android, and a short Share > Add to Home Screen guide on iOS Safari, shown once and dismissible.\n2. Service worker:\n   - Versioned cache and an offline shell.\n   - Never cache authenticated API responses or mail content.\n   - Push and notificationclick handlers that deep-link into the right screen.\n3. Web push end to end:\n   - Subscribe and unsubscribe from settings.\n   - VAPID-signed sends.\n   - Notification types: morning brief, decisions waiting for approval, awaiting-reply nudges, weekly receipt. Each type can be switched on or off, plus quiet hours.\n   - On iOS, push only works in the installed app (iOS 16.4+); detect that and say so in the UI.\n   - A test-notification button.\n   - Expired subscriptions are cleaned up.\n4. A Connections screen:\n   - Google (Gmail read-only, Calendar read-only) with connect, reconnect and disconnect.\n   - Status and last sync.\n   - The token\'s 7-day Testing-mode expiry, with a re-consent nudge on days 5-6 (push plus banner).\n   - The scopes actually granted, read from grantedScopes(), never hardcoded. This is the "cannot send" proof.\n   - Only real, working connections; no placeholders.\nTests for the new server code, then run the affected test files.\n\n' + ENV,
  { label: 'stark:pwa', phase: 'Build', agentType: 'stark', model: 'sonnet', effort: 'medium', schema: OUT })

const feats = await agent(
  CTX + '\n\nBuild the 3 product changes from ' + K + '/ANGLE-2026-11-06.md, as sized there:\n(1) "Cannot send", visible and provable: a permissions panel in onboarding and in the console, read from the stored token\'s granted scopes.\n(2) "Still open in your head": pending decisions and awaiting-reply nudges grouped by role from the profile\'s role facts. Code does the mapping first, with one fallback model call at most.\n(3) The weekly receipt: a Sunday push plus a page. It shows drafts made, handed to Gmail, killed and held; "sent by Keel: 0"; loops closed versus quiet past 5 days; and the logged model cost, kept internal.\nTests for each, then run the affected files.\n\n' + ENV,
  { label: 'stark:angle', phase: 'Build', agentType: 'stark', model: 'sonnet', effort: 'medium', schema: OUT })

const skin = await agent(
  CTX + '\n\nApply the brand kit in ' + K + '/brand/ (tokens.css, BRAND.md, the logo and icons) across the whole app: layout, onboarding, console, connections, settings, privacy, receipt, empty and error states, and the install prompt. Wire the tokens into Tailwind or CSS variables, and support light and dark. Use the brand voice rules on every visible string, including notification copy. Check at 390 px and 1280 px widths, safe areas on the installed app, focus states, and AA contrast. Do not change server behaviour. Run the UI-related tests.\n\n' + ENV,
  { label: 'stark:brand-apply', phase: 'Build', agentType: 'stark', model: 'sonnet', effort: 'medium', schema: OUT })

phase('Verify')
const verify = await agent(
  CTX + '\n\nVerify the whole tree, honouring the PAUSE and preflight rule:\n- typecheck: "npx tsc --noEmit --incremental false" (stale .tsbuildinfo has given false greens here).\n- The full vitest suite in chunks.\n- "next build", then the bundle secret scan from DEPLOY-PLAN.\n- The full mutation harness in chunks (95+ mutants; every find string must apply exactly once).\n- PWA checks against "next start" on 127.0.0.1:3070:\n  - The manifest parses and has the required fields.\n  - The icons resolve.\n  - The service worker registers.\n  - Authenticated routes are not cached.\n  - A local test push is delivered to a Playwright browser, if a Playwright install is already on the box.\nFix only clear, mechanical breakages; report everything else. Write the real results to ' + V1 + '/BUILDLOG.md, and write ' + V1 + '/DEPLOY-READY.md covering:\n- the exact env var names Vercel needs (no values);\n- what must be absent;\n- the Supabase migration order;\n- the Google OAuth client settings (Testing mode, one redirect URI, test users);\n- the live checks after deploy.\n\n' + ENV,
  { label: 'verify', phase: 'Verify', model: 'sonnet', effort: 'medium', schema: OUT })

phase('Gate')
let gate = await agent(
  CTX + '\n\nDeploy gate for Keel v1 after this build (fixes, PWA + push + connections, angle features, brand). Verification reported: ' + (verify ? verify.verification : 'verify agent returned nothing') + '. Audit:\n- auth, OAuth scopes and the cannot-send guarantee;\n- the service worker (no cached mail or tokens; scope; update path);\n- push (subscription storage, VAPID key handling, deep links, payload contents: no mail bodies in push payloads);\n- the connections and re-consent flow;\n- the new migrations and grants;\n- the bundle secret scan;\n- headers/CSP for the installed app.\nVerify claims in code and by re-running checks under the PAUSE/preflight rule. Write os/forge/audits/2026-11-06-keel-deploy-gate.md: SHIP / SHIP-WITH-FIXES / NO-GO, with findings ranked P0-P3.\n\n' + ENV,
  { label: 'ultron:gate', phase: 'Gate', agentType: 'ultron', effort: 'high', schema: GATE })

const blocking = gate ? gate.findings.filter(f => /P0|P1/.test(f.sev)) : []
let refix = null
if (blocking.length) {
  log(blocking.length + ' P0/P1 findings: one fix round')
  refix = await agent(CTX + '\n\nFix these deploy-gate findings from ' + gate.file + ', with a test for each: ' + blocking.map(f => f.sev + ' ' + f.title).join(' | ') + '. Re-run the affected tests and typecheck.\n\n' + ENV,
    { label: 'stark:gate-fixes', phase: 'Gate', agentType: 'stark', model: 'sonnet', effort: 'medium', schema: OUT })
  gate = await agent(CTX + '\n\nRe-check only these findings after stark\'s fix round (' + (refix ? refix.done.join(' | ') : 'stark returned nothing') + '): ' + blocking.map(f => f.sev + ' ' + f.title).join(' | ') + '. Append the result to os/forge/audits/2026-11-06-keel-deploy-gate.md, then give the final verdict.\n\n' + ENV,
    { label: 'ultron:recheck', phase: 'Gate', agentType: 'ultron', effort: 'high', schema: GATE })
}

return { brand, fixes, pwa, feats, skin, verify, gate, refix }
