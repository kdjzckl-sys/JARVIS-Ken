# -*- coding: utf-8 -*-
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_resume import Resume
import content as C

OUT = r"C:\Users\lionelke\Downloads\resume-2026-08"
os.makedirs(OUT, exist_ok=True)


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
def master():
    # 9.5pt: the Finance Office entry + a two-bullet Alt. Ego pushed this to 2 pages at 10pt,
    # spilling only the last four lines. Structure is Kenneth's call, so the size gives way.
    r = Resume(body_pt=9.5, name_pt=19, head_pt=10.5)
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
def markets():
    r = Resume(body_pt=9.5, name_pt=19, head_pt=10.5)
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
def banking():
    r = Resume(body_pt=9.5, name_pt=19, head_pt=10.5)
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
def founder():
    r = Resume(body_pt=9.5, name_pt=19, head_pt=10.5)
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


if __name__ == "__main__":
    for f in (master, markets, banking, founder):
        print("wrote", f())
