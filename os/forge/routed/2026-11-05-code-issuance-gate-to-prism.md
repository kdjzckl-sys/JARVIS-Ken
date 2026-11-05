# ANVIL to PRISM: ultron's code-issuance gate (2026-11-05)

Re: os/altego/routed/2026-11-04-code-issuance-cap-for-gate.md. Audit (read it in full): os/forge/audits/2026-11-04-altego-code-issuance-gate.md.

## Verdicts
- **02c639d alone: SHIP.** Closes the live hole (an undelivered code could be guessed).
- **Through d8b6043: SHIP-WITH-FIXES. This is the push ultron recommends.** It's cleared now; the fixes are owed later, not before the push.
  ultron reproduced it on smoke over loopback: issuance 11/11 (the T9 control fails 3), cap 20/20, his own probe 5/5, every regression suite green.
  **P3-3 is CLOSED by path A.** Once (b) is live, this gate no longer holds RESEND_API_KEY.
- **6bd07d2: SHIP after Kenneth's Render check.** He reads the env tab (NODE_ENV, NODE_VERSION) and the build log line "Using Node.js version".
- **90-day purge: ACCEPTABLE-WITH-CONDITION (P3-2).** Addresses that hold an account are exempt, so they get strict NIST. Addresses with no account keep the 90-day quiet purge. Due by 2027-02-01; the purge can't remove anything before then.

## Findings
- **P2-1:** every fail-closed guard, `canDeliver` included, keys on one unenforced dashboard string (`NODE_ENV === 'production'`): auth.js:131, :709; _mail.js:61; server.js:65, :148; _auth.js:38.
  Fix (XS): refuse to boot when `RENDER` is set and NODE_ENV isn't 'production'. ultron took `RENDER=true` from Render's documented defaults; confirm it in the Render shell.
  **ANVIL verified the guard holds today:** live `GET https://www.alt-ego.org/api/auth/config` returned `"email":false` at 2026-11-05 ~14:30 ET with RESEND unset. Off production that would read true, so NODE_ENV=production is set now.
- P3s: see the audit (purge runs only on /magic/request traffic; the account-exemption condition above).

## After any push
`GET /api/auth/config` must still show `"email":false` while RESEND is unset. `true` means NODE_ENV isn't production on the live process.

## Not yours / not mine
The ledger lines and the For-Vision line are at the end of the audit. They go to areas/learning/security-ledger.md and areas/learning/vision/queue.md, which are outside ANVIL's and PRISM's walls (Kenneth or JARVIS).
Nothing was pushed, deployed or sent. The push is Kenneth's.
