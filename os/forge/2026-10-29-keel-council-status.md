# Keel: venture move + Pitch Council run (ANVIL, 2026-10-29)

Kenneth, this session: "work on the ai executive assistant idea, spawn as many agents as you want to for testing, research, coding, security, compliance, designing ui/ux, marketing/brand etc." Then: "keel shouldn't belong to auctus, its a venture idea."

## Done
- Registry: `keel` owner auctus -> forge, home + `os/forge/ventures/keel/`, status dated 2026-10-29 (os/forge/ventures/registry.json).
- NOT done (walled): `os/forge/os.json` console_notes line 247 still reads "auctus/keel/tempo/rate-exposure -> TORQUE".
  Edit denied by walls, so this needs Kenneth: change it to "auctus/tempo/rate-exposure -> TORQUE".
- Not editable by ANVIL: `projects/keel.md` still says "Owner area: areas/auctus" and carries the 08-28 "keep under Auctus" log line.
- Kenneth's answers (AskUserQuestion): first user = founders / solo execs; pricing = prosumer SaaS ($20-50/user/mo).
- PITCH.md written: os/forge/ventures/keel/council/2026-10-29/PITCH.md (299 words).

## Run plan (default mode: prototype -> clerk -> 7 seats -> round 2 if 3 or 4 INVEST)
RAM was 748 MB free on battery at 58% when this started, under the 1,500 MB floor, and the standing instruction is one subagent at a time,
so every dispatch is SEQUENTIAL and waits for the floor.
Isolation: each `r1-<seat>.md` is moved byte-exact to `os/forge/ventures/keel/council/.sealed-2026-10-29/`
as soon as that seat finishes, and all seven are moved back into the run dir before tally.py runs.
Disclose this in VERDICT.md.

- [x] 1. stark prototype (done 14:31, parses, NEVER rendered; pinned CDNs, 0 network calls) -> os/forge/ventures/keel/prototype/index.html
- [x] 2. pitch-seat CLERK (done ~14:50; 46 sources, 8 UNSOURCED) -> FACTS.md
- [ ] 3. seats: graham thiel bezos jobs andreessen hoffman musk (sealed after each). 14:48 graham REFUSED by ram-floor (1,095 MB free after 45 s), battery 34% discharging ~0.9%/min. Next: graham, once free RAM is over 1,500 and he is on AC
- [ ] 4. restate check, unseal, tally.py
- [ ] 5. round 2 if exit 3
- [ ] 6. VERDICT.md, tally.py --apply
- [ ] 7. Only on GREENLIGHT: the lanes Kenneth named that the council doesn't cover. ultron security/compliance gate on the
       v1 plan (Gmail/Calendar restricted scopes, the approval-gate invariant), stark v1 + tests, brand/name clearance.
       Marketing/brand has no agent on ANVIL's roster (aston = TORQUE, ferrari/midas = PRISM). Chair drafts it or routes it.
       SUPERSEDED for the build by Kenneth's v1 order below: the build runs now, not after the vote.

## v1 build (Kenneth 2026-10-29): os/forge/ventures/keel/v1/BRIEF.md
- [ ] stark phase 1: PWA + schema + worker on a fake inbox, pluggable model layer. Waiting on the RAM floor.
- [ ] ultron gate, then vision compliance facts, then Kenneth connects Google.
- [ ] Ollama: ultron supply-chain review, then a bench, only once the box can hold a model (~5 GB free).
- RESOLVED: Claude for the test week (Kenneth 15:0x "fine use claude for this"). Budget guard defaults to $25/mo.
- 15:05 battery 21% discharging, C: 2.2 GB free, commit 94.6%. Nothing dispatched. A background watcher
  (scratchpad wait-ac-ram.ps1, gives up after 2 h) fires when on AC with free RAM >= 1600 MB. Then dispatch stark phase 1, then the seats one at a time.
- Google Cloud OAuth setup: Kenneth APPROVED (15:1x). Project owner + the one test user = kdjzck.l@gmail.com; may accept the Cloud ToS
  and download the client-secret JSON to Downloads. ABORTED 15:24 with NOTHING created: `?authuser=<email>` redirected to authuser=0
  (account not yet verified from the session), the extension disconnected twice, and the tab was killed and recreated at 350 MB free /
  98.3% commit / 13% battery. Retry only on AC with RAM: open projectcreate, verify the account chip reads kdjzck.l BEFORE Create,
  and if slot 0 isn't kdjzck.l, take the slot index from the account chooser.

## 15:33 death and resume (ANVIL, reopened by the keeper after the reboot)
- The box died on battery ~15:33 (rebooted 15:35:15). Nothing was mid-dispatch. The scratchpad watcher died with it and isn't needed now.
- 15:39: on AC, 5,001 MB free, 51.4% commit, C: 11.6 GB free. Every prerequisite is met.
- 15:4x: **stark phase 1 DISPATCHED** (one subagent; seats wait for it). Brief adds: a v1/.gitignore before the first build
  (the repo root does not ignore `.next`), a mutation proof per invariant, deleting tsbuildinfo before the final tsc, and the OAuth callback
  path + exact scope list in its report.
- **Google OAuth retry DEFERRED (chair's call):** the client needs the callback path stark defines, and its scope list is ultron's to
  gate. Making the client-secret JSON before that gate would put a secret on disk for a scope set that may change. Order: stark
  report -> ultron gate on scopes -> create the project + client (Kenneth's approval of 15:1x still stands) -> phase 4.

## Seat dispatch template (identical for all 7; only <id> changes). Order: graham thiel bezos jobs andreessen hoffman musk
> MODE: SEAT <id>. RUN DIR: os/forge/ventures/keel/council/2026-10-29/. ROUND: 1.
> Prototype: os/forge/ventures/keel/prototype/index.html. Isolation for this run: do not read any r1-*.md, anything under
> os/forge/ventures/keel/council/.sealed-2026-10-29/, or os/forge/ventures/keel/v1/ (written after the fact pack, not part of the pitch).
> Tight: lens, PITCH, FACTS, prototype; search only if your vote hinges on a fact FACTS.md doesn't settle. If a write is denied,
> put the full file text in your reply; never write it any other way.
- Seal after each seat: sha256 r1-<id>.md, then `mv` into .sealed-2026-10-29/, then sha256 again (must match). Log the hash here.
- Before tally: every sealed file moves back, the hashes are re-checked, then the restate check (step 5), then `py -3 os/forge/ventures/council/tally.py <run-dir>`.
- PITCH.md stays as written at 14:18. The v1 build order (Kenneth, after the pitch) goes in VERDICT's opportunity-cost section, not in front of the seats.
