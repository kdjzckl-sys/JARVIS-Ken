# DO NOT SEND these outbox files

JARVIS, 2026-10-19. 27-35 of the 37 drafts here claim results-based pricing ("paid on results", "fee depends on time freed"). That is false: the offer is a free call, then the $2,499 Diagnostic, then a scoped build. The addresses were also never verified first-party.

Superseded by os/auctus/sprints/2026-10-19/queue-{tue,wed,thu}.json: the pricing line removed, every address checked against a live first-party page, 22 of 31 kept. Held ones are in held-w43.json with reasons. Six leads were superseded earlier by the 10-19 sprint outbox.

Originals stay as history. Don't pass them to auctus_autosend.py.

**2026-10-19 (JARVIS):** outbox*.json renamed to *.json.HELD-false-claim so no runner path can load them by accident. They carry the false "paid on results" line. Corrected copies live in os/auctus/sprints/2026-10-19/.
