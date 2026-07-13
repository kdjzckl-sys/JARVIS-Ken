# WOW Brand engine — run log

One line per run. Format: `YYYY-MM-DD | stage | detail | counts`

- 2026-07-08 | build | Engine scaffolded (README, ICP, goal, gate, wow-merge.py). Enterprise offer drafted. | scaffold done
- 2026-07-08 | source | bmw ×3 (automotive/retail/services), NJ/NY metro. 59 verified owners (51 high-confidence), owner+phone+hook each; email thin (~26/58 published), phone+IG is the reach path. Merged → 58 unique (1 phone dup dropped). | 58 sourced
- 2026-07-08 | package | cruise ×3 wrote 58 outreach files (invite email where addr published, IG DM where not, phone-first for 1) + phone-booking script each, built on each owner's real hook. | gate GREEN 57/40 packaged
- 2026-07-08 | ui | Cockpit built: bin/wow-cockpit.js (zero-dep Node) + wow-cockpit.html + wow-cockpit.ps1 launcher. Reads live leads.csv/outreach; work-status (new/contacted/booked/dead) + notes persist to durable worklog.csv (merge replays → survives rebuild) + leads.csv. Round-trip + durability verified. | launch: bin\wow-cockpit.ps1 -> localhost:3037
