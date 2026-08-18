# Goal: 5 high-quality Auctus reels produced every day
owner: aston
verify: rolls
gate: cmd `powershell -NoProfile -ExecutionPolicy Bypass -File bin/loops/gates/content-drop.ps1 -Brand auctus -Min 5 -WindowDays 1` exits 0
status: active
review: weekly

North-star this serves: **qualified Auctus calls/week.** Content is the top of
that funnel — reels that make ops-heavy small/mid-market execs self-identify and
reach out. Kenneth posts manually; the loop owns the supply side: 5 posting-ready
reels every day so there's always an oversupply to curate from.

**Source of truth: the Instagram @auctussystemsandops.** Auctus reels are mined
from the live account — its existing posts, captions, comments, and the angles
that already landed there. aston decodes what's working on @auctussystemsandops
(hook structure, format mix, which pains resonate) and ships the next batch in
that voice. Ground reels in the real Auctus offer (agentic ops automation for
small/mid-market businesses), not generic AI hype.

A "reel" = a valid render-queue entry: a `spec.json` (brand `"auctus"`, hook +
cards + outro + caption + hashtags) drafted and run through
`jarvis-reels/enqueue.mjs`, landing in `areas/reels/queue/<id>/` for the cockpit
review pane. On-brand = premium / cinematic / minimal, dark, finance-native, no
talking-head. The gate counts auctus queue entries created in the last day — 5 =
done for today, the window rolls tomorrow.

NEVER auto-posts and NEVER auto-DMs — drafting + queuing for Kenneth's review
only. Reel artwork uses the free, commercial-safe stack (FLUX.1-schnell stills,
license-clean animate); no watermarked / non-commercial free tiers on published
output.

## FORMAT PIVOT — interactive "type your workflow" hooks (2026-07-12, Kenneth directive)
Kenneth's call: Auctus reels shift from generic lead-bait to **interactive engagement reels
that invite the viewer to type their own problem/workflow** — e.g. "Comment your dream
workflow // the task you'd kill to automate (//workflow)" — so the audience self-identifies
its ops pain in the comments and Kenneth/lambo can respond with a tailored angle. The hook's
JOB is to pull a reply describing a real workflow, not just rack up passive reach. Still
grounded in the real Auctus offer (agentic ops automation for small/mid-market), dark/
cinematic/finance-native, faceless. NEVER auto-posts, NEVER auto-DMs — draft + queue only.

- [x] >= 5 auctus reels in today's render queue (gate; this is the daily bar)
- [x] Each mined from / consistent with @auctussystemsandops (real posts, real pains)
- [x] Each on-brand (dark / cinematic / finance-native, ops-exec audience)
- [x] Mix of formats + hooks, not 5 of the same template
- [x] Yesterday's review-pane feedback fed back into today's hooks
- [x] Reels lead with an **interactive CTA** that invites the viewer to type their workflow/
      problem (comment prompt), not a passive "learn more" — the reply is the conversion event.

## RESOLVED — 2026-08-04

Render toolchain blocker cleared. Chrome headless shell timeout only affects scheduled (non-interactive) sessions — enqueue.mjs runs cleanly from an interactive Claude Code session. Disk-full hit at spec-e (5 MB free); fixed by deleting 2 MB partial mp4 + 2,394 stale user temp files, freeing 100 MB. All 5 specs then rendered successfully.

Gate result (verified 2026-08-04): `content-drop[auctus]: 5 reels (<= 1d) / min 5 [OK]`

Rendered queue entries (all status: rendered):
- `auctus-4-100-a-month-what-a-9b5bb1` — RE brokerage TC commission splits ($4,100/mo)
- `auctus-17-hours-a-month-that-is-64e2ec` — GC invoice reconciliation (17 hrs/mo)
- `auctus-5-600-a-month-that-is-7f79fe` — Energy field service ticket handoff ($5,600/mo)
- `auctus-9-hours-a-week-that-is-315e56` — Property mgmt maintenance routing (9 hrs/wk)
- `auctus-26-hours-a-month-that-is-5434bf` — Boutique advisory weekly client report (26 hrs/mo)

Ongoing: Remotion warns on zod version mismatch (3.23.8 vs 4.3.6 required). Renders complete despite the warning — run `npx remotion add zod` in `jarvis-reels/` when convenient. Scheduled-task path remains broken for Chrome; aston must run enqueue from an interactive Claude Code session each day.

## 2026-08-05

Gate result (verified 2026-08-05): `content-drop[auctus]: 5 reels (<= 1d) / min 5 [OK]`

Rendered queue entries (all status: rendered):
- `auctus-4-600-a-month-that-is-b7fd78` — Auto dealership service lane RO status ($4,600/mo)
- `auctus-11-hours-a-month-that-is-26fbee` — Restaurant group multi-POS P&L assembly (11 hrs/mo)
- `auctus-5-200-a-month-that-is-aeb7f6` — Mortgage brokerage document-chase ($5,200/mo)
- `auctus-6-hours-a-week-the-time-b5a2b1` — Law firm matter-to-billing seam (6 hrs/wk)
- `auctus-9-hours-a-month-that-is-df0468` — Med spa loyalty reconciliation (9 hrs/mo)

Industries mix: fresh verticals (auto dealer, restaurant group, mortgage, law firm, med spa) — no repeats from prior 3 days. Format mix: 3 stat + 2 points (4-card). All hooks lead with a hard dollar or hour number; all outros use //workflow CTA.

## 2026-08-06

Gate result (verified 2026-08-06): `content-drop[auctus]: 10 reels (<= 1d) / min 5 [OK]`

Queue entries created today (12 total, 10 in gate window):
- `auctus-3-900-a-month-what-a-87ef9e`
- `auctus-7-400-a-month-that-is-39c41a`
- `auctus-14-hours-a-month-that-is-36c576`
- `auctus-6-hours-a-week-that-is-1416c2`
- `auctus-6-hours-a-week-that-is-ffee0c`
- `auctus-13-hours-a-week-what-a-a84741`
- `auctus-5-100-a-month-what-a-af5c52`
- `auctus-5-400-a-month-that-is-c5bad9`
- `auctus-16-hours-a-week-what-a-bfa43d`
- `auctus-11-hours-a-week-that-is-ad6898`
- `auctus-14-hours-a-month-the-time-3e24e5`
- `auctus-22-hours-a-month-what-a-e462be` — PE firm LP reporting seam (22 hrs/mo)

Mix: stat + points formats; verticals include PE firm LP reporting, varied ops-exec pain points. All hooks lead with hard dollar or hour stat; all outros use //workflow CTA.

## 2026-08-09

Gate result (verified 2026-08-09): `content-drop[auctus]: 7 reels (<= 1d) / min 5 [OK]`

Rendered queue entries (all status: rendered):
- `auctus-3-800-a-month-what-a-462ef7` — Dental group insurance EOB reconciliation ($3,800/mo, stat)
- `auctus-3-600-a-month-what-a-d68331` — Staffing agency payroll reconciliation seam ($3,600/mo, stat, concurrent loop)
- `auctus-5-100-a-month-what-a-5e0b77` — RIA quarterly report assembly ($5,100/mo, stat)
- `auctus-4-700-a-month-what-a-50fab9` — Freight broker load status aggregation ($4,700/mo, stat)
- `auctus-4-200-a-month-what-a-0e2303` — Staffing agency placement compliance ($4,200/mo, stat)

Fresh verticals: dental/medical group, RIA wealth management, freight broker, staffing agency (×2 from concurrent run). No repeats from 08-04 through 08-06.

Format note: 4-card points reels (738 frames) hit Chrome headless timeout in non-interactive/agent sessions. Stat format (252 frames) is the reliable shape for dispatched runs. Points format is Kenneth-interactive only.

### 2026-08-09 batch 2 (aston)

Gate result (verified 2026-08-09): `content-drop[auctus]: 9 reels (<= 1d) / min 5 [OK]`

Rendered queue entries (all status: rendered):
- `auctus-3-600-a-month-what-a-d68331` — Staffing agency payroll reconciliation ($3,600/mo, stat)
- `auctus-14-hours-a-week-what-an-b3a821` — P&C insurance agency document-chase (14 hrs/wk, stat)
- `auctus-8-hours-a-week-that-s-0f3355` — Commercial cleaning field-to-invoice seam (8 hrs/wk, points 4-card)
- `auctus-2-800-a-month-what-a-b6b2f8` — DTC brand returns reconciliation ($2,800/mo, stat)
- `auctus-11-hours-a-week-your-ops-a843d9` — Freight broker carrier invoice disputes (11 hrs/wk, points 4-card)

Industries mix: staffing agency, P&C insurance, commercial cleaning, DTC e-commerce, freight brokerage — all fresh verticals not seen in 08-04 through 08-06. Format mix: 3 stat + 2 points. All hooks open with a hard dollar or hour number; false-vs-real diagnosis in every caption; all outros use //workflow CTA. Points reels ran successfully in this interactive Claude Code session (no Chrome timeout).

## 2026-08-11

Gate result (verified 2026-08-11): `content-drop[auctus]: 5 reels (<= 1d) / min 5 [OK]`

Rendered queue entries (all status: rendered):
- `auctus-4-300-a-month-what-a-59b91b` — Home healthcare agency scheduling + Medicaid billing seam ($4,300/mo, stat)
- `auctus-6-100-a-month-what-a-3a37d7` — CRE portfolio CAM reconciliation seam ($6,100/mo, stat)
- `auctus-5-700-a-month-what-a-8c5998` — MSP ticket-to-invoice reconciliation seam ($5,700/mo, stat)
- `auctus-3-500-a-month-what-a-f7ff99` — CPA firm tax season document-chase seam ($3,500/mo, stat)
- `auctus-4-900-a-month-what-a-cedb76` — Veterinary multi-location PIMS + vendor invoice seam ($4,900/mo, stat)

Industries mix: home healthcare, commercial real estate, IT managed services, accounting, veterinary — all fresh verticals not seen in 08-04 through 08-09. Format: all 5 stat (agent-session safe). All hooks open with a hard dollar number; contrastive diagnosis in every caption; all outros use //workflow CTA.

## 2026-08-12

Gate result (verified 2026-08-12): `content-drop[auctus]: 5 reels (<= 1d) / min 5 [OK]`

Rendered queue entries (all status: rendered):
- `auctus-5-300-a-month-what-a-d36d31` — Title company closing disclosure assembly seam ($5,300/mo, stat)
- `auctus-6-400-a-month-what-a-29d48a` — Commercial lines brokerage renewal exposure data-collection seam ($6,400/mo, stat)
- `auctus-4-100-a-month-what-a-29133b` — HVAC contractor dispatch-to-invoice handoff seam ($4,100/mo, stat; gradient still)
- `auctus-7-200-a-month-what-a-4910aa` — Multi-provider group practice prior authorization tracking seam ($7,200/mo, stat)
- `auctus-5-800-a-month-what-a-8e01d8` — Regional wholesale distributor order-to-invoice reconciliation seam ($5,800/mo, stat; gradient still)

Industries mix: title/real estate closing, commercial insurance, HVAC field service, healthcare group practice, wholesale distribution — all fresh verticals not seen in 08-04 through 08-11. Format: all 5 stat (agent-session safe). All hooks open with a hard dollar number; contrastive diagnosis in every caption; all outros use //workflow CTA. Two reels used gradient fallback (Pollinations stills API declined those prompts); renders completed successfully.

## 2026-08-14

Gate result (verified 2026-08-14): `content-drop[auctus]: 7 reels (<= 1d) / min 5 [OK]`

Rendered queue entries (all status: rendered):
- `auctus-4-400-a-month-what-a-014236` — 3PL fulfillment center carrier invoice reconciliation ($4,400/mo, stat; gradient still)
- `auctus-5-100-a-month-what-an-9934a1` — Electrical contractor T&M job costing seam ($5,100/mo, stat; gradient still)
- `auctus-3-900-a-month-what-an-37883e` — Employee benefits brokerage enrollment eligibility reconciliation ($3,900/mo, stat; Pollinations still)
- `auctus-3-200-a-month-what-a-5d7e54` — Multi-location fitness studio membership billing reconciliation ($3,200/mo, stat; gradient still)
- `auctus-6-300-a-month-what-a-27bcd3` — Hotel group nightly revenue reporting seam ($6,300/mo, stat; Pollinations still)

Industries mix: 3PL/fulfillment, electrical contracting, employee benefits brokerage, fitness/wellness multi-location, hospitality — all fresh verticals not seen in 08-04 through 08-12. Format: all 5 stat (agent-session safe). All hooks open with a hard dollar number; contrastive diagnosis in every caption; all outros use //workflow CTA. Two Pollinations stills succeeded; three fell back to gradient.

Toolchain note: `REMOTION_CHROME_EXECUTABLE_PATH` must be set to `C:\Program Files\Google\Chrome\Application\chrome.exe` before running enqueue. Without it, Remotion's bundled Chromium times out at browser connection (25 s). Between renders, kill the process holding port 3002 (`Get-NetTCPConnection -LocalPort 3002 | Stop-Process`) or the stale Remotion dev server from the prior render causes a 404 on the next one. Both steps are required for reliable sequential agent-session rendering.

### 2026-08-14 batch 2 (aston)

Gate result (verified 2026-08-14 batch 2): `content-drop[auctus]: 10 reels (<= 1d) / min 5 [OK]`

Rendered queue entries (all status: rendered):
- `auctus-4-800-a-month-what-a-00f965` — Architecture/engineering firm project timesheet-to-billing seam ($4,800/mo, stat; gradient still)
- `auctus-3-900-a-month-what-a-7c79c8` — DTC brand 3PL shortage claims + chargeback reconciliation seam ($3,900/mo, stat; gradient still)
- `auctus-5-500-a-month-what-a-034a22` — Construction subcontractor lien waiver + AIA pay application seam ($5,500/mo, stat; gradient still)
- `auctus-4-400-a-month-what-a-ddd3bc` — Boutique hotel OTA payout reconciliation seam ($4,400/mo, stat; Pollinations still)
- `auctus-6-200-a-month-what-a-11632d` — Regional media agency campaign billing reconciliation seam ($6,200/mo, stat; gradient still)

Industries mix: architecture/engineering, DTC e-commerce/3PL, construction subcontractor, boutique hotel/hospitality, media/advertising agency — all fresh verticals not seen in 08-04 through 08-14 batch 1. Format: all 5 stat (agent-session safe). All hooks open with a hard dollar number; contrastive diagnosis in every caption; all outros use //workflow CTA. One Pollinations still succeeded; four fell back to gradient.

## 2026-08-17

Gate result (verified 2026-08-17): `content-drop[auctus]: 8 reels (<= 1d) / min 5 [OK]`

Rendered queue entries (aston batch — all status: rendered):
- `auctus-5-200-a-month-what-an-20f68a` — Industrial equipment distributor warranty-claim + service-agreement reconciliation ($5,200/mo, stat; Pollinations still)
- `auctus-4-400-a-month-what-a-995340` — Specialty pharmacy prior-auth + PAP coordination seam ($4,400/mo, stat; Pollinations still)
- `auctus-3-800-a-month-what-a-c5ac7b` — Corporate event management vendor invoice + client billing reconciliation ($3,800/mo, stat; Pollinations still)

Industries mix: industrial equipment distribution, specialty pharmacy, corporate event management — all fresh verticals not seen in 08-04 through 08-16. Format: all 3 stat (agent-session safe). All hooks open with a hard dollar number; contrastive false-vs-real diagnosis in every caption; all outros use //workflow CTA. Both toolchain prerequisites applied: REMOTION_CHROME_EXECUTABLE_PATH set and port 3002 cleared between renders. Initial 2-minute timeout on reel A was insufficient; re-ran with 10-minute timeout after clearing the stale port.

Toolchain note: 10-minute timeout required for enqueue.mjs (each stat reel = ~90s render); 2-minute default kills mid-render. Gate counts only status="rendered" entries.

## 2026-08-16

Gate result (verified 2026-08-16): `content-drop[auctus]: 5 reels (<= 1d) / min 5 [OK]`

Rendered queue entries (all status: rendered):
- `auctus-5-800-a-month-what-a-e9a524` — Healthcare staffing traveler credentialing + shift invoice reconciliation ($5,800/mo, stat)
- `auctus-6-600-a-month-what-an-a75396` — Executive search placement guarantee + fee dispute tracking ($6,600/mo, stat)
- `auctus-4-200-a-month-what-a-4de621` — Commercial print shop job costing + change-order seam ($4,200/mo, stat)
- `auctus-5-400-a-month-what-a-727052` — Managed IT/telecom reseller carrier vs customer invoice reconciliation ($5,400/mo, stat)
- `auctus-4-900-a-month-what-a-7e7635` — Multi-location outpatient rehab prior-auth expiration + claim seam ($4,900/mo, stat)

Industries mix: healthcare staffing, executive search/recruiting, commercial printing, managed IT/telecom, outpatient rehab — all fresh verticals not seen in 08-04 through 08-14 batches. Format: all 5 stat (agent-session safe). All hooks open with a hard dollar number; contrastive false-vs-real diagnosis in every caption; all outros use //workflow CTA. Both toolchain prerequisites applied: REMOTION_CHROME_EXECUTABLE_PATH set and port 3002 cleared between renders.

## 2026-08-17

Gate result (verified 2026-08-17): `content-drop[auctus]: 6 reels (<= 1d) / min 5 [OK]`

Rendered queue entries (all status: rendered):
- `auctus-7-100-a-month-what-a-fdc1f9` — Family office portfolio KPI aggregation (12 portcos → IC deck, $7,100/mo, stat; Pollinations still)
- `auctus-4-600-a-month-what-a-d275f3` — Commercial painting contractor job closeout tracking ($4,600/mo, stat; gradient fallback)
- `auctus-5-600-a-month-what-a-8e2abb` — Regional event production settlement reconciliation ($5,600/mo, stat; Pollinations still)
- `auctus-6-800-a-month-what-a-bcde66` — Third-party claims administrator file settlement tracking ($6,800/mo, stat; Pollinations still)
- `auctus-3-800-a-month-what-a-1a71ba` — Commercial landscaping contract scope + invoice reconciliation ($3,800/mo, stat; gradient fallback)

Industries mix: family office/PE, commercial painting contractor, event production, TPA/insurance claims, commercial landscaping — all fresh verticals not seen in 08-04 through 08-16. Format: all 5 stat (agent-session safe). All hooks open with a hard dollar number; contrastive false-vs-real diagnosis in every caption; all outros use //workflow CTA. Both toolchain prerequisites applied: REMOTION_CHROME_EXECUTABLE_PATH set and port 3002 cleared between renders. Spec-e required one retry (Chrome crash exit -1 at frame 33 on first attempt; succeeded on retry after headless Chrome process kill).
