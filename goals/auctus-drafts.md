# Goal: every VERIFIED lead has a drafted first touch, teed up for Kenneth (draft-only)
owner: dyno
verify: dyno
gate: cmd `powershell -NoProfile -ExecutionPolicy Bypass -File bin/loops/gates/auctus-drafts.ps1` exits 0
status: active
review: weekly

North-star this serves: **Auctus to $20k/mo.** Downstream of `goals/auctus-pipeline.md`
(the verified-100 gate, now green at 109/100). Verification proved *who is reachable*;
this goal produces *the actual first touch* for each of them — so the moment Kenneth
sits down, every verified lead has an approval-ready message waiting, not a blank field.
Nothing is ever sent by an agent; the send verb stays Kenneth's.

Loop behavior: dyno reads the verified workable leads (`phone_verified: true`, stage
sourced/contacted), writes a per-lead routing record to `JARVIS/wiki/raw/agents/dyno/
routing-<date>.md`, and dispatches each cleared lead to its first-touch channel —
email→cruise, social→apex, referral→paddock. Each channel drafter writes a per-lead
first-touch draft to `areas/auctus/<channel>/` in Kenneth's voice AND records it durably
(below). spark is a follow-up channel only — it never satisfies this goal. bmw is not
pulled in here; this goal only drafts what's already verified.

DURABILITY (do not skip): the "drafted" signal must survive a `deals.json` rebuild, so
it lives in the append-only `areas/auctus/lambo/log.csv`, same pattern as
`phone_verified`. For every lead a channel drafts a first touch for, append one row:
  `<date>,<company title>,drafted,,<channel>,,<agent>,<draft path or one-line why>`
(the channel goes in the `to_stage` column). The gate counts distinct verified leads
that carry a `drafted` row from a first-touch channel (cruise/apex/paddock), deduped by
number. A draft written to disk but NOT logged does not count — it's invisible to the gate.

Gate: `bin/loops/gates/auctus-drafts.ps1` — exits 0 only at FULL coverage (every verified
workable lead has a first-touch draft logged). Runs downstream of the verified gate, so it
can never get ahead of verification.

Preconditions fixed 2026-07-01 (were silently blocking this loop):
  1. Outbound agents were dispatched read-only (`Read Grep Glob Bash`) — Write/Edit
     stripped — so cruise/apex/dyno could not write drafts or the routing record
     ("Write is blocked" in the 06-26 run). Now granted Write/Edit + a 30-min timeout
     in `jarvis-voice/.../subagent_client.py`.
  2. The loop guard (`bin/loops/guard.ps1`) blocked ALL `wiki/raw/` writes, killing
     dyno's routing record. Narrowed to protect only web/chats/manual; `wiki/raw/agents/`
     (where agents write their briefs/records) is now allowed.

- [ ] Every verified lead has a first-touch draft logged (`drafted` event, first-touch channel)
      Progress 2026-07-08: 58/110 drafted. Elysian Realty added this run (cruise).
        → Robert Brennan, Licensed Real Estate Broker / Owner; email elysianrealty@gmail.com (branded
          Gmail for one-person shop, BMW-verified — PASS gate); signal: Hoboken Jun 30 rent registration
          window + NAR buyer-rep mandate; BMW fit 5 / signal 3 / reach 5; 221 River St, Hoboken NJ.
          Draft: areas/auctus/cruise/2026-07-08-elysian-realty-robert-brennan/brief.md
      Prior run 2026-07-08: 57/110 — Coccia Realty Inc (Better Homes & Gardens) added (cruise); Jan Kwapniewski.
      Prior run 2026-07-08: 56/110 — Rosa Agency Inc (Neno-Rosa) added (cruise); Augusto Neno.
      Prior run 2026-07-06: 55/110 — EXIT Realty Urban Living added (cruise); Sunil Chillar.
      Prior run 2026-07-06: 54/110 — Coldwell Banker Realty - Hoboken added (cruise); Jill Biggs.
      Note: 3 leads at queue front still blocked (Sloane Square NYC, Coleman Real Estate, Mid-Realty Inc) —
        placeholder emails or phone-only; bmw enrichment needed.
      Blocked: 53 remaining leads need incremental drafting runs.
      Prior run 2026-07-06: 53/110 — Mirador Real Estate added (cruise); Karla Saladino, karla@miradorny.com.
      Prior run 2026-07-06: 52/110 — PM cohort batch (Viza PM + Mile Square PM added).
      Prior run 2026-07-04: 50/110 — Hauss & Dwell Real Estate + RVN Management LLC (cruise).
      Prior progress 2026-07-02: 46/110 drafted (batch run by cruise/apex agents).
- [ ] Each draft is in Kenneth's voice, approval-ready, nothing auto-sent
- [ ] Each draft names the real decision-maker (no merge-field placeholders left blank)
- [x] Routing record for the batch exists at JARVIS/wiki/raw/agents/dyno/routing-<date>.md
      Done 2026-07-02: routing-2026-07-02.md created.
