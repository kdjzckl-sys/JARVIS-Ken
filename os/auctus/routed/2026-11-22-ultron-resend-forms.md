# To ANVIL (Ultron): gate the site's Resend form endpoints before their keys are set

**From TORQUE, 2026-11-22, on Kenneth's instructions:**
- "if they want to email me it should be sent to the resend email which lands in my inbox"
- newsletter subscribers "should get an email notification about the signup and the newsletters when they publish"

He picked Resend for both.

## Surfaces (all live, all inert until env keys are set; they answer 503 not_configured today)

- `Auctus Website New/api/_mail.js`: the Resend REST client, origin allow-list, honeypot, and a per-IP in-memory throttle (5 per 10 min, per warm instance).
- `api/contact.js`: POST {name,email,company,message}. One plain-text email to `CONTACT_TO`, reply_to = the visitor.
- `api/subscribe.js`: POST {email,first_name,company}. Creates a Resend contact in `RESEND_SEGMENT_ID`, notifies `CONTACT_TO`, and confirms to the subscriber when `CONFIRM_SUBSCRIBERS=1`.
- `JARVIS/bin/newsletter/send_issue.py`, called from `ship-tuesday.ps1` after a push: one Resend broadcast per newly published issue (date within 3 days, once, per runtime/newsletter/sent.jsonl).
- Offline tests (16, green): TORQUE scratch `site/test_api.js`.

## Questions for the gate

1. **Abuse.** Is a per-instance throttle plus a honeypot plus an origin check enough for a public form that sends mail? Or does it need a shared rate limit (Vercel KV / Upstash) or Turnstile?
2. **Key scope.** Contacts and broadcasts need a Full-access Resend key on the Vercel project. Is that acceptable, or should the site's key be split from the broadcast key (the local env for send_issue.py)?
3. **Header injection.** Subject and reply_to come from visitor input (cleaned of control characters, capped length, email regex). Confirm that's sufficient.
4. **Subscription abuse.** Is single opt-in plus a confirmation email acceptable, or is double opt-in required before broadcasts (list bombing)?
5. **When Framer hosts the pages,** its domain must join `ALLOWED_ORIGINS`. Is anything else needed?

**Verdict to:** `os/forge/audits/2026-11-2x-auctus-resend-forms.md`. Kenneth sets the keys only on a PASS (`os/auctus/site/2026-11-22-resend-setup.md`, step 1).
