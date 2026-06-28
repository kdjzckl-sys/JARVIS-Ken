# Stripe + Calendly integration — setup & runbook

Two connectors so JARVIS agents can read your money + scheduling state and draft
safe actions while you sleep. Both are wired into repo-root `.mcp.json`. Neither
can move money out or cancel a meeting — that's enforced below, not just by
convention.

Status: **seam built, keys not yet provided, NOT Ultron-cleared.** Do steps 1–4,
then route to Ultron (step 5) before anything overnight touches these.

---

## The security model in one line

The Stripe MCP server (`@stripe/mcp@0.3.3`) exposes generic `stripe_api_read` /
`stripe_api_write` / `create_refund` tools — it has **no per-tool allowlist
flag**. So the real gate is the **Stripe restricted key**: whatever the key
can't do, no agent can do, no matter which tool it calls. Calendly is gated the
same way by the token's scopes, and the server code exposes no cancel/delete
tool at all.

---

## 1. Create the Stripe restricted key (this IS the boundary)

Stripe Dashboard → Developers → API keys → **Create restricted key**.

Start in **Test mode** (key starts `rk_test_…`) to verify, swap to the live
restricted key (`rk_live_…`) only when you've seen it work.

Set permissions:

| Resource | Permission | Why |
|---|---|---|
| Balance, Charges, PaymentIntents, Checkout Sessions, Events, Payouts, Reporting | **Read** | agents read state, never write |
| Subscriptions, Disputes | **Read** | read only — no overnight cancels/responses |
| Customers, Invoices, Products, Prices, Payment Links, Coupons | **Write** | the safe "draft" set — create an invoice or a payment link, never charge |
| **Refunds** | **None** | makes `create_refund` fail at Stripe's edge |
| Connect / Account / anything moving money out | **None** | no payouts, no transfers |

Net effect: agents can read everything and draft invoices/payment-links/products,
but **cannot refund, pay out, transfer, or cancel a subscription** even if they
try. No auto-charge surface exists.

## 2. Create the Calendly token

Calendly → Integrations & apps → API & webhooks → **Generate new token**.
Request **read** scopes broadly + scheduling-link write. Do **not** grant
event cancel/delete scopes — this server never cancels bookings anyway.
Copy it immediately (Calendly shows it once).

## 3. Set both as Windows user env vars (survives reboots + scheduled runs)

Run in PowerShell. `setx` persists them for every future `claude -p` the
overnight loops spawn (they run as you, so they inherit user env vars):

```powershell
setx STRIPE_SECRET_KEY "rk_test_xxxxxxxx"
setx CALENDLY_TOKEN "your_calendly_pat"
```

Close and reopen the terminal afterward so the vars load. (For a quick test in
the current shell only: `$env:STRIPE_SECRET_KEY="rk_test_xxx"`.)

Nothing is written to the repo — `.mcp.json` reads `${STRIPE_SECRET_KEY}` /
`${CALENDLY_TOKEN}` from the environment, and `**/.env` is gitignored.

## 4. Verify live (the integrate-skill "show the real call" step)

Restart Claude Code so it reloads `.mcp.json`, then in a session:

- Stripe: ask for `get_stripe_account_info` or a balance read → you should see
  your (test-mode) account.
- Calendly: call `calendly_whoami` → your user URI + scheduling URL.

Or hit Calendly directly to confirm the token before wiring:

```powershell
curl -s https://api.calendly.com/users/me -H "Authorization: Bearer $env:CALENDLY_TOKEN"
```

## 5. Ultron gate (mandatory — CLAUDE.md §6)

Before any scheduled/overnight run uses these, dispatch Ultron to audit the
surface: restricted-key permission scope, the Calendly server's input handling
and error/token hygiene, and the `.mcp.json` secret flow. `/audit stripe-calendly`.

---

## What the agents get

**Stripe** (read + safe-draft, no money-out): account info, balance, charges,
payment intents, customers, invoices, subscriptions, products, prices, payment
links, disputes — read; create customers/invoices/products/prices/payment-links —
write. Refunds/payouts/transfers — blocked by the key.

**Calendly** (read + single-use links): `calendly_whoami`,
`calendly_list_event_types`, `calendly_list_scheduled_events`,
`calendly_event_invitees`, `calendly_availability_schedules`,
`calendly_create_scheduling_link`. No cancel/delete tool exists.

## Versions (pinned)

- `@stripe/mcp@0.3.3` (official Stripe, npm)
- `jarvis-mcp-calendly` — self-hosted here; deps `@modelcontextprotocol/sdk@1.12.1`, `zod@3.23.8`
