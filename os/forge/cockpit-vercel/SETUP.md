# Vercel cockpit: setup runbook

Every step below is Kenneth's. None of it runs until ultron has re-gated the exporter, schema, canary
and auth (ruling `os/forge/audits/2026-10-21-cockpit-offbox-state-classes.md`, "Gate to deploy") and
Kenneth has approved the deploy.

## 0. Verify locally (no cloud)

```
cd os/forge/cockpit-vercel
python -I -B -m unittest discover -s tests -p "test_*.py"
python -I -B exporter/export_snapshot.py check          # real sources, writes nothing, prints codes only
cd web && npm run preview                                # FAKE sources, http://localhost:3061
```

The preview's passkey is placeholder-shaped and cannot sign in. To look at the board, mint a dev
session cookie from `web/.env.development.local` (the screenshot script does this).

## 1. Neon store (new project, never the Alt. Ego database)

1. Neon console: create a NEW project (for example `cockpit`), Postgres 16+, the region nearest Vercel.
2. SQL editor, as `neondb_owner`: run `store/schema.sql`.
3. **Do NOT create roles in the console** (Neon puts console-created roles in `neon_superuser`; ultron
   10-22 P1-2). If `cockpit_writer` or `cockpit_reader` already exists from the old console step, delete
   it in the Neon console first.
4. SQL editor: run `store/roles.sql` as written. It contains no password.
5. Set the two passwords from `psql` on the box, connected as `neondb_owner`, so the plaintext never
   leaves the box (ultron 10-22 R-6). Generate each with
   `python -c "import secrets; print(secrets.token_urlsafe(32))"`, then run `\password cockpit_writer` and
   `\password cockpit_reader`. No psql: use the editor fallback in `roles.sql`'s header and delete those
   history entries.
6. Run the three VERIFY blocks at the end of `roles.sql`:
   - membership query: **zero rows**;
   - every grant line matches its comment;
   - the live negative tests, connected as each role. The reader's first `set` line is SETUP and prints
     `SET`; every TEST line must fail with the error written beside it.
   **If any check fails: stop.** Recover with the `drop owned by … / drop role …` lines in VERIFY 1, run
   `roles.sql` again and re-verify. **If it fails a second time, stop and route it to ANVIL.** Do not store
   the writer URL, run the exporter or set `COCKPIT_READER_URL` until every TEST refuses as written.
7. Build each connection string by hand from the project's **pooled** host:
   `postgresql://cockpit_writer:<pw>@<pooler-host>/neondb?sslmode=require` (same for `cockpit_reader`).
   Do not paste either one into chat, `setx`, or any file in the repo.

## 2. Box: writer credential and tasks

```
python -I -B exporter/export_snapshot.py store-writer-url     # paste the cockpit_writer string; input hidden; DPAPI
python -I -B exporter/export_snapshot.py check
python -I -B exporter/install_task.py                         # dry run: read what it will register
python -I -B exporter/install_task.py --install               # JARVIS-Cockpit-Heartbeat (5 min) + Snapshot (15 min)
```

The tasks run as you, only while you are logged on, with no elevation. Run log:
`%LOCALAPPDATA%\jarvis\cockpit\run.log`. A legitimate snapshot that triples in size is refused
(`size_jump`) until you run `export_snapshot.py rebase-size`.

## 3. Vercel project

**Never connect a Git repository** (ultron 10-22 P1-1). Git integration clones the WHOLE private JARVIS
repo (deals.json, the suppression list, contact files, compass.md, memory.md) into Vercel's build
infrastructure on every push, and the auto-commit hook would make every agent edit an ungated production
deploy. Root Directory scopes the build, not the clone. Deploy only by CLI upload from `web/`, which
`web/.vercelignore` restricts to the build's own files.

0. **Before anything else** (preventive; ultron 10-22 R-1): GitHub, then Settings, then Applications,
   then Vercel, then Configure. Set Repository access to **"Only select repositories"** and make sure
   `JARVIS-Ken` is **NOT** selected. An accidental "connect" during `link` then fails instead of cloning
   the repo.
1. One time, from `os/forge/cockpit-vercel/web`, logged in as yourself (`vercel login`, NOT a `VERCEL_TOKEN`):
   `vercel link --project cockpit`. If it offers to connect a repository, answer **N** (the default may
   be Y). **Never pass `--yes`** to `link` or `deploy`. Its own project, preferably not in the `alt-ego`
   team that holds `auctus-portal`.
   Then in the project's Settings, then Git: confirm **no repository is connected**. If one was connected
   by accident, disconnect it AND uninstall or rescope the Vercel GitHub App in GitHub settings.
2. Settings, then Deployment Protection: Vercel Authentication ON for previews.
3. Environment variables. Mark every one **Sensitive** and **Production only**:

| Name | Value |
|---|---|
| `COCKPIT_SOURCE` | `neon` |
| `COCKPIT_READER_URL` | the cockpit_reader connection string |
| `COCKPIT_SESSION_SECRET` | `python -c "import secrets; print(secrets.token_urlsafe(48))"` |
| `COCKPIT_RP_ID` | the production hostname, for example `cockpit-xyz.vercel.app` |
| `COCKPIT_ORIGIN` | `https://` plus that hostname, no trailing slash |
| `COCKPIT_ENROLL_TOKEN` | `python -c "import secrets; print(secrets.token_urlsafe(32))"` (temporary) |

4. Deploy. **Step 0 of every deploy:** the Python suite from §0 is green (that suite includes the
   no-write-paths grep; ultron 10-22 P3-5). Then, from `web/`:
   - The FIRST time, deploy a **preview**: `vercel deploy --debug` (no `--prod`). Previews have no env
     vars, so they serve 503 behind Vercel Authentication. Read the upload list. It must contain only
     `app/ components/ lib/ public/` and the config files in `.vercelignore`, never `.env*`,
     `.preview-state*`, `.next`, `.vercel` or `node_modules`. If anything else is listed, stop.
   - Only then run `vercel deploy --prod`. Later deploys use `vercel deploy --prod` too.
   Every route serves 503 until the auth variables are valid (fail closed).

## 4. Passkey enrollment (once)

1. Open `https://<host>/enroll` on the device that will hold the passkey. Paste the enroll token, then
   choose Create passkey.
2. Copy the JSON it prints into a new variable `COCKPIT_PASSKEY` (Sensitive, Production).
3. Delete `COCKPIT_ENROLL_TOKEN`, then redeploy. Enrollment now refuses while `COCKPIT_PASSKEY` is set.
4. Open `https://<host>/`. You go to /login, then "Unlock with passkey". The session lasts 12 h.

Replacing `COCKPIT_PASSKEY` ends every existing session. Rotating `COCKPIT_SESSION_SECRET` does too.

## 5. Post-deploy check

The canary sweep (`tests/anon_sweep.mts`) runs against a local server with fake data, because it needs
the session secret to prove that it can go red. Against production, check from outside that anonymous
requests get nothing:

```
curl -sI https://<host>/                       # 307, location /login
curl -s -H "RSC: 1" https://<host>/ | wc -c   # 0 bytes of body
curl -s -X POST https://<host>/ -o /dev/null -w "%{http_code}\n"   # 405
```

## Troubleshooting

- **Board red, run log says `seq_regression` on every push.** Someone holding the writer credential
  inserted a huge `seq` (up to 2^53-1 is schema-valid). This fails red, never falsely green, and it is
  inside the writer's accepted blast radius (ultron 10-22 R-4). Recover in the SQL editor as
  `neondb_owner`, where `<real seq>` is the exporter's last good seq from `run.log`:
  `delete from cockpit.snapshots where seq > <real seq>; delete from cockpit.heartbeats where seq > <real seq>;`
  Then rotate the writer password (`\password cockpit_writer`) and run `store-writer-url` again.
