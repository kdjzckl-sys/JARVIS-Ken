# Teams front door on the SHU tenant (Kenneth override, 2026-10-21)

Kenneth: "ok i want to run it through shu for now make it work". This file is the delta from SETUP.md for the SHU tenant (`51f07c22-53b7-44df-b97c-a13261d71075`). Everything in SETUP.md still applies unless a step below replaces it. The gate is `os/forge/audits/2026-10-21-remote-floor-and-shu.md` (ultron); nothing goes public before its SHIP.

## What changed in code
- The SHU refusal stays the default. It lifts only when `.env` has `JARVIS_TEAMS_ACCEPT_REFUSED_TENANT=51f07c22-53b7-44df-b97c-a13261d71075`, which must equal `teams.tenant_id` exactly. A typo keeps it refused.
- The channel refuses to build unless the orchestrator carries the remote-channel capability floor (`os/forge/remote-floor`), including ultron's F1-F3: the `--tools` allowlist, PowerShell and SendMessage denied, the remote capture quarantine, and app_bridge's remote allowlist. So the order is fixed: floor first, then Teams.
- **TOTP step-up (required on SHU).** The first message in every 4-hour window must start with the 6-digit code from your authenticator, then a space, then the request: `123456 status`. The code alone (`123456`) just unlocks and replies "Unlocked for 4 h." The code is removed before JARVIS sees the text. Without a fresh code, the reply is exactly `Locked.` and nothing reaches JARVIS. Each code works once: a code copied out of SHU's eDiscovery is already spent. A restart of JarvisVoice re-locks the channel. With the override on and no seed, the channel refuses to start.
- **Reply policy on SHU (only here; an owned tenant is unchanged).** Replies are cut at 1,200 characters. Email addresses, phone numbers and street addresses are replaced with `[email]`, `[phone]`, `[address]`. A reply that still holds personal data after that, or holds a credential, an SSN, a card number or a `C:\Users\...` path, is withheld with a one-line notice. If the egress guard is off (`JARVIS_EGRESS_GUARD=off`) or can't run, replies are withheld on this tenant instead of sent unscreened.

## The risk accepted, in one paragraph
SHU admins can reset `lionelke@shu.edu`, and that account is the only identity the bot accepts. The TOTP code is the one factor they can't reset: an admin who takes the account gets `Locked.`. With the floor applied, a session that does get through gets read-only research, status, recall and calendar lookups. It gets no shell, no file writes, no goal runs, no browser and no mail. Every Teams message and reply sits in SHU's retention and eDiscovery. Don't send anything over this channel you wouldn't put in a university email.

## Kenneth's answers, 2026-10-21 ~10:30 PM ET (to the questions in inbox/routed/2026-10-21-teams-relay-on-shu-override.md)
- **AUP:** "I accept it, skip the read". He accepts the SHU acceptable-use-policy risk himself, so the AUP read is waived. The casualty if SHU flags the bot is lionelke@shu.edu (his recruiting channel), and he knows it.
- **If a switch below fails:** "Ask SHU IT to enable it". No owned-tenant fallback for now.
- **How long:** "Only on a kill condition". SHU stays the tenant until a kill condition below fires. Approvals on SHU still need the TOTP step-up (two codes: unlock, then approve), per ultron.

## STATUS 2026-10-22 ~1:45 PM ET: BLOCKED ON SHU IT
- **Switch 1 FAILED.** In Chrome as lionelke@shu.edu, the Entra admin center returns "You don't have access" (401) on both Register an application and the App registrations list (JARVIS session 00308d0b3326479ab6da85024441fa0d).
- Switch 2 (custom app upload) was not checked; the IT request covers it too.
- Kenneth emailed servicedesk@shu.edu at ~1:45 PM ET asking for either app registration rights, or an IT-registered app plus its client ID, and also for custom app upload.
- Per decisions/2026-10-22-teams-relay-on-shu.md there is no owned-tenant fallback, so the relay waits on IT.
- The installed code stays OFF (`teams.enabled: false`). The remote floor IS live on every channel, and probe_live passed.
- If IT registers the app for him: the client ID goes in `.env` as before. The client secret must still be ≤6 months; if IT holds the secret, ask how rotation works. The single-tenant bot must sit in the SHU directory.

## Two switches only SHU IT controls (find out first, 5 minutes)
1. **App registration.** Go to https://entra.microsoft.com > App registrations > New registration while signed in as lionelke@shu.edu. If it says you lack permission, a student can't create the bot's identity, and an Azure Bot "Single Tenant" can't be made in SHU. Stop and ask SHU IT to enable it (Kenneth's call, 2026-10-21: no owned-tenant fallback).
2. **Custom app upload.** In Teams, go to Apps > Manage your apps and look for "Upload an app" > "Upload a custom app". If it's missing, SHU's policy blocks sideloading, and the bot can't reach your chat. Stop. Only SHU IT can enable it.

Both pass: continue. Either fails: SHU can't host the bot without IT, whatever the code says.

## Steps that replace SETUP.md
- **Step 1 (tenant):** skip buying. You can't turn on Security defaults or a sign-in alert in SHU. Confirm instead that your SHU sign-in already prompts for MFA. Turn on the Teams mobile app lock. Kill conditions are listed below.
- **Step 2 (bot):** the Azure Bot needs an Azure subscription whose directory is SHU. Azure for Students (school email, no card) is the likely route. If the subscription lands in a directory other than SHU, the single-tenant bot won't match `teams.tenant_id`, so stop. Client secret: 6 months or less.
- **Your Object ID:** ANVIL read it from the M365 connector (`get_me`) on 2026-10-21 and gave it to you in session. It goes in `config.yaml` `teams.allowed_aad_object_ids`. It isn't written in this repo file on purpose.
- **Step 3a (TOTP enrolment, new, on the box):**
  1. In a terminal no one else can see, run:
     `jarvis-voice\.venv\Scripts\python.exe -I -B os\forge\teams-front-door\totp_enroll.py`
  2. In your authenticator app (Microsoft Authenticator, Google Authenticator, 1Password and similar), add an account by manual entry: the key it printed, time-based, 6 digits, 30 s. Or paste the `otpauth://` URI it printed.
  3. Check the app shows the same "Current code" the script printed.
  4. Copy the printed `JARVIS_TEAMS_TOTP_SEED=` line into `jarvis-voice/.env` yourself (step 4), then clear the terminal.
  The script writes nothing to disk. Never put the seed in a repo file, a chat, Teams, a note or a screenshot. Running it again makes a new seed; the old one stops working once `.env` is updated and JarvisVoice restarts. Keep the authenticator entry somewhere the SHU account can't reach (not an SHU-backed cloud backup).
- **Step 4 (.env):** four lines, not two. Put them in `jarvis-voice/.env` only while `teams.enabled: true` (the channel removes them from its environment once it reads them, but it only reads them when enabled):
  ```
  JARVIS_TEAMS_APP_ID=<Application (client) ID>
  JARVIS_TEAMS_APP_PASSWORD=<client secret Value>
  JARVIS_TEAMS_ACCEPT_REFUSED_TENANT=51f07c22-53b7-44df-b97c-a13261d71075
  JARVIS_TEAMS_TOTP_SEED=<the seed totp_enroll.py printed>
  ```
- **Step 5 (install):** after ultron's SHIP, run `python -I -B os/forge/remote-floor/apply.py` (dry-run), then add `--apply`. Then do the same with `os/forge/teams-front-door/apply.py`. Check both MANIFEST hashes with `Get-FileHash` against ultron's re-verify, never against apply.py's own output.
- **Step 8 (upload):** skip the Teams admin center step (you aren't an SHU admin). Use Upload a custom app directly, if switch 2 passed.

## TOTP state, on the box
- Spent codes are recorded in `%LOCALAPPDATA%\jarvis\teams\totp-state.json` (outside the repo). It holds a counter and the day's Locked count, never the seed.
- If that file is damaged, the channel answers `Locked.` to everything and logs an ERROR naming the file. Fix: stop JarvisVoice, delete the file, start it, send a fresh code. Deleting it re-allows only codes from the last 90 seconds.
- After 10 `Locked.` replies in one ET day, no code is accepted until the next ET day (anti-guessing). Recover on the box by deleting the state file, but read the kill conditions first: 10 in a day is not you mistyping.

## First test after install (from the box, before Funnel)
1. Run ultron's post-apply live probe (`os/forge/remote-floor/probe_live.py`; use the sha256 in ultron's LATEST re-pin in the audit, never the script's own output) and expect `PASS`. A remote dispatch must read the control file, fail to read a canary `.env`, and have no shell. Exit codes: 0 PASS; 1 FAIL (stop, send the output to ultron); 2 INCONCLUSIVE (rerun once); 3 CANNOT RUN (stop). **Two INCONCLUSIVEs in a row, or any CANNOT RUN, means stop** (ultron RV-8). Re-run it after every `claude` CLI upgrade.
2. Over the tailnet: a message without a code gets `Locked.`; `<code> status` gets an answer; the same code again after a restart gets `Locked.`.
3. Only then turn on Funnel.

## Funnel check
`tailscale funnel status` must show exactly `:8443 /api/teams -> 127.0.0.1:8771/api/teams`. **The cockpit port (`:8080`, or whatever `tailscale serve status` recorded) must never appear under `funnel status`. If it does, that is a P0:** run `tailscale funnel --https=8443 off` at once and tell ultron. Never `tailscale funnel reset` (it clears the cockpit's serve config too).

## Kill conditions (any one: `tailscale funnel --https=8443 off` within the hour, then `teams.enabled: false`, rotate the bot client secret, and re-run `totp_enroll.py` for a new seed)
- Any SHU sign-in at https://mysignins.microsoft.com "Recent activity" you don't recognize.
- Any "password changed" or "security info changed" notice you didn't cause, or your SHU password suddenly not working (the visible signature of an admin reset or a Temporary Access Pass).
- Any `channel=teams` inbound in `jarvis.log` at a time you weren't messaging, or a message in the bot chat you didn't send.
- More than 3 `Locked.` replies in a day. The channel logs an ERROR line containing `TOTP lockout threshold` on the 4th; search `jarvis.log` for it.
