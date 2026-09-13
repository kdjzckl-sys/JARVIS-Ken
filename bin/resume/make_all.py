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


def education(r):
    r.section("Education")
    r.entry(C.EDU["left"], C.EDU["right"], C.EDU["sub"])
    r.line(C.EDU["honors"], lead="Honors & Awards: ")


def role(r, meta, bullets):
    r.entry(meta["left"], meta["right"], meta["sub"])
    r.bullets(bullets)


def skills(r, technical, include_interests=True, extra=()):
    r.section("Skills, Certifications & Interests")
    rows = [technical] + list(extra) + [C.CERTS, C.LANGS]
    for lead, rest in rows + ([C.INTERESTS] if include_interests else []):
        r.line(rest, lead=lead)


# ---------------------------------------------------------------- MASTER
def master(pt=FIT_DEFAULT, drop=("prim",), cyc="short", unity="short", hsf="two", auctus="full"):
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
    r = _r(pt)
    r.header(C.NAME, C.CONTACT)
    education(r)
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
        # CYC sits here, not under Leadership: it is the engagement Auctus came out of (Kenneth,
        # 2026-09-02). Reverse-chronological within the section puts it after Alt. Ego.
        role(r, C.CYC, C.CYC_B[cyc])
    r.section("Leadership")
    role(r, C.HSF, C.HSF_B["full"][:2] if hsf == "two" else C.HSF_B["full"])
    # High Finance Club added 2026-09-02 (Kenneth). MASTER runs the one-line version because it
    # is the page with no headroom; the fitter decides whether it costs a step.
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
        r.section("Projects")
        r.bullets_lead([C.PROJ["p72"], C.PROJ["crowe"]])
    skills(r, C.SKILLS_TECHNICAL)
    return r.save(os.path.join(OUT, "Lionel, Kenneth Resume - MASTER.docx"))


# ------------------------------------------------- FINANCE (MARKETS + IB/M&A)
def finance(pt=FIT_DEFAULT, hfc="full", hsf="markets", drop=()):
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
    r.section("Internships & Part-Time Experience")
    role(r, C.SHU_FIN, C.SHU_FIN_B["short"])
    r.section("Professional Experience")
    role(r, C.ALTEGO, C.ALTEGO_B["short"])
    r.section("Leadership")
    role(r, C.CYC, C.CYC_B["full"])
    role(r, C.HSF, C.HSF_B["short"])
    r.section("Projects")
    r.bullets_lead([C.PROJ["crowe"]])
    skills(r, C.SKILLS_SALES, extra=[C.SKILLS_SALES_TECH])
    return r.save(os.path.join(OUT, "Lionel, Kenneth Resume - SALES.docx"))


# ------------------------------------------------------- AI / FOUNDER-EDGE
def founder(pt=FIT_DEFAULT):
    r = _r(pt)
    r.header(C.NAME, C.CONTACT)
    education(r)
    r.section("Founded Companies")
    role(r, C.AUCTUS, C.AUCTUS_B["tech"])
    role(r, C.ALTEGO, C.ALTEGO_B["full"])
    r.section("Internships & Part-Time Experience")
    role(r, C.WOW, C.WOW_B["full"])
    role(r, C.SHU_FIN, C.SHU_FIN_B["short"])
    role(r, C.ACQ, C.ACQ_B["short"])
    r.section("Leadership")
    role(r, C.HSF, C.HSF_B["short"])
    role(r, C.CYC, C.CYC_B["full"])
    r.section("Projects")
    r.bullets_lead([C.PROJ["crowe"], C.PROJ["p72"]])
    skills(r, C.SKILLS_BUILD)
    return r.save(os.path.join(OUT, "Lionel, Kenneth Resume - AI FOUNDER.docx"))


VARIANTS = dict(master=master, finance=finance, sales=sales, founder=founder)

if __name__ == "__main__":
    for f in VARIANTS.values():
        print("wrote", f())
