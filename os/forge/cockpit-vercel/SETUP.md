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
3. Branch, then Roles, then New role: create `cockpit_writer` and `cockpit_reader`. Copy each generated
   connection string once. Do not paste either one into chat, `setx`, or any file in the repo.
4. SQL editor: run `store/roles.sql`, then the verify block at its end. Every line must match its comment.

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

1. New project from this repo. Root Directory: `os/forge/cockpit-vercel/web`. Framework: Next.js. Its own
   project, preferably not in the `alt-ego` team that holds `auctus-portal`.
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

4. Deploy. Every route serves 503 until the auth variables are valid (fail closed).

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
