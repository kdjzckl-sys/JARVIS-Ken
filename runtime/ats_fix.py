# -*- coding: utf-8 -*-
import pathlib,re,sys
sys.stdout.reconfigure(encoding="utf-8",errors="replace")
R=pathlib.Path("areas/career/roles")
N={
"pgim-credit-sophomore-externship-2027":'ats: "pass (2026-09-22) - RE-RUN ON THE VARIANT ACTUALLY ATTACHED. The prior verdict was measured on FINANCE.pdf on 2026-09-08, before cv_route re-pointed this role to BUYSIDE-SELLSIDE; an ats: pass that names a different PDF is a claim about nothing. BUYSIDE-SELLSIDE hard checks all green, exit 0: text layer 5,490 chars over 1 page, name/email/phone/LinkedIn parse, section order EDUCATION -> INVESTMENT EXPERIENCE -> PROFESSIONAL EXPERIENCE -> SKILLS intact. Coverage 30.0% of top-30 (was 26.7% on FINANCE) - the re-route measurably improved it. credit and private credit remain genuine misses and are STILL deliberately not patched: he has M&A sourcing and equity research, not credit. Posting text retrieved this pass: areas/career/postings/pgim-credit-externship.txt"',
"pgim-real-estate-sophomore-externship-2027":'ats: "pass (2026-09-22) - RE-RUN ON THE VARIANT ACTUALLY ATTACHED (prior verdict was FINANCE.pdf, 2026-09-10). BUYSIDE-SELLSIDE hard checks all green, exit 0: text layer 5,490 chars over 1 page, all four contact fields parse, section order intact. Coverage 33.3% of top-30 - NOTE HONESTLY, this is DOWN from 40.0% on FINANCE. Coverage is a report, not a routing input, and cv_route.py/profile.yml are authoritative; recorded rather than used to argue a re-route, because the FINANCE page is no longer the finance page since the 09-18 niche split. argus modeling, property valuation and cash flow remain genuine misses, deliberately not patched. Posting text: areas/career/postings/pgim-real-estate-externship.txt"',
}
for slug,newline in N.items():
    p=R/(slug+".md"); t=p.read_text(encoding="utf-8")
    t2=re.sub(r'^ats:.*$', newline.replace('\','\\'), t, count=1, flags=re.M)
    assert t2!=t, slug
    p.write_text(t2,encoding="utf-8"); print("ats updated",slug)
