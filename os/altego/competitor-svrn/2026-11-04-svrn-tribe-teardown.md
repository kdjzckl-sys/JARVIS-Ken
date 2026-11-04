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

Next step (done 01:55, below): open svrntribe.com in Chrome, walk it, and record it, so Kenneth and PRISM are looking at the same thing before anything is built.

## Hands-on as a guest (2026-11-04, ~01:55 ET, laptop Chrome; recording: Downloads/svrn-tribe-guest-walkthrough.gif)
No account created, nothing posted, nothing bought.

**The flow a guest gets**
1. A "cockpit" desktop: the app runs inside a phone frame in the middle; around it, SVRN Radio (spinning record, now playing), "Guest / Tribe Pass: Inactive", gold W A S D keycaps, a download-the-beta card, and the community chat ("Be the first to say hello": empty at this hour).
2. Home inside the phone: 500 coins, 0/400 XP, a speedometer ("0.000 LY/sec"), "Next World: Safari, 2500 LY left", a Level 1 to 2 bar, a 3D isometric island, one big gold INCARNATE button beside your avatar, Sign in / Create account in small type, and an auto-rotating "Ritual Rooms" row of tiny 3D buildings (Gym, Kitchen, Meditation, Circadia, Track and Field, Yoga Studio, The Hive, Med-Spa, Vice Vault, Logos, Kindness).
3. INCARNATE, then "First Voyage: Choose your character" (2 robed characters), then "Choose your first spirit" (2 companions in crystal orbs: Cleo Patro, Billy Bee).
4. Then the account wall, personalized: "SVRN. It was about you... Billy Bee", email / username / password, promo opt-in, terms.
5. Close it, and every room says "The spirit has awakened. Your first spirit is ready to meet you. CONTINUE TO ACCOUNT".

**What he does well**
- Investment before the ask: you pick a character and a companion, then the sign-up wall names your companion.
- Every gate is story ("First Voyage", "Incarnate", "The spirit has awakened"), never "sign up to continue".
- One visual rule: black, one gold, small letter-spaced caps, isometric 3D dioramas, animated gold warp streaks. Very little text on the home screen and one primary button.
- Progress framed as travel: coins, XP, level, speed, distance to the next world.
- The desktop gets ambient extras (radio, chat) around a phone-sized app instead of a stretched phone layout.

**Where it's weak**
- The page says "Click the screen, then use W A S D to explore", but nothing moved for a guest (the row of rooms advanced; the world didn't). A promise the guest can't use.
- Decorative tiles that look tappable ("Next World") do nothing; Continue needed a second tap.
- Everything with substance is behind the account; a guest gets no value before the ask.
- Tiny labels (roughly 8-9 px) inside the phone frame on a laptop.
- The live chat was empty, so "live" depends entirely on traffic.

**Where Alt. Ego is already ahead**
A guest gets the whole test and a real read before any ask, and our copy is honest. What we lack is his theatre: the story framing, the single-color discipline, the travel-style progress, and the desktop cockpit.

**Proposals for Alt. Ego** (each becomes a live preview for Kenneth to approve or reject; none built):
1. Story gate: before "Save your result", let the user claim their archetype, and write the gate in that voice ("The Rebel is waiting. Save it so it's yours.").
2. Desktop cockpit: on a laptop, show the app phone-sized in the middle with your card and Brotherhood beside it, instead of stretching it.
3. Higher-Self phases as a journey: XP, level and "next phase" distance, like his travel bar.
4. Higher-Self rooms as small isometric buildings (needs an art decision: his gold-on-black vs our ratified violet/cyan/gold).
5. A companion tied to the archetype (the shadow as a character), only if Kenneth wants it.
