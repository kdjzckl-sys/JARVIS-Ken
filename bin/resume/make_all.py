# -*- coding: utf-8 -*-
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_resume import Resume
import content as C

OUT = r"C:\Users\lionelke\Downloads\resume-2026-08"
os.makedirs(OUT, exist_ok=True)

# Type size is no longer a per-variant constant. fit.py searches for the largest
# size each variant can carry on one page (bin/resume/fit.py); FIT_DEFAULT is only
# the fallback for a direct `python make_all.py` run without the fitter.
FIT_DEFAULT = 9.5


def _r(pt):
    """Name and header sizes ride the body size at the ratios the original used
    (2.00x and 1.105x), so a refit rescales the whole hierarchy, not just body."""
    return Resume(body_pt=pt, name_pt=round(pt * 2.00, 2), head_pt=round(pt * 1.105, 2))


def education(r, edu=None, split=False):
    edu = edu or C.EDU
    r.section("Education")
    if split:
        org, _, loc = edu["left"].partition("  |  ")
        r.entry_split(org, loc, edu["sub"], edu["right"])
    else:
        r.entry(edu["left"], edu["right"], edu["sub"])
    r.line(edu["honors"], lead="Honors & Awards: ")


def role(r, meta, bullets):
    r.entry(meta["left"], meta["right"], meta["sub"])
    r.bullets(bullets)


def role_split(r, meta, bullets):
    """MASTER layout (2026-11-03): location moves to the far-right column on line 1, dates to
    the far right of the title line. meta["left"] is "Org  |  Location"."""
    org, _, loc = meta["left"].partition("  |  ")
    r.entry_split(org, loc, meta["sub"], meta["right"])
    r.bullets(bullets)


def project_line(r, meta, bullets):
    """MASTER projects (2026-11-03): one header line, name left + dates right, no subtitle and
    no location -- buys back two lines toward a larger type size."""
    r.entry(meta["left"].partition("  |  ")[0], meta["right"], None)
    r.bullets(bullets)


def skills(r, technical, include_interests=True, extra=(), certs=None, interests=None):
    r.section("Skills, Certifications & Interests")
    rows = [technical] + list(extra) + [certs or C.CERTS, C.LANGS]
    for lead, rest in rows + ([interests or C.INTERESTS] if include_interests else []):
        r.line(rest, lead=lead)


# ---------------------------------------------------------------- MASTER
def master(pt=FIT_DEFAULT, drop=("fomc",), hsf="master", auctus="master", wow="master",
           fomc="short", alt="short", acq="master", lean=True, split=True, vmargin=0.30):
    """TWO-BULLET MINIMUM, 2026-09-21 (Kenneth): "make sure everything I did has 2
    bullet points minimum: this goes for all my resumes not just S&T." Every one-bullet
    set in content.py was split into two, and the one-line PROJ project stub was deleted
    outright -- a one-line project cannot carry two bullets. MASTER, which had no headroom
    at all, OVERFLOWED the page at the 8.75pt floor. The rule converts what used to be a
    bullet trim into an ENTRY cut, and this is the first one it charged. Measured:
        as-is                     OVERFLOWS at the floor
        drop Projects (P72+Crowe) 9.25pt  0.75"  (right on the thin line)
        drop CYC                  8.75pt  0.44"
        drop High Finance Club    8.75pt  0.44"  <- taken
        drop CYC + HFC            9.25pt  0.49"  (two steps, but two entries)
    CYC and HFC measure IDENTICALLY, so the choice is on the merits. HFC went because it
    still ships on FINANCE, S&T, IB and BUY SIDE -- four pages -- while CYC would have been
    down to SALES alone once AI FOUNDER was cut below (it is not, see founder()). Taking
    the two-entry cut for two size steps was rejected on this page specifically, on the
    standing precedent below: MASTER's job is being the complete chronological page, so
    completeness outranks a size step here. MASTER is back AT the 8.75pt floor.
    """
    # 2026-09-02 (Kenneth): "master resume looks good, I would like to remove Primerica from there."
    # Primerica is OFF MASTER (still on FINANCE and SALES). Measured through Word what the freed
    # block buys: approved content as-is -> 9.25pt / 0.44"; + HSF third bullet -> 9.00pt; + Unity
    # full -> back to the 8.75pt floor at 0.72" (the pushed-block signature). The room went to
    # type size: two steps off the floor for the content he had just approved beats one weak
    # bullet. MASTER is no longer AT the floor, but it has one block of headroom, not two.
    # 2026-09-02 (Kenneth): "Put CYC as experience that caused me to start Auctus, keep Projects."
    # With HFC in, MASTER at the floor holds CYC ONLY if three lines come out elsewhere -- measured
    # through Word, every combination of one or two trims overflowed; the only fit is all three:
    #   CYC short (one line) + Unity short (one line, still names Founding Father) + HSF two
    #   bullets (the "Develop sector views" line goes; it is the weakest of the three)
    #   -> 8.75pt, 0.40" slack.
    # Folding the origin into the Auctus founding bullet instead (no CYC entry) was measured too;
    # see the session note in README. The defaults below ARE the shipped MASTER.
    # 2026-09-02: High Finance Club added (Kenneth). MASTER was already at the 8.75pt floor, and
    # with HFC in it OVERFLOWS the page. Measured through Word, every option:
    #   drop CYC            -> 8.75pt, 0.58" slack  (HFC replaces CYC one-for-one; footprint unchanged)
    #   drop Projects       -> 9.00pt, 0.35"
    #   drop CYC + Projects -> 9.75pt, 0.36"
    # CYC came off: one club with one generic bullet, and it still ships on SALES and AI FOUNDER.
    # Projects would have cost Point72 (the credential hunter's board flagged for DRF / HOF /
    # T. Rowe) and Crowe. The `drop` tuple exists so the next forced cut gets measured, not argued.
    # MASTER is the densest variant — it sets the floor on type size for the set,
    # and as of 2026-09-01 it IS the floor: adding Primerica took it 9.25pt -> 8.75pt.
    # It holds one page there and fills it (0.40" slack), so this is dense, not
    # over-stuffed — but there is no headroom left. The next entry added here forces
    # a cut, and these are the two measured for that day (both keep the page legible):
    #   drop STILLMAN from Leadership -> 9.00pt (it survives on FINANCE, where the
    #     markets block is the reason it matters; on MASTER it is the third Leadership
    #     entry behind Hall Street Fund and CYC)
    #   drop the Projects block (Point72 + Crowe) -> 9.25pt
    # Both were rejected on 2026-09-01: MASTER's whole job is being the complete,
    # chronological page, so completeness outranks a size step here specifically.
    # ------------------------------------------------------------------------------
    # 2026-11-03 RESTRUCTURE (Kenneth). Everything above this line is history.
    #   * GPA 3.7 on MASTER only (EDU_MASTER).
    #   * ONE Professional Experience section holds every job, internship and fund seat
    #     ("put the internship experience and everything else all under professional
    #     experience"). Founders lead, then reverse-chronological.
    #   * CYC removed ("remove cyc").
    #   * Leadership = Entrepreneurship Club + Unity Trendsetters Founding Father.
    #   * Projects = the six stock pitches + the venture portfolio (+ FOMC if it fits).
    #   * Skills line adds consulting; certifications lead with Envestnet On Campus.
    # The `drop` tuple still exists so the next forced cut gets measured, not argued.
    # ------------------------------------------------------------------------------
    r = _r(pt)
    if lean:
        # 2026-11-03 (Kenneth: "fix the font size"): MASTER was one line short of 9.75pt.
        # Recovered from rhythm, not content: entry gap 0.38x -> 0.30x body, top/bottom
        # margin 0.35" -> 0.30" (inside the 0.30-0.40" band the build notes call free).
        from docx.shared import Inches
        r.gap_entry = round(pt * 0.30, 2)
        # Same day, "increase the font size": section gap 0.72x -> 0.55x body buys the last
        # sliver of height for 10pt without touching content or the margins again.
        r.gap_section = round(pt * 0.55, 2)
        sec = r.doc.sections[0]
        sec.top_margin = sec.bottom_margin = Inches(vmargin)
    r.header(C.NAME, C.CONTACT)
    education(r, C.EDU_MASTER, split=split)  # GPA 3.7 on MASTER only (Kenneth, 2026-11-03)
    # LEAN (default, 2026-11-03, Kenneth: "get the word count reduced"): every entry reads
    # from content.ML -- same entries, same numbers, fewer words. lean=False rebuilds the
    # 820-word version from the per-entry "master" lists for comparison.
    L = C.ML if lean else None
    rl = role_split if split else role
    r.section("Professional Experience")
    rl(r, C.AUCTUS, L["auctus"] if L else C.AUCTUS_B[auctus])
    rl(r, C.ALTEGO, L["altego"] if L else C.ALTEGO_B[alt])
    rl(r, C.UNITY_MASTER, L["unity"] if L else C.UNITY_MASTER_B)
    rl(r, C.WOW, L["wow"] if L else C.WOW_B[wow])
    rl(r, C.SHU_FIN, L["shu_fin"] if L else C.SHU_FIN_B["short"])
    rl(r, C.ACQ, L["acq"] if L else C.ACQ_B[acq])
    r.section("Leadership")
    # Hall Street Fund moved here from Professional Experience (Kenneth, 2026-11-03: "Hall
    # Street should be under Leadership experience"). It leads the section: Co-VP is the
    # most senior seat on the page.
    rl(r, C.HSF_MASTER if L else C.HSF, L["hsf"] if L else (C.HSF_B["full"][:2] if hsf == "two" else C.HSF_B[hsf]))
    rl(r, C.ECLUB, L["eclub"] if L else C.ECLUB_B)
    rl(r, C.UNITY_LEAD, L["unity_lead"] if L else C.UNITY_LEAD_B)
    r.section("Projects")
    pl = project_line if split else role
    pl(r, C.PITCHES_LEAN if L else C.PITCHES, L["pitches"] if L else C.PITCHES_B)
    pl(r, C.VENTURES_LEAN if L else C.VENTURES, L["ventures"] if L else C.VENTURES_B)
    if "fomc" not in drop:
        role(r, C.FOMC, C.FOMC_B[fomc])
    if L:
        skills(r, C.SKILLS_MASTER_LEAN, certs=C.CERTS_MASTER_LEAN, interests=C.INTERESTS_LEAN)
    else:
        skills(r, C.SKILLS_MASTER, certs=C.CERTS_MASTER)
    return r.save(os.path.join(OUT, "Lionel, Kenneth Resume - MASTER.docx"))


def _master_pre_2026_11_03(pt=FIT_DEFAULT, drop=("prim", "hfc", "crowe", "tfloor", "p72"),
                           cyc="short", unity="short", hsf="two", auctus="full"):
    """The MASTER composition as it stood before the 2026-11-03 restructure, kept so the old
    page can be rebuilt for comparison. Not registered in VARIANTS."""
    r = _r(pt)
    r.header(C.NAME, C.CONTACT)
    education(r, C.EDU_MASTER)
    r.section("Internships & Part-Time Experience")
    role(r, C.UNITY, C.UNITY_B[unity])
    if "prim" not in drop:
        role(r, C.PRIM, C.PRIM_B["short"])
    role(r, C.WOW, C.WOW_B["short"])
    role(r, C.SHU_FIN, C.SHU_FIN_B["short"])
    role(r, C.ACQ, C.ACQ_B["short"])
    r.section("Professional Experience")
    role(r, C.AUCTUS, C.AUCTUS_B[auctus])
    role(r, C.ALTEGO, C.ALTEGO_B["short"])
    if "cyc" not in drop:
        role(r, C.CYC, C.CYC_B[cyc])
    r.section("Leadership")
    role(r, C.HSF, C.HSF_B["full"][:2] if hsf == "two" else C.HSF_B["full"])
    if "hfc" not in drop:
        role(r, C.HFC, C.HFC_B["short"])
    # Stillman Exchange came OFF MASTER 2026-09-01, and it was a forced choice, not a preference:
    # with the Co-VP officer bullet added, MASTER holds Stillman OR that bullet, never both, at
    # any size down to the floor (measured three ways -- long officer line, short officer line,
    # and two-bullet HSF -- all overflow with Stillman present). The officer seat is the more
    # senior fact, and Stillman still ships on FINANCE, where markets writing is what reads.
    # Dropping it alone left 0.72" of white at the floor -- the pushed-block signature -- so the
    # space went straight back into HSF's third bullet rather than being left as dead page.
    if "projects" not in drop:
        # Full entry shape, not the old one-line lead-bullet form: a project listed as a
        # single line cannot carry two bullets, and two bullets minimum is the rule as of
        # 2026-09-21 (Kenneth). Costs vertical space on the page with the least of it.
        r.section("Projects")
        # 2026-09-21: the two original research artifacts were ABSENT from the master
        # page while two team case studies held the section. On the page whose whole job
        # is completeness, the two strongest things he has built were the two missing.
        # Crowe came off to pay for them; Point72 stays as the valuation credential.
        role(r, C.FOMC, C.FOMC_B["short"])
        if "tfloor" not in drop:
            role(r, C.TFLOOR, C.TFLOOR_B["short"])
        if "p72" not in drop:
            role(r, C.P72, C.P72_B["short"])
        if "crowe" not in drop:
            role(r, C.CROWE, C.CROWE_B["short"])
    skills(r, C.SKILLS_TECHNICAL)
    return r.save(os.path.join(OUT, "Lionel, Kenneth Resume - MASTER.docx"))


# ------------------------------------------------- FINANCE (MARKETS + IB/M&A)
def finance(pt=FIT_DEFAULT, hfc="full", hsf="markets", drop=("prim", "crowe", "stillman")):
    """MARKETS S&T and IB M&A merged (2026-09-01, Kenneth's call). One finance
    resume, not two.

    RESTRUCTURED 2026-09-10 (Kenneth) to the standard banking section format:
    Education / Professional Experience / Extracurricular Activities & Projects /
    Leadership / Skills, Certifications & Interests. This replaces the 09-01
    relevance-grouped layout, which led with a single "Finance & Investment
    Experience" block mixing employers, student orgs, and a case competition
    under one heading -- readable, but not the shape a banking screener expects.

    Three placement calls Kenneth made explicitly on 2026-09-10, all of which have
    a defensible opposite; do not reverse them without asking:

      HSF -> LEADERSHIP, not Professional Experience. The Co-VP officer seat is
        the leadership fact on the page, and putting it here makes Leadership a
        real section instead of a stub. The cost, stated at decision time and
        accepted: the Merck thesis and healthcare research -- the strongest
        markets content he has -- now sit in the bottom third.

      PROFESSIONAL EXPERIENCE ordered by RELEVANCE, not date. Acquisition Network
        (ended Mar 2026) leads over Primerica (Aug 2026 - Present) because the
        deal seat is what an S&T/AM/IB reader is looking for. Strict reverse-chron
        was offered and rejected. Primerica still sits BELOW the founder seats --
        the pre-licensing title is load-bearing, see the PRIM note in content.py.

      CYC IS NOT ON THIS PAGE. It was offered back with the Leadership section and
        declined; it ships on MASTER (under Professional Experience, as the Auctus
        origin) and on SALES / AI FOUNDER. Leadership here is HSF alone, which is
        deliberate -- one officer seat beats an officer seat plus filler.

    Crowe came BACK 2026-09-10 (Kenneth) as a full entry alongside Point72, which
    was promoted from a hardcoded stub in this file to C.P72 in content.py. Both
    now use the entry+bullet shape rather than the PROJ lead-bullet shape; PROJ
    still serves SALES and AI FOUNDER, so keep the two in sync (see content.py).

    WOW Brand stays OFF this variant (dropped 2026-09-01 for fit): podcast guest
    acquisition is the weakest signal on a page read by S&T/AM/IB, and it leads
    the SALES variant where outbound IS the point."""
    r = _r(pt)
    r.header(C.NAME, C.CONTACT)
    education(r)
    r.section("Professional Experience")
    role(r, C.ACQ, C.ACQ_B["deep"])
    role(r, C.AUCTUS, C.AUCTUS_B["full"])
    role(r, C.ALTEGO, C.ALTEGO_B["short"])
    if "prim" not in drop:
        role(r, C.PRIM, C.PRIM_B["short"])
    if "shufin" not in drop:
        role(r, C.SHU_FIN, C.SHU_FIN_B["full"])
    r.section("Extracurricular Activities & Projects")
    role(r, C.HFC, C.HFC_B[hfc])
    if "stillman" not in drop:
        role(r, C.STILLMAN, C.STILLMAN_B["markets"])
    role(r, C.P72, C.P72_B["short"])
    # 2026-09-21: Crowe out, the FOMC engine in. A business-model and go-to-market case
    # competition is the one item on a finance page that is not finance work; the rates
    # model is the only item on any page a screener has not seen from someone else.
    if "fomc" not in drop:
        role(r, C.FOMC, C.FOMC_B["short"])
    if "crowe" not in drop:
        role(r, C.CROWE, C.CROWE_B["short"])
    r.section("Leadership")
    role(r, C.HSF, C.HSF_B[hsf])
    skills(r, C.SKILLS_TECHNICAL)
    return r.save(os.path.join(OUT, "Lionel, Kenneth Resume - FINANCE.docx"))


# ----------------------------------------------------------------- SALES
def sales(pt=FIT_DEFAULT):
    """General sales resume (2026-09-01, Kenneth's call) -- deliberately NOT tuned
    to SaaS, institutional, or field sales, so one page carries SDR/BD/AE-type
    applications across verticals.

    The no-activity rule here is about SOURCE, not about the word. For WOW and
    Auctus it can claim pipeline built and a client closed but never activity:
    `areas/internships/lambo/log.csv` (the D2D funnel) is empty and the speed-dial
    console has one logged call ever, so dials, doors, meetings booked, and
    conversion rates do not exist as facts for those seats, and any such number
    would be fabrication under areas/career/ROLE-SPEC.md. Primerica's 10-15
    appointments and 100+ contacts per week are a different class of fact -- stated
    by Kenneth 2026-09-01, the same provenance as the Acquisition Network 150+/70+
    figures -- so they ship, and they are the only real activity evidence on the page. The Sales skills line names
    process, never volume, and never a CRM vendor -- the pipeline system is
    self-built, so "Salesforce"/"HubSpot" would both be untrue.

    Acquisition Network sits in this section on purpose: deal sourcing IS
    top-of-funnel origination, and it is the only seat here with a named employer
    doing outbound at volume."""
    r = _r(pt)
    r.header(C.NAME, C.CONTACT)
    education(r)
    r.section("Sales & Business Development")
    role(r, C.PRIM, C.PRIM_B["full"])
    role(r, C.WOW, C.WOW_B["full"])
    role(r, C.AUCTUS, C.AUCTUS_B["sales"])
    role(r, C.ACQ, C.ACQ_B["full"])
    # Accounts Payable came off 2026-09-21: it was a whole section heading carrying one
    # clerical entry on a page selling outbound. It survives on MASTER and FINANCE.
    r.section("Professional Experience")
    role(r, C.ALTEGO, C.ALTEGO_B["short"])
    r.section("Leadership")
    role(r, C.CYC, C.CYC_B["full"])
    role(r, C.HSF, C.HSF_B["short"])
    r.section("Projects")
    role(r, C.CROWE, C.CROWE_B["short"])
    skills(r, C.SKILLS_SALES, extra=[C.SKILLS_SALES_TECH])
    return r.save(os.path.join(OUT, "Lionel, Kenneth Resume - SALES.docx"))


# ------------------------------------------------------- AI / FOUNDER-EDGE
def founder(pt=FIT_DEFAULT, drop=("shufin", "p72", "crowe"), fomc="full", auctus="tech"):
    """TWO-BULLET MINIMUM, 2026-09-21 (Kenneth). This page took the hardest hit of the
    seven: it carried FOUR one-bullet entries (Accounts Payable, Acquisition Network,
    Hall Street Fund, CYC) plus the two one-line PROJ stubs, so the rule added six
    bullets at once and it OVERFLOWED at the floor. It needed TWO entry cuts, and this
    is where the `drop` tuple comes from -- founder() had no cut lever before today.

    Every pair measured IDENTICALLY through Word -- 8.75pt, 0.54" -- so the fitter is
    silent here and the choice is entirely on the merits:
        -shufin -p72      8.75pt  0.54"   <- taken
        -shufin -crowe    8.75pt  0.54"
        -shufin -cyc      8.75pt  0.54"
        -p72 -crowe       8.75pt  0.54"
        -cyc -p72         8.75pt  0.54"
    Trimming Auctus from the 4-bullet "tech" list instead of cutting an entry was also
    measured and does NOT work: `auctus full` OVERFLOWS with or without a second cut.
    The tech list is the page.

    WHY THESE TWO, on a page read by VC fellowships and startups behind a builder gate:
      Accounts Payable -- invoice processing is the most clerical line here and the
        least builder-shaped thing on the page. It survives on MASTER, FINANCE, IB,
        BUY SIDE and SALES.
      Point72 -- a Li Auto equity pitch is investment work, not building. It survives
        on MASTER, FINANCE, S&T, IB and BUY SIDE.
    What this deliberately KEEPS: Crowe (a business model, a go-to-market, and a budget
    is founder-shaped work, unlike the equity pitch) and CYC (cutting it here would have
    left it on SALES alone, since MASTER was cut the same day and HFC was the entry that
    went there instead)."""
    r = _r(pt)
    r.header(C.NAME, C.CONTACT)
    education(r)
    r.section("Founded Companies")
    role(r, C.AUCTUS, C.AUCTUS_B[auctus])
    role(r, C.ALTEGO, C.ALTEGO_B["full"])
    r.section("Internships & Part-Time Experience")
    role(r, C.WOW, C.WOW_B["full"])
    if "shufin" not in drop:
        role(r, C.SHU_FIN, C.SHU_FIN_B["short"])
    if "acq" not in drop:
        role(r, C.ACQ, C.ACQ_B["short"])
    r.section("Leadership")
    role(r, C.HSF, C.HSF_B["short"])
    if "cyc" not in drop:
        role(r, C.CYC, C.CYC_B["full"])
    r.section("Projects")
    # 2026-09-21: the order-book simulator joined the rates engine here and Crowe came
    # off. On a page behind a builder gate a TypeScript matching engine and a
    # dependency-free Python model ARE the portfolio; a business-model case is not code.
    role(r, C.FOMC, C.FOMC_B[fomc])
    if "tfloor" not in drop:
        role(r, C.TFLOOR, C.TFLOOR_B["short"])
    if "crowe" not in drop:
        role(r, C.CROWE, C.CROWE_B["short"])
    if "p72" not in drop:
        role(r, C.P72, C.P72_B["short"])
    skills(r, C.SKILLS_BUILD)
    return r.save(os.path.join(OUT, "Lionel, Kenneth Resume - AI FOUNDER.docx"))


# =====================================================================
# THE 2026-09-18 SPLIT -- three niche pages under FINANCE
#
# Kenneth merged MARKETS S&T and IB M&A into one FINANCE page on 2026-09-01. This
# splits them again, and adds a third. The reason is not a preference reversal; it
# is a measurement. `bin/resume/learn.py` reads the 110 role files on the career
# board, computes a niche per role from employer+title (the board's own `lane:` is
# too coarse -- `s-and-t` holds Citi Markets S&T, Evercore M&A, Point72 Academy,
# T. Rowe equity research and Optiver quant in one bucket), and counts:
#
#     st     Sales & Trading / Markets            17 roles
#     quant  Quant Trading & Research             18 roles
#     am     Asset Management / Equity Research   10 roles
#     ib     Investment Banking / M&A              9 roles
#     hf     Hedge Fund / Multi-Strategy           7 roles
#
# FINANCE was attached to 44 of those 61. One page cannot lead with a trading floor,
# a deal process, and a stock pitch at once -- it carries their intersection, which
# is smaller than any of them.
#
# WHY THERE IS NO SEPARATE HEDGE-FUND PAGE. This was the one real question, and the
# answer came out of the term data, not taste. The hedge-fund postings' distinctive
# vocabulary against the board background is `credit`, `rates`, `capital`,
# `partners`; asset management's is `equity`, `portfolio`, `asset`, `fund`,
# `healthcare`, `private`. Kenneth has equity evidence -- Merck, healthcare
# coverage, Li Auto -- and ZERO credit or rates evidence anywhere in content.py.
# So a hedge-fund page would differ from an asset-management page only in the words
# he cannot honestly write. The two get one page, BUYSIDE-SELLSIDE, which is the honest
# shape of what he has. It becomes two pages the day there is credit or rates work
# behind it, not before.
#
# WHY THERE IS NO QUANT PAGE, despite quant being the LARGEST niche at 18 roles.
# Same test, opposite result. Its distinctive terms are `quantitative`,
# `mathematical`, `software`, `engineering`, `field`, `major` -- and learn.py sorts
# the misses into PACKAGING (in content.py, off this page) and EVIDENCE (nowhere in
# content.py). Every quant miss is EVIDENCE. There is no coursework line, no
# probability or stochastic-calculus record, no competition result, no quant
# project in content.py -- so a quant page would be the AI FOUNDER page with a
# different heading, and the gap is real work, not composition. Twelve of those 18
# are insight//open-house programs anyway, which read a profile, not a page; they
# route to S&T.
#
# HOW TO CHECK THIS DECISION LATER: `python bin/resume/learn.py` after any content
# change. Coverage per niche is the number that moves.


# ------------------------------------------------------- S&T / MARKETS
def markets(pt=FIT_DEFAULT, drop=("shufin", "prim", "stillman"),
            hsf="short", hfc="short", fomc="st", tfloor="two"):
    """The 17 s-and-t roles plus the 18 quant ones: Citi Markets S&T, Evercore
    Equities, the three Fed internships, Goldman Emerging Leaders, JPM, Morgan
    Stanley Early Insights, Deutsche Bank FIC, Blackstone Future Leaders.

    RESTRUCTURED 2026-09-21 (Kenneth) to two content sections: Professional
    Experience, then Extracurricular Activities & Projects -- the same two headings,
    spelled the same way, as FINANCE and IB. This replaces the
    relevance-grouped layout that led with "Markets & Investment Experience" --
    one heading over Hall Street Fund, the FOMC model, the trading-floor sim,
    Point72 and High Finance Club, none of which are employers. The new shape is
    the one a markets screener expects, and it matches FINANCE and IB.

    THE COST, stated at decision time and accepted: the fund research -- the
    Merck thesis, the healthcare coverage, the sector views -- no longer leads.
    It sits under the second heading, below the employer block. On a page read by
    a trading desk that research IS the pitch, and the previous layout existed
    specifically to put it first. Hall Street Fund still leads its own section, so
    it is the first thing under that heading, not buried inside it. Do not reverse
    this without asking.

    There is deliberately NO Leadership section here. HSF's Co-VP seat is the one
    officer fact on the page and it ships inside the entry's title line; a third
    heading holding one entry is a stub, and the fund's research is why it is on a
    markets page at all.

    STILLMAN EXCHANGE CAME OFF 2026-09-21 (Kenneth, direct instruction) -- not a
    fit trade. Note what it costs, because the previous docstring argued the
    opposite and the argument was not wrong: weekly published equity and macro
    research on rate decisions, earnings, and policy was the closest thing on the
    page to the actual job. It still ships on FINANCE and BUYSIDE-SELLSIDE. The freed
    block goes back to the fitter; see the size table below, which predates the
    cut and is now a floor, not a ceiling.

    ACCOUNTS PAYABLE CAME OFF 2026-09-18 when the FOMC engine went on, and it was the
    fitter's call. With the rates model in at three bullets the page OVERFLOWED at the
    8.75pt floor; measured through Word:
        fomc 3 bullets, everything in     OVERFLOWS
        fomc 3 bullets, no Primerica      8.75pt  0.88"  (thin, at the floor)
        fomc 3 bullets, no Prim + no AP   9.25pt  0.79"  (still thin)
        fomc 2 bullets, everything in     8.75pt  0.42"  (at the floor)
        fomc 2 bullets, no AP             9.25pt  0.46"  <- taken
    Two size steps AND the fullest page, and the trade is right on the merits too:
    invoice processing is the most clerical line on a markets page and it survives on
    MASTER, FINANCE, IB and SALES. The bullet that came off the FOMC entry is the
    methodology one (point-in-time vintages, walk-forward, baselines fixed first); its
    substance is folded into the first bullet, so nothing measured is lost.

    Everything else is in by default, and that is a measurement, not a preference.
    Moving High Finance Club up out of Leadership removed a section heading -- an
    indivisible block -- and the page went to 9.75pt with 1.00" of white, past the
    0.75" thin-page line. Measured through Word:
        without Primerica  9.75pt  1.00"   (thin)
        with Primerica     9.75pt  0.35"   <- taken
    Primerica costs no size step at all and turns a page that reads short into one
    that reads full. It is the weakest markets fact on the page and it is still
    worth more than an inch of dead paper.

    THE HIGH FINANCE CLUB MENTEE BULLET CAME OFF 2026-09-18 to pay for the Trading
    Floor entry, and it was the cheapest thing on the page by a wide margin. One
    Trading Floor bullet costs THREE size steps unpaid (9.75 -> 9.00); every way of
    paying for it was measured through Word:
        no Trading Floor (baseline)          9.75pt  0.54"
        tfloor short, nothing else cut       9.00pt  0.38"   (three steps)
        tfloor two,   nothing else cut       8.75pt  0.74"   (floor AND thin)
        tfloor full,  nothing else cut       8.75pt  0.47"   (floor)
        tfloor two,   HSF -> short bullets   9.25pt  0.46"
        tfloor short, HFC -> short bullets   9.25pt  0.46"   <- taken
    The two 9.25pt rows measure identically, so the choice is on the merits and not
    on the fitter. Buying a second microstructure bullet with the Hall Street Fund's
    markets bullets trades published equity and macro research -- employer-adjacent,
    the closest thing on the page to the job -- for more of a personal project, on the
    one page whose docstring above says the fund research IS the pitch. The HFC bullet
    that goes instead reads "Mentee in the club's mentorship program, coached by an
    assigned mentor": being mentored is not evidence of work, and it was the only line
    on the page that described something done TO Kenneth rather than by him. Note what
    this does NOT remove -- `HFC_B["short"]` still ends "coached as a mentee on
    financial modeling and networking", and the title line still reads "Mentorship
    Program Mentee". The mentee fact survives as a clause; it stops being a bullet of
    its own. The ExxonMobil/Pioneer M&A analysis -- the half of HFC that is work --
    stays and now leads the entry alone.

    NOTE the pattern, because it is now three for three: the entry that had to come off
    was not the one that felt expendable, it was the one the fitter priced cheapest.
    Accounts payable, the Primerica line, and now the mentee bullet."""
    # 2026-11-12 (Kenneth: "keep it to 2 bullet points and the em dashes have to go include my
    # Bd internship at WOW brand"). Every entry is exactly 2 bullets, the page holds zero em
    # dashes (S&T-only keys in content.py, shared lists untouched), and WOW Brand is back after
    # being dropped for fit on 2026-09-01. WOW sits second: employer seats lead by relevance (the
    # deal seat first, per the standing precedent), then the founder seats. It runs the MASTER
    # bullets Kenneth approved 2026-11-03 ($3M+ close leads), the sales evidence an S&T reader
    # wants. Cut to pay for it: ACQ "deep" third bullet (sector view), FOMC third (leak
    # methodology, folded into bullet 1), Trading Floor third (Almgren-Chriss, folded into
    # bullet 1 via "two"), HSF third (sector views).
    r = _r(pt)
    r.header(C.NAME, C.CONTACT)
    education(r)
    r.section("Professional Experience")
    role(r, C.ACQ_ST, C.ACQ_B["full"])
    if "wow" not in drop:
        role(r, C.WOW_ST, C.WOW_B["master"])
    role(r, C.AUCTUS, C.AUCTUS_B["st"])
    role(r, C.ALTEGO, C.ALTEGO_B["st"])
    if "prim" not in drop:
        role(r, C.PRIM, C.PRIM_B["short"])
    if "shufin" not in drop:
        role(r, C.SHU_FIN, C.SHU_FIN_B["short"])
    # Heading spelled exactly as on FINANCE and IB. It read "Projects &
    # Extracurricular Activities" until 2026-09-21; the same section under two names
    # across three pages is the kind of drift a screener reading two of them notices.
    r.section("Extracurricular Activities & Projects")
    # 2026-09-21, on Kenneth's instruction to weight every page by what actually
    # separates him. THE TWO RESEARCH ARTIFACTS LEAD THIS SECTION. They were third and
    # fourth in it, below two student organizations, in the bottom third of the page.
    # On a page read by a trading desk they are the only two items no other sophomore
    # applicant is holding: an ordered-logit reaction function scored walk-forward on
    # 233 meetings, and a limit order book calibrated against 1.2 million real ITCH
    # messages. Both now run their FULL bullet sets -- the third bullet on each is the
    # methodology bullet, which is the part that reads as research rather than as a
    # project. HSF follows, and still leads every non-project entry.
    if "fomc" not in drop:
        role(r, C.FOMC, C.FOMC_B[fomc])
    if "tfloor" not in drop:
        # Microstructure sits directly under the rates model because the two answer
        # the two halves of a markets interview: what the Fed does, and what happens
        # inside the book when it does it.
        role(r, C.TFLOOR, C.TFLOOR_B[tfloor])
    # The officer seat and the fund research. Placed against its date on purpose --
    # High Finance Club started a month later -- and it outranks it on both counts.
    role(r, C.HSF, C.HSF_B[hsf])
    if "stillman" not in drop:
        role(r, C.STILLMAN, C.STILLMAN_B["markets"])
    if "hfc" not in drop:
        role(r, C.HFC, C.HFC_B[hfc])
    if "p72" not in drop:
        role(r, C.P72_ST, C.P72_B["short"])
    skills(r, C.SKILLS_TECHNICAL, certs=C.CERTS_ST)
    return r.save(os.path.join(OUT, "Lionel, Kenneth Resume - S&T.docx"))


# --------------------------------------------------- INVESTMENT BANKING
def banking(pt=FIT_DEFAULT, drop=("prim", "crowe", "stillman"), hfc="full", hsf="full"):
    """The 9 ib roles: Evercore Strategic Advisory M&A, PwC Deals financial due
    diligence, Santander CIB (both), Truist Securities IB, Stifel, Nomura,
    Houlihan Lokey corp dev.

    This page is ordered by the deal process, which is why it keeps the standard
    banking section shape Kenneth set for FINANCE on 2026-09-10 -- that structure
    was chosen for a banking screener in the first place, and it stays.

    High Finance Club runs FULL here, not short. The ExxonMobil / Pioneer analysis
    is the single most banking-shaped thing on any of his pages: a named, public,
    checkable transaction at $59.5B all-stock and $64.5B enterprise value. On a
    page read by an M&A group that is the credential; on the markets page it is a
    sector view. Same fact, different weight, which is the whole argument for
    splitting.

    Acquisition Network leads Professional Experience on relevance rather than
    date, exactly as on FINANCE: it is the only seat where he read CIMs, P&Ls and
    full financial statements against a live mandate."""
    r = _r(pt)
    r.header(C.NAME, C.CONTACT)
    education(r)
    r.section("Professional Experience")
    role(r, C.ACQ, C.ACQ_B["deep"])
    role(r, C.AUCTUS, C.AUCTUS_B["full"])
    role(r, C.ALTEGO, C.ALTEGO_B["short"])
    if "prim" not in drop:
        role(r, C.PRIM, C.PRIM_B["short"])
    if "shufin" not in drop:
        role(r, C.SHU_FIN, C.SHU_FIN_B["short"])
    # Ongoing organizations, then dated one-off work -- identical order to FINANCE.
    # Stillman ran LAST here until 2026-09-21, below two Oct 2025 case studies while
    # the same entry ran second on FINANCE. Nothing argued for the difference; it was
    # drift, and a reader holding both pages sees it.
    r.section("Extracurricular Activities & Projects")
    role(r, C.HFC, C.HFC_B[hfc])
    if "stillman" not in drop:
        role(r, C.STILLMAN, C.STILLMAN_B["full"])
    role(r, C.P72, C.P72_B["short"])
    if "crowe" not in drop:
        role(r, C.CROWE, C.CROWE_B["short"])
    r.section("Leadership")
    role(r, C.HSF, C.HSF_B[hsf])
    skills(r, C.SKILLS_TECHNICAL)
    return r.save(os.path.join(OUT, "Lionel, Kenneth Resume - IB.docx"))


# ------------------------------------------------------------ BUYSIDE-SELLSIDE
def buyside(pt=FIT_DEFAULT, drop=("crowe", "prim", "shufin", "stillman"),
            hsf="buyside", fomc="two"):
    """The 10 am roles AND the 7 hf roles -- one page, for the reason in the block
    comment above: the only vocabulary separating them is credit and rates, and
    there is no credit or rates evidence to write.

    Covers T. Rowe Price equity research, PGIM public and private credit, Churchill
    portfolio analytics, Houlihan Lokey portfolio valuation, Tulane's investment
    office, Evercore wealth management -- and Point72 Academy, Verition, Bridgewater
    investment associate, Garda, Two Sigma, Citadel.

    Built around one question a buy-side reader is actually asking: has he ever
    formed a view on a named security, written it down, and defended it to someone
    whose job was to break it. The answer is the Merck thesis, so it leads, and the
    Li Auto case study sits directly under it as the second instance of the same
    motion -- model, value, take a side, state the risk. Acquisition Network follows
    because screening 300+ companies through CIMs and full financial statements is
    diligence, which is the other half of the seat.

    Point72 runs as a full entry rather than the one-line PROJ form: on this page
    the valuation work is evidence, not a footnote.

    CROWE IS OFF BY DEFAULT, and it was measured, not preferred. With every block
    in, this page first fit at 8.75pt -- the floor -- while still leaving 0.69" of
    white: the over-stuffed signature, where space is lost to indivisible page-break
    blocks rather than to content. All four single-block cuts were measured through
    Word:
        as-is              8.75pt  0.69"
        drop Primerica     9.25pt  0.74"
        drop Accounts Pay. 9.25pt  0.74"
        drop Crowe         9.25pt  0.60"   <- taken
        drop Prim + AP     9.75pt  0.85"   (thin: past the 0.75" line)
    Crowe buys the same two size steps as the other two AND leaves the least white,
    and it is the right thing to lose here on the merits: a business-model and
    go-to-market case competition is the one item on the page that is not an
    investment judgement. Point72's Li Auto case does that job, and it stays."""
    r = _r(pt)
    r.header(C.NAME, C.CONTACT)
    education(r)
    r.section("Investment Experience")
    # 2026-09-21 (Kenneth): Hall Street Fund and the FOMC engine both cut to TWO bullets
    # on this page. HSF loses "Develop sector views ..." -- the officer bullet and the
    # Merck thesis are the two that carry the seat. FOMC runs its "two" list, which keeps
    # the model and the published loss to the futures strip and drops the leak-closing
    # methodology bullet.
    role(r, C.HSF, C.HSF_B[hsf][:2])
    role(r, C.P72, C.P72_B["short"])
    # The buy-side mentorship bullet: modeling, pitch decks, presentation, equity research.
    role(r, C.HFC, C.HFC_B["buyside"])
    if "fomc" not in drop:
        role(r, C.FOMC, C.FOMC_B[fomc])
    if "tfloor" not in drop:
        # Added 2026-09-21, and the rename is what justifies it. This page covers the
        # SELL side now, and a two-sided limit order book with a market-making seat and
        # an execution seat scored against Almgren-Chriss IS sell-side trading -- it was
        # off a page called BUY SIDE for a reason that stopped applying the day the page
        # changed name. It also refills the three cuts made the same day (Stillman off,
        # HSF and FOMC to two bullets), which left 1.04" of white at 9.75pt.
        role(r, C.TFLOOR, C.TFLOOR_B["two"])
    if "stillman" not in drop:
        role(r, C.STILLMAN, C.STILLMAN_B["markets"])
    if "crowe" not in drop:
        role(r, C.CROWE, C.CROWE_B["short"])
    r.section("Professional Experience")
    role(r, C.ACQ, C.ACQ_B["deep"])
    role(r, C.AUCTUS, C.AUCTUS_B["full"])
    role(r, C.ALTEGO, C.ALTEGO_B["short"])
    if "prim" not in drop:
        role(r, C.PRIM, C.PRIM_B["short"])
    if "shufin" not in drop:
        role(r, C.SHU_FIN, C.SHU_FIN_B["short"])
    # This page runs its OWN technical line. See SKILLS_BUYSIDE in content.py: editing
    # the shared SKILLS_TECHNICAL costs a size step on four variants at once and makes
    # FINANCE overflow, so a buy-side-only claim gets a buy-side-only line.
    skills(r, C.SKILLS_BUYSIDE)
    return r.save(os.path.join(OUT, "Lionel, Kenneth Resume - BUYSIDE-SELLSIDE.docx"))


def buyside_pe(pt=FIT_DEFAULT, drop=("fomc",)):
    """BUYSIDE-SELLSIDE tailored to a small private-equity / VC / SMB-advisory seat.
    Built 2026-10-29 for Cronus Capital Management's remote Private Equity Intern
    posting (Kenneth: "tailor my buy-sellside resume to this job"). Reusable for any
    lower-middle-market PE or search-style seat.

    SAME APPROVED TEXT, NEW READ ORDER. Nothing here is new copy: every list is an
    existing content.py list, and SKILLS_PE is a reselection of the two existing
    technical lines. What changes is what a PE reader meets first:
      1. Acquisition Network leads, as "deep": 300+ targets through CIMs, P&Ls and
         full statements, 100+ to pre-LOI against mandate criteria. That is the
         diligence and transaction-process line the posting asks for.
      2. The Merck thesis and the Li Auto model follow: the investment memo and the
         three-statement / DCF / comps work.
      3. High Finance Club runs its buy-side list (modeling, pitch-deck construction,
         presentation, equity research coaching), the posting's "pitch materials".
      4. Auctus runs FULL under Founded Companies: an AI-implementation consultancy
         scoped through discovery calls with owner-operators is the closest thing on
         any page to "guides SMBs ... tailored consulting engagements" in a
         technology-driven shop. Alt. Ego carries the venture/fintech-interest line.
    OFF: the Trading Floor sim (sell-side trading, no PE reader weight). The FOMC
    engine is off by default and is the first thing to add back if the fitter
    reports more than 0.75" of white (it is the "data analysis tools" evidence)."""
    r = _r(pt)
    r.header(C.NAME, C.CONTACT)
    education(r)
    r.section("Deal & Investment Experience")
    role(r, C.ACQ, C.ACQ_B["deep"])
    role(r, C.HSF, C.HSF_B["buyside"][:2])
    role(r, C.P72, C.P72_B["short"])
    role(r, C.HFC, C.HFC_B["buyside"])
    if "fomc" not in drop:
        role(r, C.FOMC, C.FOMC_B["two"])
    r.section("Founded Companies")
    role(r, C.AUCTUS, C.AUCTUS_B["full"])
    role(r, C.ALTEGO, C.ALTEGO_B["short"])
    skills(r, C.SKILLS_PE)
    return r.save(os.path.join(OUT, "Lionel, Kenneth Resume - BUYSIDE-SELLSIDE (PE).docx"))


def strategy(pt=FIT_DEFAULT, drop=("p72",)):
    """Strategy-consulting page. Built 2026-11-02 for Advantage Solutions' "One Advantage
    Shared Services Summer Internship 2027 - Strategy Consulting" (remote, $23/hr, Growth
    team). Kenneth: "tailor one of my resumes to this job description". Reusable for any
    corporate-strategy, growth, or consulting-style internship.

    SAME APPROVED TEXT, NEW READ ORDER, with two exceptions, both commented in content.py:
    WOW_B["closed"] (Kenneth's $3M+ statement, 11-02) and SKILLS_STRATEGY.
      1. Consulting first. CYC is the one consulting seat with a client (Cramer Connect),
         and Crowe is the business-model / go-to-market / $1.1M budget case. Together they
         cover the posting's "structured analyses, opportunity assessments, business cases".
      2. Acquisition Network runs "full": 300+ businesses assessed through CIMs and P&Ls for
         quality and fit. That is "evaluate potential new markets, partnerships, commercial
         opportunities" in deal language.
      3. Auctus runs FULL under Founded Companies: gap research across 10+ industries and
         discovery calls with owner-operators, which match the posting's "market, industry,
         customer, and competitive research" and "AI-enabled tools" lines.
      4. WOW runs under Sales & Business Development. Advantage is a sales and marketing
         agency, so the closed-business line is what this reader recognises.
    OFF by default: Point72 (the first block to add back with `--add p72` if the fitter
    reports white). Stillman, Primerica, Accounts Payable, FOMC and Trading Floor are off,
    because none of them speaks to a growth-strategy reader."""
    r = _r(pt)
    r.header(C.NAME, C.CONTACT)
    education(r)
    r.section("Strategy & Consulting Experience")
    role(r, C.CYC, C.CYC_B["full"])
    role(r, C.CROWE, C.CROWE_B["short"])
    role(r, C.ACQ, C.ACQ_B["full"])
    if "p72" not in drop:
        role(r, C.P72, C.P72_B["short"])
    r.section("Founded Companies")
    role(r, C.AUCTUS, C.AUCTUS_B["full"])
    role(r, C.ALTEGO, C.ALTEGO_B["short"])
    r.section("Sales & Business Development")
    role(r, C.WOW, C.WOW_B["closed"])
    r.section("Leadership")
    role(r, C.HSF, C.HSF_B["short"])
    skills(r, C.SKILLS_STRATEGY)
    return r.save(os.path.join(OUT, "Lionel, Kenneth Resume - STRATEGY.docx"))


def rbc_conduit(pt=FIT_DEFAULT, drop=("p72", "alt")):
    """S&T page tailored to RBC Capital Markets' 2027 Global Markets Summer Analyst,
    Origination (Conduit Finance, Wilmington DE, R-0000188791). Built 2026-11-02, Kenneth:
    "apply to rbc ... tailor it to them". The posting describes a junior trader on daily
    ABCP issuance and pricing, plus structuring and research on asset classes and peer issuers.

    Keeps MARKETS' employer-first shape (Kenneth 09-21: don't reverse it without asking).
    Changes against MARKETS, all using existing approved text:
      1. The FOMC engine leads the projects. Commercial paper is priced off the short end,
         and the Fed reaction function is the short end.
      2. Acquisition Network runs "deep", because customer concentration and earnings
         durability are how a securitization desk reads the receivables it funds.
      3. WOW goes on as "closed" (Kenneth's $3M+, 11-02). The seat builds pitch books for
         origination clients and ABCP investors, so it has a client side.
      4. SKILLS_FUNDING replaces SKILLS_TECHNICAL. It puts statements, financial math and
         programming first, matching the posting's nice-to-haves.
    OFF by default: Point72 and Alt. Ego (equity-research case and consumer app; no funding-desk
    reader weight), High Finance Club (an M&A retrospective), Primerica, AP, Stillman."""
    r = _r(pt)
    r.header(C.NAME, C.CONTACT)
    education(r)
    r.section("Professional Experience")
    role(r, C.ACQ, C.ACQ_B["deep"])
    role(r, C.WOW, C.WOW_B["closed"])
    role(r, C.AUCTUS, C.AUCTUS_B["short"])
    if "alt" not in drop:
        role(r, C.ALTEGO, C.ALTEGO_B["short"])
    r.section("Extracurricular Activities & Projects")
    role(r, C.FOMC, C.FOMC_B["full"])
    role(r, C.TFLOOR, C.TFLOOR_B["two"])
    role(r, C.HSF, C.HSF_B["markets"])
    if "p72" not in drop:
        role(r, C.P72, C.P72_B["short"])
    skills(r, C.SKILLS_FUNDING)
    return r.save(os.path.join(OUT, "Lionel, Kenneth Resume - S&T (RBC Conduit).docx"))


def evercore_isi(pt=FIT_DEFAULT, drop=("alt",)):
    """S&T page tailored to Evercore ISI's 2028 Equities: Sales & Trading Summer Intern
    Program (New York). Built 2026-11-02, Kenneth: "apply to evercore tailor it to them".
    ISI sells independent equity research. The rotation covers Cash, Electronic, Options and
    Program, and the packet commits to SALES.

    Keeps MARKETS' employer-first shape. Changes against MARKETS, all using existing approved text:
      1. WOW leads Professional Experience as "closed" (Kenneth's $3M+, 11-02). On a page
         that commits to sales, a closed number is the one sales fact a desk reads first.
      2. The equity-research evidence leads the second section: Hall Street Fund
         (healthcare coverage, Merck thesis, defended to committee), then Point72 (the Li
         Auto model and Buy-rated pitch). That's ISI's product at a student's scale.
      3. The Trading Floor sim follows ("two"). Electronic and Program are the systematic
         half of the rotation, and the order book is the only evidence on any page for them.
      4. SKILLS_BUYSIDE: equity research leads, and the line names equity and rates.
    FOMC is ON at "two". Without it the fitter measured 10.25pt with 1.10" of white, so the
    page was short on content. It's ISI's macro-and-policy beat at a student's scale.
    OFF by default: Alt. Ego, High Finance Club, Primerica, AP, Stillman."""
    r = _r(pt)
    r.header(C.NAME, C.CONTACT)
    education(r)
    r.section("Professional Experience")
    role(r, C.WOW, C.WOW_B["closed"])
    role(r, C.ACQ, C.ACQ_B["deep"])
    role(r, C.AUCTUS, C.AUCTUS_B["short"])
    if "alt" not in drop:
        role(r, C.ALTEGO, C.ALTEGO_B["short"])
    r.section("Extracurricular Activities & Projects")
    role(r, C.HSF, C.HSF_B["markets"])
    role(r, C.P72, C.P72_B["short"])
    role(r, C.TFLOOR, C.TFLOOR_B["two"])
    if "fomc" not in drop:
        role(r, C.FOMC, C.FOMC_B["two"])
    skills(r, C.SKILLS_BUYSIDE)
    return r.save(os.path.join(OUT, "Lionel, Kenneth Resume - S&T (Evercore ISI).docx"))


def bbva_gtb(pt=FIT_DEFAULT, drop=("cyc", "p72")):
    """AI FOUNDER page tailored to BBVA's 2027 GTB Advisory Data & AI Summer Internship
    (Corporate & Investment Banking, New York, $35/hr; LinkedIn 4485772562). Built 2026-11-11,
    Kenneth 11-11: "create me resumes for each of these job postings". The seat supports
    the Data & AI pillar of Global Transaction Banking Advisory: large datasets, dashboards,
    forecasting and predictive models, pipelines and scripts, and generative-AI prototypes,
    with Working Capital Advisory and Sustainability as the side pillars.

    Base is AI FOUNDER because its read order is already a builder's: Auctus "tech" (agent
    systems, the sourcing and verification pipeline, the scoring gate, Python and Postgres)
    is the closest thing on any page to "design and implement AI-enabled solutions".
    This isn't a markets page, so MARKETS' employer-first shape doesn't apply.

    SAME APPROVED TEXT, NEW READ ORDER. Every list is an existing content.py list. The only
    addition is SKILLS_DATA_AI, a pure reorder of SKILLS_BUILD's own tokens.
      1. Projects moves up from last to second, right under Founded Companies, and the
         FOMC engine runs FULL. An ordered-logit model fitted on 36 years of decisions and
         scored walk-forward is the posting's "forecasting and predictive models using
         historical and current data". The third bullet (point-in-time vintages, baselines
         fixed first) is its "attention to detail ... with data, code".
      2. The Trading Floor sim follows ("short"). It was calibrated against 1.2 million real
         NASDAQ messages, and the tape falsified 5 parameters. That is the posting's "large and
         complex datasets" and "develop prototypes ... evaluate their effectiveness".
         Crowe stays off, as on the base.
      3. Acquisition Network leads the internships, moved up from last. "Investment Banking
         Intern" reads first in a CIB division, and CIMs, P&Ls and full financial statements
         are the posting's "experience with financial datasets ... corporate finance".
      4. WOW runs "closed" instead of "full" (Kenneth's $3M+, 11-02). Payments are what
         transaction banking sells. The second bullet keeps the 61 -> 1,100+ verified-record
         dataset build.
      5. Accounts Payable is BACK ON (the base drops it). 70-100 vendor invoices a day through
         Unimarket and Banner Finance is the payables side of working capital, which is
         GTB Advisory's Working Capital pillar and the posting's "treasury" plus.
      6. Leadership is Hall Street Fund alone ("short"). Pitching to an investment committee
         is the posting's "translate complex analytical findings into clear, concise business
         communication". CYC is off by default.
      7. SKILLS_DATA_AI replaces SKILLS_BUILD: the same tokens with Python, Postgres/Supabase
         and Excel first (the posting says "Python and SQL preferred" and asks for "advanced
         proficiency in Excel"), then LLM systems and API integration, then the web stack, then finance.
         SQL, Google Apps Script, Tableau/Data Studio, dashboards, ML/NLP and cloud are NOT
         claimed anywhere in content.py, so they aren't on this page.
    OFF by default: CYC and Point72. If the fitter reports more than 0.75" of white, add back
    CYC first (`--add cyc`). "Turning qualitative findings into frameworks and data-informed
    decisions" is the posting's "partner with stakeholders ... translate business challenges
    into data ... solutions". Point72 is second (three-statement model and DCF, corporate-finance
    weight only). Never on this page: Primerica, Stillman, High Finance Club, Crowe, Unity, E-Club.
    If it OVERFLOWS at the floor, pass drop=("cyc", "p72", "hsf") first. That removes the
    Leadership heading as a whole block, and HSF is the least data-shaped entry left on the page.
    Not measured yet."""
    r = _r(pt)
    r.header(C.NAME, C.CONTACT)
    education(r)
    r.section("Founded Companies")
    role(r, C.AUCTUS, C.AUCTUS_B["tech"])
    role(r, C.ALTEGO, C.ALTEGO_B["full"])
    r.section("Projects")
    role(r, C.FOMC, C.FOMC_B["full"])
    if "tfloor" not in drop:
        role(r, C.TFLOOR, C.TFLOOR_B["short"])
    if "p72" not in drop:
        role(r, C.P72, C.P72_B["short"])
    r.section("Internships & Part-Time Experience")
    role(r, C.ACQ, C.ACQ_B["short"])
    role(r, C.WOW, C.WOW_B["closed"])
    if "shufin" not in drop:
        role(r, C.SHU_FIN, C.SHU_FIN_B["short"])
    if "hsf" not in drop or "cyc" not in drop:
        r.section("Leadership")
        if "hsf" not in drop:
            role(r, C.HSF, C.HSF_B["short"])
        if "cyc" not in drop:
            role(r, C.CYC, C.CYC_B["full"])
    skills(r, C.SKILLS_DATA_AI)
    return r.save(os.path.join(OUT, "Lionel, Kenneth Resume - DATA & AI (BBVA GTB).docx"))


def rbc_gm_2028(pt=FIT_DEFAULT, drop=("alt", "hfc", "stillman")):
    """S&T page tailored to RBC Capital Markets' Summer 2028 Global Markets Summer Program,
    Sales & Trading (Brookfield Place, New York; 10-week rotation across Global Equities, Fixed
    Income, and Currencies & Commodities). Built 2026-11-11 from
    os/career/postings/2026-11-11/rbc-gm-sales-trading-2028.md. Kenneth 11-11: "create me
    resumes for each of these job postings". This is the flagship NY S&T rotation, NOT the
    Wilmington Conduit Finance seat rbc_conduit() was built for; do not attach that page here.

    Base page: MARKETS. Keeps its employer-first shape (Kenneth 09-21: don't reverse it without
    asking). SAME APPROVED TEXT, NEW READ ORDER: every bullet list is an existing content.py
    list, and SKILLS_RBC_GM reorders and subsets tokens already on existing SKILLS_* lines.
    Changes against MARKETS:
      1. WOW goes on second as "closed" (Kenneth's $3M+, 11-02). The rotation includes "client
         feedback reports" and "Corporate and Analyst marketing data", so it has a client side,
         and the second bullet (manual prospecting rebuilt into a systematic sourcing process)
         is the posting's "identify ways to add value and improve practices".
      2. Auctus runs "tech"[:2] instead of "short": the founding line plus the outbound system
         architected on Next.js, Node, and Postgres. That answers "engineering tools and
         streamline processes to aid efficiency" and "programming/coding languages preferred".
      3. Hall Street Fund LEADS the second section, ahead of the FOMC engine. The posting's first
         rotation line is "analyzing and developing trade ideas in equity and fixed income
         products", and the Merck allocation is the one idea on any page that was pitched and
         taken. Its third bullet (sector views from filings, sell-side estimates, and macro data)
         is "aggregating sector/market news flow", and the Co-VP seat is the leadership ask.
      4. FOMC follows at "two": the fixed-income half of that first line, and "analyzing data to
         form summaries of overall changes in market positions" (scored against what the futures
         strip priced). The methodology bullet folds into the first, as on MARKETS.
      5. The Trading Floor sim runs "two": the market-making and execution seats cover the
         trading half of the rotation and the "engineering tools" line a second time.
      6. Point72 stays ON: the Li Auto Buy-rated pitch is a second equity trade idea, and a
         team of four is the posting's "key role as a team member".
      7. SKILLS_RBC_GM replaces SKILLS_TECHNICAL: sector and macro across equity and rates
         leads ("basic market knowledge"), programming closes it (Python, TypeScript, Node,
         Postgres, the posting's preferred qualification). Accounts payable, M&A
         accretion/dilution and the AI-prompting clause are dropped for this reader.
         Word, PowerPoint and Outlook are NOT claimed: they are on no page, and the posting
         asking for them is not evidence. Excel is the only Office tool on the line.
    OFF by default: Alt. Ego (consumer app, no GM-desk weight), High Finance Club (an M&A
    retrospective), Stillman Exchange (off S&T on Kenneth's 09-21 instruction; gated here, not
    added). Primerica and Accounts Payable are not on this page at all.
    If the fitter reports white past 0.75", add back "stillman" first: weekly equity and macro
    research on rate decisions, earnings, and policy is the closest line he has to "aggregating
    sector/market news flow". It came off S&T on Kenneth's direct instruction, so confirm with
    him before shipping it; without his OK, add "alt" instead. If the page overflows, drop
    "p72" first (Hall Street Fund still carries the equity trade idea)."""
    r = _r(pt)
    r.header(C.NAME, C.CONTACT)
    education(r)
    r.section("Professional Experience")
    role(r, C.ACQ, C.ACQ_B["deep"])
    role(r, C.WOW, C.WOW_B["closed"])
    role(r, C.AUCTUS, C.AUCTUS_B["tech"][:2])
    if "alt" not in drop:
        role(r, C.ALTEGO, C.ALTEGO_B["short"])
    r.section("Extracurricular Activities & Projects")
    role(r, C.HSF, C.HSF_B["markets"])
    role(r, C.FOMC, C.FOMC_B["two"])
    role(r, C.TFLOOR, C.TFLOOR_B["two"])
    if "p72" not in drop:
        role(r, C.P72, C.P72_B["short"])
    if "stillman" not in drop:
        role(r, C.STILLMAN, C.STILLMAN_B["markets"])
    if "hfc" not in drop:
        role(r, C.HFC, C.HFC_B["short"])
    skills(r, C.SKILLS_RBC_GM)
    return r.save(os.path.join(OUT, "Lionel, Kenneth Resume - S&T (RBC GM 2028).docx"))


def trillium(pt=FIT_DEFAULT, drop=()):
    """S&T page tailored to Trillium Trading's Equity Trader Intern, Summer 2027 (New York;
    six weeks, $1,000/week). Built 2026-11-11 from os/career/postings/2026-11-11/
    trillium-equity-trader-intern-2027.md. Kenneth 11-11: create me resumes for each of these
    job postings. Trillium is a proprietary trading firm in US, Canadian and OTC equities and
    US options. The intern researches market-microstructure patterns for inefficiencies, helps
    enhance existing trade strategies, joins daily trade review, and places simulated split-second
    orders on an in-house keyboard platform, working with a dedicated mentor.

    Keeps MARKETS' employer-first shape (Kenneth 09-21: don't reverse it without asking).
    SAME APPROVED TEXT, NEW READ ORDER. Every list is an existing content.py list. The one
    addition is SKILLS_TRILLIUM, a pure reorder of SKILLS_FUNDING with no token added or removed.
    Changes against MARKETS:
      1. The Trading Floor sim leads the projects at "full" (MARKETS ran FOMC first). The
         posting's first responsibility is "researching market microstructure patterns for
         inefficiencies". A price-time-priority book with market-making and execution seats,
         calibrated against 1.2M real NASDAQ messages, is that work at a student's scale. Its
         third bullet (the superadditive impact rule found and fixed, execution rescored against
         Almgren-Chriss) is the closest thing on any page to "research and enhance our existing
         trade strategies" and to post-trade review.
      2. The FOMC engine follows at "two" (MARKETS: "full"). It answers "economics, risk
         assessment, and decision-making" and the quantitative ask, and the published loss to
         the futures strip is the benchmarking habit a trade review runs on. The leak-closing
         methodology bullet goes, and ALFRED vintages stay inside two[0].
      3. Acquisition Network runs "full" (MARKETS: "deep"). "Weighing downside and upside
         drivers" against mandate criteria is the risk-assessment line a prop reader wants. The
         sector-fragmentation bullet is a deal-sourcing view with no weight on an equities desk.
      4. High Finance Club stays at "short", and here the mentee bullet is the point, not the
         weak line MARKETS called it: "working closely with a dedicated mentor" is a stated
         part of the role.
      5. SKILLS_TRILLIUM puts Python, TypeScript and Excel first. Trillium builds its trading
         technology in-house, and TypeScript is evidenced on the same page by the Trading Floor.
    Hall Street Fund runs "markets". Setting the general-meeting agenda and defending sector
    views from filings, estimates and macro data against committee challenge sits closest to
    "group meetings hosted by senior traders" and "following industry and overall market news".
    Point72 stays. A team-of-four model and Buy-rated pitch is the "group projects" evidence
    the About You section asks for, and Auctus carries "entrepreneurial spirit".
    OFF by default: Alt. Ego (the consumer app adds no desk weight once Auctus carries the founder
    signal). Also off: Primerica, Accounts Payable, Crowe. Stillman Exchange is NOT wired: it is
    the direct match for "market news" (weekly research on rate decisions, earnings, policy), but
    it came off S&T on Kenneth's 09-21 instruction. Putting it back is his call, not a fit trade.
    If the fitter reports white, add back `alt` first (a second founder seat answers the
    entrepreneurial ask). If it lands at the 8.75pt floor, drop `hfc` before `p72`. The mentor
    line describes the job, while the team project answers a stated qualification."""
    r = _r(pt)
    r.header(C.NAME, C.CONTACT)
    education(r)
    r.section("Professional Experience")
    role(r, C.ACQ, C.ACQ_B["full"])
    role(r, C.AUCTUS, C.AUCTUS_B["short"])
    if "alt" not in drop:
        role(r, C.ALTEGO, C.ALTEGO_B["short"])
    r.section("Extracurricular Activities & Projects")
    role(r, C.TFLOOR, C.TFLOOR_B["full"])
    role(r, C.FOMC, C.FOMC_B["two"])
    role(r, C.HSF, C.HSF_B["markets"])
    if "hfc" not in drop:
        role(r, C.HFC, C.HFC_B["short"])
    if "p72" not in drop:
        role(r, C.P72, C.P72_B["short"])
    skills(r, C.SKILLS_TRILLIUM)
    return r.save(os.path.join(OUT, "Lionel, Kenneth Resume - S&T (Trillium).docx"))


def boc_mkd(pt=FIT_DEFAULT, drop=("alt", "tfloor")):
    """S&T page tailored to Bank of China's MKD Product Team Intern (location not stated in the
    paste; USD $19.00/hr). Built 2026-11-11, Kenneth 11-11: "create me resumes for each of these
    job postings". Posting (os/career/postings/2026-11-11/bank-of-china-mkd-intern.md), in one
    line: a markets product seat that writes the daily market update, runs client due diligence,
    KYC and onboarding, and produces marketing material and reports, all aimed at the team's goal
    of a larger client base and higher transaction volumes. Writing and macro are both musts.

    Keeps MARKETS' employer-first shape (Kenneth 09-21: don't reverse it without asking).
    Changes against MARKETS, all using existing approved text:
      1. Stillman Exchange comes back and leads the second section ("markets": rate decisions,
         earnings and policy on a weekly deadline). The posting's first duty is a market update,
         and its first must is writing plus macro. This is the only published macro writing he
         has. It came off the standing S&T page on Kenneth's 09-21 instruction, so this one-off
         reverses that for one reader. That's his call.
      2. The FOMC engine follows at "two". It covers US policy and macro indicators on
         point-in-time ALFRED data, the US half of "China/US macro indicators ... and policies".
      3. WOW goes on as "closed" (Kenneth's $3M+, 11-02), directly under Acquisition Network.
         Payment-processing volume closed and a client pool grown from 61 to 1,100+ are the
         team's stated goal (client base, transaction volumes) at a student's scale. If Kenneth
         would rather show "marketing material" than the close, WOW_B["full"] swaps in the
         outreach-packet bullet.
      4. Acquisition Network leads on "deep" (diligence, earnings durability, customer
         concentration), the nearest thing on any page to "client due diligence". Auctus runs
         full[:2], the founding line plus the outbound engine (decision-maker verification,
         970+ / 210+): client acquisition. The 8-systems bullet goes.
      5. Accounts Payable comes back ("short": 70-100 invoices/day, document control). KYC and
         onboarding are document-control work at volume, and "help manage increased workloads
         during busy periods" is the invoice cycle.
      6. Hall Street Fund keeps "markets". Its third bullet (sector views from macro data,
         defended against committee challenge) is the macro and communication evidence. Point72
         stays: a four-person team, and Li Auto against BYD / NIO / XPeng is the only
         China-linked work on any page.
      7. SKILLS_MKD replaces SKILLS_TECHNICAL. It reselects existing tokens so that macro
         analysis and thesis writing read first.
    OFF by default: Alt. Ego, Trading Floor and High Finance Club (no weight for an MKD product
    reader), plus Primerica. If the fitter reports more than 0.75" of white, add back "hfc"
    first (`--add hfc`): the ExxonMobil / Pioneer analysis is the "other reports" evidence, and
    it costs two short lines. If the page overflows instead, cut "shufin" first.
    NEVER ON THE PAGE: Mandarin. The posting calls it a must. LANGS stays exactly as it is."""
    r = _r(pt)
    r.header(C.NAME, C.CONTACT)
    education(r)
    r.section("Professional Experience")
    role(r, C.ACQ, C.ACQ_B["deep"])
    role(r, C.WOW, C.WOW_B["closed"])
    role(r, C.AUCTUS, C.AUCTUS_B["full"][:2])
    if "alt" not in drop:
        role(r, C.ALTEGO, C.ALTEGO_B["short"])
    if "shufin" not in drop:
        role(r, C.SHU_FIN, C.SHU_FIN_B["short"])
    r.section("Extracurricular Activities & Projects")
    role(r, C.STILLMAN, C.STILLMAN_B["markets"])
    role(r, C.FOMC, C.FOMC_B["two"])
    role(r, C.HSF, C.HSF_B["markets"])
    role(r, C.P72, C.P72_B["short"])
    if "hfc" not in drop:
        role(r, C.HFC, C.HFC_B["short"])
    if "tfloor" not in drop:
        role(r, C.TFLOOR, C.TFLOOR_B["two"])
    skills(r, C.SKILLS_MKD)
    return r.save(os.path.join(OUT, "Lionel, Kenneth Resume - MARKETS (Bank of China).docx"))


def scotia_ib(pt=FIT_DEFAULT, drop=("alt", "wow", "shufin", "eclub")):
    """IB page tailored to Scotiabank's 2027 Summer Intern, Investment Banking (New York).
    Built 2026-11-11, Kenneth 11-11: "create me resumes for each of these job postings"
    (os/career/postings/2026-11-11/scotiabank-ib-summer-2027.md). The posting describes a
    generalist IB intern who supports client pitches, builds financial and valuation models,
    pro-forma statements and comps, sources the data behind them, and prepares client and
    marketing presentations, with placements across Energy, Technology, Real Estate, Power
    and Utilities, Infrastructure and M&A groups.

    Keeps BANKING's deal-process shape: Professional Experience, then Extracurricular
    Activities & Projects, then Leadership. SAME APPROVED TEXT, NEW READ ORDER: every list
    is an existing content.py list. The one addition is SKILLS_IB, a reorder of tokens that
    are already on SKILLS_TECHNICAL / SKILLS_PE. Changes against BANKING:
      1. Acquisition Network still leads as "deep". 300+ targets through CIMs, P&Ls and full
         statements, plus the sector view, answer "sourcing the data required to perform
         financial analysis" and "analysis of companies and industries". Its title already
         says Investment Banking Intern.
      2. The Unity Executive Assistant seat goes in second (UNITY_MASTER, UNITY_MASTER_B,
         the MASTER split). It carries the 2 partnership decks for Fortune 100 / Fortune 500
         companies, which is the page's only employer-side "marketing materials and
         presentations" fact. Its triage bullet is the posting's "time management ...
         through prioritization" line almost word for word. Auctus stays FULL, third: its
         sourcing engine and its real-estate and M&A systems speak to the Real Estate and
         Technology groups.
      3. High Finance Club runs its "buyside" list, not "full". ExxonMobil / Pioneer is the
         Energy and M&A credential BANKING already led with. The second bullet swaps
         "networking" for financial modeling, pitch-deck construction and presentation
         delivery, which are the posting's first and last responsibilities.
      4. PITCHES replaces Point72. Its second bullet IS the Li Auto three-statement / DCF /
         comps work, so nothing is lost. It adds the STRL pitch (comps, estimates, valuation;
         Sterling Infrastructure is the Infrastructure group's name) and the GE Vernova pitch
         (Power and Utilities). That covers "client pitches", "valuation models" and
         "comparable company analysis" in one entry.
      5. Leadership adds the Unity Founding Father / President entry under Hall Street Fund
         (Co-VP, run "short"). The posting asks for "excellent leadership capabilities" and
         "outstanding achievement in ... extracurricular activities", and BANKING answered
         that with one officer seat. The chapter is still NOT chartered, and UNITY_LEAD_B
         already says so.
      6. SKILLS_IB replaces SKILLS_TECHNICAL. Excel leads, because it is the only tool the
         posting names ("especially within MS Excel"). Valuation and modeling follow. The
         accounts payable clause and equity research are dropped. PowerPoint / MS Office is
         NOT claimed: no page carries it. Add it only if Kenneth states it.
    OFF by default: WOW Brand, Alt. Ego, Accounts Payable and the Entrepreneurship Club.
    Primerica, Stillman, Crowe, FOMC and Trading Floor have no `if` block here: no IB group
    reads them. If the fitter reports white (more than 0.75"), add `wow` back first. Its
    "master" list ("presenting ... and assessing each business's needs") is the closest
    approved text to "evaluating and analyzing the financial needs of corporate clients".
    Then `eclub` (leadership, communication), then `alt` (Technology group)."""
    r = _r(pt)
    r.header(C.NAME, C.CONTACT)
    education(r)
    r.section("Professional Experience")
    role(r, C.ACQ, C.ACQ_B["deep"])
    role(r, C.UNITY_MASTER, C.UNITY_MASTER_B)
    role(r, C.AUCTUS, C.AUCTUS_B["full"])
    if "wow" not in drop:
        role(r, C.WOW, C.WOW_B["master"])
    if "alt" not in drop:
        role(r, C.ALTEGO, C.ALTEGO_B["short"])
    if "shufin" not in drop:
        role(r, C.SHU_FIN, C.SHU_FIN_B["short"])
    r.section("Extracurricular Activities & Projects")
    role(r, C.HFC, C.HFC_B["buyside"])
    role(r, C.PITCHES, C.PITCHES_B)
    r.section("Leadership")
    role(r, C.HSF, C.HSF_B["short"])
    if "unity_lead" not in drop:
        role(r, C.UNITY_LEAD, C.UNITY_LEAD_B)
    if "eclub" not in drop:
        role(r, C.ECLUB, C.ECLUB_B)
    skills(r, C.SKILLS_IB)
    return r.save(os.path.join(OUT, "Lionel, Kenneth Resume - IB (Scotiabank).docx"))


def bnp_gcm(pt=FIT_DEFAULT, drop=("alt", "p72")):
    """S&T page tailored to BNP Paribas' Global Banking / Global Capital Markets Summer
    Internship (New York; program year not stated in the paste, the Winter 2028 - Spring 2029
    grad window implies Summer 2028). Built 2026-11-11, Kenneth 11-11: "create me resumes for
    each of these job postings". Posting: os/career/postings/2026-11-11/bnp-paribas-gcm-summer-2028.md.
    Placement is one of three desks: DCM/LCM (bond and loan financing for investment-grade
    issuers), IG Syndicate (executing bond deals, keeping a running dialogue with the market),
    or Corporate Sales (helping corporate treasuries hedge rates, FX and commodities, rotating
    Rates / FX / Commodities). It asks for a strong academic story, analytical and
    quantitative skill, strong writing, Excel and MS Office, and "a strong and preferably
    demonstrable interest in Capital Markets".

    Keeps MARKETS' employer-first shape (Kenneth 09-21: don't reverse it without asking).
    The closest precedent is rbc_conduit (another origination/funding seat that prices off the
    short end). Same approved text in a new read order. The only addition is SKILLS_GCM, a
    reselection of tokens already in SKILLS_TECHNICAL / SKILLS_BUYSIDE / SKILLS_FUNDING.
    Changes against MARKETS:
      1. WOW goes on as "closed" (Kenneth's $3M+, 11-02), second under Acquisition Network.
         Payment processing is a treasury / cash-management product. Global Banking sells cash
         management, and Corporate Sales cross-sells "other treasury and banking products" to
         the same CFOs. It is the one closed client number on any page.
      2. Acquisition Network stays "deep" and leads. Earnings durability, customer
         concentration and full financial statements are the credit read behind an IG
         bond or loan, which is the DCM/LCM "financial analysis and modeling" line.
      3. The FOMC engine leads the second section ("two"). Rates is the first Corporate Sales
         desk, every IG bond prices as a spread to the curve, and benchmarking against the
         fed funds futures strip is exactly the "demonstrable interest in Capital Markets" ask.
      4. Stillman Exchange comes BACK ("markets"), directly under Hall Street Fund. The posting
         asks for "strong writing skills", and Syndicate's job is to "maintain an active
         dialogue with the market and provide updates to internal and external clients".
         Weekly research on rate decisions, earnings and policy is the closest thing on any
         page to that. NOTE: Kenneth took Stillman off MARKETS on 09-21 by direct instruction.
         This page puts it back for this reader only. It is behind "stillman" and is his call.
      5. Hall Street Fund runs "markets" (3 bullets): an officer seat, research pitched to a
         committee, and views defended against challenge. That is "articulate ideas well to
         clients and colleagues".
      6. The Trading Floor sim drops to last and runs "two". Its execution seat answers
         "contributing to trade execution", but that is the narrowest of the three desks.
      7. SKILLS_GCM leads with Excel (asked for twice) and puts the equity-and-rates line
         ahead of valuation. M&A accretion/dilution and accounts payable come off.
    OFF by default: Alt. Ego (a consumer app, no capital-markets reader weight) and Point72.
    Primerica, Accounts Payable and High Finance Club stay off, as on MARKETS (an all-stock
    M&A retrospective carries no financing read).
    If the fitter reports more than 0.75" of white, add back P72 first: a three-statement
    model, DCF and comps is the DCM "financial analysis and modeling" line. Alt. Ego is
    second. If the page overflows or sits at the floor, drop "tfloor" first, then "stillman"."""
    r = _r(pt)
    r.header(C.NAME, C.CONTACT)
    education(r)
    r.section("Professional Experience")
    role(r, C.ACQ, C.ACQ_B["deep"])
    role(r, C.WOW, C.WOW_B["closed"])
    role(r, C.AUCTUS, C.AUCTUS_B["short"])
    if "alt" not in drop:
        role(r, C.ALTEGO, C.ALTEGO_B["short"])
    r.section("Extracurricular Activities & Projects")
    if "fomc" not in drop:
        role(r, C.FOMC, C.FOMC_B["two"])
    role(r, C.HSF, C.HSF_B["markets"])
    if "stillman" not in drop:
        role(r, C.STILLMAN, C.STILLMAN_B["markets"])
    if "p72" not in drop:
        role(r, C.P72, C.P72_B["short"])
    if "tfloor" not in drop:
        role(r, C.TFLOOR, C.TFLOOR_B["two"])
    skills(r, C.SKILLS_GCM)
    return r.save(os.path.join(OUT, "Lionel, Kenneth Resume - CAPITAL MARKETS (BNP Paribas).docx"))


# Tailored one-off pages. NOT in VARIANTS, so fit.py's standing seven-page run is
# unchanged; build one with: py -3 bin/resume/fit_one.py buyside_pe
TAILORED = dict(buyside_pe=buyside_pe, strategy=strategy, rbc_conduit=rbc_conduit,
                evercore_isi=evercore_isi,
                bbva_gtb=bbva_gtb,
                rbc_gm_2028=rbc_gm_2028,
                trillium=trillium,
                boc_mkd=boc_mkd,
                scotia_ib=scotia_ib,
                bnp_gcm=bnp_gcm)


# FINANCE stays. It is no longer the markets page or the banking page, but 20 roles
# on the board are corp-dev, pe-vc or fit-other -- PwC, Prudential, KPMG, PGIM Real
# Estate, Blackstone BXPE, Stryker, the Richmond Fed -- and those want a general
# finance page, not one of the three niche ones.
VARIANTS = dict(master=master, finance=finance, markets=markets, banking=banking,
                buyside=buyside, sales=sales, founder=founder)

if __name__ == "__main__":
    for f in VARIANTS.values():
        print("wrote", f())
