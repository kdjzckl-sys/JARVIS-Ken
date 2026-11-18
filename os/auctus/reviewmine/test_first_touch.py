"""Offline tests for first_touch.py. Every store is a fixture in tmp_path: the real deals.json, log.csv,
routing record, suppression list, audit log and cruise folder are never read for decisions or written.

  py -3 -I -m pytest os/auctus/reviewmine/test_first_touch.py -q
"""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import first_touch as FT  # noqa: E402

G = FT.gate

REVIEWS = [
    ("r1", 1, "3 months ago", "Called four times and left two voicemails, nobody ever called me back about the leak under my sink."),
    ("r2", 1, "5 months ago", "Left a voicemail twice and nobody got back to us for a week while water sat in the basement."),
    ("r3", 2, "2 years ago", "No call back after the estimate visit, had to find another company."),
    ("r4", 1, "3 years ago", "Bill came to double the quote with hidden fees for parts."),
    ("r5", 2, "a year ago", "Sloppy work, the sink still leaks."),
    ("r6", 1, "4 years ago", "Not happy at all."),
]
GOOD_BODY = (
    "Mike,\n\n{opener}\n\n"
    "I'm Kenneth. I set up missed call text back for small plumbing shops, so a call that lands while the "
    "crew is under a sink still gets an answer within a few minutes.\n\n"
    "When a call comes in while you're on a job or after hours, what happens to it today?\n\nKenneth"
)


@pytest.fixture()
def world(tmp_path, monkeypatch):
    raw = {"trade": "plumber", "area": "Montclair NJ", "run": "2026-11-17", "searched": 3, "skipped": {},
           "businesses": [
               {"name": "Acme Plumbing LLC", "phone": "+19735550142", "website": "https://acmeplumbingnj.com/",
                "url": "https://www.google.com/maps/place/Acme+Plumbing/data=!4m7?authuser=0&hl=en",
                "rating": 4.0, "review_count": 80, "sorted": True,
                "low_reviews": [{"id": i, "stars": s, "date": d, "text": t, "owner_reply": ""} for i, s, d, t in REVIEWS]},
               {"name": "Boro Drain Co", "phone": "+19735550199", "website": "", "url": "https://www.google.com/maps/place/Boro",
                "rating": 4.2, "review_count": 40, "sorted": True,
                "low_reviews": [{"id": "b1", "stars": 1, "date": "2 months ago",
                                 "text": "Left a voicemail and nobody called me back.", "owner_reply": ""}]},
               {"name": "Old Pipe Inc", "phone": "+19735550111", "website": "", "url": "https://www.google.com/maps/place/Old",
                "rating": 4.5, "review_count": 60, "sorted": True,
                "low_reviews": [{"id": "o1", "stars": 1, "date": "3 years ago",
                                 "text": "Never called me back.", "owner_reply": ""}]},
           ]}
    rp = tmp_path / "raw.json"
    rp.write_text(json.dumps(raw), encoding="utf-8")
    deals = {"deals": [
        {"id": "acme-plumbing-llc", "title": "Acme Plumbing LLC", "subtitle": "Mike Russo · Owner", "stage": "sourced",
         "channels": {"phone": "973-555-0142", "email": "mike@acmeplumbingnj.com"}},
        {"id": "boro-drain-co", "title": "Boro Drain Co", "subtitle": "Ana Ruiz · Owner", "stage": "contacted",
         "channels": {"phone": "973-555-0199", "email": "info@borodrain.com"}},
    ]}
    (tmp_path / "deals.json").write_text(json.dumps(deals), encoding="utf-8")
    (tmp_path / "outbound.json").write_text(json.dumps({"per_lead": [
        {"lead_id": "acme-plumbing-llc", "verified": True, "channels": ["cruise"], "checks": {"email": "pass"}},
        {"lead_id": "boro-drain-co", "verified": True, "channels": ["cruise"], "checks": {"email": "pass"}}]}), encoding="utf-8")
    (tmp_path / "channels.json").write_text(json.dumps({"leads": {}}), encoding="utf-8")
    (tmp_path / "suppression.txt").write_text("# test\n", encoding="utf-8")
    (tmp_path / "log.csv").write_text("date,company,event,from_stage,to_stage,acv,source,notes\n", encoding="utf-8")
    (tmp_path / "audit.jsonl").write_text("", encoding="utf-8")
    (tmp_path / "gate.config.json").write_text(json.dumps({
        "sender_identity": "test@example.org", "physical_address": "PO Box 1, Testville, NJ 07000",
        "daily_cap": 10, "channel": "email", "gate_version": 1}), encoding="utf-8")
    (tmp_path / "autosend").mkdir()
    (tmp_path / "cruise").mkdir()
    for mod, name, val in [
        (FT, "DEALS", tmp_path / "deals.json"), (FT, "LOG", tmp_path / "log.csv"), (FT, "CRUISE", tmp_path / "cruise"),
        (FT, "AUDIT", tmp_path / "audit.jsonl"), (G, "LEAD_STORE", tmp_path / "deals.json"),
        (G, "ROUTING", tmp_path / "outbound.json"), (G, "SIDECAR", tmp_path / "channels.json"),
        (G, "SUPPRESSION", tmp_path / "suppression.txt"), (G, "CONFIG_PATH", tmp_path / "gate.config.json"),
        (G, "AUTOSEND_DIR", tmp_path / "autosend"), (G, "AUDIT_LOG", tmp_path / "audit.jsonl"),
    ]:
        monkeypatch.setattr(mod, name, val)
    return tmp_path, rp


def seed(world) -> dict:
    tmp, rp = world
    assert FT.main(["seed", "--raw", str(rp), "--date", "2026-11-18"]) == 0
    return json.loads((tmp / "cruise" / "2026-11-18-reviewmine-diagnosis" / "seeds.json").read_text(encoding="utf-8"))


def write_body(world, body: str, subject: str = "Missed calls at Acme") -> Path:
    tmp, _ = world
    d = tmp / "cruise" / "2026-11-18-reviewmine-diagnosis"
    s = json.loads((d / "seeds.json").read_text(encoding="utf-8"))
    s["messages"][0]["subject"], s["messages"][0]["body"] = subject, body
    (d / "seeds.json").write_text(json.dumps(s), encoding="utf-8")
    return d


def test_seed_keeps_only_emailable_leads(world):
    s = seed(world)
    assert [m["lead_slug"] for m in s["messages"]] == ["acme-plumbing-llc"]  # boro = role inbox, old pipe = thin + not in pipeline
    m = s["messages"][0]
    assert m["fact"]["text"] == ("Three of the six 1 and 2 star reviews I read on your Google listing say nobody "
                                 "called them back, two of them from the last year.")
    assert m["fact"]["source_url"] == "https://www.google.com/maps/place/Acme+Plumbing/data=!4m7"
    assert m["fact"]["read_on"] == "2026-11-17" and m["template"] == "diag-callback"
    assert m["subject"] == "" and m["body"] == ""                       # seeds carry no body: cruise writes it
    assert "texts" not in json.dumps(s) and "sink" not in json.dumps(s)  # review text never leaves the capture


def test_role_inbox_comes_back_with_allow_role(world):
    tmp, rp = world
    assert FT.main(["seed", "--raw", str(rp), "--date", "2026-11-18", "--allow-role"]) == 0
    s = json.loads((tmp / "cruise" / "2026-11-18-reviewmine-diagnosis" / "seeds.json").read_text(encoding="utf-8"))
    assert {m["lead_slug"] for m in s["messages"]} == {"acme-plumbing-llc", "boro-drain-co"}


def test_response_on_record_is_skipped(world):
    tmp, rp = world
    with (tmp / "log.csv").open("a", encoding="utf-8", newline="") as fh:
        csv.writer(fh).writerow(["2026-11-10", "Acme Plumbing LLC", "stage-change", "contacted", "replied", "", "x", ""])
    assert FT.main(["seed", "--raw", str(rp), "--date", "2026-11-18"]) == 0
    assert not (tmp / "cruise" / "2026-11-18-reviewmine-diagnosis").exists()


def test_good_draft_builds_and_logs_once(world):
    s = seed(world)
    d = write_body(world, GOOD_BODY.format(opener=s["messages"][0]["fact"]["text"]))
    assert FT.main(["build", str(d)]) == 0
    ob = json.loads((d / "outbox.json").read_text(encoding="utf-8"))
    m = ob["messages"][0]
    assert m["to"] == "mike@acmeplumbingnj.com" and m["template"] == "diag-callback" and m["fact"]["text"] in m["body"]
    assert "reply stop" not in m["body"]                                # the runner adds the footer, not cruise
    assert not (d / "held.json").exists()
    assert FT.main(["build", str(d)]) == 0                             # idempotent ledger
    rows = [r for r in csv.DictReader((world[0] / "log.csv").open(encoding="utf-8")) if r["event"] == "drafted"]
    assert len(rows) == 1 and rows[0]["to_stage"] == "cruise" and rows[0]["company"] == "Acme Plumbing LLC"


@pytest.mark.parametrize("mutate,expect", [
    (lambda b, o: b + "\n\nCalled four times and left two voicemails, sound familiar?", "words copied from a captured review"),
    (lambda b, o: b.replace("today?", "today? Free Tuesday at 2?"), "question marks"),
    (lambda b, o: b.replace(o + "\n\n", "").replace("\n\nKenneth", "\n\n" + o + "\n\nKenneth"), "first paragraph"),
    (lambda b, o: b.replace(o, o + " Another says the price changed from the quote."), "second leak"),
    (lambda b, o: b.replace("under a sink", "“under a sink”"), "quotation marks"),
    (lambda b, o: b.replace(o, "A few reviews mention missed calls."), "opener sentence is not in the body"),
    (lambda b, o: b.replace("I'm Kenneth.", "I'm Kenneth —"), "reads like AI"),
])
def test_bad_drafts_are_held_not_patched(world, mutate, expect):
    s = seed(world)
    op = s["messages"][0]["fact"]["text"]
    d = write_body(world, mutate(GOOD_BODY.format(opener=op), op))
    assert FT.main(["build", str(d)]) == 3
    held = json.loads((d / "held.json").read_text(encoding="utf-8"))["messages"][0]
    assert any(expect in r for r in held["reasons"]), held["reasons"]
    assert not (d / "outbox.json").exists()
    assert not [r for r in csv.DictReader((world[0] / "log.csv").open(encoding="utf-8")) if r["event"] == "drafted"]


def test_opener_grammar():
    base = {"leak": "quote", "low_n": 4, "count": 1, "recent": 0}
    assert FT.opener(base) == "One of the four 1 and 2 star reviews I read on your Google listing says the price changed from the quote."
    assert FT.opener({**base, "count": 2, "recent": 2}).endswith("say the price changed from the quote, both from the last year.")
    assert FT.opener({**base, "count": 4, "low_n": 4, "recent": 1}).startswith("All four of the 1 and 2 star reviews")
    assert FT.opener({**base, "count": 1, "low_n": 1, "recent": 1}) == (
        "The one 1 or 2 star review I read on your Google listing says the price changed from the quote, from the last year.")
