# SVRN Tribe teardown (PRISM, 2026-11-04)

Kenneth: "reverse engineer svrn.tribe because he has things I want to be in my app but he does it perfectly." Read from public pages only: svrntribe.com, its web app shell, and the app's public web bundle (downloaded to a temp folder, read, deleted). No account, no login, nothing posted. I did NOT open the 3D world itself (the box was at 97% committed memory), so the look and feel below comes from the code, not from playing it. Seeing it is the next step.

## What it is
"Enter the SVRN world." A self-improvement app you **walk around in**: W A S D on a laptop, pinch to zoom on a phone (it asks you to rotate to landscape). Every part of the self-improvement program is a **building** in the world. Guests can walk in without an account. A **Tribe Pass** membership unlocks more. It ships as a website (svrntribe.com) and an iPhone beta on TestFlight, from one codebase.

## How it's built
| Layer | What he uses | Evidence |
|---|---|---|
| App | **Expo (React Native) + expo-router**, compiled for the web | `/app/_expo/static/js/web/entry-*.js` (8.2 MB) |
| The world | **three.js on expo-gl** (3D), Reanimated + gesture handler | library signatures in the bundle |
| Page shell | a plain page wrapping the app in a frame, with community chat, info rail and radio beside it; they talk over a postMessage channel `svrn:desktop-community-chat:v1` | svrntribe.com source |
| Backend | **Replit** (`svrn-tribe-1.replit.app`), about 92 `/api/*` endpoints, object storage for uploads | bundle URLs |
| Money | **Stripe** membership: checkout, customer portal, sync; Tribe Pass with a trial counted in hours; a "$9.99" string appears (price not confirmed) | `/api/membership/stripe/*`, "Tribe Pass N Hours" |
| Other | push notifications, Leaflet + OpenStreetMap map, device-motion, tap sounds on buttons, fonts Inter + VT323 (pixel) + Caveat (handwritten), a YouTube playlist as "SVRN Radio" | bundle + page |

## Feature inventory, mapped to Alt. Ego's three worlds
| His feature (screens / endpoints) | What it does | Alt. Ego world it maps to |
|---|---|---|
| The walkable world, buildings: gym, kitchen/meal, meditation, yoga studio, track and field, kryo sauna, med spa, circadia, kindness center, the hive, tree home | each habit area is a place you walk into | **Higher-Self** (today: tabs) |
| Forge cards, gym/kitchen/yoga cards with artwork, "reforge" art, packs | habits and plans as collectible cards | **Higher-Self** catalogs (today: lists) |
| Therapy rooms: Council of Selves, Distortion Dojo, Origin Compass, Cloud Catcher, Architect's View; reframe; daily inquiry | self-knowledge exercises as mini-games | **Astra** (today: Field Map, Daily Insight, Reflection) |
| Rituals, ritual archive, daily challenge, stats, "now", hopescroll | daily loop and streak | **Higher-Self** / Home |
| Society forum, compose, tribes and tribe chapters (join), feed and posts, friends, mutuals, suggestions, search | the social layer | **Brotherhood** (today: screens, invites not wired) |
| Live community chat beside the world, open to guests | one room everyone sees | **Brotherhood** |
| Map with location presence, visibility toggle, meetups | find tribe members nearby | **Brotherhood** (high risk, see below) |
| Store: cosmetics, sprite sets, egregore | paid or earned cosmetics | none today |
| Tribe Pass: guest gate, pass gate, trial in hours, Stripe | monetization | our **Core / Circle** plan |
| Vice Vault (a downloadable browser extension) | blocks vices | none today |
| Tap sounds, pixel font, radio | game feel | none today |

## What he does that we don't
1. **The world is the menu.** You don't pick a tab; you walk to the gym. That's the thing that makes it feel like a game, not an app.
2. **Guest-first with clear gates.** Guests get in; a "Guest" gate and a "Tribe Pass" gate appear only at the point of value. We gate saving and the worlds behind sign-in.
3. **Everything is a card.** Habits, workouts and meals are cards with art you collect and "reforge".
4. **A live room.** One chat everyone (guests too) can see from the first minute, so the place feels inhabited.
5. **A trial you can feel.** "Tribe Pass 3 Hours": a countdown trial, not a feature list.
6. **Game feel.** Tap sounds, a radio, retro type.
7. **One codebase for web and iPhone** (Expo), shipping to TestFlight already.

## What to take, and what not to
- **Take the patterns, never the code, art or names.** "Tribe Pass", "Egregore", "Council of Selves", "Distortion Dojo" are his. Reading his public bundle to learn the structure is fine; copying it is not.
- **Strongest fits for Alt. Ego** (each one goes into the live preview for Kenneth to approve or reject, per his 11-04 rule):
  1. **Higher-Self as a place**: a small map of buildings (gym, kitchen, study, rest) instead of tabs. Biggest change, biggest feel.
  2. **Plans as cards**: the catalogs we already have (courses, gym, hobbies, routines) rendered as collectible cards matched to your archetype.
  3. **Astra exercises as mini-games**: turn Reflection and the Field Map into short interactive rooms.
  4. **A live room in Brotherhood**: one moderated chat for the House.
  5. **A timed Circle trial**: "Circle, 48 hours free" instead of a static price card.
  6. **Game feel**: tap sounds and haptics, off by default on web.
- **Don't copy without a security review:**
  - **Location presence and meetups.** Alt. Ego's age floor is 16. Showing where minors are, or arranging meetups with strangers, is a serious child-safety risk. Not without ultron, and probably never for under-18s.
  - **Open chat for guests.** It needs moderation, reporting and rate limits first.
- **Don't switch stacks for this.** Moving Alt. Ego to Expo would be a rewrite. The world can be built inside the current web app (three.js runs in the page we already have) and ships through Capacitor.

## What I couldn't check
- How the world actually looks and plays (not opened: memory).
- His user numbers, retention, or whether the Pass price is $9.99.
- Whether the Replit backend holds up under load.

Next step: once the laptop has restarted, open svrntribe.com in Chrome, walk it for two minutes on laptop and phone size, and record it, so Kenneth and PRISM are looking at the same thing before anything is built.
