# Teams front door on the SHU tenant (Kenneth override, 2026-10-21)

Kenneth: "ok i want to run it through shu for now make it work". This file is the delta from SETUP.md for the SHU tenant (`51f07c22-53b7-44df-b97c-a13261d71075`). Everything in SETUP.md still applies unless a step below replaces it. The gate is `os/forge/audits/2026-10-21-remote-floor-and-shu.md` (ultron); nothing goes public before its SHIP.

## What changed in code
- The SHU refusal stays the default. It lifts only when `.env` has `JARVIS_TEAMS_ACCEPT_REFUSED_TENANT=51f07c22-53b7-44df-b97c-a13261d71075`, which must equal `teams.tenant_id` exactly. A typo keeps it refused.
- The channel refuses to build unless the orchestrator carries the remote-channel capability floor (`os/forge/remote-floor`). So the order is fixed: floor first, then Teams.

## The risk accepted, in one paragraph
SHU admins can reset `lionelke@shu.edu`, and that account is the only identity the bot accepts. With the floor applied, that identity gets read-only research, status, recall and read-only account lookups. It gets no Bash, no file writes, no goal runs and no browser. Every Teams message and reply sits in SHU's retention and eDiscovery. Don't send anything over this channel you wouldn't put in a university email.

## Two switches only SHU IT controls (find out first, 5 minutes)
1. **App registration.** Go to https://entra.microsoft.com > App registrations > New registration while signed in as lionelke@shu.edu. If it says you lack permission, a student can't create the bot's identity, and an Azure Bot "Single Tenant" can't be made in SHU. Stop and use an owned tenant (SETUP.md step 1).
2. **Custom app upload.** In Teams, go to Apps > Manage your apps and look for "Upload an app" > "Upload a custom app". If it's missing, SHU's policy blocks sideloading, and the bot can't reach your chat. Stop. Only SHU IT can enable it.

Both pass: continue. Either fails: SHU can't host the bot without IT, whatever the code says.

## Steps that replace SETUP.md
- **Step 1 (tenant):** skip buying. You can't turn on Security defaults or a sign-in alert in SHU. Confirm instead that your SHU sign-in already prompts for MFA. Turn on the Teams mobile app lock. Kill condition: any SHU sign-in you don't recognize (https://mysignins.microsoft.com), then run `tailscale funnel --https=8443 off` the same hour.
- **Step 2 (bot):** the Azure Bot needs an Azure subscription whose directory is SHU. Azure for Students (school email, no card) is the likely route. If the subscription lands in a directory other than SHU, the single-tenant bot won't match `teams.tenant_id`, so stop. Client secret: 6 months or less.
- **Your Object ID:** ANVIL read it from the M365 connector (`get_me`) on 2026-10-21 and gave it to you in session. It goes in `config.yaml` `teams.allowed_aad_object_ids`. It isn't written in this repo file on purpose.
- **Step 4 (.env):** three lines, not two. Add `JARVIS_TEAMS_ACCEPT_REFUSED_TENANT=51f07c22-53b7-44df-b97c-a13261d71075`.
- **Step 5 (install):** after ultron's SHIP, run `python -I -B os/forge/remote-floor/apply.py` (dry-run), then add `--apply`. Then do the same with `os/forge/teams-front-door/apply.py`. Check both MANIFEST hashes with `Get-FileHash` against the audit.
- **Step 8 (upload):** skip the Teams admin center step (you aren't an SHU admin). Use Upload a custom app directly, if switch 2 passed.

## First test after install (from the box, before Funnel)
Do the deny-pattern probe ultron writes in the audit brief. A remote dispatch must fail to read a canary `.env` and fail to run Bash. Only then turn on Funnel.
