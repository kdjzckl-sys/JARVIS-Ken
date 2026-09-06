# Incident — `jarvis-voice/.env.bak` committed and pushed

**Found:** 2026-09-05, during a pre-commit index scan.
**Status:** contained (file untracked + ignored, `99f1a56f`). **Rotation and
history rewrite are outstanding and are Kenneth's calls.**

---

## What happened

`jarvis-voice/.env.bak` was tracked from **2026-07-29** (`f5683d17`, an
auto-commit titled *"chore(areas): update 110 files"*) and is present on
`origin/main` at `github.com/kdjzckl-sys/JARVIS-Ken`. It carries 8 credential
names, 7 populated:

```
GROQ_API_KEY             MISTRAL_API_KEY          CEREBRAS_API_KEY
GOOGLE_API_KEY_MERCEDES  GOOGLE_API_KEY_FERRARI   ELEVENLABS_API_KEY
JARVIS_HTTP_TOKEN        JARVIS_EMAIL_PASSWORD
```

**Repo is private** (verified via `gh repo view`). That bounds the exposure. It
does not end it: the blob sat on a remote for 38 days, and private repos still
have clones, CI, and anyone ever granted read access.

### Root cause

`jarvis-voice/.gitignore:6` ignores the literal name `.env`. A file named
`.env.bak` matches no pattern there, so it inherited **none** of the original's
protection — and with an auto-commit Stop hook running every turn, "not ignored"
becomes "pushed" within one turn.

This is a repeating shape, not a one-off. Three instances on 2026-09-05 alone:
the Primerica warm list (caught before commit), a `.env` backup created during
the Alt. Ego migration (caught before commit), and this one (**not** caught —
38 days old).

### Why it was nearly missed again

The first scan looped a matcher per staged file, hit the command timeout, and
was killed mid-iteration having printed zero hits — output identical to a clean
pass. Re-run as a single `git grep --cached` it finished in seconds and found
it. **A check whose failure looks like success is not a check.**

---

## Part 1 — Rotation (do this first; this is the part that matters)

A history rewrite makes the file hard to find. Rotation makes the credential
worthless. Only the second one actually ends the incident.

### Priority order

| # | Credential | Why this rank | Rotate at |
|---|---|---|---|
| 1 | `JARVIS_EMAIL_PASSWORD` | Can **send mail as Kenneth**. Impersonation, not just spend. | Google Account → App passwords (revoke + reissue) |
| 2 | `JARVIS_HTTP_TOKEN` | Auth to the JARVIS HTTP surface, which is **Tailscale-reachable** (`pf5j1vpp.tailbd7b13.ts.net:8080`). Access to the box. | Generate locally, update every consumer below |
| 3 | `ELEVENLABS_API_KEY` | The only **billable** key in the set. | elevenlabs.io → Profile → API Keys |
| 4 | `GOOGLE_API_KEY_MERCEDES`, `GOOGLE_API_KEY_FERRARI` | Free tier, but Google keys are often over-scoped. Check scope before assuming low stakes. | Google AI Studio → API keys |
| 5 | `GROQ_API_KEY` | **Second exposure.** A Groq key was already scrubbed from this repo's history once and never rotated. | console.groq.com → API Keys |
| 6 | `MISTRAL_API_KEY`, `CEREBRAS_API_KEY` | Free tier. A stolen free key costs someone else's rate limit. | console.mistral.ai / cloud.cerebras.ai |

### Blast radius — every location that must be updated after rotating

Keys live in **18 places**, not one. Measured 2026-09-05:

- `jarvis-voice/.env` — GROQ, ELEVENLABS, JARVIS_HTTP_TOKEN, JARVIS_EMAIL_PASSWORD, the two Google keys
- `jarvis-mcp/.env`
- `%LOCALAPPDATA%\hermes\profiles\<seat>\.env` — 16 seats. **The hermes root
  `.env` is not a fallback**: `--profile` repoints `HERMES_HOME`, so each seat
  carries its own copy.

| Key | Hermes profiles holding it | Count |
|---|---|---|
| `MISTRAL_API_KEY` | aston, bolt, extro, kenny, lambo, mercedes, midas, nissan, pagani | 9 |
| `GOOGLE_API_KEY` | bmw, bugatti, extro, ferrari, ford, kenny, mercedes, midas, structuro, ultron, vision | 11 |
| `CEREBRAS_API_KEY` | bmw, bugatti, structuro, ultron, vision | 5 |

Miss one profile and that seat fails silently at next dispatch. After rotating,
run a **dispatch** check, not a liveness check — a key that returns 200 on
`/models` can still fail a real tool loop.

---

## Part 2 — History rewrite (optional, second, destructive)

### Read this before deciding

**A force-push does not guarantee deletion on GitHub.** Rewritten-away commits
remain reachable by direct SHA URL until GitHub garbage-collects, which you
cannot trigger yourself — it requires opening a support request. Pull requests
and cached views can retain the blob independently.

So: rewriting history is **hygiene**, not remediation. If you do only one thing,
do Part 1. If you do the rewrite and skip rotation, the incident is still open.

### Preconditions

`git-filter-repo` is **not installed** (verified: not on PATH, not a git
subcommand, not importable as a Python module).

Repo scale, for expectations: 1389 commits, 5 branches, 209 MB `.git`, one
worktree, and `f5683d17` is reachable only from `main` / `origin/main`.

### Runbook

```bash
# 0. Install the tool
pip install git-filter-repo

# 1. Back up. Non-negotiable — this is the undo button.
cd /c/Users/lionelke/Downloads
git clone --mirror https://github.com/kdjzckl-sys/JARVIS-Ken.git JARVIS-Ken-backup.git

# 2. Work on a fresh mirror, never the live working copy.
git clone --mirror https://github.com/kdjzckl-sys/JARVIS-Ken.git JARVIS-rewrite.git
cd JARVIS-rewrite.git

# 3. Strip the blob from every commit.
git filter-repo --invert-paths --path jarvis-voice/.env.bak

# 4. Verify it is gone. Expect NO output from both.
git log --all --oneline -- jarvis-voice/.env.bak
git grep -I --all-match -l 'ELEVENLABS_API_KEY=' $(git rev-list --all) 2>/dev/null | head

# 5. filter-repo removes the remote by design. Put it back, then force-push.
git remote add origin https://github.com/kdjzckl-sys/JARVIS-Ken.git
git push --force --all origin
git push --force --tags origin
```

### After the rewrite

- **Every existing clone is broken** and must be re-cloned. Do not `git pull` an
  old clone — it will reintroduce the old history. This working copy at
  `Downloads/JARVIS` included.
- Every commit SHA after 2026-07-29 changes. Anything referencing an old SHA —
  notes, decisions, `journal/`, the worklog — becomes a dangling reference.
- The auto-commit Stop hook must be **stopped** for the duration, or it will
  commit into a tree you are mid-rewrite on.
- Ask GitHub Support to GC unreachable objects if you want the SHA-URL path
  closed.

---

## Prevention (already applied)

`99f1a56f` added at the repo root:

```
*.env.bak
.env.bak*
**/.env.bak
```

A nested `.gitignore` that names `.env` exactly does not protect derivatives,
and the root patterns now catch them repo-wide.

**Standing rules this incident earned:**

1. Write backups of credential files **outside** the repository. The act of
   backing up a secret is the moment of maximum exposure.
2. Scan the **index** (`git grep --cached`), not the working tree — it is what
   would actually be published, and it is orders of magnitude faster.
3. Every scan must print an affirmative completion verdict. Treat a missing
   verdict as FAILED, never as clean.
4. Match on **structure** (JWT triple-segment, high-entropy runs, connection
   strings), not just vendor prefixes. A Supabase service-role key is a JWT and
   has no `sk-` to grep for.
