# Lane 4: feasibility and permissions per job (2026-11-07)

This lane tests the "Needs" column of USE-CASES.md against primary docs.
- Every web source was read on 2026-11-07. They are numbered L1 to L45.
- Lines from FACTS.md are cited as FACTS §n (with its Wn or Nn number). This lane didn't research them again.
- SINGLE means only one source backs the claim.
- The effort grades (S/M/L) are this lane's own judgment for a two-person team on Next.js and Postgres. They aren't sourced, and they're counted once as UNSOURCED.

## Three strongest findings

**1. Reading Gmail is the expensive part, not the write scopes.**
- `gmail.readonly` is Restricted. It triggers restricted-scope verification, which "can potentially take several weeks", and a CASA assessment every 12 months (L1, L4, L6).
- Every job reads Gmail, so Keel pays this gate once, whichever jobs it builds.
- Every job's "acts alone" half works with no write scope at all, using Keel's own memory (see the job table below).
- Drafting is where the choice of scope matters:
  - **A draft inside Gmail** needs `gmail.compose`, `gmail.modify` or `https://mail.google.com/` (L3). All three are Restricted, and Google describes each one as able to send (L1).
  - **`gmail.send`** is only Sensitive (L1). Verification takes "up to 10 days" (L5), and that page names no security assessment. But it gives Keel's server the power to send.
  - **v1.3's hand-off** ("opens it in your mail app to send", FACTS §8) needs no write scope. It is the only path where "Keel never writes to anyone without your tap" is guaranteed by the scopes themselves.

**2. A calendar write reaches the other person even when `sendUpdates=none`.**
- An inserted event "appears on all the primary Google Calendars of the attendees you included" (L11).
- `sendUpdates` controls email only, and even then Google warns that "some emails might still be sent" (L10).
- So a hold must have zero attendees.
- The narrowest scope that can write a hold is `calendar.app.created`, which lets Keel create its own secondary calendar and write only there (L2). `events.insert` accepts this scope (L10).

**3. Outside Google, the gates control who can install Keel, and writes to a CRM can leak.**
- **Slack.** A Marketplace listing needs "10 or more active workspaces", and the functional review takes "up to 10 weeks" (L25). Until Keel is listed, `conversations.history` is limited to 1 request a minute (L27), so the Customers job has to run on the Events API (L28).
- **Stripe.** Before an OAuth app passes Marketplace review, the only way for other accounts to install it is external testing, capped at "25 testers per app" (L21, L22). This closes the open FACTS item on Stripe App install review. Review also requires that an app use only data "required for existing app functionality" (L24).
- **Pipedrive.** Review of a public app "may take up to 21 business days". A private app skips review (L33).
- **CRMs.** A deal-stage change that Keel makes on its own can trigger the founder's own HubSpot automation (L31). HubSpot workflows can "Send marketing emails… to contacts" or "Automatically enroll contacts in a sequence" (L30). So a CRM write doesn't stay inside the founder's accounts.

## The Google gate, scope by scope

| Scope | Google's words | Class | Review it triggers |
|---|---|---|---|
| `gmail.readonly` | "View your email messages and settings" | Restricted (L1) | Restricted verification and a yearly CASA assessment (L4, L6) |
| `gmail.metadata` | labels and headers, "but not the email body" | Restricted (L1) | The same, so reading metadata only saves nothing |
| `gmail.compose` | "Manage drafts and send emails" | Restricted (L1) | The same |
| `gmail.modify` | "Read, compose, and send emails" | Restricted (L1) | The same. It is what labelling or archiving needs (FACTS §A3, N7) |
| `gmail.send` | "Send email on your behalf" | Sensitive (L1) | Sensitive verification, up to 10 days (L5) |
| `gmail.labels` | "See and edit your email labels" | Non-sensitive (L1) | None, but it can't put a label on a message (FACTS N7) |
| `calendar.*` (all scopes) | see L2 | Sensitive, per Nylas (FACTS N9) and one setup guide (L9, search summary). Google's own page gives no class (L2), so there is no primary source: UNSOURCED | Up to 10 days (L5) |
| `meetings.space.readonly` | metadata of any space the user can access | Sensitive (L16) | Up to 10 days |
| `drive.file` | files "you open with an app" | Non-sensitive (L18) | None |
| `drive.readonly` | all Drive files | Restricted (L18) | CASA |

**CASA**
- The self-scan route "is deprecated" (L7).
- The assessment is done by assessors Google has empanelled (L4), repeated yearly, and tiered by "user count, requested scopes" (L6).
- No Google page states a price (L4, L6, FACTS §3).
- Reseller prices appeared only in search summaries, because the pages returned 403 (L8, SINGLE vendor):
  - TAC Basic: $540 per app.
  - TAC Premium: $720 on one page, $855 on another.
  - TAC Enterprise Tier 3: $4,500.
  - The pages disagree on whether these are annual or one-time.
- FACTS' $15k–75k figure dates from 2019 (via R3).

**Limited Use**
- Data may be used only for "providing or improving user-facing features" (L14).
- Humans may not read the data except in listed cases (L14).
- Workspace data can't train a generalized model. Personalized models for a single user are exempt (L15).

**Partial grants.** Users "can select which permissions they want to approve" (L13). Each job therefore has to switch itself off cleanly when one of its scopes is missing. That is a cross-cutting cost of size M.

**Background watching.** Gmail push needs a `watch` call renewed "at least once every 7 days", delivered over Cloud Pub/Sub and capped at "one event per second" per user (L12).

## Job by job

"Read scopes" are what the "acts alone" half needs. "Write" is what drafting or acting inside the tool would add.

| Job | Read scopes | Write it would add, and how that sends by accident | Acts alone with no write? | Effort |
|---|---|---|---|---|
| **Pipeline** | `gmail.readonly`.<br>HubSpot: `crm.objects.contacts.read`, `crm.objects.deals.read`, `sales-email-read` (L29).<br>Pipedrive: `deals:read`, `contacts:read`, `activities:read`, `mail:read` (L32).<br>Attio: `record_permission:read`, `object_configuration:read`, `list_entry:read`, `note:read` (L34) | Write scopes: `crm.objects.deals.write`, `deals:full` or `record_permission:read-write`.<br>A stage change can enroll the deal in the founder's own automation (L31), and that automation can email contacts or start a sequence (L30).<br>Pipedrive sequence steps can "Send automatically" (FACTS N18) | **Yes.** Lead memory, flags for quiet threads and ranking all live in Postgres. Writing back to the CRM is where it leaks | M using Keel's memory; another M for each CRM |
| **Calendar** | `calendar.events.readonly`, or `calendar.freebusy` if it only needs open slots (L2) | For holds: `calendar.app.created` (L2, L10).<br>Any event with attendees lands on their calendars (L11) | Briefs and double-booking flags: yes.<br>Holds: need that one write scope | S |
| **Investors** | `gmail.readonly`.<br>Stripe: `invoice_read`, `subscription_read`, `customer_read`, `balance_read` (L20) | Writing the update into a Google Doc needs only `drive.file`, which is non-sensitive (L18).<br>But `drive.file` can also share that Doc, and the sharing email defaults to "true" (L19). That collides with the catalog's "never share a file" rule | Yes. Tracking asks and pulling numbers are reads | M |
| **Inbox chief of staff** | `gmail.readonly` | Labelling or archiving needs `gmail.modify`, which is Restricted and can send (L1) | Yes, provided the sorting lives in Keel, not in Gmail | M (the work is sorting quality) |
| **Customers** | Slack: `channels:history` for public channels and `groups:history` for private ones (L26), received through the Events API's `message.channels` event (L28).<br>Stripe: `charge_read`, `invoice_read`, `event_read` (L20) | None needed. `charge_write` covers refunds (L20), and the rule already says a credit is never issued | Yes | L (two marketplace gates) |
| **Money** | Stripe: as above, plus `payout_read` (L20).<br>Xero: `accounting.invoices.read`, `accounting.banktransactions.read` and a `.read` scope per report. Apps created from 2026-03-02 must use these (L38, secondary).<br>QuickBooks: `com.intuit.quickbooks.accounting` has no read-only version (L36, search summary, SINGLE) | Stripe `invoice_write` can "create, finalize, and void" invoices (L20).<br>QuickBooks' only accounting scope is a write scope. Production keys require Intuit's app assessment questionnaire, about 40 minutes per one vendor (L37).<br>Stripe offers restricted keys tagged for agents. These fall under approval rules covering "payouts, refunds, and account configuration changes" (L23) | Stripe and Xero: yes.<br>QuickBooks: only through discipline in Keel's code, not through the scope | M with Stripe only; L once accounting is added |
| **Hiring** | `gmail.readonly`.<br>ATS: an Ashby key gets read or write per module, over Basic Auth. No OAuth is documented (L45) | Whether a write to the ATS emails the candidate: UNSOURCED | Yes | M for each ATS |
| **Meetings** | `calendar.events.readonly`, `gmail.readonly`.<br>Meet transcript entries: `meetings.space.readonly`, which is Sensitive (L16, L17). Transcript files in Drive need `drive.readonly`, which is Restricted (L16).<br>Granola API: Business or Enterprise plans only, with an API key (L41).<br>Otter: a reported enterprise API, with no date found (L42, secondary) | The recap is a draft (see finding 1) | Yes: the brief and the action list | S for briefs; M with transcripts |
| **Relationships** | `gmail.readonly` | LinkedIn: section 8.2 of its user agreement bars using "bots or other unauthorized automated methods to… send or redirect messages" (L43).<br>LinkedIn also names browser extensions that "automate activity" as violations (L44) | Logging touches from mail: yes.<br>LinkedIn touches can only be entered by hand | S, on top of Pipeline's memory |
| **Admin** | `gmail.readonly` | None | Yes | S |
| **Metrics** *(new; lane 2, F5)* | Stripe reads (L20).<br>Notion: "Read content", limited to pages shared with the integration (L39).<br>Linear: `read`, which is "always" present (L40) | Not needed: Notion's "Insert content" or Linear's `write` | Yes, entirely | M |
| **Travel and events** *(new; lane 2, F5)* | `gmail.readonly`, for confirmations | Booking spends money, so it falls under "never" | Tracking only | S |
| **Contracts** *(new; lane 2, F5)* | `gmail.readonly` | Signing falls under "never" | Tracking deadlines only | S |

## What this changes in USE-CASES.md

- **Calendar:** replace "Calendar write for holds" with `calendar.app.created` and zero attendees. Anything with an attendee moves to the drafted lane, because it lands on the other person's calendar even when no email goes out.
- **Pipeline:** "CRM read/write" becomes CRM read plus Keel's own memory. Writing back to the CRM becomes its own opt-in line in the charter, with a warning about the founder's automations.
- **Investors:** drafting in Google Docs through `drive.file` is cheap to get through review, but the scope can also share files. Keel's code has to refuse the share call.
- **Customers:** plan for Slack's gate (10 workspaces, up to 10 weeks of review) and Stripe's 25-tester cap before the first paying user outside the test group.
- **Money:** prefer Stripe and Xero. QuickBooks offers only a read-write scope (SINGLE).
- **Drafting, for every job:** keep the hand-off. Adding `gmail.send` is cheap at review because it is only Sensitive. But "never sends" would then depend on Keel's code rather than on what the scopes allow.

## UNSOURCED and gaps

1. The effort grades (this lane's judgment).
2. The class of the Calendar scopes from a Google primary page (only secondary sources were found).
3. Whether an event with no attendees ever sends mail (the same gap FACTS reports).
4. Whether a write to an ATS emails the candidate.
5. How long Stripe's Marketplace review takes.
6. Whether Attio and Linear review public apps. Attio documents only a workspace admin approving the install (L35).
7. A link into Gmail's compose window that keeps a reply in its thread, for the hand-off.
8. A current CASA price from a primary source.

## Sources (all read 2026-11-07)

L1 https://developers.google.com/workspace/gmail/api/auth/scopes · L2 https://developers.google.com/workspace/calendar/api/auth · L3 https://developers.google.com/workspace/gmail/api/reference/rest/v1/users.drafts/create · L4 https://developers.google.com/identity/protocols/oauth2/production-readiness/restricted-scope-verification · L5 https://developers.google.com/identity/protocols/oauth2/production-readiness/sensitive-scope-verification · L6 https://support.google.com/cloud/answer/13465431 · L7 https://appdefensealliance.dev/casa/tier-2/tier2-overview · L8 https://tacsecurity.com/?p=18721 and https://tacsecurity.com/google-casa-cloud-application-security-assessment/ (search summary; fetch 403) · L9 https://docs.unified.to/skills/google-calendar-oauth-app/SKILL.md (search summary, secondary) · L10 https://developers.google.com/workspace/calendar/api/v3/reference/events/insert · L11 https://developers.google.com/workspace/calendar/api/guides/create-events · L12 https://developers.google.com/workspace/gmail/api/guides/push · L13 https://developers.google.com/identity/protocols/oauth2/resources/granular-permissions · L14 https://developers.google.com/terms/api-services-user-data-policy · L15 https://developers.google.com/workspace/workspace-api-user-data-developer-policy · L16 https://developers.google.com/workspace/meet/api/guides/authenticate-authorize · L17 https://developers.google.com/workspace/meet/api/reference/rest/v2/conferenceRecords.transcripts.entries/list · L18 https://developers.google.com/workspace/drive/api/guides/api-specific-auth · L19 https://developers.google.com/workspace/drive/api/reference/rest/v3/permissions/create · L20 https://docs.stripe.com/stripe-apps/reference/permissions · L21 https://docs.stripe.com/stripe-apps/api-authentication/oauth · L22 https://docs.stripe.com/stripe-apps/test-app · L23 https://docs.stripe.com/keys · L24 https://docs.stripe.com/stripe-apps/review-requirements · L25 https://docs.slack.dev/slack-marketplace/slack-marketplace-review-guide · L26 https://docs.slack.dev/reference/scopes/groups.history · L27 https://docs.slack.dev/changelog/2025/05/29/rate-limit-changes-for-non-marketplace-apps · L28 https://docs.slack.dev/reference/events/message.channels · L29 https://developers.hubspot.com/docs/apps/developer-platform/build-apps/authentication/scopes · L30 https://knowledge.hubspot.com/workflows/choose-your-workflow-actions · L31 https://knowledge.hubspot.com/object-settings/set-up-pipeline-automations-for-objects · L32 https://pipedrive.readme.io/docs/marketplace-scopes-and-permissions-explanations · L33 https://pipedrive.readme.io/docs/marketplace-app-approval-process · L34 https://docs.attio.com/rest-api/endpoint-reference/objects/list-objects.md · L35 https://docs.attio.com/rest-api/guides/authentication · L36 https://developer.intuit.com/app/developer/qbo/docs/learn/scopes (search summary; page didn't render) · L37 https://www.apideck.com/blog/quickbooks-security-review.md (secondary) · L38 https://www.apideck.com/blog/xero-scopes.md (secondary) · L39 https://developers.notion.com/reference/capabilities · L40 https://linear.app/developers/oauth-2-0-authentication · L41 https://docs.granola.ai/help-center/sharing/integrations/granola-api · L42 https://www.nojitter.com/digital-workplace/otter-ai-debuts-centralized-hub-for-meeting-insights (search summary, secondary) · L43 https://www.linkedin.com/legal/user-agreement · L44 https://www.linkedin.com/help/linkedin/answer/a1341387 · L45 https://developers.ashbyhq.com/docs/authentication

Repo: `council/2026-11-07/FACTS.md` (§3, §8, §A2–A3); `research/use-cases/lane-2-human-ea-job-menus.md` (F5, the new lanes).

Count: 45 web sources and 2 repo files. 8 UNSOURCED lines.
