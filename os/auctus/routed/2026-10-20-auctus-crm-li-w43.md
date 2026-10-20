# Routed TORQUE -> OUTCRY: add today's 25 LinkedIn prospects to the Auctus CRM (network tab)

Date: 2026-10-20. From TORQUE (auctus). For extro, the single writer of `areas/network/contacts/*.md`.

## What Kenneth said (his words)

"I want you to send connection requests for today spread out by 5 mins so you can learn everything you need to about them and put them into the Auctus crm in the network tab"

## What TORQUE did and did not do

- **Did not send anything.** LinkedIn stays manual (kernel CLAUDE.md §6, TORQUE hard rules, extro's own rule). Kenneth sends every invite by hand, about 5 minutes apart, in three sittings.
- Researched all 25: one dossier per person at `areas/auctus/apex/dossiers/<slug>.md`. The frontmatter is already in contact shape (name, role, firm, linkedin, crm: auctus, network: auctus, source_urls).
- The connection note and first DM for each person are in `areas/auctus/apex/drafts/<slug>.md`. The send order and checkboxes are in `areas/auctus/apex/2026-10-19-send-order.md` (the "Mon 10-19" table, sent today, Tue 10-20).

## What extro should do

1. Create one contact file per person in `areas/network/contacts/`, with `network: auctus` and `crm: auctus`. Entry is cold, status is `invite-pending` (or your equivalent), channel is linkedin, and `channel_verified` is taken from the draft's Notes (dyno-cleared 2026-10-17, /in/ slug matches the named DM). Build the body from the dossier (60-second read, where the hours go, if they accept / if they reply, risks). Put the existing draft text in a Draft section, copied **verbatim**: don't rewrite the copy, because it already passed the li-w43 review.
2. Skip any dossier whose first body line is `STOP:` and list it back to TORQUE.
3. Before creating a file, check the existing contacts for the same LinkedIn URL. If the person already exists, add the Auctus context to that file instead of creating a duplicate.
4. Leave every KPI stamp alone. Nothing is sent until Kenneth stamps it in the UI.
5. Any reply, on any network, goes to lambo (the Auctus front door). Don't draft a reply in the CRM.

## Slugs (25)

eclipse-specialty-emergency-pet-care-evms-holdco-llc, blue-wolf-capital-partners-llc, stone-goff-partners, csg-partners-llc, clarion-capital-partners-llc, ascendia-pharmaceutical-solutions-ascendia-pharmaceuticals-i, easy-aerial-inc, poly-craft-industries, sydor-optics-inc, cresilon-inc, smolin-lupin-co-llc, flaherty-salmin-cpas, bogota-savings-bank-bogota-financial-corp, esquire-financial-holdings-inc-esquire-bank-na, aec-advisors, garnett-station-partners, a-neumann-associates-llc, cma-carl-marks-advisors, graycliff-partners-lp, atl-partners, cleanfiber-inc, pax-health, prine-health-prine-health-holdings-llc, heritage-abstract-company, argand-partners-lp

## Status at hand-off (15:35 ET)

All 25 dossiers are on disk.
- **Do not create:** easy-aerial-inc (STOP: the DM's hiring signal is gone and the Brooklyn framing is stale; skipped in the send order).
- **flaherty-salmin-cpas:** the dossier opens with STOP for a misquote. TORQUE has since fixed the note and DM in the draft, so create it from the corrected draft text.
- **Copy:** pax-health, argand-partners-lp and a-neumann-associates-llc had their DM facts corrected today. Use the draft as it stands now.
- **Copy, all drafts:** "we sell it on the outcome" was removed from all 103 drafts (JARVIS ruled it a false pricing claim on 10-19). Don't reintroduce it.
- **Channels:** aec-advisors also has an email queued in os/auctus/sprints/2026-10-19. Note it on the contact as one channel only.
- **Already worked:** garnett-station-partners was called on 09-01 (stage contacted). Note it.

The rest of the week's 75 follow the same path, one day at a time, as Kenneth sends them.
