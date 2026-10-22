# Auctus sales process: first touch to paid client

TORQUE, 2026-10-21. One page and one path. Every step names the file or tool it runs on and who presses the button. Nothing sends unless Kenneth sends it. The one exception is email, which goes out only when Kenneth runs `--live`.

## The path

| # | Stage (deals.json) | What happens | Runs on | Whose verb |
|---|---|---|---|---|
| 1 | sourced | bmw finds the decision-maker and a direct phone. bosch adds a verified email or LinkedIn. | bmw / bosch, `bin/enrich/gaps.py` | agents |
| 2 | sourced -> verified | dyno checks ICP fit, deliverability, identity match and DNC, and routes each lead per channel. Anything unverified goes nowhere. | dyno, `areas/auctus/dyno/prior_touch.py` | agents |
| 3 | contacted | First touch. **Phone** (dial sheet), **email** (cruise outbox -> send gate, 10/day cap), **LinkedIn** (apex drafts, ~25 invites a day sent by hand). | `areas/auctus/lambo/warm-250/thu-call-block.md`, `bin/outbound/auctus_autosend.py`, `areas/auctus/apex/` | **Kenneth** dials and sends LinkedIn. Email goes out on his `--live` run |
| 4 | contacted | Follow-up. Email touch 2 three business days after touch 1 (gate enforced). LinkedIn DM after the invite is accepted. A personalized Loom only after an acceptance or a reply. SMS only with logged consent. | cruise / apex / spark drafts | **Kenneth** |
| 5 | replied | lambo claims every reply and all channel agents go quiet. Reply drafted within 60 minutes. | lambo, `/front-door` | **Kenneth** sends |
| 6 | meeting (booked) | Book the free 20-minute call. Always offer two named slots ("Friday 2:00 or Saturday 11:00"). Never say "let me know when works." Score them on the 3 qualification questions (below) on the phone or through Calendly's required questions. | Calendly, `bin/auctus/qualify.py` | **Kenneth** |
| 7 | meeting (held) | Run the free call: frame, then their workflow in numbers, then whether it's worth fixing, then the ask. End on a dated Diagnostic kickoff or an honest "not a fit." | `os/auctus/inbound/market/free-call-script.md` | **Kenneth** |
| 8 | proposal | Diagnostic SOW, $2,499. The first three clients pay $1,250. Send it the same day. | `os/auctus/inbound/show-rate/2026-10-12-precall-page-and-first-24h.md` (SOW fill sheet) | **Kenneth** |
| 9 | won (paid) | Collect payment through the Stripe LIVE portal. Kick off within 48 hours. Log `--held yes` and `bought`. | `portal.auctussystemsops.com`, `os/auctus/inbound/inbound.py` | **Kenneth** |
| 10 | build / retainer | The Diagnostic scopes the build, then implementation plus a monthly run fee. | portal SOW template | **Kenneth** |

**Logging rule.** Every dial, send, accept, reply, booking and held call gets a row in `areas/auctus/lambo/log.csv` on the same day. Today the log holds 1 call event in 1,429 rows and zero LinkedIn invite rows. Until that changes, nothing can say which channel works.

## Qualification (score 0-6, from `bin/auctus/qualify.py`)

1. **Business.** A named operating business (2), vague (1), or not a buyer: a student, job seeker, AI agency or freelancer (0).
2. **Size.** Headcount in the 2-50 band (2), at the edges (1), solo or enterprise (0).
3. **Workflow.** They can name one repeated workflow and roughly how often it runs (2), vague pain (1), none (0).

5-6 = confirm the call and ask one prep question. 3-4 = confirm the call and ask one qualifying question. 0-2 = a polite no plus the newsletter. **A booking that scores 0-2 does not count toward the 10.**

## Known gaps in this path (as of 2026-10-21)

- **Calendly.** The live link is `strategy-call`, titled "Consulting Appointment." The free 20-minute event with 3 required questions has **not been created**, and the API token returns 401, so I can't see bookings. Kenneth's fix takes 10 minutes: create the event, add the 3 questions, regenerate the token.
- **Replies.** `auctus_autosend.py replies` reads the inbox, and it hasn't run since the 10-20 sends. Run it every morning before calling.
- **Call script.** `free-call-script.md` is written for real-estate and title firms ("files", "close"). For HVAC and P&C prospects, swap "file" for "job" or "policy" when you say it out loud.
