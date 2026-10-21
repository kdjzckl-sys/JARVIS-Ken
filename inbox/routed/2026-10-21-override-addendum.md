# Override addendum — send authority ratified, build scope widened

**Routed by JARVIS on Kenneth's instruction, 2026-10-21.**
**Owner OS:** forge (ANVIL). **Amends:** `inbox/routed/2026-10-21-command-channel-v1.md` (its "no send-authority changes" wall is replaced by the terms below). **Governing decision:** `decisions/2026-10-21-send-authority-override.md` — read it before building; it carries the guardrails and kill conditions verbatim.

Kenneth overrode the board: both gates PROCEED.

## New build scope (on top of command-channel v1, in this order)

1. **Hash-bound approval relay first** — it gates everything else. Approval card renders the exact outbound bytes; the tap authorizes their hash. Kenneth's AAD identity only.
2. **Auto-reply lane (email + Teams)** — hermes-mail's drafting extended with a send verb behind: scope classifier failing toward DRAFT, excluded classes (legal / money / relationship-sensitive / Auctus prospect replies), 10/day cap, kill switch, actions-ledger logging. **Ultron audit including an adversarial inbound corpus (run by a non-gated party, misses fail toward draft) before the first live auto-reply.**
3. **LinkedIn one-tap execution** — staged by extro/apex → approval card → execution via Kenneth's logged-in Chrome, human-paced, ≤5/day first 30 days, never exceeding his manual volume, instant reply-handoff, kill switch. **Ultron audit of send_cdp.py + the staging/execution path before the first live action** (that audit is already owed from 09-28 and the script is live on email today — flag this to ultron as overdue regardless).
4. **Monitoring freshness fix** — the daily brief must report these lanes' true state same-day (it was 48h stale about the cruise gate on 10-21). Part of go-live, not a follow-up.

## Kill conditions (wire them as code, not prose)

- LinkedIn: any checkpoint / captcha / warning / restriction, or any day over cap → lane kill switch down, permanent revert to manual. Kill check 2026-11-04.
- Auto-reply: one unauthorized commitment, or one reply to an excluded-class or injection-crafted message → revert to drafts-only.

## Still forbidden (not touched by the override)

Headless-scheduled LinkedIn actions. Auto-send on any lane without its ultron audit. Cold-opening anyone on any channel outside already-ratified lanes.
