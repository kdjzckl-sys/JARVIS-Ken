# Connect your phone to JARVIS — Tailscale + the cockpit (free, no email, no chat app)

The free phone path that needs no messaging account and no email: put your phone
and the box on the same private network (Tailscale), then open the jarvis-ui
cockpit (`:3001`) in your phone's browser from anywhere.

- **Cost:** $0 (Tailscale personal tier).
- **No new account beyond a Tailscale login** (sign in with Apple/Microsoft/GitHub
  — your choice; you control which identity).
- **Exposure:** none public. The box port stays bound to localhost; Tailscale
  proxies it only to *your* devices, over HTTPS.

## Security boundary — read this

The cockpit has **no login of its own**, and its command input can drive the
orchestrator (vault writes, shell, agent dispatch). So **your tailnet is the
auth boundary.** Two hard rules:

- **Do NOT enable Tailscale Funnel** (that makes it public). Use `serve` only —
  tailnet-private.
- Don't share the box node with anyone you wouldn't hand a shell.

## Step 1 — Install Tailscale (you, ~5 min)

Tailscale isn't on the box yet (checked: not installed). You do this part — it's
an admin install + interactive login I can't do for you.

1. **Box (this Windows machine):** install from https://tailscale.com/download/windows,
   launch it, sign in. Pick a stable identity (Apple/Microsoft/GitHub).
2. **Phone:** install **Tailscale** from the App Store, sign in with the **same**
   identity. Now both devices are on your private tailnet.
3. Note the box's name: in the Tailscale app (or `tailscale status` on the box)
   it shows a MagicDNS name like `desktop-xxxx.your-tailnet.ts.net`.

## Step 2 — Expose the cockpit to your tailnet (I can do this, or you run it)

With jarvis-ui running on `:3001`, on the box:

```powershell
tailscale serve --bg https / http://localhost:3001
```

This publishes the cockpit at `https://<box-magicdns-name>/` to your tailnet
only, with automatic HTTPS. `--bg` keeps it running. Check it with
`tailscale serve status`. (No change to how jarvis-ui starts — Serve proxies the
existing localhost port.)

## Step 3 — Use it from your phone

With Tailscale **on** on your phone, open the browser to
`https://<box-magicdns-name>/`. You get the live cockpit: agent status, KPIs,
briefs, rollups — JARVIS's state in your pocket, from anywhere.

## Honest caveat — view now, command after a fix

Today this is **view-strong**: you can watch everything JARVIS is doing. The
text-**command** path (typing an utterance to dispatch an agent / write to the
vault from the cockpit) is currently unreliable — the dashboard's `--handle`
dispatch can't complete a run yet (see the jarvis-ui dashboard notes). So out of
the box this is "watch JARVIS," not "talk to JARVIS."

Making it two-way is a separate fix: wire the cockpit's command input to the
orchestrator over the events bus so a dispatch actually completes and the reply
lands back on the page. That's the follow-on task — ask me to do it once
Tailscale is up and you can see the cockpit on your phone.

## Prereqs / notes

- jarvis-ui must be running (`:3001`). Production-style: `pm2 start ecosystem.config.js`
  from `jarvis-ui/` (see that file), or `npm run start` in `jarvis-ui/apps/web`.
- Keep the box awake for the cockpit to be reachable (same constraint as every
  other JARVIS surface — the daemon lives here).
- If `tailscale serve` says HTTPS isn't enabled, turn on MagicDNS + HTTPS
  certificates in the Tailscale admin console (Settings → Features), then retry.
