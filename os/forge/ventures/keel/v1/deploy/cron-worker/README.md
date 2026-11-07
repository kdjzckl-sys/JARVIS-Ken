# keel-cron: UNDEPLOYED FALLBACK (Cloudflare Worker cron trigger)

**Do not deploy this unless Vercel Schedules stops working.** Since 2026-11-07 Keel's 15-minute trigger is Vercel
Schedules: `vercel.json` declares `schedules.keel-worker` (`*/15 * * * *`, a `path` target, `GET`). Hobby allows
`*/15` there with a fixed 15-minute jitter window and 5,000 runs per billing period (vercel.com/docs/schedules/limits,
read 2026-11-07). Schedules is in public beta. If Vercel ends it, changes the Hobby limits, or a run stops showing in
the dashboard's execution history, this Worker is the way back. Nothing has been deployed from this folder.

While it stays undeployed, Cloudflare receives nothing from Keel and `content/privacy.md` does not list it. If it is
ever deployed, put the Cloudflare line back in `content/privacy.md` first: "runs the 15-minute timer that starts each
read. It sees a status code, never mail, names or addresses."

Never run wrangler inside the JARVIS repo: it writes `.wrangler/` state next to this file, and the JARVIS auto-commit hook
commits whatever is not ignored. Run it from the `keel-app` working copy (`deploy/cron-worker` there).

## What it does

Calls `GET https://<prod-domain>/api/cron/worker` with `Authorization: Bearer <CRON_SECRET>` every 15 minutes. It has
no fetch handler and no `workers.dev` URL. It logs the status code only. Its request times out at 70 s, past the
route's 60 s `maxDuration`, so it never cuts off a pass that is still running.

## Deploying it (fallback only)

First remove the `schedules` block from `vercel.json` and redeploy, or the pass runs twice per quarter hour.

wrangler is pinned to **4.152.0** (published 2026-10-22, checked against the npm registry on 2026-11-06). It needs
Node 22 or newer. Run every command from this folder.

```
cd deploy/cron-worker                                (in the keel-app working copy, never in JARVIS)
npx wrangler@4.152.0 login                           (opens Cloudflare OAuth in the browser)
npx wrangler@4.152.0 deploy                          (creates keel-cron with the */15 trigger)
npx wrangler@4.152.0 secret put CRON_SECRET          (paste the SAME value as Vercel's CRON_SECRET)
npx wrangler@4.152.0 secret put KEEL_WORKER_URL      (paste https://<prod-domain>/api/cron/worker)
```

`secret put` prompts for the value, so it never lands in shell history. `keel-prod.env` is deleted after step 8 of
`DEPLOY-READY.md` and Vercel's copy is Sensitive (it can't be read back), so make a fresh `CRON_SECRET` (32 random
bytes, hex), set it in Vercel and redeploy, then `secret put` the same value here. Never put either value in
`wrangler.toml`.

Reading the cron log:

- **Past runs:** Cloudflare dashboard > Workers & Pages > keel-cron > Settings > Triggers > Cron Events. Each run
  shows success or exception. The Logs tab shows the `keel-cron: status NNN` lines.
- **Live:** `npx wrangler@4.152.0 tail keel-cron`, then wait for the next quarter hour.
- **Expected:** `keel-cron: status 200` every 15 minutes. A 401 means the two `CRON_SECRET` values differ. A 503 means
  the app is missing a key (the body purge still ran). `not configured` means a Worker secret is missing.

Rotating `CRON_SECRET`: set the new value in Vercel and redeploy, then `secret put CRON_SECRET` here right away.
Runs in between return 401 and do nothing.
