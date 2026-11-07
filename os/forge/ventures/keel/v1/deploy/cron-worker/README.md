# keel-cron (Cloudflare Worker cron trigger)

Calls `GET https://<prod-domain>/api/cron/worker` with `Authorization: Bearer <CRON_SECRET>` every 15 minutes.
Vercel Hobby refuses a `*/15` cron, so `vercel.json` schedules nothing. This Worker is the only caller of the route
and the only holder of `CRON_SECRET` outside Vercel. It has no fetch handler and no `workers.dev` URL. It logs the
status code only.

wrangler is pinned to **4.152.0** (published 2026-10-22, checked against the npm registry on 2026-11-06). It needs
Node 22 or newer. Run every command from this folder.

```
cd os/forge/ventures/keel/v1/deploy/cron-worker      (or deploy/cron-worker in the keel-app repo)
npx wrangler@4.152.0 login                           (opens Cloudflare OAuth in the browser)
npx wrangler@4.152.0 deploy                          (creates keel-cron with the */15 trigger)
npx wrangler@4.152.0 secret put CRON_SECRET          (paste the SAME value as Vercel's CRON_SECRET)
npx wrangler@4.152.0 secret put KEEL_WORKER_URL      (paste https://<prod-domain>/api/cron/worker)
```

`secret put` prompts for the value, so it never lands in shell history. Paste `CRON_SECRET` from the file that
`scripts/prod-env.mjs` wrote (`%USERPROFILE%\keel-prod.env`). Never put either value in `wrangler.toml`.

Reading the cron log:

- **Past runs:** Cloudflare dashboard > Workers & Pages > keel-cron > Settings > Triggers > Cron Events. Each run
  shows success or exception. The Logs tab shows the `keel-cron: status NNN` lines.
- **Live:** `npx wrangler@4.152.0 tail keel-cron`, then wait for the next quarter hour.
- **Expected:** `keel-cron: status 200` every 15 minutes. A 401 means the two `CRON_SECRET` values differ. A 503 means
  the app is missing a key (the body purge still ran). `not configured` means a Worker secret is missing.

Rotating `CRON_SECRET`: set the new value in Vercel and redeploy, then `secret put CRON_SECRET` here right away.
Runs in between return 401 and do nothing.
