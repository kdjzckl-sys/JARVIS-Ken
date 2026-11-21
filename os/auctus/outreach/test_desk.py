"""Checks for desk.py. py -3 -I os/auctus/outreach/test_desk.py"""
import datetime as dt
import importlib.util
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("desk", HERE / "desk.py")
D = importlib.util.module_from_spec(spec)
spec.loader.exec_module(D)

bad = 0


def check(name, got, want):
    global bad
    if got != want:
        bad += 1
        print(f"FAIL {name}: got {got!r}, want {want!r}")


day = dt.date
# business days skip weekends and Thanksgiving
check("bday_add over weekend", D.bday_add(day(2026, 11, 20), 1), day(2026, 11, 23))
check("bday_add over Thanksgiving", D.bday_add(day(2026, 11, 25), 1), day(2026, 11, 27))
check("bdays_between", D.bdays_between(day(2026, 11, 16), day(2026, 11, 23)), 5)
check("bdays_between same day", D.bdays_between(day(2026, 11, 23), day(2026, 11, 23)), 0)

# callbacks land on the named weekday, else the next business day
check("callback weekday", D.callback_due("try him Tuesday", day(2026, 11, 20)), day(2026, 11, 24))
check("callback tmr", D.callback_due("keeps hanging up, try tomorrow", day(2026, 11, 20)), day(2026, 11, 23))

# Kenneth's notes vs BMW's analyst notes that share the "m/d:" prefix
check("kenneth note", D.is_kenneth_note("left voicemail, call back Sarah"), True)
check("analyst note", D.is_kenneth_note("Founder/owner. DATED 2nd-office signal. Serves Bergen NJ. office line"), False)
check("dial is not a conversation", D.is_conversation("Dialed twice, no one picked up, left voicemail"), False)
check("gatekeeper is not a conversation", D.is_conversation("gk said he's in a meeting"), False)
check("real exchange is a conversation", D.is_conversation("he doesn't own his own buildings, has other vendors"), True)

# stop rules
check("not interested (garbled order)", bool(D.LOST.search("Not a conversation in interested having")), True)
check("remove me", bool(D.LOST.search("asked to remove them from the list")), True)
check("bad number", bool(D.BAD_PHONE.search("number disconnected")), True)
check("voicemail is not a stop", bool(D.LOST.search("left voicemail")), False)

# dated notes are parsed out of the notes string, "Gap 6/7." is not a date
deal = {"id": "x", "title": "X Co", "notes": "Gap 6/7. Essex.  11/16: left voicemail  11/18: call back Thursday", "subtitle": "Jo Smith · Owner"}
touches, notes = D.touches_for(deal, [], [], day(2026, 11, 20))
check("two dated notes", [n[1] for n in notes], ["left voicemail", "call back Thursday"])
check("two call touches", touches, [(day(2026, 11, 16), "call"), (day(2026, 11, 18), "call")])
flags = D.outcome_flags(notes)
check("callback due Thursday", flags["callback"][0], day(2026, 11, 19))
check("dm name", D.dm_name({"subtitle": "Thomas Santoro Jr Â· Broker Manager"}), "Thomas Santoro Jr")

# episodes split on a 30-day gap
ep = D.current_episode([(day(2026, 8, 1), "call"), (day(2026, 11, 16), "call"), (day(2026, 11, 18), "email")])
check("episode restarts after a gap", ep[0][0], day(2026, 11, 16))

# signal tiers: checked strong, auto-checked category, dated-but-unmatched, too old
t = day(2026, 11, 23)
check("checked strong", D.signal_of({"notes": "SIGNAL CHECK 2026-11-12 STRONG: Opened 23rd office (May 21, 2026)"}, t)[0], "strong")
check("checked no", D.signal_of({"notes": "SIGNAL CHECK 2026-11-12: no strong dated buying signal"}, t)[0], "checked-no")
auto = D.signal_of({"notes": "Signal: Acquired MAKRAF IME (2026-07-15) · BMW fit 4 / signal 4 / reach 4"}, t)
check("auto m&a", (auto[0], auto[1][:6]), ("strong", "[m&a] "))
check("platform is a tool, not a deal", D.signal_of({"notes": "Signal: runs the Qualia Connect platform (2026-09-01) · BMW fit 4 / signal 4"}, t)[0], "dated")
check("older than 18 months", D.signal_of({"notes": "Signal: Acquired a rival (2024-01-10) · BMW fit 4 / signal 4"}, t)[0], "undated")
check("low score stays dated", D.signal_of({"notes": "Signal: Acquired a rival (2026-07-10) · BMW fit 4 / signal 3"}, t)[0], "undated")

# call window follows the lead's state
cad = {"call_window_local": {"start": "09:00", "end": "17:00"}}
check("CA window in ET", D.call_window_et("CA", t, cad), "12 PM-8 PM ET")
check("NJ window in ET", D.call_window_et("NJ", t, cad), "9 AM-5 PM ET")

# log rows: a first touch moves sourced -> contacted; not-interested -> lost; booked -> meeting
row = D.log_row({"title": "X Co", "stage": "sourced", "source": "bmw:x"}, "call", "voicemail", "asked for Jo", t)
check("log call", (row["event"], row["from_stage"], row["to_stage"], row["notes"]),
      ("call", "sourced", "contacted", "[voicemail] asked for Jo · via desk"))
row = D.log_row({"title": "X Co", "stage": "contacted"}, "call", "not-interested", "", t)
check("log lost", (row["from_stage"], row["to_stage"]), ("contacted", "lost"))
row = D.log_row({"title": "X Co", "stage": "contacted"}, "booked", "", "Tue 4pm", t)
check("log booked", (row["event"], row["to_stage"]), ("stage-change", "meeting"))
row = D.log_row({"title": "X Co", "stage": "contacted"}, "li-invite", "", "", t)
check("log li invite", (row["event"], row["from_stage"]), ("linkedin-invite-sent", ""))

# append_log writes one LF-terminated row to the file it is pointed at
with tempfile.TemporaryDirectory() as tmp:
    p = Path(tmp) / "log.csv"
    p.write_bytes(b"date,company,event,from_stage,to_stage,acv,source,notes\n")
    old = D.LOG
    D.LOG = p
    D.append_log(D.log_row({"title": "Acme, Inc.", "stage": "contacted"}, "email", "", "", t))
    D.LOG = old
    raw = p.read_bytes()
    check("csv quoting + LF", raw.splitlines()[-1].decode(), '2026-11-23,"Acme, Inc.",email-sent,,,,,· via desk')
    check("no CRLF", b"\r" in raw, False)

print("desk tests: " + ("ok" if not bad else f"{bad} FAILED"))
sys.exit(1 if bad else 0)
