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
- [~] 2. pitch-seat CLERK (dispatched 14:34, 1543 MB) -> FACTS.md
- [ ] 3. seats: graham thiel bezos jobs andreessen hoffman musk (sealed after each)
- [ ] 4. restate check, unseal, tally.py
- [ ] 5. round 2 if exit 3
- [ ] 6. VERDICT.md, tally.py --apply
- [ ] 7. Only on GREENLIGHT: the lanes Kenneth named that the council doesn't cover. ultron security/compliance gate on the
       v1 plan (Gmail/Calendar restricted scopes, the approval-gate invariant), stark v1 + tests, brand/name clearance.
       Marketing/brand has no agent on ANVIL's roster (aston = TORQUE, ferrari/midas = PRISM). Chair drafts it or routes it.
