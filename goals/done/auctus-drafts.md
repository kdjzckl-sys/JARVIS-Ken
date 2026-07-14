# Goal: every VERIFIED lead has a drafted first touch, teed up for Kenneth (draft-only)
owner: dyno
verify: dyno
gate: cmd `powershell -NoProfile -ExecutionPolicy Bypass -File bin/loops/gates/auctus-drafts.ps1` exits 0
status: absorbed
review: weekly

<!-- ABSORBED 2026-07-14 into goals/auctus-pipeline.md (usage control — the two were an
     upstream→downstream chain; now one loop with a combined gate). This file is kept in
     goals/done/ for its per-lead draft history; the live work continues under auctus-pipeline. -->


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
      Progress 2026-07-14: 71/110 drafted. Heritage Financial Corporation added this run (apex).
        → Tina Shah, Founder/CEO; LinkedIn https://www.linkedin.com/in/tina-shah-97a79256/ (confirmed via getheritageloans.com/team); signal: independent JC boutique mortgage broker with lean LO team = Gap 8 intake-automation buyer; Jersey City NJ 07307.
          Draft: areas/auctus/apex/2026-07-14-heritage-financial-corporation-tina-shah/brief.md
      Prior run 2026-07-14: 70/110 drafted. Landmark Title Agency Inc added this run (cruise).
        → Ralph C. Bisesi, President/Founder; email info@landmarktitleagency.com (role address accepted — sole founder-run Hoboken title shop, owner monitors inbox); signal: FinCEN RRE rule vacated Mar 19 2026 (DOJ appeal live), Hoboken LLC/investor transaction density = above-average reporting surface; Hoboken NJ 07030.
          Draft: areas/auctus/cruise/2026-07-14-landmark-title-agency-inc-ralph-bisesi/brief.md
      Prior run 2026-07-14: 69/110 drafted. The Property Shop Inc added (cruise).
        → Vicky Sucato, Owner/Broker; email vickysucato@aol.com (personal AOL, D&B-confirmed DM); signal: NAR/NJ buyer-rep written-agreement mandate hitting a 2-person mixed res+commercial desk; Bayonne NJ 07002.
          Draft: areas/auctus/cruise/2026-07-14-the-property-shop-inc-vicky-sucato/brief.md
      Prior run 2026-07-12: 66/109 drafted. KZA Realty Group added this run (cruise).
        → Kathy Zamechansky, Owner & President; email kzama@aol.com (personal AOL, verified — 35-yr Bronx CRE veteran monitors directly); signal: Westchester expansion (Patch.com) + FARE Act rental compliance (eff. 2025-01-01); Bronx NY.
          Draft: areas/auctus/cruise/2026-07-12-kza-realty-group-kathy-zamechansky/brief.md
      Prior run 2026-07-12: 65/109 drafted. Nicholas Real Estate Agency added this run (cruise).
        → Nicholas Tselepis, Broker/Owner; email info@nicholasrealestate.com (role address accepted — 46-yr owner-run Clifton independent, owner monitors inbox); signal: NJ buyer-rep written-agreement mandate + Passaic-corridor rent-control tailwind; Clifton NJ 07011.
          Draft: areas/auctus/cruise/2026-07-12-nicholas-real-estate-agency-nicholas-tselepis/brief.md
      Prior run 2026-07-12: 64/109 drafted. Boutique Realty (JC office) added (cruise); gate total dropped from 110→109 (one lead deduped/exited window).
      Prior run 2026-07-11: 64/110 drafted. 6th Borough Property Management added (cruise).
        → Joseph Cecala, President/Owner; email info@6thboroughpm.com (role address accepted — sole-operator Hoboken PM, owner manages inbox; same gate as Hudson PM precedent); signal: Hoboken rent-leveling annual registration cycle (June 30 window); Hoboken NJ 07030.
          Draft: areas/auctus/cruise/2026-07-11-6th-borough-property-management-joseph-cecala/brief.md
      Prior run 2026-07-11: 63/110 drafted. EXIT On The Hudson Realty added (cruise).
        → Annette Rubin, Owner / Broker; email annetterubin@exitonthehudson.com (direct named DM email); signal: NJ CPEA buyer-rep written-agreement mandate on every showing; Bayonne NJ 07002.
          Draft: areas/auctus/cruise/2026-07-11-exit-on-the-hudson-realty-annette-rubin/brief.md
      Prior run 2026-07-11: 62/110 drafted. Hudson Property Management LLC added (cruise).
        → Michael Bellino, President / Managing Member (BBB-confirmed since 2008); email info@hudsonpm.com (sole-operator PM, owner manages inbox); signal: JC rent-control audit + Oct-2025 $100/day/unit penalty ordinance + Hoboken rent-leveling Jun 30 deadline; Hoboken NJ 07030.
          Draft: areas/auctus/cruise/2026-07-11-hudson-property-management-llc-michael-bellino/brief.md
      Prior run 2026-07-10: 61/110 drafted. Lighthouse Realty of NJ added this run (cruise).
        → Vincent Alu, Broker of Record; email VincentAlu@aol.com (name inferred from AOL address, DOBI-confirmed BoR); signal: NAR buyer-rep written-agreement mandate; Bayonne NJ (Hudson County).
          Draft: areas/auctus/cruise/2026-07-10-lighthouse-realty-of-nj-vincent-alu/brief.md
      Prior run 2026-07-10: 60/113 drafted. Twill Realty LLC added this run (cruise).
        → George Twill, Owner / President / Broker; email info@twillrealty.com; signal: Union City rent-leveling ordinance + NAR buyer-rep mandate; 500-504 Paterson Plank Rd, Union City NJ.
          Draft: areas/auctus/cruise/2026-07-10-twill-realty-llc-george-twill/brief.md
      Prior run 2026-07-10: 59/110 drafted. Scarpato Real Estate added (cruise).
        → Salvatore Scarpato, Broker / Owner; email info@scarpatorealestate.com (role address accepted for solo owner-operator, BMW-verified); signal: NB Bergenline rent-leveling ordinance + NAR buyer-rep mandate; 7216 Bergenline Ave, North Bergen NJ.
          Draft: areas/auctus/cruise/2026-07-10-scarpato-real-estate-salvatore-scarpato/brief.md
      Prior run 2026-07-08: 58/110 drafted. Elysian Realty added this run (cruise).
        → Robert Brennan, Licensed Real Estate Broker / Owner; email elysianrealty@gmail.com (branded
          Gmail for one-person shop, BMW-verified — PASS gate); signal: Hoboken Jun 30 rent registration
          window + NAR buyer-rep mandate; BMW fit 5 / signal 3 / reach 5; 221 River St, Hoboken NJ.
          Draft: areas/auctus/cruise/2026-07-08-elysian-realty-robert-brennan/brief.md
      Prior run 2026-07-08: 57/110 — Coccia Realty Inc (Better Homes & Gardens) added (cruise); Jan Kwapniewski.
      Prior run 2026-07-08: 56/110 — Rosa Agency Inc (Neno-Rosa) added (cruise); Augusto Neno.
      Prior run 2026-07-06: 55/110 — EXIT Realty Urban Living added (cruise); Sunil Chillar.
      Prior run 2026-07-06: 54/110 — Coldwell Banker Realty - Hoboken added (cruise); Jill Biggs.
      Note: Queue front blocked leads — placeholder/no-email: Sloane Square NYC (firstname@), Coleman Real Estate (firstname@), Mid-Realty Inc (no email), plus additional phone-only leads. Of 39 remaining undrafted: 2 have LinkedIn (Boutique Realty Hoboken office / lana-walsh-falcicchio; Century 21 Viewpoint Realty / carla-von-byrden) → apex-draftable next; 6 have pattern-matched/guessed emails (title agencies, not usable); 31 blocked phone-only → need bmw enrichment to unlock.
      Blocked: 39 remaining leads. Next apex targets: Boutique Realty (Hoboken office) and Century 21 Viewpoint Realty. bmw enrichment is the unlock for the 31 phone-only leads.
      Prior run 2026-07-06: 53/110 — Mirador Real Estate added (cruise); Karla Saladino, karla@miradorny.com.
      Prior run 2026-07-06: 52/110 — PM cohort batch (Viza PM + Mile Square PM added).
      Prior run 2026-07-04: 50/110 — Hauss & Dwell Real Estate + RVN Management LLC (cruise).
      Prior progress 2026-07-02: 46/110 drafted (batch run by cruise/apex agents).
- [ ] Each draft is in Kenneth's voice, approval-ready, nothing auto-sent
- [ ] Each draft names the real decision-maker (no merge-field placeholders left blank)
- [x] Routing record for the batch exists at JARVIS/wiki/raw/agents/dyno/routing-<date>.md
      Done 2026-07-02: routing-2026-07-02.md created.
