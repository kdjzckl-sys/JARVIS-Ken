# 2026-10-07: Hult retention venture: co-founders hold the majority, and Brotherhood is rebuilt clean-room, never licensed or assigned

**Status:** active
**Decided by:** the Decision Board (default depth, 1 debate round, plus fresh eyes), ratified by Kenneth 2026-10-07 (see Ratification).
**Convened on:** Kenneth's `/board`, 2026-10-07. Venture brief: `os/forge/hult-campus/README.md` (working name Roll Call; `NAMING.md` recommends **Holdfast**).
**Supersedes:** nothing. No prior decision covers Alt. Ego IP or this venture's equity.
**Deliberation brief:** `JARVIS/wiki/raw/agents/board/2026-10-07-hult-venture-equity-and-brotherhood-ip.md`

## Unresolved (read this first)

1. **Is Alt. Ego's code already in the public domain?** `Alt.-Ego-/LICENSE` has been **The Unlicense** since the initial commit `ccc63db` (2026-04-25). The repo is private, but it has one outside collaborator, `kdjzckl-sys`. If that account belongs to anyone other than Kenneth, a copy has already been received under a public-domain dedication, which is perpetual and irrevocable per unlicense.org. **Settled by:** Kenneth confirming who `kdjzckl-sys` is, then counsel. Until then, every IP statement below is provisional. This is an **Alt. Ego raise blocker**, independent of Hult.
2. **Who does an IP assignment go to before an entity exists?** The board said "CIIAA on day one", but a CIIAA, restricted stock and an 83(b) all need an issuing company. The board also said "form nothing before 12-15". Those two conflict. **Settled by:** counsel on a pre-incorporation IP and confidentiality agreement (assigning to the company on formation), or forming the entity at the first co-founder commitment.
3. **Can recruiting wait until after YC W27 (11-02)?** The Bear seat would do no venture work before 11-02 beyond naming candidates. But a spring pilot needs IRB *approval*, not just a filing, before late January, and approval takes weeks. **Settled by:** asking SHU's IRB office its current turnaround time.
4. **Whether the 2026-27 Hult terms still match.** The board relied on the published T&C: a 10% fully-diluted warrant at the final payment, 2-4 members, at least 51% of equity held by listed eligible members, and "original work of the Participants". The T&C page still showed the 2025 age cutoff.
5. **Seton Hall's IP policy** once a faculty PI is involved. Not checked.

## The call

**D1, equity: proceed with conditions.**
- A 3-person team: Kenneth, an outcome lead (psych/public health/nursing), and a community lead.
- **Kenneth holds below 50%, personally, not through Alt. Ego.** The co-founders operate it. (Capital argues for ≤40%; see the vote.)
- Before any entity exists: **no equity number promised in writing or out loud.** Verbal promises create implied-partnership risk. A signed, non-binding founder memo is fine.
- At formation: restricted stock, 4-year vest, 1-year cliff, repurchase of unvested shares at cost, an 83(b) within 30 days, no acceleration. An IP assignment from every contributor before they write a line.
- The outcome lead earns co-founder status by getting the IRB protocol filed with a faculty PI.
- Hult requires at least 51% to sit with listed eligible members. Anyone paid in equity must be a listed member. Anyone else is paid cash under contract.

**D2, Brotherhood IP: no license, no assignment.**
1. **Replace the Unlicense in `Alt.-Ego-` now**, before anyone new sees the repo. Ford: "'At formation' is too late."
2. **The December activity is not a study.** Off-the-shelf group tools, zero Alt. Ego code, usability and engagement only, no outcome surveys. Outcome data comes only from the IRB-approved spring pilot.
3. **Any software is a clean-room build.** A new repo, written from a mechanics spec by a listed team member who is not Kenneth (the CS seat, if needed) and who has never seen the Alt. Ego code. No Alt. Ego PRDs are passed over.
4. **Fully separate Class A infrastructure**: its own Neon project, credentials and deploy accounts. With no RLS, the connection string is the security boundary.
5. **The fallback (Adversary only), if code is ever wanted:** form Alt. Ego, assign Kenneth's IP to it, replace the Unlicense, then grant a terminable, non-exclusive, field-limited license with a non-exclusive grant-back. Never an assignment. Never perpetual and irrevocable.

**Also for Alt. Ego:** in the YC W27 application, disclose this venture, its relationship to Brotherhood, and Kenneth's time cap on it.

## Vote

| Seat | D1 | D2 | Confidence |
|---|---|---|---|
| Operator (chairman) | Proceed with conditions; Kenneth <50% | Clean-room (moved from Defer on the Unlicense) | MEDIUM / HIGH on order |
| Capital (kenny) | Proceed with conditions; Kenneth ≤40% (moved from 50%) | Clean-room (moved from license) | MEDIUM |
| Bear (berkshire) | Proceed with conditions; Kenneth <50%; no venture work before 11-02 | Clean-room (moved from Defer) | MEDIUM |
| Adversary (ultron) | Proceed with conditions; no equity before 12-15; IP assignment on day one | No code in phase 1; clean-room by a non-Kenneth builder, or terminable license as fallback | HIGH on separation, MEDIUM on route |
| Domain (maybach) | Proceed with conditions; Kenneth <50%, held personally; disclose to YC | Clean-room (moved from license) | MEDIUM-HIGH |

Every D2 move cited the Unlicense, which is new evidence the Adversary surfaced in round 1, so none of the moves is bare agreement. Diversity on this board came from role and isolation only. Every seat ran on Claude (Class A), per `BOARD.md` §3.

## Protected dissent (verbatim)

**Capital (kenny), on license terms, if a license ever happens:** "If a license ever happens, it has to be irrevocable. A license that can be terminated on core tech leaves the co-founders' equity and Hult's warrant close to worthless, and every investor will discount for it."

**Adversary (ultron), opposing it:** "Never assign. Never grant a perpetual, irrevocable license." And: "if a consumer company buys Roll Call, it gets Brotherhood's mechanics for good. Alt. Ego can't get them back."

**Bear (berkshire), the dissent it was assigned (the "do not proceed" case):** "The Hult prize is worth about $56 in expectation (B). YC W27 is due Nov 2 with 4 gaps still open: 0 users, no demo, no deck, no entity (raise brief). The evidence is weak: the best belonging intervention showed +2pp, the peer-mentoring RCT was null, and contracts run $0-30K. An IRB with a faculty PI is needed before January, and whether the SHU campus round runs is unconfirmed. The co-founder hours Roll Call would absorb are better spent recruiting an Alt. Ego co-founder. The raise brief says that moves the odds more than any deck."

**Bear (berkshire), its own condition, adopted by no other seat:** "No Roll Call work before the YC submission on 11-02 beyond naming candidates."

**Domain (maybach):** "Roll Call co-founders don't fix the solo-founder risk. They make it worse by adding a focus question: 'your team is on the other company.'"

**Fresh eyes (ford), on the draft verdict:** "The kill condition also uses AND, so it only fires if both the CIIAA and the IRB fail. It should be OR." (Corrected below.) And: "A December pilot with first-year students is human-subjects activity, and running it before IRB approval (not just filing) contaminates the evidence." (Corrected in D2 step 2.)

## Kill condition

**Kill condition:** By the check date, either (a) no enrolled co-founder has signed the founder memo or (b) no IRB protocol has been submitted with a named SHU faculty PI. If either is missing, the Hult venture is dropped for the 2026-27 cycle.
**Kill check:** 2026-12-15

Companion tripwires (checked by hand, not parsed by the ledger):
- **2026-11-02:** YC W27 not submitted because of time spent on this venture → drop the venture.
- **2027-03-31:** the venture hasn't advanced past the campus round or open application and has no sponsoring-office letter → dissolve while nothing has vested.
- **At every Alt. Ego raise close:** zero commits in `Alt.-Ego-` that came from the venture or its team without a written assignment.

## Rejected, and why

- **Assigning Brotherhood to the venture.** It would cut a piece out of Alt. Ego's three-world product and move up to 46-60% of the value to co-founders and Hult (Capital, round 1). All five seats rejected it.
- **Licensing now, from Kenneth personally.** That would encumber Alt. Ego's chain of title before the entity exists and in the middle of YC diligence. And if the Unlicense is effective, the license transfers nothing exclusive.
- **Forking the Alt. Ego repo.** A fork carries mostly UI, the full PRDs, and patterns unfit for student data: client-settable auth-disable, browser-direct LLM calls, no RLS.
- **Kenneth as majority holder.** A majority makes him the operator, and the Hult EV of about $56 can't justify the hours that would take from Alt. Ego.
- **A perpetual, irrevocable license.** Rejected by the majority; see the protected dissent.
- **Running outcome surveys in December.** That would be human-subjects research before IRB approval.

## Ratification

**Ratified by Kenneth 2026-10-07** (selected "Ratify as staged" when asked in-session). Ratified as staged: Kenneth below 50%, held personally; no equity number before an entity exists; a clean-room build by a non-Kenneth listed member; no license or assignment of Alt. Ego code. Capital's ≤40% dissent was offered as an option and not taken. The kill check 2026-12-15 stands.

Unresolved #1 was answered the same day, after the board ran. `kdjzckl-sys` is Kenneth's own GitHub account (repo owner/admin, same email as all 94 commits). The repo is private with 0 forks, and alt-ego.org/LICENSE returns 404. So the Unlicense was never distributed. Kenneth approved replacing it with a proprietary notice, applied in `Alt.-Ego-` the same session. Counsel still reviews it at formation.

Name confirmed by Kenneth: **Holdfast** (replaces the working name "Roll Call"; see `os/forge/hult-campus/NAMING.md`).
