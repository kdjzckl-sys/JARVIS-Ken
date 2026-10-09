# Holdfast pilot protocol (draft v0, 2026-10-07)

Owner once the team exists: the outcome lead. Until then this is a draft for that person
to rewrite, not a protocol to run. Nothing here has been approved by an IRB or a
university office.

## Two pilots, two jobs

| | Fall micro-pilot | Spring pilot |
|---|---|---|
| When | Dec 2026, 4 weeks | Spring term 2027, weeks 1-8 |
| n | ~30 first-years, 5-6 pods | ~120 first-years, randomized 60 pods / 60 waitlist |
| Job | Does anyone show up twice? Usability, check-in attendance, commitment proof rate | The impact claim: loneliness, wellbeing, re-enrollment |
| Claim allowed | "X of Y students attended 3 of 4 check-ins" | Effect sizes with confidence intervals |

## Design (spring)

- **Population:** first-year undergraduates at the sponsoring university, opt-in.
  Oversample first-generation students if the office can recruit through its own lists.
- **Arms:** randomized at the student level, before pod matching. Waitlist control gets
  pods in week 9, so nobody is denied the program, only delayed. That's the standard
  ethical answer to "why did you withhold help".
- **Intervention:** pods of 4-6, weekly commitments with podmate proof, Sunday
  20-minute check-in, peer leader per 3-4 pods, quiet flag at 2 missed check-ins or
  7 days silent.
- **Measures, week 0 and week 8:**
  - UCLA Loneliness Scale, 3-item (Hughes et al. 2004)
  - Warwick-Edinburgh Mental Wellbeing Scale, short form (SWEMWBS, 7 items)
  - Sense of belonging (a validated campus-belonging scale; outcome lead picks)
  - Intent to re-enroll next fall (single item, self-report)
- **Behavioral (intervention arm only):** commitments set/proven, check-in attendance,
  quiet flags raised and resolved.
- **Hard outcome:** fall 2027 re-enrollment. Comes from the university only under a
  written data agreement (FERPA). Without one, self-report at a September follow-up.

## Power (what n~120 can and cannot show)

Two arms, alpha 0.05 two-sided, power 0.80:

- **Continuous outcomes (loneliness, wellbeing):** 60 per arm detects d = 0.51.
  Adjusting for the week-0 score (ANCOVA, assuming pre/post r = 0.5) brings that to
  about d = 0.44. With 20% attrition (48 per arm): d = 0.57, or about 0.49 with the
  adjustment. Belonging interventions in the literature mostly land below that, so a
  null at this size is likely and must not be spun as "no effect".
- **Re-enrollment (binary):** going from 80% to 90% retention needs about 200 per arm;
  +5 points from SHU's 81.45% needs about 850 per arm (the bugatti brief says 421; my
  recalculation with the same formula gives about 846 per arm, so it looks halved).
  At 60 per arm the retention number is **descriptive only**. Pitch it as "pod members
  re-enrolled at X% vs Y%", with the interval, and say it isn't powered.

The honest Hult claim at n~120 is: engagement is real, loneliness moved by d with a
CI, and early re-enrollment looks like X with a wide interval. That is more than any
consumer wellbeing finalist has shown, and the judges score the method as well as the
number.

## Approvals and data (Class A)

- **IRB:** if results will be presented as research (a Hult pitch arguably counts),
  go through the university IRB, likely exempt or expedited for minimal-risk surveys.
  At Seton Hall an undergraduate cannot be principal investigator: a **faculty PI is required**.
  Alternatively, run it as the sponsoring office's own program evaluation, with the
  team receiving de-identified aggregates. The outcome lead decides with the IRB office.
- **Consent:** written, revocable, separate consent for the advisor escalation.
- **Crisis protocol:** a wellbeing survey of first-years will surface someone in
  crisis. Before launch, a written handoff to the counseling center, with peer leaders
  trained on it. No launch without this.
- **Storage:** student identities and survey responses stay on Anthropic-lane/own
  infrastructure only (Class A, CLAUDE.md §8). No third-party LLM sees a response.
  Analysis runs on de-identified exports.
- **Retention data:** registrar data only under a FERPA-compliant agreement with the
  university as data owner.
