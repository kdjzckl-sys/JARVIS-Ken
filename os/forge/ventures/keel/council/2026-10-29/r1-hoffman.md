# Hoffman lens — round 1

**Restatement:** Keel is a prosumer web app ($20–50/user/mo) that reads a founder's mail and calendar overnight and pushes a morning queue of drafted replies, calendar moves and nudges to approve, hold or kill, for founders and solo execs who juggle several roles with no human EA.

Lens function: distribution and scale. Framework drawn from *Blitzscaling* (Hoffman and Yeh, 2018), which names four growth factors (market size, distribution, gross margin, network effects) and two growth limiters (no product/market fit, operations that can't scale), and from the recurring *Masters of Scale* theme that you design distribution before launch rather than discover it afterward. Paraphrased throughout. No quotes.

## Through this lens

**1. What channel gets the first 100 users, and has Kenneth shown he can work it?** None is named. PITCH.md defines the channel only by what it isn't ("standalone, not an Auctus install"), and the only distribution artifact is a carousel caption ("DM me 'keel'") that was never posted (FACTS §5, R15). Every channel on Kenneth's record has produced zero conversions: Auctus calls 53 connects and 0 booked, 7 cold emails with 5 bounced and 0 replies, free call slots with 0 bookings, an Instagram with 25 followers, WARRANT/MUSTER founder-account posts with 0 rows and 0 impressions, S&T cold email 0/66, and Keel v1 at 0 of 12 (FACTS §5). The one channel that has worked at all, LinkedIn-opened at 89/213, produced recruiting conversations, not buyers. The pitch doesn't say what will be different this time.

**2. Does the product spread itself, or does every user cost a sale?** Every user costs a sale. Keel is single-player: one founder's queue doesn't get better when another founder joins, so the *Blitzscaling* network-effect moat doesn't apply. The prototype also leaves out the cheaper mechanism, embedded virality. Every approved item "Sends this from rae@lumen.example," and the booking link sits on the user's own domain (`cal.lumen.example/sam`), so nothing branded as Keel ever reaches a recipient. The promise of a trusted assistant you approve works against a "drafted by Keel" footer on investor mail anyway. The competitors do have spread mechanisms. Per Growth Unhinged and Indie Hackers (search summary, pages not fetched), Fyxer got its first $1M from the founder DMing users to post on LinkedIn, used a $50 referral credit to turn each user into a distribution node inside their company, and now buys about half its new growth through performance marketing. Cora launched to Every's paid subscriber base with a waitlist of more than 10,000 (every.to). Google CC, Copilot in Outlook and ChatGPT Pulse reach users through products they already pay for (FACTS §1b).

**3. What's the gross margin at scale, and can it fund paid distribution if organic stalls?** Unknown. The burden is on the pitch, and the only number in the record points the wrong way. The one measured cost-to-serve is JARVIS at about $1,970/mo for one user, the $5–15 target is `UNSOURCED` (FACTS §2c), and Fyxer's realized revenue is about $7.9/user/mo against a $30–50 list price (FACTS §1a). On top of that comes an annual CASA assessment for send scopes, with the tier and cost unconfirmed (FACTS §2c). With realized revenue possibly under $10 and cost unmeasured, no cost per acquired user can be underwritten, so buying growth is not an available fallback.

**4. Is the market winner-take-most, and is speed possible on Kenneth's hours?** At the platform layer it looks winner-take-most: Google, Microsoft and OpenAI are building the morning push brief into products with installed bases, and Fyxer ($40M+), Motion ($60M) and Instinct ($350M total, single-source) are funded to move fast (FACTS §1a, §1b, §4). *Blitzscaling*'s rule is that in such a market speed beats efficiency. Kenneth has about 3.5 h/day available against plans asking 5.5–7, his Keel hours are `UNKNOWN`, Keel isn't named in compass, and Alt. Ego application deadlines fall this week (FACTS §5). So the speed the market demands isn't available to him. The pitch also dropped the one hedge against a winner-take-most horizontal market, R4's vertical claim that "horizontal assistants compete with free" (FACTS §7).

**5. What breaks first at 10x the users?** Cost and quality first, then Kenneth's hours. Drafting decisions means an LLM reads every user's overnight mail (the prototype shows "214 new emails and three calendars"), so cost scales per user from a measured $1,970/mo baseline. A 13.7% call error rate at 10x volume turns into trust incidents like Instinct's unchecked send (FACTS §2c, §4). Operations already scale with Kenneth's hours: his own one-user precursor shows 22 loops needing attention, 17 of them failed, and 356 inbox items unrouted (FACTS §5). That matches the instant-PASS pattern of operations that scale linearly with the founder's time.

## The deciding reason

Keel has no distribution. The pitch names no channel for the first 100 users, and every channel on Kenneth's record has converted at zero, with no stated reason this one would be different. The product has no network effect and no embedded virality, because drafts go out under the user's own name and nothing Keel-branded reaches a recipient. The margin needed to buy growth is unmeasured, against a measured cost of $1,970 per user per month. Meanwhile the competitors already own distribution: Every's subscriber base, Fyxer's referral and paid engine, and the platforms' installed seats. Three of this seat's four instant-PASS patterns apply.

```vote
{
  "seat": "hoffman",
  "round": 1,
  "restatement": "Keel is a prosumer web app ($20-50/user/mo) that reads a founder's mail and calendar overnight and pushes a morning queue of drafted replies, calendar moves and nudges to approve, hold or kill, for founders and solo execs who juggle several roles with no human EA.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "PITCH.md: the channel is defined only as 'standalone, not an Auctus install'; no acquisition channel is named",
    "FACTS.md §5: Auctus outbound 53 connects / 0 booked; 7 cold emails, 5 hard-bounced, 0 replies; free call slots 0 bookings; Auctus IG 25 followers",
    "FACTS.md §5: WARRANT/MUSTER founder-account posts.csv has no rows, 0 impressions, 0 signups; Keel carousel 'DM me keel' written 10-23, never posted",
    "FACTS.md §5: S&T cold email 0/66; LinkedIn-opened 89/213 produced recruiting conversations, not buyers; Keel v1 0 of 12",
    "FACTS.md §2c: JARVIS cost-to-serve about $1,970/mo for one user; the $5-15 sellable target is UNSOURCED",
    "FACTS.md §1a: Fyxer realized about $7.9/user/mo against a $30-50 list",
    "FACTS.md §1b: Google CC, Copilot in Outlook and ChatGPT Pulse ship the push brief inside products users already hold",
    "FACTS.md §5: about 3.5 h/day available vs plans asking 5.5-7; Keel hours UNKNOWN; Keel not named in compass",
    "prototype: every approved item 'Sends this from rae@lumen.example'; booking link on the user's own domain; no Keel-branded surface reaches a recipient",
    "https://www.growthunhinged.com/p/fyxer-ai-growth (search summary): Fyxer's first $1M from founder DMs asking users to post on LinkedIn; about half of new growth now from performance marketing",
    "https://indiehackers.com/post/how-fyxer-ai-went-from-0-to-17m-arr-in-12-months-and-what-you-can-learn-bb61b343f7 (search summary): $50 referral credit made each user a distribution node inside their org",
    "https://every.to/p/the-every-bundle-now-includes-cora: Cora distributed through Every's paid subscriber base, waitlist above 10,000"
  ],
  "falsifier": "One named channel run by Kenneth producing measured pull from founders outside his circle: at least 25 waitlist signups from founders or solo execs with no EA and at least 3 paid pre-orders at $20 or more, on 10 hours or less of his time; or evidence of a spread mechanism, such as recipients of Keel-drafted mail asking for the tool.",
  "kill_condition": "By 2026-11-28 (the existing kill-check date), fewer than 25 founder/solo-exec waitlist signups from a single named channel, or zero paid pre-orders, means Keel is dead as a standalone venture.",
  "test": "14 days, a 10-hour cap, $0. Post a 45-second screen recording of the approve/hold/kill queue three times from Kenneth's LinkedIn and X, and send 40 personal DMs to founders he can reach, each linking a waitlist page with a $20 first-month pre-order. Log every post, DM, signup and payment. Pass: at least 25 signups from founders/solo execs with no EA, at least 3 paid pre-orders, and 2.5 or more signups per hour of Kenneth's time, measured, not projected.",
  "changed": false,
  "new_evidence": ""
}
```
