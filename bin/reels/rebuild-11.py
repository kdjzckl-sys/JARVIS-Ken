#!/usr/bin/env python3
"""
Rebuild the 11 copy-ready Auctus reels.

Four things this pass fixes, in order of how much they matter:

1. FABRICATED FIGURES. The Auctus hooks carry 42 distinct dollar amounts across
   95 reels, and 27 of those amounts are reused across unrelated verticals --
   $3,800 is simultaneously a dentist practice, a fitness studio, an insurance
   firm, a landscaping company, an event manager and an outplacement service.
   They are generated plausible numbers, not measured client data. Posting
   "$4,400 a month -- what a 3PL fulfillment center spends" to an actual 3PL
   operator, on a trust sale, with no source, is a credibility risk that one
   question destroys. Every unsourced figure is replaced with a second-person
   mechanism claim the viewer verifies against their own week.

   The one number kept is 60.8% of leasing calls going unanswered: it traces to
   the 2026-06-22 Mercedes brief and industry (NAA) data, and its attribution
   now rides in the caption.

2. A REDUNDANT CARD introduced by the earlier hook trim. On the stat-derived
   reels the old stat label survived as a second card, so the reel said the same
   sentence three times -- hook, card 1, card 2. Rebuilt from scratch instead.

3. NO RESOLUTION. All 168 Auctus reels name a problem and stop. There is no
   proof anywhere in the corpus, and proof is the only thing a skeptical
   owner-operator is shopping for. Every reel now ends on a "wired:" card that
   states the mechanism -- what the fix actually does. It claims a mechanism,
   never an outcome, so nothing here needs a citation it does not have.

4. ARCHETYPE MONOCULTURE. 78% of Auctus hooks were the same number-callout.
   These lead second-person, which is the only archetype that reliably drives
   sends -- and it is also Kenneth's own 2026-07-12 directive: the hook's job is
   to pull a reply describing a real workflow.

  python bin/reels/rebuild-11.py            # validate + diff
  python bin/reels/rebuild-11.py --apply    # write (backs up to .pre-v2)
"""
import json, os, sys, shutil, argparse

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
QUEUE = os.path.join(ROOT, "areas", "reels", "queue")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audit import word_budget, INTRO_SECONDS, words  # noqa: E402

SPC = 4.0
HOOK_BUDGET = word_budget(INTRO_SECONDS)
CARD_BUDGET = word_budget(SPC)

# id: (hook, [(text, sub), ...], keyword, [tags], caption_lead, caption_body)
REELS = {
    "auctus-11-hours-a-week-that-is-ad6898": (
        "Your timesheets are approved. Payroll just can't see them.",
        [("Approvals live in the time-tracking platform.", "Payroll runs off a spreadsheet."),
         ("So Friday is a chase for something already done.", "Twice, if anyone forgets."),
         ("Wired: approval status writes straight to the payroll file.", "The chase stops existing.")],
        "timesheet",
        ["#staffingagency", "#staffingops", "#opsautomation", "#auctussystems"],
        "Your timesheets are approved. Payroll just can't see them.",
        "The approval already happened in the time-tracking platform. Payroll runs off a "
        "spreadsheet that never hears about it, so Friday becomes a chase for a decision "
        "somebody already made."),

    "auctus-11-hours-a-week-your-revenue-61d037": (
        "Your CRM and your accounting tool have never met.",
        [("Sales closes the deal. The CRM updates.", "Nothing else does."),
         ("Ops exports a CSV. Finance re-keys every line.", "Same data, typed twice."),
         ("AR waits days to send the first invoice.", "Cash sits still."),
         ("Wired: a closed-won deal writes its own invoice.", "No export, no re-key.")],
        "crm",
        ["#saasops", "#revenueoperations", "#crmautomation", "#auctussystems"],
        "Your CRM and your accounting tool have never met.",
        "Sales closes, the CRM updates, and then a human carries the same data into "
        "accounting by hand. Every deal, every week. The delay isn't finance being slow "
        "- it's a missing connection."),

    "auctus-4-400-a-month-what-a-014236": (
        "Your carrier invoice and your WMS never get compared.",
        [("Shipment counts live in the WMS.", "Charges live on the invoice."),
         ("Someone matches them by hand before every payment run.", "Or nobody does."),
         ("Wired: the mismatch surfaces before the bill is approved.", "Not after you pay.")],
        "freight",
        ["#3pl", "#fulfillment", "#logistics", "#auctussystems"],
        "Your carrier invoice and your WMS never get compared.",
        "Both numbers already exist. They just live in two systems that don't talk, so "
        "the variance gets found after the payment run - if it gets found."),

    "auctus-5-100-a-month-what-an-9934a1": (
        "Your GC invoice is waiting on someone's handwriting.",
        [("Field hours land on a paper ticket.", "Materials land on another."),
         ("The office rebuilds the cost sheet before every invoice.", "From scratch, each time."),
         ("Wired: field entry builds the sheet live.", "Invoice ready when the job is.")],
        "jobcost",
        ["#electricalcontractor", "#construction", "#fieldservice", "#auctussystems"],
        "Your GC invoice is waiting on someone's handwriting.",
        "T&M job costing runs on paper tickets that have to be found, read and re-typed "
        "before anything can be billed. The job finished days ago. The invoice didn't."),

    "auctus-5-400-a-month-that-is-c5bad9": (
        "You're calling carriers for data your AMS already has.",
        [("Renewal confirmations post to the AMS.", "Nobody trusts them."),
         ("Producers call to confirm what's already on file.", "Same fact, verified twice."),
         ("Wired: renewals surface as a daily exception list.", "Chase only the gaps.")],
        "renewals",
        ["#insuranceagency", "#commercialinsurance", "#opsautomation", "#auctussystems"],
        "You're calling carriers for data your AMS already has.",
        "The confirmation posted. Nobody trusts the system enough to look, so a producer "
        "picks up the phone and verifies a fact the agency already owns."),

    "auctus-5-800-a-month-what-a-8e01d8": (
        "You find the mismatch after the customer is billed.",
        [("The PO says one quantity. Fulfillment shipped another.", "Both are recorded."),
         ("Nobody compares them until the credit memo.", "The customer notices first."),
         ("Wired: the variance flags before the invoice goes out.", "No credit memo needed.")],
        "purchaseorder",
        ["#distribution", "#wholesale", "#supplychain", "#auctussystems"],
        "You find the mismatch after the customer is billed.",
        "The purchase order and the fulfillment confirmation are both sitting in your "
        "systems. Nothing compares them until a customer does."),

    "auctus-6-200-a-month-what-a-52659c": (
        "Your supplement is late. It lives in three inboxes.",
        [("Adjuster approvals arrive by email.", "Material costs arrive by text."),
         ("Scope changes live in somebody's truck.", "Nothing reconciles."),
         ("Wired: one claim record every trade writes to.", "The supplement files on time.")],
        "supplement",
        ["#roofing", "#insuranceclaims", "#contractor", "#auctussystems"],
        "Your supplement is late. It lives in three inboxes.",
        "Approvals in email, material costs in texts, scope changes in someone's truck. "
        "The supplement isn't late because anyone is slow - it's late because no single "
        "record exists to file it from."),

    "auctus-60-8-of-leasing-calls-go-3bbbcd": (
        "60.8% of your leasing calls go unanswered.",
        [("62% of inquiries land after the office closes.", "Nobody's manning 9pm."),
         ("A 5-minute response converts 21x better than next-day.", "The renter doesn't wait."),
         ("Not a staffing problem. An hours problem.", "You can't hire your way out."),
         ("Wired: a line that answers, qualifies, books the tour.", "Before anyone clocks in.")],
        "leasing",
        ["#propertymanagement", "#realestate", "#opsautomation", "#auctussystems"],
        "60.8% of your leasing calls go unanswered.",
        "62% of leasing inquiries land outside business hours, and a 5-minute response "
        "converts 21x better than a next-day callback. That lead doesn't wait - it calls "
        "the next unit on the list.\n\n(Figures: NAA / industry leasing data, via the "
        "2026-06-22 market brief.)"),

    "auctus-what-gets-you-to-2m-breaks-d6a125": (
        "What got you to $2M breaks at $5M.",
        [("Same team. Same tools. A new ceiling.", "Nothing broke. It outgrew."),
         ("Every jump exposes a seam the last one hid.", "Usually a handoff."),
         ("It's rarely an effort problem. It's architecture.", "More people won't fix it."),
         ("Wired: the handoff gets a system, not a hire.", "The ceiling moves.")],
        "ceiling",
        ["#opsautomation", "#businessgrowth", "#smallbusiness", "#auctussystems"],
        "What got you to $2M breaks at $5M.",
        "Not because the team got worse. Because the same manual handoffs that were "
        "survivable at $2M become the constraint at $5M, and hiring against them just "
        "adds people to a broken seam."),

    "auctus-your-clients-aren-t-paying-for-912c48": (
        "Your clients aren't paying for the work.",
        [("They're paying to stop checking on it.", "Certainty is the product."),
         ("Most firms optimise output. Clients buy confidence.", "Different things."),
         ("Churn isn't bad work. It's silence.", "They stopped being sure."),
         ("Wired: status they can see without asking you.", "The check-in stops.")],
        "certainty",
        ["#clientretention", "#professionalservices", "#opsautomation", "#auctussystems"],
        "Your clients aren't paying for the work.",
        "Clients rarely churn because the work was bad. They churn because they were "
        "never sure it was working, and asking felt like nagging."),

    "auctus-your-team-loses-9-hours-a-017514": (
        "Your team's real job this week was copy-paste.",
        [("Every quote re-typed by hand.", "Same data, three systems."),
         ("Follow-ups that never get sent.", "The lead goes cold."),
         ("A report nobody has time to build.", "So the decision waits."),
         ("Wired: the data moves itself. The report is waiting.", "Nobody re-types anything.")],
        "copypaste",
        ["#opsautomation", "#smallbusiness", "#businessops", "#auctussystems"],
        "Your team's real job this week was copy-paste.",
        "Not the work you hired them for. Quotes re-typed between three systems, "
        "follow-ups that never went out, a report that never got built."),
}


def build(spec, hook, cards, kw, tags, cap_lead, cap_body):
    out = dict(spec)
    out["brand"] = "auctus"
    out["template"] = "points"
    out["hook"] = hook
    out["secondsPerCard"] = SPC
    out["kicker"] = "Auctus Systems & Ops"

    # Reuse existing art direction where the reel had any; the visual language
    # is not what this pass is changing.
    art = []
    for c in (spec.get("cards") or []):
        if isinstance(c, dict) and c.get("imagePrompt"):
            art.append(c["imagePrompt"])
    if isinstance(spec.get("stat"), dict) and spec["stat"].get("imagePrompt"):
        art.insert(0, spec["stat"]["imagePrompt"])

    built = []
    for i, (text, sub) in enumerate(cards):
        card = {"text": text, "sub": sub}
        if i < len(art):
            card["imagePrompt"] = art[i]
        elif art:
            card["imagePrompt"] = art[-1]
        built.append(card)
    out["cards"] = built
    out.pop("stat", None)
    out.pop("quote", None)

    out["outro"] = "Comment //%s with the step your team still runs by hand." % kw
    out["caption"] = "%s\n\n%s\n\nComment //%s and I'll map the same seam in your shop.\n-> @auctussystemsandops" % (
        cap_lead, cap_body, kw)
    out["hashtags"] = tags
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    a = ap.parse_args()
    print("budgets at a %.1fs intro / %.1fs card: hook %dw, card %dw (text+sub)\n"
          % (INTRO_SECONDS, SPC, HOOK_BUDGET, CARD_BUDGET))

    fails = 0
    for rid, (hook, cards, kw, tags, cl, cb) in REELS.items():
        p = os.path.join(QUEUE, rid, "spec.json")
        if not os.path.exists(p):
            print("MISSING %s" % rid)
            fails += 1
            continue
        spec = json.load(open(p, encoding="utf-8-sig"))

        problems = []
        hw = len(words(hook))
        if hw > HOOK_BUDGET:
            problems.append("hook %dw > %d" % (hw, HOOK_BUDGET))
        for i, (t, s) in enumerate(cards):
            cw = len(words(t)) + len(words(s))
            if cw > CARD_BUDGET:
                problems.append("card %d %dw > %d" % (i, cw, CARD_BUDGET))
        if len(tags) != 4:
            problems.append("%d tags" % len(tags))
        if not any(t.lower() == "#auctussystems" for t in tags):
            problems.append("no branded tag")

        status = "FAIL" if problems else "PASS"
        if problems:
            fails += 1
        print("%s  [%dw] %s   //%s" % (status, hw, hook, kw))
        for pr in problems:
            print("        ! %s" % pr)
        if a.apply and not problems:
            if not os.path.exists(p + ".pre-v2"):
                shutil.copy(p, p + ".pre-v2")
            new = build(spec, hook, cards, kw, tags, cl, cb)
            with open(p, "w", encoding="utf-8", newline="\n") as f:
                json.dump(new, f, ensure_ascii=False, indent=2)
            print("        wrote (backup .pre-v2)")

    print("\n%d/%d clean" % (len(REELS) - fails, len(REELS)))
    if not a.apply:
        print("dry run - re-run with --apply")


if __name__ == "__main__":
    main()
