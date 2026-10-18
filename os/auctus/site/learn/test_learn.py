"""Tests for the landing-page learning layer. Run: py -3.14 -m pytest os/auctus/site/learn -q
(or plain: py -3.14 os/auctus/site/learn/test_learn.py)."""
import importlib.util, json, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent


def _load(name):
    spec = importlib.util.spec_from_file_location(name, HERE / f"{name}.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


score, compare, learn = _load("score"), _load("compare"), _load("learn")

FIXTURE = """<!doctype html><html><head><title>t</title>
<link href="https://fonts.googleapis.com/css2?family=Fraunces" rel="stylesheet">
<script>var website = "not copy";</script></head><body>
<nav><a href="#book" class="cta">Book a call</a></nav>
<section><h1>Take back the hours. Grow the top line.</h1>
<p>I install AI workflows that cut cost and save time.</p>
<a href="https://calendly.com/x/y?utm_source=site" class="cta">Book</a></section>
<section hidden><p>Our clients love our website.</p></section>
<section><h2>Price</h2><p>The Diagnostic is $2,499.</p>
<a href="mailto:kenneth@auctussystemsops.com">Email</a></section>
</body></html>"""


def test_structural_is_deterministic():
    a, _ = score.structural(FIXTURE)
    b, _ = score.structural(FIXTURE)
    a.pop("slop"); b.pop("slop")  # slop is its own tested tool; keep this test offline-fast
    assert json.dumps(a, sort_keys=True) == json.dumps(b, sort_keys=True)


def test_structural_values():
    s, visible = score.structural(FIXTURE)
    assert s["headline_words"] == 8
    assert s["ctas"] == 3 and s["cta_destinations"] == 3
    assert s["sections"] == 3
    # hidden section and <script> text are not visible copy
    assert s["forbidden"]["website_visible"] == {}
    assert s["forbidden"]["implied_client_visible"] == {}
    assert s["forbidden"]["price_2500_html"] == 0
    assert "Our clients" not in visible
    assert s["outcome_words"] >= 4 and s["deliverable_words"] >= 1


def test_forbidden_terms_fire():
    bad = FIXTURE.replace("<section hidden>", "<section>") + "auctus@gmail.com $2,500"
    s, _ = score.structural(bad)
    assert s["forbidden"]["website_visible"] == {"website": 1}
    assert s["forbidden"]["implied_client_visible"] == {"our clients": 1}
    assert s["forbidden"]["gmail_html"] == 1 and s["forbidden"]["price_2500_html"] == 1


def test_verdicts():
    assert compare.verdict(10, 8, "low") == "better"
    assert compare.verdict(4.8, 5.1, "high") == "better"
    assert compare.verdict(False, True, "true") == "better"
    assert compare.verdict(None, 3, "low") == "unmeasured"
    assert compare.verdict(1, 2, "noisy-low") == "worse (noisy)"


def test_learn_insufficient_then_decide(tmp_path=None):
    tmp = Path(tmp_path or tempfile.mkdtemp())
    learn.VISITS, learn.OUTCOMES = tmp / "v.jsonl", tmp / "o.jsonl"
    table, status = learn.summarize()
    assert status.startswith("NO DATA")
    learn.append(learn.VISITS, {"version": "a", "visits": 50, "from": "2026-10-17",
                                "to": "2026-10-20"})
    _, status = learn.summarize()
    assert status.startswith("INSUFFICIENT") or status.startswith("DECIDE")
    learn.append(learn.VISITS, {"version": "a", "visits": 200, "from": "2026-10-21",
                                "to": "2026-10-30"})
    learn.append(learn.VISITS, {"version": "b", "visits": 250, "from": "2026-11-01",
                                "to": "2026-11-20"})
    for e in ("booked", "held"):
        learn.append(learn.OUTCOMES, {"key": e, "version": "b", "date": "2026-11-02",
                                      "event": e, "utm_content": "", "src": "t"})
    table, status = learn.summarize()
    assert status == "DECIDE: keep b (most held calls per visit)."
    assert [t for t in table if t["version"] == "a"][0]["held"] == 0


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
