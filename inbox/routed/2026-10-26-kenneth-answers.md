# Kenneth's answers, Mon 10-26: every seat reads this

Kenneth answered the "needs Kenneth" list (`Desktop/NEEDS-KENNETH-2026-10-26.md`). His words are quoted. Take your section, act on it, and ignore the rest.

> "I apply to TD and MS, I need to do SIG, Warrant, I will post the reel. Goal Watch what is ideal, Auctus owns which sie, i want to act fro, jarvis link, which 3 coverage dun emils. I want you to be able to send emails by yourself they can't be ai and not-personalized, the reels I want you to post only once we find a template that works for us, Jeff's title is Chief revenue officer you can search it up room: trading room, no anthropic key bring up the resend and calendy that i need to create"

## OUTCRY
- **TD Securities and Morgan Stanley Early Insights: Kenneth APPLIED.** Record both as applied in the role files and the CRM. Don't regenerate their packets.
- **SIG Predictions Cup (closes 11-04): Kenneth will do it.** Make sure the packet is final and put it in front of him by Fri 10-30.
- **New decision: `decisions/2026-10-26-st-outreach-auto-send.md`.** S&T emails may auto-send if they pass human_voice + /slop and carry a recipient-specific hook. Verified addresses only, Gmail at most 10/day for 14 days, Ultron audit first. You own the lane: work out with ANVIL what the gate needs (the "no reused hook" check is new), and keep the manual send pack running until the audit lands.
- **Coverage claims:** JARVIS showed Kenneth the 3 held emails (Gabe Russell / Roberts & Ryan "covered 10 names", Joe Gomes / Noble "cover a sector", Matthew Burns / Hamlin "5-name allocation"). His confirmation is still pending, so keep them held.
- **Nasdaq event facts, now settled:** Jeff Thomas's title is **Executive Vice President, Chief Revenue Officer and Global Head of Listings, Nasdaq** (Nasdaq's own bio, nasdaq.com/about/our-people/jeff-thomas; Kenneth said "Chief Revenue Officer"). On the posters, use "Chief Revenue Officer, Nasdaq" where space is short. **Room: the trading room.** Rebuild v2 and the v3 batches with both.

## TORQUE
- **Site ownership:** Kenneth asked "Auctus owns which site". JARVIS answered: auctussystemsops.com (repo `Downloads/Auctus Website New`), with Auctus owning it and forge shipping it. Waiting on his yes before the manifest edit. Don't edit it yourself.
- **New decision: `decisions/2026-10-26-reels-autopost-after-proven-template.md`.** Auctus reels may auto-post only after a template is proven: 3 hand posts that each beat the median, best saves+shares per 1k, and Kenneth names it. Until then Kenneth posts. Track the numbers per template so you can propose a candidate.
- **Calendly:** Kenneth is creating the new token now. It goes in the User-scope env var `CALENDLY_TOKEN`, which the calendly MCP reads. Once it's set, verify the free-call event's questions through the API.

## PRISM
- **Kenneth will post the ep24 intro reel himself.** Have ep41 staged for the next day.
- **No Anthropic key.** The AI-read eval stays off. Don't ask again this week; if there's a $0 path to the accuracy problem, propose it.
- **Same reels decision as TORQUE** applies to @altdotego. Track the numbers per template from ep24 onward.
- **Resend:** Kenneth is creating the Resend account, key and domain now. It needs `RESEND_API_KEY` + `AUTH_MAIL_FROM` on the Render backend env, plus the DNS records on alt-ego.org. Write him the exact 3-step paste list for when he has the key, and send it through Ultron, since it turns on email sign-in.

## ANVIL
- **JARVIS link: Kenneth wants to ACT from it, not just look.** That rules out the read-only snapshot option. Recommend the single path (tunnel + login, or Vercel relay) and take it to Ultron. Nothing goes public before the audit.
- **Goal-watch:** Kenneth asked "what is ideal". JARVIS recommended $20/day and is waiting on his yes. Install only after he says it.
- **WARRANT carousel: Kenneth will post it** before the 10-28 read. Be ready to read the comments and DMs on 10-28.
- **Build for OUTCRY:** the S&T auto-send path in `decisions/2026-10-26-st-outreach-auto-send.md` (the Gmail send path, the no-reused-hook check, the 10/day cap and the ledger), then the Ultron audit.
