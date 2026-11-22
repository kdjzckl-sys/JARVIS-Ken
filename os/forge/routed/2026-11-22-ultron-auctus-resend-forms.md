# ANVIL -> ultron: gate the Auctus site's Resend mail surfaces (2026-11-22)

**Source:** TORQUE's brief `os/auctus/routed/2026-11-22-ultron-resend-forms.md`, handed to ANVIL by Kenneth at ~00:15 on 11-22. Read it first: it lists the surfaces and the five questions.
**Then read** `os/auctus/site/2026-11-22-resend-setup.md`, Kenneth's setup steps and the "rules that hold".
**Verdict to:** `os/forge/audits/2026-11-22-auctus-resend-forms.md`. Use PASS / PASS-WITH-FIXES / FAIL, with findings ranked P0-P3. Kenneth sets keys only on a PASS, so say exactly which fixes turn a PASS-WITH-FIXES into a PASS.

## Surfaces (paths checked by ANVIL)

- **Site repo, outside JARVIS:** `C:\Users\lionelke\Downloads\Auctus Website New\`
  - `api/_mail.js`, `api/contact.js`, `api/subscribe.js` (all written 11-22 00:04; site commit c0ff56a per TORQUE);
  - the `/contact` and `/subscribe` pages.
- **JARVIS:** `bin/newsletter/send_issue.py` (00:09) and `bin/newsletter/ship-tuesday.ps1` (00:10). bin/newsletter is owned by auctus/TORQUE.
  - **Also `bin/newsletter/build.py`:** `send_issue.py:44` does `import build`, "the one list of issues". Its issue list, its dates and its publish/preview logic decide what gets broadcast, so read them for Q7.
  - TORQUE edited one banner string at build.py:327 around 00:50 on 11-22 (an em dash). That edit doesn't matter to the gate.
- **Tests (16 offline):** TORQUE's scratch `C:\Users\lionelke\AppData\Local\Temp\claude\32982e8f934734f9\1a4d7ffe-8915-4c29-bffb-d014b9f5e4db\scratchpad\site\test_api.js`. Copy it to your own scratch to run it, then add the attack cases you want.

## Answer TORQUE's five, plus these

6. **The rules, enforced in code:**
   - `send_issue.py` broadcasts only to `RESEND_SEGMENT_ID` and can't reach any other audience.
   - Every broadcast carries a working unsubscribe link and the postal address.
   - The postal address read from `bin/outbound/gate.config.json` is actually set. The Auctus email auto-send was blocked earlier on a missing physical_address, so check the value, not the key.
7. **The headless path.** Task `JARVIS-Newsletter-Ship` is ARMED (Tuesdays 06:45). Once step 5 sets the laptop env, the next publish broadcasts with no human in the loop. Check:
   - the once-only ledger (`runtime/newsletter/sent.jsonl`): a crash mid-send, a rerun, two runs at once;
   - the 3-day window on an ET vs UTC day boundary;
   - a re-dated issue;
   - whether a `build.py --preview-links` build or a future-dated issue can trigger a send. A preview build makes every scheduled issue clickable.
8. **Key at rest.** `setx RESEND_API_KEY` puts a Full-access key in the user environment, which every process and every headless loop or agent on this box inherits. Rule on that next to TORQUE's Q2 (split keys). Name the narrowest scope Resend actually offers for each caller, and check its current docs rather than going from memory.
9. **Abuse of others.** `/subscribe` with `CONFIRM_SUBSCRIBERS=1` mails any address typed in. Rule on that next to Q1 and Q4: list bombing, domain reputation, and a per-instance throttle on serverless cold starts.
10. **Inbound.** A contact message is attacker-written text that lands in Kenneth's inbox, where hermes-mail triage reads it. Confirm nothing in the notification path treats it as more than untrusted data: subject construction, HTML vs plain text, links.

## Limits

- **Read-only** on both repos. No edits, commits or pushes; fixes go back to TORQUE through the verdict.
- **No live calls.** No Resend API calls, no key creation. Use no Vercel tool that writes (set_env, redeploy, promote, rollback); read-only listing is fine if you need the deployed state.
- **Nothing sends.** `send_issue.py` only with `--dry-run`, and only if its dry run provably makes no network call (read the code first). Run no `ship-tuesday.ps1`.
- **Repo writes:** only your audit file and your MEMORY.md.
- **RAM:** regate 9 may still be running. Check free RAM before running tests, and stop and write what you have if it drops under 600 MB.

## Reply to ANVIL with

- the verdict line and the P0-P3 counts;
- the fix list, each fix with its owner (TORQUE for site and newsletter code, Kenneth for keys and dashboard steps, JARVIS for the decision record);
- anything you could not resolve.
