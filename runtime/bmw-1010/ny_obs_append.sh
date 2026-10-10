#!/bin/sh
# Append one task-observer observation with computed number + collision check (scratch helper).
L="C:/Users/lionelke/.claude/projects/C--Users-lionelke-Downloads-JARVIS/skill-observations/log.md"
MAX=$(grep -o '### Observation [0-9]*' "$L" | grep -o '[0-9]*' | sort -n | tail -1)
P=$((MAX + 1))
if grep -qE "^### Observation ${P}:" "$L"; then echo "COLLISION on #${P}"; exit 1; fi
BEFORE=$(wc -l < "$L")
cat >> "$L" <<EOF

### Observation ${P}: Form ADV PDF is a full firm dossier for VC-seat leads (phone, officers, sourced headcount)

**Status:** OPEN
**Date:** 2026-10-10
**Session context:** BMW nightly VC+Startups lane, NY slice + VC platform-seat sourcing
**Skill:** New skill candidate: vc-firm-adv-dossier (or an addition to the target/BMW lead-sourcing methodology)
**Type:** open-source
**Phase/Area:** Verification gate - phone, DM corroboration, headcount for investment-adviser firms

**Issue:** The brief named Form ADV Item 1.F only as a phone source. The same IAPD PDF (reports.adviserinfo.sec.gov/reports/ADV/<CRD>/PDF/<CRD>.pdf) also carries Schedule A (named executive officers with titles and start dates = a second independent DM source) and Item 5.A (employee count = a SOURCED headcount, which the gate otherwise fails as unknown for small firms). The IAPD JSON API does not expose the phone or headcount; only the PDF does. No PDF library was installed on the box, so a pure-python FlateDecode + Tj/TJ extractor was written and worked on every ADV tried. Separately, the web search index was thin for fall-dated wire releases; firm Form D (relatedPersons, issuerPhoneNumber, totalAmountSold, signature date) supplied the dated fund-raise signal that press search could not.

**Suggested improvement:** In the lead-sourcing methodology, add an 'investment-adviser dossier' step: for any VC/PE/growth firm, pull the ADV PDF once and read Item 1.F (main line), Item 5.A (headcount), Schedule A (officers); pull the fund's latest Form D/A for a dated capital signal. Ship a stdlib-only PDF text extractor with the skill so the step does not depend on pypdf being installed.

**Principle:** One regulatory filing often answers several gate questions at once; read the whole filing before searching for each fact separately, and prefer stdlib tooling for verification steps that must run on any box.
EOF
AFTER=$(wc -l < "$L")
C=$(grep -cE "^### Observation ${P}:" "$L")
echo "appended #${P} lines ${BEFORE}->${AFTER} count=${C}"
