# Unity Trendsetters - landing page

Built 2026-09-20. Closes the open item in `club-events/unity-positions-package-2026-09-08.md`
section 4: *"Where the role sheet lives - a public link the posts can point at."*

Live: https://claude.ai/artifact/3TpJ7GrE9ZeDGzqPzrnhVy  (**private** - share from the page's
Share menu before any post points at it, or applicants hit a wall.)

## Files

| File | What |
|---|---|
| `_index.tpl.html` | **Edit this.** Everything except the lockup |
| `index.html` | **Generated. Never hand-edit.** Template with the lockup spliced in, theme-aware |
| `_preview.png` | Full-page render, 1200px wide |

Rebuild: edit `_index.tpl.html`, re-splice `<!--LOGO-->` with `../nasdaq/_logo.svg.html`
(rewriting `fill="#FFFFFF"` to `var(--lockup-ink)` and `fill="#FFC426"` to `var(--lockup-gold)`),
then republish `index.html` to the SAME artifact URL.

## Decisions baked in

- **BRAND.md is the design system, not a new one.** Ink `#101014`, Signal `#FFC426`,
  Paper `#FAF7F0`, Signal Deep `#E0A400`; Anton display, Archivo Black headings, Archivo body.
- **Dark-first, with a real light theme.** BRAND.md's rule that Signal fails as text on Paper is
  encoded as a token: gold type swaps to Signal Deep `#E0A400` on a light ground. The lockup's
  white and gold are driven from the same tokens so the mark inverts instead of vanishing.
- **Kaushan Script appears only inside the lockup**, per BRAND.md. Never page text.
- **Hours are stated only where they are documented.** EVP 6-8, President 6-8, Guest Relations &
  Membership 7-9. The three merged seats read **TBC** rather than a number nobody set - see below.

## Open before this is shared

- [ ] **Three hours figures.** Marketing & Media, Head of Communications, Secretary & Treasurer
      show TBC. The 8-seat estimates do not add up across a merge and were never measured.
      Hours are one of the two things an applicant actually decides on - fill them.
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
- [ ] Share the artifact. It is private on publish.
