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


def skills(r, technical, include_interests=True):
    r.section("Skills, Certifications & Interests")
    for lead, rest in [technical, C.CERTS, C.LANGS] + ([C.INTERESTS] if include_interests else []):
        r.line(rest, lead=lead)


# ---------------------------------------------------------------- MASTER
def master(pt=FIT_DEFAULT):
    # MASTER is the densest variant — it sets the floor on type size for the set.
    r = _r(pt)
    r.header(C.NAME, C.CONTACT)
    education(r)
    r.section("Internships & Part-Time Experience")
    role(r, C.WOW, C.WOW_B["full"])
    role(r, C.SHU_FIN, C.SHU_FIN_B["short"])
    role(r, C.ACQ, C.ACQ_B["full"])
    r.section("Professional Experience")
    role(r, C.AUCTUS, C.AUCTUS_B["full"])
    role(r, C.ALTEGO, C.ALTEGO_B["full"])
    r.section("Leadership")
    role(r, C.HSF, C.HSF_B["full"])
    role(r, C.CYC, C.CYC_B["full"])
    role(r, C.STILLMAN, C.STILLMAN_B["full"])
    r.section("Projects")
    r.bullets_lead([C.PROJ["p72"], C.PROJ["crowe"]])
    skills(r, C.SKILLS_TECHNICAL)
    return r.save(os.path.join(OUT, "Lionel, Kenneth Resume - MASTER.docx"))


# ------------------------------------------------------------ MARKETS / S&T
def markets(pt=FIT_DEFAULT):
    r = _r(pt)
    r.header(C.NAME, C.CONTACT)
    education(r)
    r.section("Markets & Investment Experience")
    role(r, C.HSF, C.HSF_B["markets"])
    role(r, C.STILLMAN, C.STILLMAN_B["markets"])
    r.entry("Point72 Equity Research Case Study  |  Seton Hall University", "Oct 2025",
            "Team of Four — Li Auto Inc. (NASDAQ: LI)")
    r.bullets([
        "Built a three-statement model, DCF, and comparable company analysis; delivered a Buy-rated pitch grounded in valuation, sensitivity, and an explicit risk/reward case.",
    ])
    r.section("Internships & Part-Time Experience")
    role(r, C.WOW, C.WOW_B["short"])
    role(r, C.SHU_FIN, C.SHU_FIN_B["short"])
    role(r, C.ACQ, C.ACQ_B["full"])
    r.section("Professional Experience")
    role(r, C.AUCTUS, C.AUCTUS_B["short"])
    role(r, C.ALTEGO, C.ALTEGO_B["short"])
    r.section("Leadership")
    role(r, C.CYC, C.CYC_B["full"])
    skills(r, C.SKILLS_TECHNICAL)
    return r.save(os.path.join(OUT, "Lionel, Kenneth Resume - MARKETS S&T.docx"))


# --------------------------------------------------------------- IB / M&A
def banking(pt=FIT_DEFAULT):
    r = _r(pt)
    r.header(C.NAME, C.CONTACT)
    education(r)
    r.section("Internships & Part-Time Experience")
    role(r, C.ACQ, C.ACQ_B["deep"])
    role(r, C.SHU_FIN, C.SHU_FIN_B["full"])
    role(r, C.WOW, C.WOW_B["short"])
    r.section("Professional Experience")
    role(r, C.AUCTUS, C.AUCTUS_B["short"])
    role(r, C.ALTEGO, C.ALTEGO_B["short"])
    r.section("Leadership")
    role(r, C.HSF, C.HSF_B["markets"])
    role(r, C.CYC, C.CYC_B["full"])
    role(r, C.STILLMAN, C.STILLMAN_B["full"])
    r.section("Projects")
    r.bullets_lead([C.PROJ["p72"], C.PROJ["crowe"]])
    skills(r, C.SKILLS_TECHNICAL)
    return r.save(os.path.join(OUT, "Lionel, Kenneth Resume - IB M&A.docx"))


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


VARIANTS = dict(master=master, markets=markets, banking=banking, founder=founder)

if __name__ == "__main__":
    for f in VARIANTS.values():
        print("wrote", f())
