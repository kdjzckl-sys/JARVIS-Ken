#!/usr/bin/env python3
"""Tests for seat_gate.py (NY-only seat rule + insight pay exemption, Kenneth 2026-10-16).

  py bin/career/test_seat_gate.py      # exit 1 on any failure. Class C, no network.
"""
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import seat_gate as g  # noqa: E402

FAILS = []


def check(name, got, want):
    if got != want:
        FAILS.append("%s: got %r, want %r" % (name, got, want))


def role(slug="x-intern-2027", **kw):
    d = {"_slug": slug, "role": kw.pop("role", "Summer Intern"), "status": "open", "_score": 80}
    d.update(kw)
    return d


# Seat verdicts gate the queue before score.
check("nyc passes", g.blocked(role(seat="nyc", location="New York, NY", pay="$40/hr")), None)
check("remote passes", g.blocked(role(seat="remote", location="Remote", pay="paid")), None)
check("unset blocks", bool(g.blocked(role(location="New York"))), True)
check("out blocks", bool(g.blocked(role(seat="out", location="Chicago, IL"))), True)
check("ask blocks", bool(g.blocked(role(seat="ask", location="Rowayton, CT"))), True)
check("unverified blocks", bool(g.blocked(role(seat="unverified", location="US"))), True)
check("bad value blocks", bool(g.blocked(role(seat="chicago"))), True)

# Pay: unpaid kills an internship, an insight program is exempt.
check("unpaid internship blocks", bool(g.blocked(role(seat="nyc", location="NYC", pay="unpaid (stated)"))), True)
check("unpaid insight passes", g.blocked(role(slug="sc-insight-program", role="Spring Insight Programme",
                                              seat="nyc", location="New York", pay="unpaid (stated)")), None)
check("unverified pay passes", g.blocked(role(seat="nyc", location="NYC", pay="")), None)
check("pay class stated rate", g.pay_class({"pay": "$55/hr (stated)"}), "paid")
check("pay class none", g.pay_class({"pay": "none: a 45-minute session"}), "unpaid")
check("pay class stated none", g.pay_class({"pay": "stated: none"}), "unverified")

# Violations: live out-of-NYC seats, open holds, mistags.
V = lambda **kw: [m for _, m in g.violations([role(**kw)])]
check("out still open", len(V(seat="out", location="Chicago, IL")), 1)
check("out killed is fine", V(seat="out", location="Chicago, IL", status="killed"), [])
check("applied is not gated", V(location="Newark, NJ", status="applied"), [])
check("ask on watch is fine", V(seat="ask", location="Westport, CT", status="watch"), [])
check("ask open is a violation", len(V(seat="ask", location="Westport, CT")), 1)
check("nyc mistag caught", len(V(seat="nyc", location="Jupiter, FL")), 1)
check("remote mistag caught", len(V(seat="remote", location="Wilmington, DE")), 1)
check("jersey city counts as nyc", V(seat="nyc", location="Jersey City, NJ"), [])
check("unset live is a violation", len(V(location="New York")), 1)
check("unpaid internship live", len(V(seat="nyc", location="NYC", pay="unpaid")), 1)

# Away (2026-10-19): S&T anywhere with housing covered; otherwise Kenneth's affordability call.
AW = dict(seat="away", location="Chicago, IL", pay="$35/hr")
check("away st housed passes", g.blocked(role(track_class="st", housing="provided", **AW)), None)
check("away stipend passes", g.blocked(role(track_class="markets-scoped", housing="stipend", **AW)), None)
check("away no housing blocks", bool(g.blocked(role(track_class="st", housing="none", **AW))), True)
check("away housing unset blocks", bool(g.blocked(role(track_class="st", **AW))), True)
check("away non-st blocks", bool(g.blocked(role(housing="provided", **AW))), True)
check("away housed unpaid internship blocks", bool(g.blocked(role(
    track_class="st", housing="provided", seat="away", location="Chicago", pay="unpaid"))), True)
check("away st watch is fine", V(track_class="st", housing="none", status="watch", **AW), [])
check("away unhoused open is a violation", len(V(track_class="st", housing="none", **AW)), 1)
check("away housed open is fine", V(track_class="st", housing="provided", **AW), [])
check("away non-st is a violation", len(V(housing="provided", status="watch", **AW)), 1)
check("st out live is a violation", len(V(track_class="st", seat="out", location="Chicago, IL", status="watch")), 1)
check("st out killed is fine", V(track_class="st", seat="out", location="Chicago, IL", status="killed"), [])

# Split: insight programs count regardless of pay; unverified-pay internships stay separate.
roles = [role(slug="a-insight-day", role="Insight Day", seat="remote", location="virtual", pay=""),
         role(slug="b", seat="nyc", location="NYC", pay="$30/hr", work_mode="in-person"),
         role(slug="c", seat="nyc", location="NYC", pay="", work_mode="hybrid")]
s = g.split(roles, ["a-insight-day", "b", "c"])
check("split remote", s["remote"], ["a-insight-day"])
check("split in-person", s["in-person"], ["b"])
check("split unverified", s["unverified-pay"], ["c"])

if FAILS:
    print("FAIL (%d):" % len(FAILS))
    for f in FAILS:
        print("  - " + f)
    sys.exit(1)
print("PASS: seat_gate tests")
