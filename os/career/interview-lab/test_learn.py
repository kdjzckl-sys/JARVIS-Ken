"""Offline tests for learn.py. No network.   py test_learn.py"""
import json
import os
import tempfile

import learn


def rec(q, url, typ="forum_report", desk="rates", **kw):
    r = {"q": q, "verbatim": True, "desk": desk, "category": "technical", "firm": None, "round": None,
         "year": 2024, "source_url": url, "source_type": typ, "via": "fetch", "context": ""}
    r.update(kw)
    return r


def run(records):
    d = tempfile.mkdtemp()
    raw = os.path.join(d, "raw")
    os.makedirs(raw)
    with open(os.path.join(raw, "t.jsonl"), "w", encoding="utf-8") as fh:
        for r in records:
            fh.write(json.dumps(r) + "\n")
    learn.RAW, learn.OUT_BANK, learn.OUT_EVIDENCE = raw, os.path.join(d, "bank.json"), os.path.join(d, "ev.md")
    assert learn.build() == 0
    return json.load(open(learn.OUT_BANK, encoding="utf-8"))


def test_independent_sites_outrank_one_site_repeating():
    recs = [rec("What is DV01?", "https://a.com/1"), rec("What's DV01?", "https://b.com/1"),
            rec("Explain DV01", "https://c.com/1")]
    recs += [rec("What is a repo?", "https://spam.com/%d" % i) for i in range(6)]
    b = run(recs)
    top = b["questions"][0]
    assert "DV01" in top["q"] and top["domains"] == 3, top


def test_rejects_rows_without_a_source():
    b = run([rec("What is contango?", ""), rec("What is contango?", "https://x.com/c", desk="commodities")])
    assert b["meta"]["records"] == 1 and b["meta"]["rejects"]["no source url"] == 1


def test_same_url_same_question_counts_once():
    b = run([rec("What is gamma?", "https://x.com/g", desk="equity-derivatives")] * 2)
    assert b["meta"]["records"] == 1


def test_different_questions_do_not_merge():
    b = run([rec("What is contango?", "https://x.com/1", desk="commodities"),
             rec("Walk me through your resume.", "https://y.com/1", desk="fit")])
    assert b["meta"]["clusters"] == 2


def test_off_pick_desk_ranks_below_equal_evidence_pick():
    b = run([rec("What drives exchange rates?", "https://a.com/fx", desk="fx"),
             rec("What is backwardation?", "https://a.com/cm", desk="commodities")])
    assert b["questions"][0]["desk"] == "commodities"


if __name__ == "__main__":
    n = 0
    for name, fn in sorted(globals().items()):
        if name.startswith("test_"):
            fn()
            n += 1
    print("%d tests passed" % n)
