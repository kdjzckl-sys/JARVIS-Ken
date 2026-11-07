# Keel brand, v1 (2026-11-06)

Review surface: `brand-kit.html` in this folder (open it in a browser; it makes no network requests).
Source of truth for every value: `tokens.json`. `tokens.css` and the swatch and contrast tables in `brand-kit.html` are generated from it by `tools/build-tokens.mjs`.
Nothing in `v1/` was changed. The app adopts this kit in a later, separate pass (see "Adopting it" at the end).

---

## 1. Positioning

**Positioning line**

> Keel reads your inbox, drafts the replies and shows the loops you left open. It cannot send. You press send.

**Short form** (app store line, manifest description, the sign-in screen): *Reads and drafts. Cannot send.*

**Who it is for** (from `ANGLE-2026-11-06.md`): a founder or solo exec with no human EA, whose inbox holds what they can't afford an agent to mishandle: a raise in progress, investors and the board, client-confidential mail. They have refused, revoked or never granted an AI tool the right to send.

**What the brand claims, and only this.** Each claim is in the code today; the test behind each is named where one was checked:

| Claim | Where it's true |
|---|---|
| It cannot send, forward, label or delete. | Grant is `openid email gmail.readonly calendar.readonly`; a token with any other scope is revoked and refused (`tests/crypto-oauth.test.ts`). |
| It never picks who a reply goes to. | `to` comes from the thread's own headers (`tests/handoff.test.ts`). |
| It won't make up a date, a number or a promise. | A draft with a `[[fill: ...]]` marker can't be approved (`FILL_IN_RE`). The ANGLE pass did not check test coverage of this gate; confirm it before marketing copy leans on it. |
| It shows everything it learned about you, with sources, and you can delete any of it. | "What Keel knows about you" (personal 18/18). |
| Mail bodies are gone within 24 hours. | Retention purge. |

**What the brand never claims:** that it is faster, smarter or cheaper than Duet, Fyxer or Gemini; that it measures drift (not built); that it is secure "by design" or "bank-grade" (say the specific thing instead); that it handles, clears or replies to anything. Keel drafts. You send.

**The name.** A keel is the part of a boat below the waterline. Nobody sees it, and it is the reason the boat stays upright and holds its course. Keel does its work below the surface of your day and keeps you on the course you chose. The bulb at the bottom of the mark is ballast, in brass, and brass is the color of your decision everywhere in the product.

## 2. Personality

Keel is a founder's instrument, not a gadget. Think of a ship's barometer or a good watch: it is exact, it says the same thing the same way every time, and it is quiet until something needs you.

| Keel is | Keel is not |
|---|---|
| **Calm.** It reports, it doesn't react. A full inbox and an empty one get the same tone. | Cheerful, urgent or alarmed. |
| **Exact.** Numbers, names, times. "3 decisions", "2:15 PM", "6 days quiet". | Vague ("a few things", "soon") or clever. |
| **Discreet.** It says less than it knows. A push carries a count, never a name. | Chatty, or a persona with feelings. |
| **Accountable.** It shows its work: what it read, what it drafted, what it didn't do, and where each fact came from. | Humble-bragging ("I've got you covered"). |

## 3. Voice and tone

### Rules

1. **Say what happened, then what's next.** One fact, one action. Numbers beat adjectives.
2. **Claim exactly the grant.** Keel *reads*, *drafts*, *holds*, *opens in Gmail*. It never *sends*, *replies*, *handles*, *takes care of* or *clears*. If a sentence would be false on a read-only token, it's wrong.
3. **Say "nothing sent" where it's news, not everywhere.** On every push about drafts, on every error that touches mail, and in the weekly receipt. Not as a sign-off on every screen.
4. **Keel refers to itself as "Keel", in the third person.** Never "I". It is an instrument, not a colleague. The founder is "you".
5. **Sentence case everywhere.** No exclamation marks, no emoji, no all-caps words, no "AI", "magic", "supercharge", "effortless", "10x", "unlock", "seamless".
6. **Errors don't apologize.** They say what happened, whether anything was sent, and the one thing that fixes it. Never "Oops" or "Something went wrong."
7. **Times are exact and local.** "Keel reads again at 2:15 PM", not "shortly".
8. **The button and its result use the same word.** Approve, then Approved. Hold, then Held. Kill, then Killed. Open in Gmail, then In Gmail.
9. **Two voices, two faces.** Keel's words are set in the sans. Words from people (quoted mail) and drafts that will go out under your name are set in the serif. Never set Keel's own voice in the serif.

### Do and don't

**Onboarding** (the first screen after Google sign-in)

- Do: "Keel can read your mail and calendar. It can't send, forward or delete anything; Google didn't give it that permission. Start the first read, and in about a minute you'll see what's waiting on you."
- Don't: "Welcome aboard! Your AI chief of staff is ready to supercharge your inbox. Let's go!"
- Why: the do names the permission in plain words and says what happens next and how long it takes. The don't is hype, a persona, and promises nothing checkable.

**Push notification** (a pass found decisions)

- Do: title "Keel", body "3 decisions drafted, nothing sent."
- Don't: title "Inés Moreau needs you", body "Your investor is waiting on the term sheet. Reply now before it's too late."
- Why: a push shows on a lock screen. It carries a count, never a name, subject or quote, and it never manufactures urgency. The real deadline is inside the app, behind your lock.

**Empty state** (the queue has nothing pending)

- Do: "Nothing is waiting on you. Keel reads again at 2:15 PM." Secondary line: "Last read at 2:00 PM: 41 new messages, none needed you."
- Don't: "Inbox zero! You're crushing it."
- Why: the do proves Keel looked (it says when, and how much) and says when it looks next. Praise isn't information.

**Error** (Google access ended, e.g. the 7-day Testing token)

- Do: "Google ended Keel's access on Thursday at 9:12 AM. Keel can't read new mail until you reconnect. Nothing was sent." Button: "Reconnect Google".
- Don't: "Oops! Something went wrong. Please try again later."
- Why: what happened, when, what it means, the reassurance that is actually true, and one fix with a verb that names it.

**Permission line** (on every decision card, under the draft)

- Do: "If you approve: a Gmail draft opens to ines@northline.vc, taken from this thread's headers. You press send."
- Don't: "Click approve to send."

### Notification copy

Pushes carry counts, never names, subjects or quoted text. Title 32 characters or fewer, body 90 or fewer (two lines on a lock screen).

| Event | Title | Body |
|---|---|---|
| A pass found decisions | Keel | 3 decisions drafted, nothing sent. |
| One decision | Keel | 1 decision drafted, nothing sent. |
| Weekly receipt (Sunday) | Your week with Keel | 18 drafts, 11 opened in Gmail, 4 held, 3 killed. Sent by Keel: 0. |
| Google access ended | Keel can't read your mail | Google access ended. Reconnect to keep Keel reading. Nothing was sent. |
| Token refused (excess scope) | Keel disconnected Google | Google offered more than read-only access, so Keel refused it. Reconnect to fix. |

## 4. Naming

- **Keel.** Capital K, the rest lowercase. Never KEEL, never Keel AI, Keel.ai, KeelHQ, "the Keel", or "Keel app" in running text. Possessive: Keel's.
- Lowercase `keel` only where the medium forces it: code, URLs, file names, package names.
- The wordmark is a drawing. Never retype it in a font. In running text, "Keel" in the text face is correct.
- **Product nouns** (use these exact words, in UI and in support):
  - **decision**: one thing Keel drafted for you. Three kinds: *reply*, *calendar move*, *nudge* (a mail you sent with no answer in 14 days).
  - **draft**: the text of a reply. It goes out under your name, so it is set in the serif.
  - **the queue**: today's decisions.
  - **Approve / Hold / Kill**: the three controls. Results: *In Gmail* (a reply), *Approved* (a calendar move handed to Google Calendar), *Held*, *Killed*.
  - **fill-in**: a blank Keel refused to guess, such as a date, amount or link. A draft with a fill-in can't be approved.
  - **What Keel knows about you**: the profile page.
  - **Still open in your head**: the open loops, by role.
  - **weekly receipt**: the Sunday summary.
  - **Permissions**: the panel that shows the scopes actually granted.
- The category line "inbox chief of staff" is for marketing and the positioning line. Inside the product Keel is just Keel: no "assistant", "agent", "bot" or "copilot".

## 5. Logo

Files in `logo/` are hand-drawn SVG: original geometry on a 32-unit grid, no font outlines, no stock or traced marks.

| File | Use |
|---|---|
| `keel-lockup.svg` / `-on-dark.svg` / `-mono.svg` | Symbol plus wordmark: sign-in, the site header, documents. |
| `keel-symbol.svg` / `-on-dark.svg` / `-mono.svg` | The mark alone, 24 px and up. |
| `keel-wordmark.svg` / `-on-dark.svg` / `-mono.svg` | Where the symbol is already present nearby (the app's top bar next to the icon). |
| `keel-favicon-16.svg` | 16 to 23 px: the mark redrawn on the pixel grid, on its tile. |
| `keel-app-icon.svg` | Manifest `purpose: "any"`, desktop installs. Pre-rounded tile. |
| `keel-app-icon-maskable.svg` | Manifest `purpose: "maskable"`, Android and iOS home screens. Full bleed. |

**The symbol.** A waterline, and below it a raked fin and a brass ballast bulb, nose forward. Waterline 28 by 2 units; fin 8 units wide at the top tapering to 4, leading edge raked 3 aft; bulb 23 by 6. At 16 px a unit is half a pixel, so every straight edge lands on a whole pixel.

**The wordmark.** Drawn letters, one stroke weight (3.4 units at a 24-unit cap height), flat terminals, a 16-unit x-height. The crossbars of both e's sit dead level: they are the waterline again.

**Color.** Primary: harbor ink `#0e262a` with the brass bulb `#b27617` on light. On dark: foam `#e7f1ee` with brass `#e4bb65`. Mono: one color for everything, bulb included (`currentColor`). The bulb is brass or it is the mono color. Nothing else.

**Clear space.** The bulb's height (6 units) on every side. **Minimum size.** Lockup 72 px wide; symbol 24 px; below 24 px use `keel-favicon-16.svg`.

**Don't:** rotate or tilt the mark (it is a plumb line; it stays vertical); recolor the bulb (coral, blue or a gradient); add a hull, sail, waves or an anchor; outline it; put the brass bulb on a brass fill; retype the wordmark in a font; set it in all caps.

## 6. App icon and splash

- **Icon.** The waterline runs edge to edge, so it meets the mask in every shape the OS cuts (circle, squircle, rounded square). Above the line is `surface`, below is the page color: the keel hangs in the deeper water. Everything except the waterline sits inside the 40% safe-zone circle; the bulb's far corner is 163 px from center against a 204.8 px limit. The waterline is meant to be cut by the mask.
- **Splash (installed app).** Background `#091d1f` (the manifest `background_color` and `theme_color`; the current app still uses `#0F1F22`). The waterline crosses the full screen at 40% height, and the keel hangs centered beneath it. One line at the bottom, `ink-3`: "Reads and drafts. Cannot send." No spinner, no tagline animation. Handover to the queue: the line stays put and the queue fades up beneath it over 480 ms (`tide`, `settle` easing). Under reduced motion it's a 120 ms cross-fade.
- iOS needs `apple-touch-startup-image` PNGs per device size, and Android builds its splash from the manifest icon plus `background_color`. Both can be rasterized from these SVGs with `next/og` `ImageResponse` when the app adopts the kit. Nothing was rasterized in this pass.

## 7. Color

Authored in OKLCH, shipped with an sRGB hex fallback. Dark ("night watch") is home: the installed app, the splash, the icon. Light ("day watch") follows the system setting.

- **Harbor** (backgrounds and ink): a teal-tinted near-neutral, hue 195 to 210. It is never pure black and never grey. The night page is `oklch(0.215 0.026 205)` `#091d1f`.
- **Brass** (`accent`, `ballast`, `focus`): **marks your decision, and nothing else.** It fills Approve, draws the focus ring, and is the ballast in the mark. It is never decoration, a link color or a highlight. One brass fill per screen.
- **Tide blue** (`hold`): held, waiting, informational.
- **Coral** (`kill`): killed, destructive, errors. Calm, never alarm red.
- **Fill-in** (`fill-in`, `fill-in-ink`): a pale brass wash behind a blank Keel refused to guess. It's the same family as brass because it is a decision waiting on you.

### Contrast (measured on the shipped hex, WCAG 2.2, floored to two decimals)

Every text pair clears AA (4.5:1) in both themes; most clear AAA (7:1). Non-text edges and graphics clear 3:1. The full table, with live samples, is in `brand-kit.html` and in `tokens.json` under `contrast.$extensions.keel.results`.

| Pair | Dark | Light |
|---|---|---|
| ink on bg / surface / surface-raised | 15.08 / 13.71 / 12.08 | 14.58 / 15.34 / 15.79 |
| ink-2 on bg / surface / surface-raised | 10.37 / 9.42 / 8.30 | 8.40 / 8.84 / 9.10 |
| ink-3 on bg / surface / surface-raised | 7.08 / 6.44 / 5.67 | 5.45 / 5.74 / 5.91 |
| ink-3 on bg-sunk | 7.65 | 4.97 |
| accent-text on bg / surface / surface-raised | 9.60 / 8.72 / 7.69 | 5.64 / 5.93 / 6.11 |
| hold on bg / surface / hold-tint | 9.12 / 8.29 / 6.86 | 6.23 / 6.55 / 5.84 |
| kill on bg / surface / kill-tint | 7.75 / 7.04 / 6.20 | 5.72 / 6.02 / 5.40 |
| on-accent on accent (Approve label) | 8.85 | 8.17 |
| on-accent on accent-hover | 10.11 | 7.08 |
| fill-in-ink on fill-in | 8.08 | 7.64 |
| line-strong (control edge) on bg / surface / surface-raised | 4.13 / 3.75 / 3.31 | 3.59 / 3.78 / 3.89 |
| focus ring on bg / surface / surface-raised | 9.60 / 8.72 / 7.69 | 5.64 / 5.93 / 6.11 |
| accent-edge (Approve boundary) on bg / surface | 9.60 / 8.72 | 3.71 / 3.90 |
| ballast (mark) on bg / surface / bg-sunk | 9.60 / 8.72 / 10.37 | 3.52 / 3.71 / 3.21 |

The lowest text pair is light `ink-3` on `bg-sunk` at 4.97. The lowest non-text pair is light `ballast` on `bg-sunk` at 3.21. Brass on white is a pale shape (1.87:1), so light-mode Approve carries a 1 px `accent-edge` boundary at 3.71 or better. Re-measure after any edit: `node tools/build-tokens.mjs --check` exits 1 if any pair drops under its floor or any color leaves sRGB.

## 8. Type

**System stacks, no web font.** The sans is `-apple-system, BlinkMacSystemFont, "Segoe UI Variable Text", "Segoe UI", system-ui, Roboto, ...`, which gives SF Pro on Apple, Segoe UI Variable on Windows and Roboto on Android. The serif is `ui-serif, "New York", "Iowan Old Style", "Sitka Text", Charter, ...`, which gives New York on Apple and Sitka on Windows.

Why not one free font through `next/font`:
1. **The installed app draws before the network does.** A system face is already on the device, so the queue renders offline and on a bad connection with no swap, no layout shift and zero font bytes. `next/font` self-hosts and avoids third-party requests, but it still ships 30 to 90 KB per face that the service worker has to cache and version.
2. **It should feel native to the device it's on.** An instrument you keep on your home screen should read like the phone it lives on, not like a website.
3. **Distinctiveness lives elsewhere.** It lives in the drawn wordmark, in brass used only for your decision, and in the two-voice rule: Keel speaks in the sans, people speak in the serif. That split is the typographic idea. You can always tell whether you're reading Keel or reading something that will go out under your name.

**Scale** (Bringhurst's classical steps: 12, 14, 16, 18, 21, 24, 36, 48; px, unitless line-height):

| Token | Size / line | Weight | Use |
|---|---|---|---|
| caption | 12 / 1.4 | 600 | Counts in tabs and badges only. |
| meta | 14 / 1.45 | 400 | Timestamps, who, field labels. |
| body | 16 / 1.5 | 400 | Keel's prose. Inputs never below 16 (iOS zooms below it). |
| letter | 18 / 1.65 | 400, serif | Drafts and quoted mail. Max 66ch. |
| lede | 18 / 1.5 | 400 | One line under a headline. |
| section | 21 / 1.3 | 600 | Section heads. |
| title | 24 / 1.2 | 600 | Decision card title on phone. |
| display | 36 / 1.1 | 600 | Card title on desktop; sign-in headline on phone. |
| hero | 48 / 1.04 | 600 | Sign-in and the weekly receipt on desktop. One per screen. |

Every count, time and amount uses `font-variant-numeric: tabular-nums`. Line length is 66ch at most.

## 9. Space, shape, elevation, motion

- **Space:** 4 px base: 2, 4, 8, 12, 16, 24, 32, 48, 64, 96. Gutters are 16 px on a phone and 32 px from 768 px up. Tap targets are 48 px at the least, which covers iOS 44 pt and Material 48 dp.
- **Radius follows hierarchy:** the bigger the container, the softer the corner. mark 4 (fill-in, chips), control 10 (inputs, draft well), button 12, card 16, sheet 24, pill 999 (the permissions badge only). Never one radius for everything.
- **Elevation:** in dark, depth comes from surface lightness (bg, then surface, then surface-raised) plus a 1 px ring, not from shadow. In light, shadows are tinted with harbor ink, never neutral grey. Four levels: 0 to 3.
- **Motion: Keel settles, it never bounces.** No overshoot, no spring, no parallax.
  - press 90 ms: button press, scale 0.98.
  - state 160 ms: approved, held, killed.
  - settle 280 ms: a card or panel arriving.
  - tide 480 ms: the one orchestrated moment, used when the splash hands over and when the queue fills after a push.
  - Easings: settle `cubic-bezier(0.2, 0.7, 0.2, 1)` to enter, standard `(0.3, 0, 0.2, 1)` to move, exit `(0.4, 0, 1, 1)` to leave.
  - Under `prefers-reduced-motion`, every duration is 0 except cross-fades, which cap at 120 ms.

## 10. Components (rendered in `brand-kit.html`)

- **Buttons.** 48 px tall, radius 12, 16/600 sans, horizontal padding 20.
  - *Approve*: `accent` fill, `on-accent` label, a 1 px `accent-edge` boundary, `accent-hover` on hover.
  - *Quiet*: `surface-raised` with a `line-strong` edge.
  - *Hold*: transparent, `hold` label, `line-strong` edge.
  - *Kill*: transparent, `kill` label.
  - *Destructive confirm* (Delete everything): `kill-tint` fill, `kill` edge and label.
  - States: hover; focus-visible (a 2 px `focus` ring at 2 px offset); pressed (scale 0.98, 90 ms); disabled (a dashed `line-strong` edge and an `ink-3` label, with the reason always written next to it).
- **Approve / Hold / Kill.** Kill on the left, Hold, then Approve on the right where the thumb lands. Approve carries its consequence under the label: "Opens Gmail. You press send." for a reply, "Opens the event in Google Calendar. You save it." for a calendar move. Keys: Shift+A, H, K. A bare A only says how. Approve stays locked for a moment after a card opens, and stays locked while a fill-in remains; the reason is written beside it, never just a grey button. There is never an auto-advance after Approve.
- **Decision card.** A `surface` card at radius 16. It has a kind chip (Reply, Calendar move, Nudge), who and when in `meta`, a title, and the why in `ink-2`. The draft sits in a `surface-raised` well at radius 10, set in the serif at 18/1.65, 66ch max. Then the "If you approve" line naming the recipient and where it came from, then the control bar.
- **Queue row states.** In Gmail (`accent-text`, check), Held (`hold` on `hold-tint`, clock), Killed (`kill`, cross; title in `ink-3`).
- **Permissions badge.** A pill with an envelope glyph: "Read-only. Can't send." It opens the Permissions panel. The panel lists each Google permission as granted or not granted, rendered from the scopes on the stored token (`grantedScopes()`), never from a hardcoded string. It ends with "Sent by Keel: 0. It can't send."
- **Notifications.** See section 3. They carry counts only.
- **Installed-app splash.** See section 6.
- **Empty state and error banner.** See section 3. The error banner uses `kill-tint` with `ink` text and a `kill` edge, and offers one action.

## 11. Rebuilding

```
node os/forge/ventures/keel/brand/tools/build-tokens.mjs           # rewrite tokens.css, hex + contrast in tokens.json, the brand-kit.html tables
node os/forge/ventures/keel/brand/tools/build-tokens.mjs --check   # write nothing; exit 1 on any failing pair or out-of-gamut color
```

Node built-ins only. No install.

## 12. Adopting it (later, not done here)

- `v1/app/globals.css` keeps its own prototype palette (`--harbor #0f1f22`, `--brass #e5bc5c`, ...). The adoption pass imports `tokens.css` and maps the old names onto the `--k-` tokens one to one. It also adds light mode, which the app doesn't have yet (it is dark only today).
- `v1/app/manifest.ts`: `background_color` and `theme_color` change to `#091d1f`, and `description` becomes the short form. The icons get regenerated from `logo/keel-app-icon*.svg` and `keel-favicon-16.svg` with `next/og` `ImageResponse` (a Next built-in, no dependency).
- `v1/lib/push/sender.ts` already sends "N decisions drafted, nothing sent." That matches. The weekly receipt and access-ended pushes use the table in section 3.
- The Permissions panel and the "If you approve" recipient line are product change 1 in `ANGLE-2026-11-06.md`. They need stark and ultron, not a brand pass.

## Decisions 2026-11-06 (JARVIS, on Kenneth's delegation: "do this for me")

Reviewed `brand-kit.html`, the rendered app icon (`any-512`) and the 390 px console in dark. All four open calls are settled as the kit proposed:

1. **Symbol: kept.** A waterline, a raked fin and a brass ballast bulb read as a keel at 512 px and hold at 16 px (the redrawn favicon). Literal is right for a product whose promise is stability, not cleverness.
2. **Brass only on Approve: kept.** It is the product thesis in color: the one action with consequences is the only warm thing on the screen, and you press it, not Keel.
3. **Dark as home: kept.** Light follows the device setting. Dark stays the default and the installed-app splash.
4. **System fonts: kept.** Zero font bytes offline. Sans for Keel's voice, serif for mail and drafts, so you can always tell whose words you are reading.

Two UI defects seen in the 390 px console, queued for the next stark pass (not brand changes):
- The third queue tab ("Follow-ups") is cut off at the right edge with its count hidden. Either all tabs fit at 390 px or the strip shows that it scrolls.
- The decision card leaves about 150 px of empty space under the "If you approve" line. The card should end at its content.

Kenneth can overturn any of these; nothing above is a hard rule.
