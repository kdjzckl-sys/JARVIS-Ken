# Unity Trendsetters - landing page

Built 2026-09-20. Closes the open item in `club-events/unity-positions-package-2026-09-08.md`
section 4: *"Where the role sheet lives - a public link the posts can point at."*

Live: https://claude.ai/artifact/3TpJ7GrE9ZeDGzqPzrnhVy  (**private** - share from the page's
Share menu before any post points at it, or applicants hit a wall.)

## Files

| File | What |
|---|---|
| `_index.tpl.html` | **Edit this.** Everything except the lockup and the plates |
| `build.py` | Splices the route-03 lockup and any `photos/` into the template |
| `index.html` | **Generated. Never hand-edit.** |
| `photos/` | Drop JPGs here. First becomes the full-width plate, next two the paired plate. Empty is fine — the markers are removed and no placeholder ever renders. Optional `photos/captions.txt`, one line per photo |
| `_archive-v2-marketing.tpl.html` | The superseded marketing-grammar draft. Kept, not live |
| `_preview.png` | Full-page render, 1200px wide |

Rebuild: edit `_index.tpl.html`, run `python build.py`, then republish `index.html` to
the **same** artifact URL (`Artifact` with `url:`) — publishing without the URL creates a
second page and orphans the link every post points at.

## Decisions baked in

- **BRAND.md supplies the colour, the club's own flyer supplies the type.** Paper `#FAF7F0`,
  Ink `#101014`, Signal Deep `#E0A400`. The faces are **Instrument Serif + Source Sans 3** —
  the ones already set on `club-events/journey-flyer.html`, so the page and the printed piece
  agree. Anton and Archivo live in the lockup and on the flyers, not in page text.
- **One ink on one stock.** Paper ground throughout, no dark sections. BRAND.md's rule that
  Signal fails as text on Paper is honoured by using Signal Deep `#E0A400` instead, and gold
  appears three times only — the five vacancies, the principal item of the programme, and
  link hover. Where gold carries information, never where it decorates.
- **Kaushan Script appears only inside the lockup**, per BRAND.md. Never page text.
- **Hours are stated on every seat.** GR&M 7-9, EVP 6-8, President 6-8, Marketing & Media 5-7
  plus the event day, Communications 4-6, Secretary & Treasurer 4-5. The last three were derived
  on 2026-09-21, not set by Kenneth - the arithmetic is below and he overrides any of it.
- **The programme grammar supersedes the marketing grammar.** The page is set as an order of
  proceedings, not a landing page: no 01/02/03 chapter markers, no stat tiles, no three-up value
  props, no accent button bars. `AUDIT-2026-09-20.md` reviews the **v2 marketing draft**, which
  is archived, not live - read it for the pattern-library and slop findings that still bind, not
  as a description of this page.

## 2026-09-21 — hours set on all five seats

The three `Hours to be set` figures are filled, so the page now supports the
sentence the posts have been making since 09-08: *roles, hours, and what each
seat is measured on.* **Kenneth did not set these numbers — they were derived,
and one word from him overrides any of them.** The derivation, from the 8-seat
table in `club-events/unity-positions-package-2026-09-08.md`:

| Seat | 8-seat ancestors | Raw sum | Published | Why |
|---|---|---|---|---|
| Marketing & Media | Marketing 4–5 + Media 3–4 | 7–9 | **5–7, plus the whole of an event day** | Same ~30% overlap discount already applied to Guest Relations & Membership (9–13 raw → 7–9 published). Keeping it under 7–9 is what makes "GR&M is the largest job on the board" still true. Media's `+ full event days` is real and survives the merge, so it is stated rather than averaged away. |
| Head of Communications | none — new seat | — | **4–6** | Carved out of the off-feed half of Membership (4–6), which is the work this seat actually inherits. No ancestor, so this is the softest of the three. |
| Secretary & Treasurer | Secretary 2–3 + Treasurer 2–3 | 4–6 | **4–5** | Both jobs are real but share one admin rhythm — same meetings, same filings — so the top of the range comes down, not the bottom. |

The package's own warning still governs: these are proposals built from event
cadence, not logged time. Revise at the end of the fall. Publishing a number
you later triple is how you lose an eboard in November.

## Open before this is shared

- [ ] **Attendance integer.** The page deliberately never says "thirty students". Thirty is the
      seat allocation locked 2026-09-02, not a counted turnout, and turnout was never written
      down. Do not add a number to this page that isn't real.
- [ ] **The affiliation claim.** The page presents Unity Management Co. and Trendsetters
      Foundation side by side without asserting a corporate relationship, because the evidence
      for one is circumstantial (shared mission language, shared Unity Conference, same founder,
      same metro) and nothing on either org's public surface states it. See
      `JARVIS/wiki/pages/entities/unity-brands-management.md`. Leave it that way unless Kenneth
      confirms otherwise.
- [ ] `trend-setters.net` did not resolve on 2026-09-01, so the Trendsetters Foundation block
      carries no link. Re-check before adding one.
- [ ] **Share the artifact.** It is private. Open it, Share menu,
      "anyone with the link" — otherwise every applicant who taps the link
      in a post hits a wall. This is the one blocking item.
- [ ] A 09-14 photograph. `build.py` picks up whatever lands in `photos/`
      and splices the plates automatically; the page ships complete without
      them and never renders a placeholder. A real photo beats everything
      else on this list.
