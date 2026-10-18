# Cruise batch 2026-10-15: workspace warmup batch (9 first touches)

First batch for the new sender, under decisions/2026-10-15-auctus-sender-workspace-warmup.md (cap 10/day, weekdays, ramp review 2026-10-29). Draft only. cruise wrote `outbox.json` and nothing else; no gate authorize, no transport, nothing sent. The runner adds the postal address and opt-out footer.

**human_voice.py:** 9/9 pass (four bodies trimmed 1 to 3 words to get under 120; nothing padded or disguised).
**Gate pre-check (read-only, imported functions, no authorize):** all 9 addresses resolve to their own lead in deals.json, 0 suppressed, 0 in audit.jsonl CLICKING/SENT/UNCONFIRMED, 0 replied, 0 placeholder patterns, 0 role inboxes.

**Still blocking the send (from the decision file, not cruise's to fix):** `physical_address` is null in gate.config.json, the `kenneth-auctus` profile is not signed in, and the DMARC record is missing.

## How the 9 were picked

dyno routed 0 leads today (routing-2026-10-15-0641), so the pool is the cruise-cleared leads already drafted in the 09-28, 09-29, 10-01, 10-06 and 10-13 outboxes, none of which has ever sent (audit.jsonl holds no send records). Each lead was re-checked today: it's still at stage sourced or contacted, the address equals deals.json `channels.email` exactly, and the first-party provenance is written in the lead's notes or the dyno record. The warmup filter added three rules:

1. **Business-domain mailboxes only.** Complaints from consumer Gmail, Yahoo and AOL recipients feed straight into the provider spam-rate metrics that a new domain is judged on.
2. **No lead also staged on another channel.** dyno flagged Chelsea as "pick one opener"; Chelsea and Fleetwood both have apex drafts.
3. **No hook that tells a stranger their building is out of compliance.**

All 9 are NJ or NY: Oakhurst, Woodbridge, Rochelle Park, New Rochelle x2, NYC x3 (CSG's Fallon sits in Middletown NJ) and Garden City. Each body was rewritten fresh from the lead's own notes. These are not the old drafts with new dates.

**Slots** are Friday 10-23 and Saturday 10-24 only. They are not checked against Kenneth's calendar: the calendar connector is not his account. Sat 10-17 was the earliest allowed, but it was skipped on purpose because the three blockers above make the send date unknown. 10-23 and 10-24 stay valid if the batch goes out any weekday through Thu 10-22. If it hasn't sent by then, re-date before running. The finance and PE recipients (Stone Goff, CSG, Cornell Pace) got two Friday options, because a Saturday ask reads oddly to that audience.

**Note for the runner:** these 9 leads also appear in older outboxes on disk (2026-09-28 and 2026-10-13) with stale October 5 to 9 and 20 to 22 slots. Run only this batch's outbox. The audit dedupe would block a double send after one goes out, but it would not stop a stale-dated version going first.

Angles (template tags): ordinance-trigger x3, own-workflow, merger-integration, post-close-integration, new-service-line, deal-velocity, regulatory-change.

## The 9

| # | Lead | Person | To | Angle | Hook (source: deals.json notes) |
|---|---|---|---|---|---|
| 1 | Silvera Realty Co. | Esther Silvera, CEO / Broker of Record | esther@silverarealtyco.com | ordinance-trigger | Eatontown Ord. 17-2026 (08-26) CO rewrite, Long Branch O-16-26 (07-22); her community pages cover both |
| 2 | Partners Realty Group | Dan Lombardi, Broker/Owner | danl@njhomepartners.com | ordinance-trigger | South Amboy Ord. 2026-10 (06-17) lead inspection at every turnover, names the agent |
| 3 | Botwinick & Company | Steven Botwinick, Partner | SteveB@Botwinick.com | merger-integration | Abrams & McKeever merger plus Boca Raton office; 9/1 voicemail is logged |
| 4 | Cornell Pace Inc. | Celeste Vasquez, SVP Operations | cvasquez@cornellpace.com | own-workflow | Her own bio: voluntary lead testing of vacant units; ZIP 10801 under the NYS registry; runs Yardi |
| 5 | Librett Real Estate Group | Steve Librett, Founder & President | Steve@Librett.com | ordinance-trigger | About 3,000 units; HQ ZIP 10801 under the NYS lead rental registry |
| 6 | Stone-Goff Partners | Dave DeFelice, Principal, Portfolio Ops | dave@stonegoff.com | post-close-integration | Promoted to Principal in January; 5Q platform plus One11 add-on in May; 8/28 voicemail is logged |
| 7 | CSG Partners | Patrick Fallon, COO | pfallon@csgpartners.com | new-service-line | Post-transaction ESOP services launched in April; Suckow named |
| 8 | MidCap Advisors | Douglas Hendrickson, Co-Founding Partner | douglas.hendrickson@midcapadvisors.com | deal-velocity | Three 2026 sell-side closings; 28-person team with no ops seat; 8/28 call logged |
| 9 | Abstracts, Inc. | Sal Turano, President & founder | sturano@abstractsinc.com | regulatory-change | Three FinCEN posts on its own site (03-20, 05-15, 05-22); NYSLTA exec committee; founded 1984 |

The full subjects and bodies are in `outbox.json`.

## Excluded from the pool (one line each)

- jamie-pavlis-real-estate-inc: AOL mailbox, a consumer provider, so it's held for after warmup.
- amodio-real-estate-and-properties-llc: Gmail mailbox, consumer provider. Fit 32.
- shaw-properties: Gmail mailbox, consumer provider.
- joncar-realty-inc: Yahoo mailbox, consumer provider.
- katora-realty: no first-party source for the email is documented in its notes or the dyno record.
- oneill-logistics: no first-party source for `sreilly@` is documented. It's first-initial plus last name, which could be a pattern.
- chelsea-financial-services: apex draft staged 09-29. dyno said to pick one opener, not both channels.
- fleetwood-realty: apex draft staged 09-29, the same dual-channel risk.
- gumley-haft, matthew-adam-properties: the hook tells a stranger their building lapsed on HPD, which carries high complaint risk during warmup. Fit 36.
- benson-thomson, newbrook, eidman, puharic: deals.json holds annotated patterns ("(first@)", "(first initial + last)"), so the gate would deny for no provenance, and they aren't verified anyway.
