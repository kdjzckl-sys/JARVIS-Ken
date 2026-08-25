---
agent: vision
query: Structural vs. procedural enforcement of an invariant — one rule/type/constraint that cannot be bypassed vs. a convention every future author must remember — audited across jarvis-ui, auctus-portal, and wall-street-os
date: 2026-08-19
mode: dossier
domain: stack-internals
top_finding: An invariant is structural only if a *new* call site inherits it without its author doing anything; the operational test is to count the call sites that omit the safe path, because that count IS the current state of the guarantee. Measured across three repos, every "guaranteed" invariant Kenneth has that is expressed as an optional argument, a prop, or a documented convention is already partially broken and nobody knew — `rateLimit()` in `auctus-portal/lib/deliver.ts:127` makes fail-closed an **opt-in** `{ failClosed?: boolean }` defaulting to fail-OPEN, and **1 of 5** call sites passes it (the magic-link verify and request endpoints both fail open on a Postgres error); `reducedMotion` in `jarvis-ui` is threaded as a prop and **3 of 5** children in a single JSX block at `AgentNetwork.tsx:136-172` receive it while `RoutedPacket` and `ProjectionUpdater` do not, so a `useFrame` bead still flies across the screen for a reduced-motion user despite a code comment at `globals.css:96-97` asserting the opposite; and `currentClient(): Promise<Client | null>` (`lib/session.ts:12`) makes the unsafe state *representable*, which 5 portal pages then paper over with `!`. The counter-example in the same fleet proves the distinction is real and cheap: `wall-street-os/middleware.ts` uses a deny-by-default matcher so a route added tomorrow is protected with zero author effort — and even that one has a procedural precondition, returning `NextResponse.next()` for the entire app if two OAuth env vars are unset. Structural fixes that survive scrutiny in Kenneth's stack are exactly three: a deny-by-default route matcher, an ESLint `no-restricted-imports` rule (which IS a gate here because `next build` still lints by default in Next 15.5.22 — `runLint = true`, `shouldLint = !ignoreESLint && runLint`), and `<Canvas frameloop>` at the root of the R3F tree. A `MotionConfig` provider and a "wrapper module everyone should import" are procedure wearing a costume.
applies_to: [jarvis, auctus, alt-ego, general]
connects_to: [2026-07-31-fail-closed-gates-over-llm-written-data, 2026-08-06-app-level-multi-tenancy-fail-closed-tenant-resolution, 2026-08-08-entitlement-vs-authorization-two-tier-gates, 2026-08-17-shadcn-radix-vs-handrolled-component-ownership, agent-config-governance, library-drift-governance, spec-code-drift, jarvis, auctus-systems-and-ops, alt-ego]
---

# Structural vs. Procedural Invariants: What Actually Survives the Next Author

`VERIFY:` Four claims here are load-bearing. Everything below is separated into what I read or measured on disk today, and what I inferred.

**CONFIRMED — read on disk 2026-08-19, file:line given.**

1. **Fail-closed is an opt-in flag defaulting to fail-open, and 4 of 5 call sites omit it.** `auctus-portal/lib/deliver.ts:123-139`:
   ```ts
   export async function rateLimit(
     key: string, max: number, windowMs: number,
     opts: { failClosed?: boolean } = {},
   ): Promise<boolean> {
     if (hasDb()) {
       try { return await pgRateLimit(key, max, windowMs); }
       catch (e) {
         const verdict = opts.failClosed ? "denying" : "allowing";
         console.error(...);
         return !opts.failClosed;      // ← default path returns TRUE = allow
       }
     }
     return localRateLimit(key, max, windowMs);
   }
   ```
   Call sites: `app/admin/actions.ts:97` passes `{ failClosed: true }`. `app/api/auth/request/route.ts:30` and `:31` (magic-link issuance, per-email and per-IP), `app/api/auth/verify/route.ts:21` (token verification), and `app/api/messages/route.ts:18` do **not**. On a Postgres throw, those four allow the request.
2. **`reducedMotion` is a prop, and the prop is missing at 2 of 5 sibling call sites in one JSX block.** `jarvis-ui/apps/web/components/AgentNetwork.tsx:136-172` renders `<NeuralMesh reducedMotion={…}>`, `<AgentOrb reducedMotion={…}>`, `<ConnectionLine reducedMotion={…}>` — and then `<RoutedPacket key={ping.id} ping={ping} positionsRef={positionsRef} />` (line 166) and `<ProjectionUpdater positionsRef={…} labelRegistry={…} />` (line 168) with no `reducedMotion` at all. `RoutedPacket`'s `useFrame` (`AgentNetwork.tsx:209`) translates a glowing bead across the viewport unconditionally.
3. **`useFrame` call sites: 6, not 14.** Exhaustive grep of `useFrame(` in `jarvis-ui/apps/web` excluding `node_modules`/`.next`: `AgentNetwork.tsx:209`, `AgentNetwork.tsx:413`, `AgentNetwork.tsx:489`, `AgentOrb.tsx:274`, `ConnectionLine.tsx:137`, `Orb.tsx:226`. **The prompt's "6" is correct; the prior stark brief's "14" is wrong** — 15 lines *mention* `useFrame` (imports + the 6 calls + prop plumbing), which is the likely source of the inflated number.
4. **WCAG 2.2.2 normative text, quoted verbatim** from W3C Recommendation *Web Content Accessibility Guidelines (WCAG) 2.2*, fetched 2026-08-19: *"For any moving, blinking or scrolling information that (1) starts automatically, (2) lasts more than five seconds, and (3) is presented in parallel with other content, there is a mechanism for the user to pause, stop, or hide it unless the movement, blinking, or scrolling is part of an activity where it is essential; and ... For any auto-updating information that (1) starts automatically and (2) is presented in parallel with other content, there is a mechanism for the user to pause, stop, or hide it **or to control the frequency of the update** unless the auto-updating is part of an activity where it is essential."* Note the **auto-updating bullet carries no five-second threshold.**
5. **Next 15.5.22 still lints on `next build`.** `jarvis-ui/node_modules/next/dist/build/index.js`: `async function build(dir, reactProductionProfiling = false, debugOutput = false, debugPrerender = false, runLint = true, …)` and `const ignoreESLint = Boolean(config.eslint.ignoreDuringBuilds); const shouldLint = !ignoreESLint && runLint;`. `jarvis-ui/apps/web/next.config.ts` has **no** `eslint` key. Therefore `shouldLint === true`.
6. **`.claude/settings.json` PreToolUse matcher is `"Write|Edit"`**, and `.claude/hooks/compass-protect.ps1` reads `$payload.tool_input.file_path`. There is **no** `permissions.deny` block in that file (only `permissions.allow`, 60 entries).
7. **R3F 9.6.1 `frameloop` semantics, read from `node_modules/@react-three/fiber/dist/events-b389eeca.esm.js`:** `setFrameloop` stops the clock when `frameloop === 'never'`; `invalidate()` returns immediately if `state.frameloop === 'never'`; `update()` only runs subscribers when driven, and in `'never'` mode clock time comes from an explicit `advance(timestamp)`. `AgentNetwork.tsx:134` already uses `frameloop={renderAgents.length === 0 ? "never" : "always"}`. `Orb.tsx:505`'s `<Canvas>` has **no** `frameloop` prop → defaults to `'always'`.
8. **`npm config get ignore-scripts` = `false`**, and there is no `.npmrc` in `JARVIS/`, `jarvis-ui/`, `auctus-portal/`, `wall-street-os/`, or `$HOME`.

**INFERRED — not observed, do not act on these alone.**

- *(inference)* That a reduced-motion user actually *sees* the `RoutedPacket` bead move. I read the code path; I did not run the app with `prefers-reduced-motion: reduce` forced and watch it. The code has no branch that could stop it, but I did not observe the pixels.
- *(inference)* That the 4 fail-open `rateLimit` call sites are reachable in a realistic outage. It requires `hasDb()` true and `pgRateLimit` throwing. I did not induce a Neon failure.
- *(inference)* That `frameloop="demand"` under reduced motion would look acceptable. Mechanically it silences continuous motion; whether the orb reads as "broken" rather than "still" is a design judgment I did not test.
- *(inference)* WCAG *applicability* to `jarvis-ui`. The SC text plainly matches the markup. Whether Kenneth *needs* to conform is a scoping question — `jarvis-ui` is a single-user cockpit on `127.0.0.1:3001` plus Tailscale, not a public web page. Conformance is a claim you make about a published page.

## Mode

**dossier** — a deep file on one concrete distinction, tested against named artifacts at named line numbers in three repos plus the W3C normative text and two node_modules source trees. Not a landscape survey; the animation-library question is the specimen on the slide, not the subject.

## Answer

A guarantee is **structural** if a new call site, a new route, a new component, or a new author inherits it *by default and without acting*. It is **procedural** if the safe behavior requires someone to do something — pass a flag, wrap a component, remember a convention, read a comment.

The distinction is not about quality of implementation. Every procedural gate in Kenneth's fleet is well-written, well-commented, and correct at the sites where it was applied. That is exactly the trap: **procedural gates fail silently and only at the margins**, so the code you read looks right and the one place it is missing is invisible until something else surfaces it.

The operational test, and the thing to take away: **count the call sites that omit the safe path.** Not "is the gate implemented well" — "how many places already forgot it." That number is not a code-quality metric, it is the *current value of the invariant*. Today, in this fleet: `failClosed` 1/5, `reducedMotion` 3/5, auth-before-validation 10/17. None of those numbers were known before this audit, which is the whole argument.

And there is a sharper corollary that shows up three separate times below: **the cheapest way to make an invariant procedural is to make the unsafe state representable in the type.** `{ failClosed?: boolean }`, `Promise<Client | null>`, and an optional `reducedMotion` prop are all the same defect — the type offers a wrong answer, so the wrong answer gets written.

## How it works

### The five specimens, ranked by how badly the guarantee has already rotted

#### 1. `rateLimit()` — fail-closed as an opt-in argument (**auctus-portal**) — WORST

The brief [[2026-07-31-fail-closed-gates-over-llm-written-data]] established fail-closed as the default posture. `auctus-portal` implements a rate limiter that knows about fail-closed, documents it, and makes it **an optional fourth parameter defaulting to fail-open** (`lib/deliver.ts:127`, `return !opts.failClosed` at `:135`).

The single site that passes `failClosed: true` is `adminLogin` (`app/admin/actions.ts:97`), and the comment there is excellent — *"fail-closed because here the limiter IS the authentication control rather than inbox courtesy."* That reasoning is right. It is also exactly the reasoning that has to be re-derived, correctly, by every future caller. Four callers didn't:

| Call site | What it limits | On a Postgres throw |
|---|---|---|
| `app/admin/actions.ts:97` | admin key guesses, 10 / 15 min | **denies** ✓ |
| `app/api/auth/request/route.ts:30` | magic links per email, 5 / 15 min | allows |
| `app/api/auth/request/route.ts:31` | magic links per IP, 20 / 15 min | allows |
| `app/api/auth/verify/route.ts:21` | token verifications per IP, 30 / 15 min | allows |
| `app/api/messages/route.ts:18` | client messages, 30 / 10 min | allows |

The exploitable one is `auth/request` — unlimited link issuance to arbitrary addresses means client-email enumeration and outbound mail through Kenneth's Resend account during a DB blip. `auth/verify` failing open matters less than it looks because the token is a 32+ char-HMAC (`lib/auth.ts:23-33`, and `secret()` **throws** rather than falling back — that one *is* structural), so unlimited guesses still aren't a practical forgery path. The rate limit there is defense in depth, and defense in depth that fails open is not depth.

**The structural version is one character of API design:** make the option required (`opts: { failClosed: boolean }`) so TypeScript refuses to compile any call site that hasn't decided, or invert the default so forgetting is safe. Either removes the choice from future authors. Note that a *comment* saying "pass failClosed for auth paths" would be the classic non-fix.

#### 2. `reducedMotion` as a prop through an R3F tree (**jarvis-ui**) — the worked example

`jarvis-ui` has a global CSS reduced-motion block at `app/globals.css:119-128` (`animation-duration: .01ms !important` on `*`) plus a targeted one at `:99-105`. Both are **structural for CSS**: any `@keyframes` any future author writes is covered without them doing anything. That is the guarantee stark measured, and it is real.

The three.js layer is where it converts. `globals.css:96-97` carries this comment:

> *"The `prefers-reduced-motion` halt is handled inside the component (useFrame is skipped when reduced motion is set)."*

That statement is **4/6 true.** The mechanism is a `useState(false)` + `matchMedia` listener in two roots (`Orb.tsx:463-470`, `AgentNetwork.tsx:77-84`) whose value is then hand-carried down as a prop:

| `useFrame` site | Reduced-motion handling | Verdict |
|---|---|---|
| `Orb.tsx:226` | `if (reducedMotion \|\| !meshRef.current) return;` | full stop ✓ |
| `AgentOrb.tsx:274` | `if (reducedMotion) { park at base; return; }` | full stop ✓ |
| `AgentNetwork.tsx:413` (`NeuralMesh`) | `edgeBrightness(..., reducedMotion)` returns constants (`:262`, `:269`) | motion stopped, per-frame buffer writes continue ◐ |
| `ConnectionLine.tsx:137` | packets gated at `:196` (`state === "working" && !reducedMotion`) — but the `error`-state line opacity at `:176` runs `0.22 + 0.22 * (0.5 + 0.5*Math.sin(t*24))` with **no** reduced-motion branch | **partial — ~3.82 Hz opacity flicker survives** ✗ |
| `AgentNetwork.tsx:209` (`RoutedPacket`) | prop never passed (`:166`) | **none** ✗ |
| `AgentNetwork.tsx:489` (`ProjectionUpdater`) | prop never passed (`:168`) | none, but output is static when orbs are parked — cost is battery, not motion ◐ |

On the flicker: `Math.sin(t*24)` is 24 rad/s ÷ 2π = **3.82 Hz**, above WCAG's three-flashes-per-second line. It is *not* a 2.3.1 violation — the general flash threshold also requires the flashing area to exceed 25% of a 10-degree visual field, and a 1px bezier line does not — but it is unambiguously "blinking" under 2.2.2, and it is not covered by the CSS block because it is a `THREE.Material.opacity` written per frame from JS.

**The generalizable shape:** stark's brief argued against adopting `motion` partly because it would *convert* a structural CSS guarantee into a procedural one. That argument is correct and it is also already moot — **the conversion already happened, three.js did it, and it happened without anyone deciding.** The library was never the risk. The risk is the *category*: any JS that writes styles per frame is outside CSS's reach, and the moment that exists, the guarantee is procedural.

#### 3. `currentClient(): Promise<Client | null>` — a nullable type that invites `!` (**auctus-portal**)

Per MEMORY, the P0 here was "App Router layout is NOT an auth gate." The fix applied is documented at `app/portal/layout.tsx:11-13`: *"child pages resolve the client again through `currentClient()` rather than receiving it by prop, so no page can accidentally render without a session."*

The intent is right. The implementation is procedural, and you can see it in the type. `lib/session.ts:12` returns `Client | null`, so every page writes:

```ts
const client = (await currentClient())!;   // portal/page.tsx:20, deliverables:16,
                                           // messages:8, paperwork:19, timeline:25
```

Five non-null assertions. The comment at `portal/page.tsx:20` is honest — *"layout guarantees a session"* — but a `!` is precisely the syntax for "I am overriding the type system based on a fact it can't see." If a future page under `/portal` is added and its author copies that line, the invariant holds only because the layout still runs. If someone adds a route *outside* `/portal` that reads client data, nothing stops them.

Worse, the failure mode isn't a clean deny — with `client = null`, the page throws a runtime `TypeError` on first property access, which Next renders as a 500. That is **fragile-closed, not fail-closed**: it happens to not leak, by accident of property access order.

**The structural version:** `export async function requireClient(): Promise<Client> { const c = await currentClient(); if (!c) redirect("/"); return c; }`. Now the unsafe state is unrepresentable, every `!` disappears, and each page is its own gate. This is Next.js's own Data Access Layer recommendation and it is ~4 lines. It also directly satisfies the pattern in [[2026-08-06-app-level-multi-tenancy-fail-closed-tenant-resolution]] — tenant resolution should be a function you cannot call and get an unscoped answer from.

#### 4. Server Action authorization — right gate, wrong *position* (**auctus-portal**)

`app/admin/actions.ts:29-34` gets the hard part right, and says so:

> *"Every action re-checks `isAdmin()` — a Server Action is a public POST endpoint, so the fact that it's only rendered behind the admin layout guards nothing on its own."*

All 17 mutating exports do reach `requireAdmin()`, most via `withClient()` (`:36-46`), which calls it first. So authorization coverage is 17/17. But because the gate is a *statement inside a function body*, its **position** is also a per-author decision, and **7 of 17** run attacker-controlled input handling before it:

`addMilestone` (throws `"Title is required"`), `addDeliverable` (same), `addMeeting` (throws `"Title and time are required"`, then `"Unparseable meeting time"`), `toggleOnboardingStep` (`"Unknown onboarding step"`), `setDocStatus` (`"Unknown status"`), `setMeetingStatus` (`"Unknown status"`), `replyToClient` (returns silently on an empty body).

Honest assessment of the impact: **small, and mostly closed by the framework, not by the code.** Next.js redacts Server Action error messages in production to an opaque digest, so the six `throw`s are indistinguishable from `"Not authorized"` to an unauthenticated caller. The one real signal is `replyToClient`, which *returns normally* (no error) for an empty body but throws for a non-empty one — a two-state oracle confirming the action ID exists. Trivial. But note *why* it's trivial: production error redaction is a **structural** mitigation that happens to cover a procedural mistake. Kenneth got lucky, and "lucky" is the diagnosis, not the fix. `addDoc` (`:296`) is the one that would have mattered — it calls `requireAdmin()` *before* `assertUploadable`/`putBlob`, correctly, so an unauthenticated 25 MB upload never touches storage. One author, one file, remembered on the expensive path and not on six cheap ones. That is the procedural signature exactly.

#### 5. `middleware.ts` — the one genuinely structural gate in the fleet (**wall-street-os**)

```ts
export const config = {
  matcher: ["/((?!_next/static|_next/image|favicon.ico).*)"],
};
```

**Deny by default, allowlist the exceptions.** A route added tomorrow is protected with zero effort from its author. Public paths are a named 3-element list (`/login`, `/api/auth`, `/api/health`). This is the shape everything else in this brief should converge toward, and it costs 45 lines.

It still carries a procedural precondition, and it is the interesting kind — an **environment** precondition rather than an author one:

```ts
if (!hasGoogle && !hasMicrosoft) return NextResponse.next();   // entire app public
```

Documented and deliberate ("the entire app runs open during CI"). But it means the invariant "authenticated" depends on four env vars being present in every environment that ever serves real traffic. A deploy where secrets didn't propagate is silently, completely public — no error, no log, no 500. Contrast the *correct* handling one file over in `auctus-portal/lib/auth.ts:24-33`, where a missing `PORTAL_SECRET` **throws at first use**: *"A dev-time fallback here would ship to production the first time someone forgot the env var."* Same class of problem, opposite defaults, in the same fleet, three weeks apart. (The adjacent line, `const token = secret ? await getToken(...) : null`, *does* fail closed — a missing `AUTH_SECRET` yields `null` → redirect. So the file is half-right, which is the usual state of a procedural gate.)

**A cheap structural fix exists:** move the "is auth configured" question to module load and throw when `NODE_ENV === "production"`. CI keeps its open mode; production cannot boot ungated.

### 6. The JARVIS repo's own hook — structural against two tool names, procedural against everything else

CLAUDE.md §3 rule 5 states the invariant procedurally: *"Compass is sacred. Never edit `compass.md` directly."* `.claude/hooks/compass-protect.ps1` states the same invariant structurally — it denies with exit 2, it fails closed on its own crash (the `catch` block also exits 2, and the comment says why), and it documents its trust assumption about `CLAUDE_SLASH_COMMAND`. This is genuinely good work and it is the best example in the repo of *the same rule written both ways*.

The hole is in the wiring, not the script. `.claude/settings.json` registers it as `PreToolUse` with `matcher: "Write|Edit"`, and the script reads `tool_input.file_path`. **A `Bash` tool call has no `file_path`, and the matcher does not select `Bash` in the first place.** So `sed -i`, `Set-Content`, `>` redirection, `git checkout`, and `python -c "open(...).write(...)"` all reach `compass.md` untouched. There is no `permissions.deny` entry as a second layer.

This is not hypothetical: **the operating mode active in this very session instructs agents to prefer Bash (`sed`, heredocs) over Write/Edit wherever Bash can do the job.** A configuration change one layer up routes writes around the gate, and neither layer knows about the other. That is the purest form of the failure this brief is about — the guarantee is structural with respect to a *tool name*, not with respect to *the file*. This belongs on [[agent-config-governance]].

### The taxonomy, stated once

| Enforcement | Mechanism | New author inherits it? | Fleet examples |
|---|---|---|---|
| **Structural** | Deny-by-default route matcher | yes | `wall-street-os/middleware.ts` |
| **Structural** | Type that can't express the unsafe state | yes (compile error) | *proposed* `requireClient()` |
| **Structural** | DB constraint / RLS policy | yes | **none — see below** |
| **Structural** | CSS cascade (`*` selector in a media query) | yes | `jarvis-ui/globals.css:119`, `wall-street-os/globals.css:86` |
| **Structural** | Root-level kill switch the subtree can't bypass | yes | `<Canvas frameloop>` |
| **Structural-ish** | Lint rule **that a required build runs** | yes | possible in `jarvis-ui` (`next build` lints) |
| **Procedural** | Optional argument defaulting to unsafe | no | `rateLimit(..., { failClosed })` |
| **Procedural** | Prop threaded by hand | no | `reducedMotion` |
| **Procedural** | Function you must remember to call, in the right order | no | `requireAdmin()` |
| **Procedural** | A comment or a CLAUDE.md rule | no | `globals.css:96`, §3 rule 5 |
| **Procedural** | A gate scoped to a tool name | no | `matcher: "Write|Edit"` |

**On RLS specifically, since the prompt asked:** there is no RLS anywhere left to audit. Per MEMORY, Alt. Ego moved off Supabase to self-hosted Neon on 2026-08-17 with *"no RLS, conn string IS the boundary"*, and `auctus-portal` stores both records and docs in Neon behind a single `PORTAL_DB_URL`. So the fleet has **deleted its only available structural data-layer boundary and replaced it with app-level filtering** — `app/api/files/[docId]/route.ts:23`'s `client.docs.find((d) => d.id === docId)` is the entire tenancy control for document downloads. The comment there is right that this is safer than a signed URL, and the scoping is correct *at that call site*. But it is the fifth instance of the same pattern: correct, procedural, and dependent on the next route handler doing the same thing. This is precisely the surface [[2026-08-06-app-level-multi-tenancy-fail-closed-tenant-resolution]] covers, and the migration silently moved it from the "database enforces it" column to the "every query author enforces it" column. **(inference)** That trade may well have been right for other reasons (cost, self-hosting, no Supabase dependency) — I have no evidence it was *evaluated* as a security trade, and the memory entry doesn't mention one.

**On `--ignore-scripts`, since the prompt asked:** `npm config get ignore-scripts` returns `false` and there is no `.npmrc` in any of the four repos or in `$HOME`. So the mitigation named in [[2026-08-17-shadcn-radix-vs-handrolled-component-ownership]] and [[2026-06-27-npm-electron-install-time-supply-chain]] is currently **procedural at 100%** — it exists only as a flag someone might type. A one-line `.npmrc` with `ignore-scripts=true` in each repo root converts it to structural for every future `npm install` by every future person and every CI job. The cost: `jarvis-ui/apps/web` has a `postinstall` (`node scripts/copy-vad-assets.mjs`) that would need an explicit `npm rebuild` or a direct invocation. That is a real but bounded cost and it is the *only* one — worth doing, and it is the single highest-leverage line in this brief.

### WCAG 2.2.2 — the conformance question, answered from the normative text

Read against the quoted SC text, for `jarvis-ui`:

**Moving/blinking/scrolling bullet (needs all three: auto-start, >5s, in parallel).** Qualifying content, exhaustively:

| Source | Declaration | Auto-start | >5s | Verdict |
|---|---|---|---|---|
| `globals.css:70` `.live-dot` | `live-blink 2.4s ease-in-out infinite` | yes, on mount | yes (`infinite`) | **applies** — 7 call sites (`AgentFleetPanel:65`, `AuctusPipelinePanel:37`, `LearningPanel:37`, `MarketsPanel:50`, `MissionPanel:51`, `ReelsPanel:39`, `TokenUsagePanel:41`) |
| `tailwind.config.ts:53-54` | `ring-spin 120s` / `ring-spin-rev 90s linear infinite` | yes | yes | **applies** — `CommandCore.tsx:17,27` |
| `globals.css:174` `.agent-link-pulse` | `link-fire 1.1s linear infinite`, gated `[data-active="true"]` | yes, when an agent goes active | yes if active >5s | **applies conditionally** |
| `globals.css:261` | `agent-pulse-soft 1.4s infinite`, gated `[data-state="dispatched"]` | yes | yes if dispatched >5s | **applies conditionally** |
| Tailwind `animate-pulse` ×3 (`ChannelBand:86`, `KpiStrip:67`, `ScriptPanel:165`) | 2s infinite | yes | yes | **arguably exempt** — Note 4 exempts preload/progress indicators as "essential"; these are loading skeletons |
| Tailwind `animate-ping` ×1 (`markets/TvGrid.tsx:20`) | 1s infinite | yes | yes | **applies** |
| 6 `useFrame` loops (three.js) | continuous | yes | yes | **applies** |

An important note on the "5 seconds" clause: a `2.4s` iteration with `infinite` **does** exceed five seconds. The threshold is on how long the moving content lasts, not on one cycle. A common misreading would exempt `.live-dot`; it doesn't.

**Auto-updating bullet — this is the bigger and less obvious hit.** It has **no** five-second threshold: auto-start + in parallel with other content is enough, and the required mechanism is pause/stop/hide *or frequency control*. `jarvis-ui` has **25 `setInterval` sites** (grep of `app/`, `components/`, `hooks/`, `lib/`), from `Header.tsx:11` (1000 ms wall clock) through four 4000 ms data polls (`AgentFleetPanel:48`, `dashboard/DashboardClient:84`, `dashboard/RollupClient:101`, `MissionPanel:36`) up to 3600000 ms. The strongest single case is `Heartbeat.tsx:15`, which calls `router.refresh()` on an interval — a whole-tree re-render of auto-updating information. **There is no pause control and no frequency control anywhere in the app.**

**The honest conformance verdict, three parts:**

1. **`jarvis-ui` would fail SC 2.2.2 at Level A on both bullets** if it were a published web page. That is a technical reading of the normative text against the markup, and it holds.
2. **It is not a published web page.** It binds `127.0.0.1:3001` (`next start -p 3001 -H 127.0.0.1`) and is reached over Tailscale. WCAG conformance is a claim made about published content; there is no user besides Kenneth and no procurement requirement. **Fixing this is not urgent and I won't pretend it is.**
3. **`auctus-portal` is the surface where a conformance claim has money attached** — it is client-facing, and enterprise clients ask for a VPAT. And here is the correction: **`auctus-portal` already passes 2.2.2 at Level A, for free.** It has **zero** `@keyframes`, **zero** `animate-*` utilities, **zero** `setInterval`, and exactly **4** transitions (`globals.css:101` 140 ms, `globals.css:135` 140 ms, `PortalNav.tsx:39` `transition-colors`, `ProgressBar.tsx:18` `transition-[width] duration-500`). Nothing auto-starts; nothing lasts >5s; nothing auto-updates.

**So stark's "auctus-portal has no `prefers-reduced-motion` block — this is a live defect" is overstated, and I'm correcting it.** With no animation to reduce, the missing block violates nothing at Level A or AA. The only SC in the neighborhood is 2.3.3 Animation from Interactions, which is **Level AAA** and targets non-essential interaction-triggered motion (parallax, scroll effects) — a 140 ms border-color fade is not that.

What *is* true, and is the better framing, is that `auctus-portal`'s compliance is **vacuous, not structural.** It holds by absence. The first author who adds a loading spinner converts a free guarantee into a procedural obligation with no reminder and no failing test. Adding the 6-line `@media (prefers-reduced-motion: reduce) { * { ... } }` block *now*, while there is nothing to break, converts it to structural for ~$0 — that is the argument for doing it, not "you have a defect."

### Which structural fixes are real, and which are costumes

**1. `<Canvas frameloop>` — GENUINELY STRUCTURAL.** From R3F 9.6.1 source: with `frameloop='never'`, `setFrameloop` stops the clock, `invalidate()` returns immediately, and subscribers run only via an explicit `advance(timestamp)`. No `useFrame` callback — including one written next year by someone who never heard of `reducedMotion` — can execute. `frameloop='demand'` is the softer form: subscribers run only on invalidated frames, so a `sin(elapsedTime)` animation produces one static value per demanded frame rather than continuous motion.

The fix is one prop on two Canvases:
- `AgentNetwork.tsx:134` — currently `frameloop={renderAgents.length === 0 ? "never" : "always"}`. The codebase **already uses this lever**, for perf. Extend the ternary with `reducedMotion`.
- `Orb.tsx:505` — no `frameloop` prop at all, so `'always'`. Today the orb's `useFrame` early-returns under reduced motion but the rAF loop and `gl.render` still run every frame: battery burned to render an unchanged scene.

Caveat: `'never'` means *nothing renders* until `advance()` is called, so a naive flip blanks the canvas. `'demand'` + `invalidate()` on state change is the right shape.

**2. ESLint `no-restricted-imports` on `useFrame` — STRUCTURAL HERE, and only because of a fact I had to verify.** A lint rule is structural only if something that must pass before shipping runs it. `jarvis-ui` has **no** `.github/workflows`, and `lint` is a separate script (`"lint": "eslint ."`) that nothing calls. On that basis alone the rule would be a costume. **But** `next build` in 15.5.22 lints by default (`runLint = true`; `shouldLint = !ignoreESLint && runLint`; no `eslint` key in `next.config.ts`), and the cockpit launcher cannot serve without a build. So a rule in `apps/web/eslint.config.mjs` restricting `useFrame` from `@react-three/fiber` — forcing every animation through a wrapper hook that reads reduced-motion from context — **would** break the build. That makes it a gate.

Two conditions to state plainly, because they're how this decays: (a) it dies the moment anyone sets `eslint.ignoreDuringBuilds` or runs `next build --no-lint`; (b) Next has been progressively removing build-time linting, so **re-verify this on the next major upgrade** — this is exactly the docs-version-diff discipline already in the ledger as les-00003.

**3. A "wrapper module that is the only permitted import path" — COSTUME, unless (2) enforces it.** On its own, "always import from `lib/motion.ts`" is a convention with a folder for a face. It has the same enforcement power as the comment at `globals.css:96` — which is to say, it was 4/6 accurate. A wrapper becomes structural *only* when paired with a lint rule in a required build. The wrapper is the mechanism; the lint rule is the enforcement. Shipping the wrapper alone is the failure mode this whole brief describes.

**4. `<MotionConfig reducedMotion="user">` at root layout — STRUCTURAL WITH NAMED HOLES, and moot.** It would work for framer-motion components inside that React tree, because every motion component reads `MotionConfigContext`. It does **not** cover: `motion/mini`'s imperative `animate()` (no React context), a nested `<MotionConfig reducedMotion="never">`, or a second React root / portal outside the provider. And it is moot for Kenneth: stark's recommendation to ship no animation library stands, and I found nothing to overturn it. **The real lesson is the inverse of how it's usually pitched** — `MotionConfig` is held up as proof that "you can just configure motion safely." What it actually demonstrates is that a library needs a *root-level context kill switch* before a per-component guarantee can be made structural at all. Three.js has one (`frameloop`). Hand-rolled `requestAnimationFrame` — including `KpiStrip.tsx`'s `useCountUp`, which does check `matchMedia` at `:26-27` — has **none**. A fourth rAF loop written tomorrow inherits nothing.

**5. `.npmrc` with `ignore-scripts=true` — STRUCTURAL, cheapest item in the brief.** Covers every future `npm install`/`npm ci` by every person and every job, with no one remembering anything. Cost: one `postinstall` in `jarvis-ui/apps/web` needs an explicit invocation.

## How this applies to Kenneth's stack

Ordered by expected value, not by how interesting they are.

1. **`auctus-portal/lib/deliver.ts:127` — make `failClosed` required, or invert the default.** This is client-facing production auth infrastructure with money attached, the defect is a typed optional parameter, and 4 of 5 call sites are on the wrong side of it. Change the signature, let TypeScript find the callers, decide each one explicitly. ~20 minutes.
2. **Add `.npmrc` with `ignore-scripts=true` to all four repo roots.** One line each. Converts the fleet's entire install-time supply-chain posture from procedural to structural. Handle `jarvis-ui/apps/web`'s `postinstall` explicitly. ~15 minutes.
3. **`auctus-portal` — add `requireClient(): Promise<Client>` and delete the five `!`.** Makes the unsafe state unrepresentable and satisfies the DAL pattern. ~30 minutes.
4. **`wall-street-os/middleware.ts` — throw at boot if `NODE_ENV === "production"` and no provider is configured.** Removes the silent-total-bypass path while keeping CI's open mode. ~10 minutes.
5. **`.claude/settings.json` — add a `permissions.deny` entry for `compass.md`, or extend the hook matcher to `Bash`.** The current gate does not cover the tool the current operating mode prefers. Note the second option is harder than it sounds: a Bash hook has to parse a command string rather than read a `file_path`, which is a substring-matching problem, i.e. procedural again. `permissions.deny` is the structural answer if it supports path patterns.
6. **`jarvis-ui` — pass `reducedMotion` to `RoutedPacket`, gate `ConnectionLine.tsx:176`'s error flicker, and set `frameloop` on both Canvases.** Correct the two/three misses *and* install the root-level kill switch, because only the second one protects the seventh `useFrame`.
7. **`auctus-portal` — add the 6-line reduced-motion block now**, while it costs nothing, on the "vacuous vs. structural" argument above. Not because it's a defect today.
8. **Alt. Ego, before beta.** This is the one that matters most long-term and has no line number yet. Alt. Ego is on Neon with no RLS and the connection string as the boundary, and it is the surface that will have *real users with each other's data*. Every finding above is a preview of what app-level-only tenancy costs at scale. The structural move — one query helper that cannot return an unscoped row, enforced by a lint rule in a build that must pass — is far cheaper to install before the routes exist than after. **The moment to decide is now, not at beta.**

## How this connects to the wiki

- **Strengthens:** [[2026-07-31-fail-closed-gates-over-llm-written-data]] — supplies the counter-example that brief needs: a fail-closed gate can be perfectly implemented and still be fail-open in production, if fail-closed is an argument rather than the default.
- **Strengthens:** [[2026-08-06-app-level-multi-tenancy-fail-closed-tenant-resolution]] — the Supabase→Neon migration removed RLS fleet-wide, so app-level tenant resolution is now the *only* boundary in both `auctus-portal` and Alt. Ego. That brief moved from advisory to load-bearing on 2026-08-17.
- **Strengthens:** [[2026-08-08-entitlement-vs-authorization-two-tier-gates]] — `admin/actions.ts` shows the third axis beyond *which* gate and *whether* it ran: **where in the function body it sits.** 17/17 gated, 7/17 gated after input handling.
- **Strengthens:** [[agent-config-governance]] — the `matcher: "Write|Edit"` vs. Bash-preferring operating mode is a config-layer bypass of a correctly-written hook, with neither layer aware of the other.
- **Strengthens:** [[library-drift-governance]] and [[spec-code-drift]] — `globals.css:96-97` is a spec/implementation pair that drifted to 4/6 with no signal. A comment asserting an invariant is a spec.
- **Contradicts:** the stark brief `2026-08-18-react-animation-motion-vs-css-rsc-boundary` on two counts — **14 `useFrame` call sites** (actual: **6**), and **`auctus-portal`'s missing reduced-motion block is "a live defect"** (actual: it violates no Level A or AA criterion, because the repo has zero animation; the block is worth adding pre-emptively, not remedially). Its central bundle and `reducedMotion: "never"` findings I did not re-measure and have no reason to doubt.
- **New page worth writing:** `[[structural-vs-procedural-invariants]]` — the taxonomy table, the omitted-call-site-count test, and the "unsafe state representable in the type" corollary. This is a first-class concept that will be cited by every future auth, tenancy, and agent-config brief.
- **New page worth writing:** `[[root-level-kill-switch]]` — the narrower mechanism: a subsystem is only safely governable if it exposes one root-level switch its subtree cannot bypass. `frameloop` has one, `MotionConfig` has one with holes, raw `requestAnimationFrame` has none, and the CSS cascade *is* one. Useful for evaluating any future runtime dependency.

## Where we're uncertain

- **Versions and dates.** Next 15.5.22, `@react-three/fiber` 9.6.1, WCAG 2.2 as published at `w3.org/TR/WCAG22/` fetched 2026-08-19. The lint-on-build claim is the most perishable — Next has been progressively removing build-time linting and this needs re-verification on the next major.
- **I read code paths; I ran nothing.** No browser test with `prefers-reduced-motion` forced, no induced Postgres failure, no unauthenticated POST at a Server Action. Every "this fails open" is a source-read conclusion. That is the same standard as les-00001 warns about in the other direction — I have not confirmed *behavior*, only *the absence of a branch that could produce different behavior*.
- **WCAG applicability, not the SC text.** The normative text is quoted verbatim and I'm confident in the mapping. Whether a localhost/Tailscale cockpit is "a web page" for conformance purposes is a scoping judgment, and I've stated my reading rather than pretending it's settled.
- **The Server Action error-redaction claim.** I asserted that Next redacts Server Action errors in production; I did not read that code path in `next@15.5.22` or build a production bundle to observe it. If it's wrong, the pre-auth `throw`s become a real (if minor) enumeration oracle. `(unverified — single-source, from framework behavior I did not confirm in this version)`.
- **The Alt. Ego recommendation is (inference).** I have no access to the Alt. Ego repo in this session — that surface is Bugatti's lane. Everything in item 8 reasons from the MEMORY entry about the Neon migration, not from code.
- **I did not audit `bin/loops/` or `bin/revolver/`** beyond confirming the revolver's file list. MEMORY records that the revolver's class gate was an inverted denylist (P0) and that 3 ungoverned lanes leak Class A — which is almost certainly the sixth specimen for this taxonomy, and probably the worst one. It deserves its own pass rather than a paragraph here.

## If Kenneth wants to push further

1. **Write the omitted-call-site audit as a script, not a habit.** Every finding here came from the same three-step move: find the safe path, find every call site, diff. That is mechanical — a ~60-line Node script over the TypeScript AST could report "`rateLimit`: 5 calls, 1 passes `failClosed`" and "`reducedMotion`: 6 consumers, 4 supplied" on demand, for any named symbol. Run it in `/predeploy`. It turns this brief from a finding into a **fail-closed gate against procedural drift** — which is, pleasingly, the exact thing the brief argues for. **This is the highest-value follow-up on the page.**
2. **Do the revolver pass.** MEMORY says the class gate was an inverted denylist and 3 lanes are ungoverned. Given Class A is the default posture and everything above shows how reliably defaults decide outcomes, an inverted denylist governing which prompts leave Anthropic is the same defect class with the highest stakes in the fleet. It needs the same audit, and it should probably go to ultron rather than vision.

## Sources

Accessed 2026-08-19. Tier 1 = source code read on disk / W3C normative text / official docs. Tier 2 = maintainer statements. Tier 3 = community.

1. **W3C, *Web Content Accessibility Guidelines (WCAG) 2.2*, W3C Recommendation** — SC 2.2.2 Pause, Stop, Hide (Level A), normative text quoted verbatim. https://www.w3.org/TR/WCAG22/ — the conformance claim in this brief rests entirely on this text, specifically the asymmetry between the moving/blinking bullet (5-second threshold) and the auto-updating bullet (none). Tier: **1 (normative)**.
2. **`@react-three/fiber@9.6.1` source**, `node_modules/@react-three/fiber/dist/events-b389eeca.esm.js` — `setFrameloop`, `invalidate`, `update`, `loop`. Establishes that `frameloop='never'` structurally silences all `useFrame` subscribers. Tier: **1 (source)**.
3. **`next@15.5.22` source**, `node_modules/next/dist/build/index.js` — `build(dir, …, runLint = true, …)` and `shouldLint = !ignoreESLint && runLint`. Establishes that ESLint is a build gate in this version. Tier: **1 (source)**.
4. **`auctus-portal`** — `lib/deliver.ts:123-139`, `lib/auth.ts:23-45`, `lib/session.ts:1-32`, `app/admin/actions.ts` (all 17 exports), `app/portal/layout.tsx`, `app/admin/layout.tsx`, `app/api/files/[docId]/route.ts`, `app/api/admin/link/route.ts`, `app/api/auth/{request,verify}/route.ts`, `app/api/messages/route.ts`, `app/globals.css`. Tier: **1 (source)**.
5. **`jarvis-ui/apps/web`** — `components/AgentNetwork.tsx`, `AgentOrb.tsx`, `ConnectionLine.tsx`, `Orb.tsx`, `pipeline/KpiStrip.tsx`, `app/globals.css`, `tailwind.config.ts`, `next.config.ts`, `package.json`, and the 25-site `setInterval` grep. Tier: **1 (source)**.
6. **`wall-street-os`** — `middleware.ts`, `.eslintrc.json`, `app/globals.css:86-94`. Tier: **1 (source)**.
7. **`JARVIS/.claude/settings.json` and `.claude/hooks/compass-protect.ps1`** — PreToolUse matcher scope and the hook's `tool_input.file_path` read. Tier: **1 (source)**.
8. **`npm config get ignore-scripts`** — returned `false`; no `.npmrc` in four repo roots or `$HOME`. Tier: **1 (measured)**.
9. **Prior art: `JARVIS/wiki/raw/agents/stark/2026-08-18-react-animation-motion-vs-css-rsc-boundary.md`** — bundle measurements, `reducedMotion: "never"` default in `framer-motion@13.1.0`, upstream issue #3746. Two of its counts corrected here. Tier: **2 (in-house prior brief, itself source-derived)**.
10. **`JARVIS/CLAUDE.md` §3 rule 5, §6, §8** — the procedural statement of the compass invariant and the Class A routing rules the revolver follow-up depends on. Tier: **1 (project spec)**.

### Triangulation notes

- **"`useFrame` call sites = 6."** Triangulated across [5] (exhaustive grep, 6 hits), the prompt's stated figure (6), and [9]'s figure (14). Two of three converge on 6; the 15-line total for all `useFrame` *mentions* explains the third. **Resolved: 6.**
- **"`next build` runs ESLint in 15.5.22."** Single-source-of-truth from [3], but read at two points in the same file (the default parameter and the `shouldLint` computation) plus the absence of an `eslint` key in [5]'s `next.config.ts`. Three mutually-required conditions all check out. Confident, but flagged as the most perishable claim in the brief.
- **"`auctus-portal` passes SC 2.2.2 at Level A."** Triangulated: [1]'s three-part test, against [4]'s exhaustive animation grep (0 `@keyframes`, 0 `animate-*`, 0 `setInterval`, 4 transitions). Converges cleanly and **contradicts [9]'s "live defect" characterization.** The contradiction is one of framing, not fact — [9] correctly observed the missing block, incorrectly implied a live violation.
- **"fail-open by default in `rateLimit`."** Triangulated across the implementation ([4] `deliver.ts:135`, `return !opts.failClosed`), the grep of all five call sites, and the author's own comment at `actions.ts:93-97` explaining *why* one site needed the flag — which is itself evidence the author knew the default was unsafe and reasoned about it exactly once.
