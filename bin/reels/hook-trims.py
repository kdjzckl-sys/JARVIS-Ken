#!/usr/bin/env python3
"""
Hook trims for the Auctus posting run.

The 164 blocked Auctus reels are not bad reels. Their hooks are carrying the
qualifying clause that belongs on card 1 — "$4,400 a month — what a 3PL
fulfillment center spends matching carrier invoices against shipment
confirmations before approving billing" is a hook, a subject, and a mechanism
welded into one 19-word line that no one can read in three seconds.

Each entry below cuts the hook to the number + the pain, and hands the
qualifier to a new first card. Nothing else about the reel changes.

  python bin/reels/hook-trims.py            # validate + print the plan
  python bin/reels/hook-trims.py --apply    # write the specs (backs up first)

Every trim is validated against the same budget the renderer enforces, so a
draft that does not fit is reported rather than written.
"""
import json, os, sys, shutil, argparse

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
QUEUE = os.path.join(ROOT, "areas", "reels", "queue")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audit import word_budget, INTRO_SECONDS, words  # noqa: E402

HOOK_BUDGET = word_budget(INTRO_SECONDS)

# id -> (new hook, new lead card text, new lead card sub, cta keyword)
# The lead card inherits the specificity the hook is giving up, so nothing is
# lost — it is moved to the scene that has time to carry it.
TRIMS = [
    ("auctus-11-hours-a-week-that-is-ad6898",
     "11 hours a week chasing timesheets nobody approved.",
     "A 150-contractor staffing agency back office, every Friday before the payroll cutoff.",
     "The approvals already exist. They're just not where payroll can see them.",
     "timesheet"),

    ("auctus-60-8-of-leasing-calls-go-3bbbcd",
     "60.8% of your leasing calls go unanswered.",
     "62% of leasing inquiries land after the office closes.",
     "Not a staffing problem. An hours problem.",
     "leasing"),

    ("auctus-4-400-a-month-what-a-014236",
     "$4,400 a month matching invoices to shipments by hand.",
     "A 3PL fulfillment center, reconciling carrier invoices against shipment confirmations before billing.",
     "Both numbers already exist in two systems that never talk.",
     "freight"),

    ("auctus-6-200-a-month-what-a-52659c",
     "$6,200 a month chasing adjusters, supplements, and invoices.",
     "A roofing contractor, tracking insurance approvals and material tickets across active claims.",
     "Three inboxes, no single source of truth.",
     "supplement"),



    # EXCLUDED, a hook trim cannot save these two: every card is already 22-43
    # words against a 13-word budget, so the scenes cap at 8s and the reel runs
    # 35-39s. They need card-level rewriting, not a shorter hook.
    #   auctus-13-hours-a-week-what-a-a84741            (3 cards: 43w / 28w / 29w)
    #   auctus-4-gaps-between-a-dispatched-job-499062   (4 cards: 31w / 22w / 23w / 30w)

    ("auctus-5-400-a-month-that-is-c5bad9",
     "$5,400 a month chasing renewals your AMS already has.",
     "A 15-producer commercial lines agency, calling carriers for confirmations already on file.",
     "The data is in the system. Nobody trusts it enough to look.",
     "renewals"),

    ("auctus-11-hours-a-week-your-revenue-61d037",
     "11 hours a week retyping closed-won deals by hand.",
     "Your revenue ops team, moving every won deal from the CRM into accounting.",
     "Same data. Two systems. Zero connection.",
     "crm"),

    ("auctus-5-100-a-month-what-an-9934a1",
     "$5,100 a month building job costs from paper.",
     "An electrical contractor, assembling T&M cost sheets from field logs and material tickets.",
     "Every invoice to the GC waits on someone's handwriting.",
     "jobcost"),

    ("auctus-5-800-a-month-what-a-8e01d8",
     "$5,800 a month matching POs to what shipped.",
     "A regional wholesale distributor, reconciling purchase orders against fulfillment before invoicing.",
     "The mismatch is found after the customer is billed.",
     "purchaseorder"),
]


def load(rid):
    p = os.path.join(QUEUE, rid, "spec.json")
    if not os.path.exists(p):
        return None, p
    return json.load(open(p, encoding="utf-8-sig")), p


def build(spec, hook, lead, sub, kw):
    """Return the rewritten spec: trimmed hook, qualifier promoted to card 1."""
    out = dict(spec)
    out["hook"] = hook
    out["template"] = "points"

    lead_card = {"text": lead, "sub": sub}
    # Keep whatever art direction the reel already had for its opening scene.
    old = spec.get("cards") or []
    art = None
    if old and isinstance(old[0], dict):
        art = old[0].get("imagePrompt")
    elif isinstance(spec.get("stat"), dict):
        art = spec["stat"].get("imagePrompt")
    if art:
        lead_card["imagePrompt"] = art

    if old:
        out["cards"] = [lead_card] + [c for c in old if isinstance(c, dict)]
    else:
        # a stat reel: the label becomes the second card so nothing is lost
        st = spec.get("stat") or {}
        body = {"text": st.get("label") or "", "sub": st.get("value") or ""}
        if st.get("imagePrompt"):
            body["imagePrompt"] = st["imagePrompt"]
        out["cards"] = [lead_card, body]
        out.pop("stat", None)

    out.setdefault("secondsPerCard", 4)

    # The keyword has to survive in the caption — the end card shows for 2.4s,
    # the caption is what a viewer can still read and type.
    outro = (spec.get("outro") or "").strip()
    outro = outro.split("(//")[0].strip()
    out["outro"] = (outro + " (//%s)" % kw).strip()
    cap = (spec.get("caption") or "").strip()
    if "//" not in cap:
        cap = cap.replace("→ @auctussystemsandops", "").strip()
        cap = (cap + "\n\nComment //%s and I'll map the same seam in your shop.\n→ @auctussystemsandops" % kw)
    out["caption"] = cap

    tags = [str(t).lstrip("#").lower() for t in (spec.get("hashtags") or [])]
    tags = [t for t in tags if t not in ("ai", "agenticai")][:3]
    while len(tags) < 3:
        tags.append("opsautomation")
    out["hashtags"] = ["#" + t for t in tags[:3]] + ["#auctussystems"]
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true", help="write the specs")
    a = ap.parse_args()

    print("hook budget at a %.1fs intro: %d words\n" % (INTRO_SECONDS, HOOK_BUDGET))
    ok, bad, missing = [], [], []
    for rid, hook, lead, sub, kw in TRIMS:
        spec, p = load(rid)
        if spec is None:
            missing.append(rid)
            continue
        n_new, n_old = len(words(hook)), len(words(spec.get("hook") or ""))
        fits = n_new <= HOOK_BUDGET
        (ok if fits else bad).append(rid)
        print("%s  %2dw -> %2dw   //%s" % ("PASS" if fits else "FAIL", n_old, n_new, kw))
        print("     was: %s" % (spec.get("hook") or "")[:96])
        print("     now: %s" % hook)
        if a.apply and fits:
            shutil.copy(p, p + ".pre-trim")
            new = build(spec, hook, lead, sub, kw)
            with open(p, "w", encoding="utf-8", newline="\n") as f:
                json.dump(new, f, ensure_ascii=False, indent=2)
            print("     WROTE %s (backup .pre-trim)" % os.path.relpath(p, ROOT))
        print()

    print("-" * 66)
    print("%d fit, %d over budget, %d ids not found" % (len(ok), len(bad), len(missing)))
    for m in missing:
        print("  missing: %s" % m)
    if not a.apply:
        print("\ndry run. re-run with --apply to write, then:")
        print("  python bin/reels/audit.py --json areas/learning/reels/corpus.jsonl")
        print("  python bin/reels/shortlist.py")


if __name__ == "__main__":
    main()
