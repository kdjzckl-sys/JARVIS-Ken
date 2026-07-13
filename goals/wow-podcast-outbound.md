# Goal: WOW Brand podcast — 40 fully-packaged, verified guest invites teed up for the phone
owner: bmw
verify: dyno
gate: cmd `powershell -NoProfile -ExecutionPolicy Bypass -File bin/loops/gates/wow-podcast-outbound.ps1 -Target 40` exits 0
status: paused
review: weekly
driver: WOW-Nightly scheduled task (bin/agents/wow-nightly.ps1, daily 01:30) — NOT the goal-runner.
        This goal is `paused` so the 02:00 goal-runner doesn't also drive bmw on it. The full chain
        (source NY-new → merge → package → load Supabase) runs deterministically in wow-nightly.ps1;
        the gate above is the local batch checkpoint it reports.

Kenneth's D2D/outbound internship at **WOW Brand** — a company running an in-house podcast for
business owners + entrepreneurs. The team acquires guests by cold email + cold call + IG DM,
prospecting SMB owners by hashtag + locale. This loop automates the top of that funnel: source
verified owners, personalize an invite off a real hook, draft the phone follow-up — so the team
runs volume and Kenneth shows an engine, not a spreadsheet. Booking the guest is Kenneth's / the
team's job (see README "Hard rules"); the loop fills the funnel and drafts every touch.

The "sale" is a **free guest feature** (exposure for the owner's business), NOT a service pitch.
Personalization is built around *why this owner would be a great guest*.

Engine home: `areas/internships/wow-brand/`. Live store: **Supabase** (project `wow-brand`,
`chjcmezyezlwuoteaicx`) — the cockpit at localhost:3037 reads/writes it. `leads.csv` is the local
pipeline artifact the gate reads. Region: **NY only** (NYC + Long Island + Westchester + Hudson
Valley; NJ archived to `archive-nj/`). Verticals: automotive, retail, services.

Loader: `bin/wow-supabase.js` pushes packaged leads into Supabase (upsert by slug; never touches
work/note). It needs a **service_role key** in `.env.local` — until that's added, newly-sourced
leads stay local and don't auto-land in Supabase.

Loop behavior:
1. **bmw** sources verified NJ/NY SMB owners per vertical → `leads-<vertical>.csv`
   (owner + direct phone + email + IG handle + a real hook + confidence). No fabrication —
   bmw's verification gate applies. Owner-op main line counts as direct reach; switchboards/
   franchises do not.
2. Merge into `leads.csv`, dedupe by phone digits, slug each, mark `status: sourced`.
3. **cruise** packages each lead into `outreach/<slug>.md` — the personalized invite
   (email where one exists, IG DM where it doesn't; leads on the hook + WIIFM) AND the
   phone follow-up call script, in one voice. `wow-merge.py` then flips `status: packaged`
   from filesystem truth. Draft-only — nothing sends. (**spark** = a later SMS/text
   follow-up layer, consent-gated; not in v1.)
4. Gate counts `status: packaged` leads with owner+phone+email+hook all present and a non-empty
   `outreach/<slug>.md`, deduped by phone. Green at 40, then bmw refills the top.

## Checklist (loopable — all machine-checkable via the gate)
- [ ] 40 leads sourced + verified (owner, direct phone, hook, + email OR IG) across the 3 verticals
- [ ] Each merged into `leads.csv`, deduped by phone, slugged
- [ ] Each packaged: personalized invite email + phone follow-up script in `outreach/<slug>.md`
- [ ] Gate green at 40 packaged, deduped

## Kenneth's / WOW team's hands — NOT loopable (plain bullets, never gate)
- Send the invite emails (the engine drafts; a human fires — nothing auto-sends).
- Make the phone follow-up calls off the drafted script; book the guest.
- Any Instagram DM is sent by a human (no headless IG automation — account-ban risk).
