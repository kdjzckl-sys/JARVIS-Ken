# Second draft brief (2026-11-20)

**Kenneth:** "pretend to be the icp of every playbook read it & grade it, use the council so there is no bias and after that ... do a second draft and do extended research ... make the playbook Auctus theme or branded".

**Where the first draft stands.** Twenty-one isolated reader seats graded the 7 playbooks; the tally is in `VERDICT.md`, with the raw seats in `<slug>__A|B|C.json`.
- Every playbook scored a median 5-6 out of 10.
- Book the call: **0 yes, 14 maybe, 7 no.**
- `pull_to_call` was the weakest score in every edition (3-5).
- Every seat found industry details that were wrong.
- The branding is handled in the renderer. Don't style anything; just write.

## Your job

Rewrite your edition as a second draft that a reader in that industry would rate 8+ and act on.

1. **Read the evidence.**
   - Your seats' JSON files: `os/auctus/playbook/council/2026-11-20/<source-slug>__*.json`.
   - Your section of `VERDICT.md`.
   - The first draft.
   - `os/auctus/playbook/EDITION-SPEC.md`: format, callout labels and hard rules. All still binding.
   - For format reference on new editions: the sector evidence file named in your prompt.
2. **Research deeply on the web.**
   - Use WebSearch with `mode: "extended"`, then WebFetch the primary sources.
   - Verify every industry fact the seats corrected, and find what they said was missing. For example: NJ attorney review, ALTA Best Practices Pillar 3 (public framework), Form ADV Part 2A Item 5 and Form CRS, Intapp, the Yardi/RealPage/Entrata market, CSR booking-rate benchmarks, distributor contract pricing.
   - Primary sources only for rules and numbers. A vendor's number is labelled as the vendor's claim.
   - Don't retry a 403 or 429 with another client.
   - If a seat's correction is right, fix it. If you can't verify it, don't assert it either way.
3. **Fix what every seat flagged.** Work through all 15 top fixes and every "wrong for my industry" item. Take a fix you reject only with a reason, and say so in your report.
4. **Apply these changes, which hold for every edition:**
   - **A. Pull to the call.**
     - Just before Sources, write a section titled "The free 20-minute call: what you get". It covers:
       - what to send before the call (optional: your office or location list);
       - what we do before it (we read your public Google reviews and sort them into the four leaks);
       - what you leave with (your top leak, its rough monthly cost on your numbers, and a straight answer on whether to fix it yourself or with help).
     - No price: the fee is fixed by size, quoted on the call, and credited to the build.
     - Put one short sentence pointing to it at the end of the short version and at the end of the scorecard.
   - **B. Who wrote this.** One line near the top: "Written by Kenneth Lionel, founder of Auctus Systems & Ops in Hoboken, NJ. Auctus builds the automations in this playbook." Claim no clients, no years of experience and no results.
   - **C. How we handle your data**, as a short `**Rule of thumb.**` callout or a short section. It says:
     - an NDA before any access;
     - read-only exports, never logins we keep;
     - client data is processed only with Anthropic's Claude under its commercial terms, which don't train on customer data, so verify that wording at anthropic.com before you write it;
     - deleted at the end of the engagement on request.
     - Industry add-ons: HIPAA BAA before any PHI, Reg S-P service-provider terms for advisers, the FTC Safeguards Rule and ALTA Pillar 3 vendor terms for title, client confidentiality for law and CPA firms.
   - **D. "What your system already does, and where it stops."** One line per leak. Most CRMs and PMS tools already alert and auto-text, so the fix is to audit what is configured and who acts on it, not to "turn on a text".
   - **E. Money reaches the bottom line.** The worksheet goes from the leak to recovered revenue, to contribution margin, to profit. Where the reader thinks in EBITDA or enterprise value (private equity, larger operators), add one line: x margin x multiple. Keep the invented example labelled invented.
   - **F. Shorter and sharper.** 3,000-3,600 words of prose. Cut whatever a seat said it would skip.
5. **Quality.**
   - Kenneth's voice, no em dashes.
   - Run `py -3 -I bin/slop/score.py <your file>` and fix what it flags.
   - Run `py -3 -I os/auctus/playbook/test_render.py`; your edition must pass its checks.
6. **Report.** Under 250 words:
   - word count and slop result;
   - the top fixes you made;
   - any you rejected, and why;
   - new sources;
   - anything you couldn't verify.

**Scratch files:** use names that include your slug. Parallel writers collided on a shared `trim.py` last time.

Nothing is published or sent. Touch only your output file.
