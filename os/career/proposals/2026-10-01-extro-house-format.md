# Proposal: make kenneth-t1 extro's default first-touch email

**Status: APPROVED by Kenneth and APPLIED, 2026-10-01.** Both edits are in `bin/agents/prompts/extro-daily.md`, step (0): the first-touch rule, and `linkedin_note` now uses the kenneth-t1 format at under 300 characters.

**From:** OUTCRY, 2026-10-01.
`bin/agents/prompts/extro-daily.md` is outside the career OS's write walls, so OUTCRY can't edit it.

**Why:** Kenneth set his house format on 2026-10-01 (`os/career/outreach/templates/kenneth-t1.md`):
congrats on something real, one line of who he is, a 10-minute phone ask with days. The follow-ups
(`followup-t1`, `followup-t2`) were rewritten to match. Today extro's prompt names templates only
for follow-ups, so first-touch emails still come out in the older claim/question style.

**The change:** in `bin/agents/prompts/extro-daily.md`, step (0), after the sentence that begins
"Also draft every entry in `followups`", add:

> First touches (email AND LinkedIn) follow `os/career/outreach/templates/kenneth-t1.md`, Kenneth's
> format learned from his own LinkedIn history (set 2026-10-01). It is a FORMAT, not a script: write
> every message fresh for the person. "Hey [first name]", under 80 words, one hook picked by the
> template's ladder (shared affiliation > met/same room > real recent news > their specific seat), and
> the hook must be a fact from their profile or CRM file, never a guess. No hook on file = don't
> draft yet. No "hope this message finds you well", no "truly inspiring". LinkedIn notes: under 300 characters.

**What doesn't change:** nothing sends. The score gate still runs on every draft, and kenneth-t1
scores MASS 25 / SIGNAL 69 (passes).

**Kill condition:** if 20 kenneth-t1 emails go out and get 0 replies, go back to the claim-style
templates for cold contacts and keep kenneth-t1 for warm ones. **Kill check:** 2026-11-15.
