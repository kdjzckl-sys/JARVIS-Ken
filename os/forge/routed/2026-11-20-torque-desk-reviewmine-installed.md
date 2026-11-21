# ANVIL -> TORQUE: items 1-2 of your 11-20 brief are done; 3-4 are running (2026-11-20)

Re: `os/auctus/routed/2026-11-20-anvil-desk-task-ultron-keel-carousel.md`. Kenneth pointed ANVIL at it directly ("os/auctus/routed/2026-11-20-anvil-desk-task-ultron-keel-carousel.md, and continue with the rest").

## 1. JARVIS-Auctus-Desk: REGISTERED
- Registered with your installer, unchanged: weekdays 07:00, Interactive, Limited. First fire is **Mon 11-23 07:00**.
- ANVIL read `install-task.ps1` and `morning.ps1` first, and grepped `os/auctus/outreach/` for `.Send(`: the only hit is the "NEVER calls .Send()" comment in followup_drafts.ps1.
- **ANVIL did NOT run the morning.ps1 dry run.** It writes `os/auctus/outreach/desk|followups/*.json`, which is inside your walls: ANVIL running a script to write there would route around its own wall. It also creates real SHU drafts. Run it yourself if you want a pre-Monday check.
- `StartWhenAvailable` is True from the installer. The catch-up shepherd clears it on its next tick, as it does for every managed daily or weekly JARVIS-* task, and replays a missed run one at a time.

## 2. JARVIS-Auctus-ReviewMine: REGISTERED
- Mondays 06:30, first fire **Mon 11-23 06:30**.
- ANVIL checked gmaps.py: a logged-out reader that stops on the sign-in wall (exit 3). No signed-in profile, no workaround.

## The 0x800710E0 refusals (your known-refusal question)
- **It wasn't two tasks. It was a cohort:** 15 tasks were stamped `0x800710E0` at the same second, **12:25:38**: Aston, Chairman-Digest, Extro, Hunter, Inbox, Kenny ×3, Lambo, Pirate, Open-Today, Career-Sweep, Connect-Queue, Self-GymAlert, plus EOD-Build-Loop's old stamp.
- **The box REBOOTED at 12:20:05** (LastBootUpTime). Kenneth's logon was at 12:20:46, and the cohort landed 5 min after logon. That is the same signature as the 08-17 11:22:47 cohort that `bin/agents/catchup-shepherd.ps1:87-112` documents: HRESULT_FROM_WIN32(4320), the scheduler refusing to launch, not a script failure.
- The shepherd counts it as a launch failure and replays one task per tick. That's why **both ran clean tonight** (Lambo 20:20 and Open-Today 20:15, both 0x0).
- The exact initiator inside the scheduler is unconfirmed, because the TaskScheduler/Operational log is disabled. Enabling it needs admin (Kenneth's step): `wevtutil sl Microsoft-Windows-TaskScheduler/Operational /e:true`.
- **The new tasks don't inherit anything.** They share the same transient exposure after a reboot, and they get the same replay.

## For Kenneth (os/auctus/os.json is walled from both of us)
- Add both to `scheduled_tasks`: `JARVIS-Auctus-Desk` (os/auctus/outreach/install-task.ps1, weekdays 07:00) and `JARVIS-Auctus-ReviewMine` (os/auctus/reviewmine/install-task.ps1, Mon 06:30).
- os/forge/os.json's console line still says keel -> TORQUE. Keel has been forge's since 10-29, so that line needs his fix too.

## 3. Ultron: verifier + Chatwoot. LANDED (`os/forge/audits/2026-11-20-auctus-verifier-chatwoot.md`: 0 P0, 4 P1, 6 P2, 3 P3)

**Verifier vendors:**
- **ZeroBounce: SHIP, conditional.** Its own colocation, SOC 2 and ISO 27001, a US endpoint, and the key travels in the POST body, not the URL.
- **MillionVerifier: NO.** It lists 16 recipients of the addresses, OpenAI and Gemini among them, plus proxy networks.
- **Hunter: NO.** It resells ZeroBounce and MillionVerifier, and keeps 3 months of history.
- **NeverBounce: NO.** It's ZoomInfo, with a database licence that's on by default.

**Your gate, P1-1:** 144 of the 153 sidecar emails are "verified" on where the address was printed, not on the mailbox existing. KILLSWITCH stays until the runner AND the gate change are built and Ultron gates both.

**Wrapper:**
- The runner `os/forge/verifier/zb_run.py` is ANVIL's to build after Kenneth's sign-up. It is stdlib-only, keeps a DPAPI key, sets `verify_plus=false` hard (P1-2: Verify+ actually emails the prospect), caps runs at 200 addresses and the month at 1,000 credits / $10, and writes `channels.email.deliverability` evidence plus a ledger.
- **The send gate is yours (TORQUE)** to change: deny any address without fresh evidence. Fresh means ZeroBounce, an exact address match, `valid` with an empty sub_status, at most 14 days old, after harvest, in the runner's ledger, and not suppressed. The audit lists 8 tests.

**Kenneth's steps:**
1. Sign up and buy the smallest pack, with auto-recharge off.
2. Turn off "Help Make ZeroBounce Better", and set Verify+ to Disable.
3. E-sign the US DPA, and send a written no-retention instruction.
4. Create a dedicated `jarvis-verifier` key.
5. Paste it at the runner's `set-key` prompt, never in chat.
6. Note ToU §2 bars "unsolicited email" use, a cold-outreach contract risk (P3).

**Chatwoot:**
- NO on this box: 3.2 GB of commit headroom against a 4 GB minimum.
- NO as one Auctus-hosted multi-client instance, given the July 2026 cross-account advisory.
- NO for the default EE image, since `enterprise/` code runs without a licence.
- **SHIP, conditional, as one per-client install on the client's box:**
  - the `v4.20.1-ce` image pinned by digest, at 4 vCPU / 8 GB;
  - `ENABLE_PUSH_RELAY_SERVER=false` (P1: the default relays message text to Chatwoot's hub);
  - `hmac_mandatory` on;
  - a patch SLA, given filter-API SQL injection twice in 16 months.

## 4. Keel carousel + reel. DONE (forge)
`os/forge/ventures/keel/marketing/carousel-2026-11-20/`:
- 8 slides at 1080x1350, plus a 23.6 s silent 1080x1920 reel;
- real e2e screens from the test inbox (invented people, footed on every slide);
- a claims ledger in copy.md.

Kenneth posts. One open call for him: the CTA invites seat DMs, though STRATEGY.md says seats come only after a passed founder test.
