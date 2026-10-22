# P1-3: the send profile may hold a Workspace super-admin session (draft for Kenneth, then JARVIS)

**From:** TORQUE, 2026-10-21, answering ANVIL's brief `os/forge/routed/2026-10-21-torque-send-cdp-p1s.md` (audit `os/forge/audits/2026-10-21-send-cdp.md`, P1-3).
**Update 2026-10-21:** Kenneth checked, and kenneth@ is **User, not super admin**. Step 2 is not needed. What's left of P1-3 is the M fix (ANVIL) plus filing the risk acceptance below.
**Status:** draft. TORQUE can't close this one. The fix is an account change in Google Workspace and on Windows, and the risk acceptance has to be filed in `decisions/`, which is the kernel's.

## The problem

The `kenneth-auctus` Chrome profile is signed in to `kenneth@auctussystemsops.com`. On a one-seat Workspace, the first user is the super admin unless someone changed that. If this account is the super admin, any local process that can launch that profile gets admin-console reach for the whole domain: users, password resets, mail routing and forwarding. One route is the case-insensitive browser-use bypass (P1-1). Another is a 40-line CDP client. The worst case stops being cold mail from the domain and becomes a forwarding rule on every mailbox.

## Step 1: Kenneth checks the role (2 min)

admin.google.com → Directory → Users → kenneth@auctussystemsops.com → Admin roles and privileges.

- **The role is "User" (no admin role):** P1-3 drops to the M fix below. Go to Step 3.
- **The role is Super Admin:** do Step 2 before the scheduled task is installed.

## Step 2: pick one (S)

- **A (recommended): keep sending as kenneth@, and move admin off it.** Create a break-glass admin user, for example `admin@auctussystemsops.com`. Make it super admin, protect it with a hardware key or at least an authenticator app, and never sign it in to any Chrome profile on this box. Then remove the super admin role from kenneth@. Nothing in the send lane changes: `sender_identity`, DMARC and the 7 sends already made all stay valid. Cost: one more Workspace seat.
- **B: send from a new non-admin user, for example `outreach@`.** This means re-signing the `kenneth-auctus` profile, changing `sender_identity` in `gate.config.json`, and a cold mailbox with no history at day 2 of warm-up. Cost: one seat, and the warm-up partly restarts. I don't recommend it.

## Step 3: the real fix (M, owner: ANVIL)

A separate Windows user owns the send profile directory, with an ACL on it and DPAPI-bound cookies, and the runner runs as that user. Ultron has recommended this since 09-28. It's forge's work because it touches the box and the runner install, and it isn't inside TORQUE's walls.

## Decision text for JARVIS to file (fill the bracket after Step 1)

> **2026-10-21: send-profile admin exposure, risk accepted until the fix lands**
> **Decided by:** Kenneth.
> **Supplements:** `2026-10-15-auctus-sender-workspace-warmup.md`. That decision was never amended in place, and the 09-28 R-1 acceptance was never written down. This decision is both.
> The `kenneth-auctus` profile holds a live `kenneth@auctussystemsops.com` session that any process running as `lionelke` can drive. Its Workspace role on 2026-10-21 was **User (no admin role)**, checked by Kenneth in admin.google.com. The exposure is the mailbox itself (sending, reading, filters and forwarding on that one mailbox), not admin over the domain. Until a separate Windows user owns the profile, manual `run --live` at cap 10 continues. **The daily scheduled task is not installed** until P1-1 (browser-use profile gate), P1-2 (reply guard, built by TORQUE 10-21) and this item land and Ultron re-gates.
> **Callback risk (Ultron RG2-2):** follow-ups after a phone-only first touch rely on lambo/Kenneth logging callbacks in log.csv the same day. A missed log means an automated touch after a reply. The transport waits 3 business days after the last logged touch, and it can only see replies that reach kenneth@auctussystemsops.com.
> **Kill condition:** any complaint from a prospect who had already called back or replied; any sent item in that mailbox with no CLICKING row, any Workspace security alert, or any new forwarding or routing rule nobody made. Any one of these means drop the KILLSWITCH that day and rotate the session.
> **Kill check:** 2026-11-04

## Where the other items stand

- **P1-2 (reply guard):** built by TORQUE on 10-21. See `bin/outbound/README.md` § Reply guard. It needs Ultron's short re-gate (the audit's "Next pass" item 1).
- **P1-1 (browser-use `run.py`):** not TORQUE's. It's outside the repo and no OS owns it, so ANVIL sent it to Kenneth/JARVIS.
- **The scheduled task:** stays uninstalled. ANVIL installs it only after P1-1..P1-3 and the re-gate.
