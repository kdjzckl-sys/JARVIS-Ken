# Monday 10-19: Kenneth's runbook (one page, in order)

Built by PRISM, 2026-10-18, from the CMO plan, the Advisory memo and founder script 01. Everything below is ready to run. You send and post every item by hand, and nothing goes out automatically.

**The bar to beat:** last 7 days = **16 landings, 2 CTA clicks, 0 intake starts, 1 complete** (`os/altego/dashboard/2026-10-17-baseline.json`).

---

## 1. Push the landing (2 min, first thing)

From `Downloads/altego-wt/landing`:

```
git push origin feat/landing-simple:beta/friends-2026-10-05
```

This fast-forwards from `ef44b13`, checked 10-17. It ships landing v2 plus the entry fix: no "About 10 minutes" anywhere.

**Live check, about 5 min after the push:**

```
curl -s https://www.alt-ego.org/app | grep -c "About 10 minutes"     # expect 0
curl -s https://www.alt-ego.org/ | grep -c "Start free"               # expect 1 or more
```

If the old text is still live, go to Render → altego-backend → **Manual Deploy → Deploy latest commit**. Root files only auto-deploy sometimes (MEMORY 10-04 vs 10-15). Tell PRISM once it's live, and PRISM re-snapshots the funnel before any texts go out.

## 2. Texts to 15 people who aren't close friends (30-45 min, before noon)

This is the Bear's test. It tells us whether strangers will do this at all.

Same message to each person, with your result filled in. Never write "10" minutes. Leave the time out, or say "about 25" until you've timed it.

> yo I finally got my app to a point where you can actually use it. it's a personality test, gives you your type and your shadow, the trait you don't want to hear. mine said [TYPE], shadow [SHADOW], which is annoyingly accurate. take it and tell me if yours is wrong www.alt-ego.org/?via=kenneth-ep110

**Log it** in `areas/alt-ego/beta-launch/tracker.md`: today's date, invited = 15. It's the first real row the tracker has had.

**Wednesday read:**
- **Kill signal:** fewer than 4 of 15 start, or fewer than 2 finish. That means the problem is the product or the hook, not traffic.
- **Go signal:** above that, wave 2 goes Thursday, plus group chats (copy B in `cmo-plan.md`, tag `kenneth-ep120`).

## 3. Call 5 of the 6 people who finished (10 min each)

This closes the playbook's Idea-stage gap and gives us deck slides 2 and 6 and the reel hooks. Ask these in order. Don't explain the product first, and don't defend it when they criticize it.

1. "How would you feel if you could no longer use Alt. Ego?" Get one of: **very disappointed / somewhat disappointed / not disappointed** (the Sean Ellis question; over 40% "very" is the PMF signal).
2. "Tell me about the last time you wanted to know something like this about yourself. What did you actually do?"
3. "Walk me through when you took it. Where were you, and was there a point you almost stopped?"
4. "What did your card get right? What did it get wrong?"
5. "Did you show it to anyone? Who, and what did they say?"
6. "Who are the 2 people you'd most want to compare yours with?" Text them yourself with tag `kenneth-ep130`.

**Write their words down, not your summary**, in `os/altego/csuite/interviews/2026-10-19.md`. Their exact phrasing becomes the first frame of the next reels. Names stay local (Class A).

## 4. Founding-creator email to Personality Hacker (5 min)

This is the $0 offer only. The Advisory Board held paid creators until the warm channels are measured, around 10-29. The address is published at personalityhacker.com/contact. Watch one of their recent videos first and write the first line about it.

> **To:** joel.and.antonia@personalityhacker.com
> **Subject:** a personality test I built, and a founding spot for you
>
> Hi Joel and Antonia,
>
> [ONE LINE about a specific recent video of yours, in your own words.]
>
> I'm Kenneth, a freshman at Seton Hall studying math finance. I built Alt. Ego myself over the past year. It's a free personality test: you get your type, your shadow (the trait you'd rather not hear about), and a card at the end you can share. It's at www.alt-ego.org.
>
> Your audience already thinks hard about type, so you were the first people I wanted to ask. I'm offering a founding creator spot: you and your audience get in first, and I'll build one feature around your feedback. You'd get your own link, and I'll send you the exact numbers it drives.
>
> Even if that's not a fit, I'd take your honest read on whether it gets your type right.
>
> Kenneth Lionel
> Founder, Alt. Ego
> www.alt-ego.org

Their link when they say yes: `www.alt-ego.org/?via=kenneth-ep201`.

## 5. Film and post founder script 01 on your personal IG (30 min, evening)

Script: `os/altego/brand-books-lab/scripts/01-took-my-own-test.md`. It's 35-40s, your face, a 3s screen recording of your real card, and original audio.

**Fill before shooting:**
- your archetype
- your Shadow line, word for word
- one real moment you acted like it
- an honest "does it fit"

**Post it:**
- Bio link: `www.alt-ego.org/?via=kenneth-ep1`
- Caption: "Built it. Took it. The Shadow part stung. What did yours say?"

Also a Story: a screenshot of your card, with a link sticker to `www.alt-ego.org/?via=kenneth-ep101`.

## 6. @altdotego ep1 (10 min, 12:00 ET). Optional, measurement only.

The board cut @altdotego to 3 test posts (ep1-ep3). Post `2026-10-08b-which-one/which-one_1080x1920.mp4` with bio `?via=altdotego-ep1`, then run:

```
/posted altego --draft os/altego/marketing/2026-10-16-reel-stress-test/captions/d01-which-one.md --platform instagram --via altdotego-ep1
```

---

## Still open (only you can answer)

- **speedrun leave of absence: GO or NO-GO.** The residency is Feb-Apr 2027 in SF. Decide it before submitting.
- **Age floor: 16 or 18+.** This sets the App Store rating and the privacy policy.
- **The Taste Director's dissent:** does the four-screen design pass (start, intake question, reveal, Origin Card) go to ANVIL ahead of account deletion?
