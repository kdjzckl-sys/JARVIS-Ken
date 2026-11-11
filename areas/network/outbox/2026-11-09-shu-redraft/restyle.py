"""Restyle the 2026-11-09 SHU redraft into Kenneth's Oct 20 shape, brief. Class C, offline. NOTHING SENDS.

Kenneth, 2026-11-10: "the ones I already sent please dont draft them on my outlook email and i want them to be
like the emails i sent out for the oct 20 event but keep it brief"

The Oct 20 shape (read from his SHU Sent Items, "Betting odds and beer sales" + "811 tickets", 2026-10-20):
    Hi <First>,
    <who he is, one line>. <one plain statement about them>
    <phone/call ask in his words>. <closer>
    Best,
    Kenneth

    py -3 restyle.py skip-sent              mark people already emailed from SHU as skip (sent.json evidence)
    py -3 restyle.py export 4               write restyle/in-<k>.json for the line writers
    py -3 restyle.py build [--closer desk|founder]
                                            rebuild every live body from restyle/lines-*.json (old body kept in body_v1)
"""
from __future__ import annotations

import glob
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
NL = chr(10)
SIGNOFF = "Best," + NL + "Kenneth"

# Already emailed from SHU (Sent Items scan 2026-09-15..2026-11-09, 191 messages; Gmail sent is empty for 120d).
SENT = {
    "chris-droussiotis": "SHU Sent 2026-11-04 'Unity Trendsetters advisor' to christakis.droussiotis@shu.edu",
    "jodie-gunzberg": "SHU Sent 2026-11-04 'Emory math to S&P Dow Jones' to jodie@infistrategies.com",
    "larry-tabb": "SHU Sent 2026-10-22 'Liquidity gets liquidity, and the overnight session' to ltabb@bloomberg.net",
    "lauren-steiner": "SHU Sent 2026-10-22 'Netflix's bridge' to lauren.steiner@us.hsbc.com",
    "laurie-mcmullen": "SHU Sent 2026-10-22 first email to laurie.mcmullen@clking.com; follow-up not drafted",
    "matthew-raskin": "SHU Sent 2026-10-22 first email to matthew.raskin@db.com; follow-up not drafted",
    "michael-gormally": "SHU Sent 2026-10-22 first email to michael.gormally@pgim.com; follow-up not drafted",
    "michael-perilli": "SHU Sent 2026-10-22 first email to michael.perilli@mackayshields.com; follow-up not drafted",
    # Kenneth sent these restyled drafts himself on 2026-11-10 (SHU Sent Items, read 2026-11-11)
    "justin-dillon": "SENT by Kenneth 2026-11-10 19:55Z (restyled draft) to jdillon@jwkorth.com",
    "justin-parker": "SENT by Kenneth 2026-11-10 19:54Z (restyled draft) to jparker@investdavenport.com",
    "keener-billups": "SENT by Kenneth 2026-11-10 18:43Z (restyled draft) to kbillups@wileybros.com",
    "kevin-mcpartland": "SENT by Kenneth 2026-11-10 18:38Z (restyled draft) to kevin@kevinonthestreet.com",
    "kiernan-mccloskey": "SENT by Kenneth 2026-11-10 18:36Z (restyled draft) to Kiernan.M.McCloskey@chartwellip.com",
    "kevin-mclaverty": "SENT by Kenneth 2026-11-10 18:41Z (restyled draft) to kevin.mclaverty@penserra.com",
}

# Kenneth's own wording, from the Oct 20 sends, varied the way he varied it.
IDENTITY = [
    "I'm Kenneth Lionel, a sophomore at Seton Hall studying Mathematical Finance.",
    "Kenneth Lionel here, a Mathematical Finance sophomore at Seton Hall.",
    "I'm Kenneth Lionel, a Mathematical Finance student at Seton Hall.",
]
ASK = [
    "I'd love to get on the phone with you to hear more about your experiences.",
    "I'd really like to get on a call and hear more about what you've learned along the way.",
    "I'd love to get on a call to hear more about your experience.",
]
CLOSER = {
    # S&T audience: the founder line swapped for where he's headed. Switch with --closer founder.
    "desk": [
        "I'm working toward a seat on a markets desk, so your perspective would mean a lot.",
        "I'm working toward a career in sales and trading, so your perspective would mean a lot.",
        "I'm working toward a markets seat myself, so hearing how you got there would mean a lot.",
    ],
    # his exact Oct 20 line, plus his other phrasing of it
    "founder": [
        "I'm also a founder myself, working toward sustainable income now and building companies down the road, so your perspective would mean a lot.",
        "I'm also a founder, working on sustainable income today and the companies I want to build down the road.",
    ],
}


def pick(options: list[str], key: str, salt: str) -> str:
    h = int(hashlib.sha256((salt + key).encode()).hexdigest(), 16)
    return options[h % len(options)]


def load(p: str) -> dict:
    return json.loads(Path(p).read_text(encoding="utf-8-sig"))


def save(p: str, d: dict) -> None:
    Path(p).write_text(json.dumps(d, indent=1, ensure_ascii=False) + NL, encoding="utf-8")


def drafts() -> list[tuple[str, dict]]:
    return [(p, load(p)) for p in sorted(glob.glob(str(HERE / "drafts" / "*.json")))]


def skip_sent() -> None:
    n = 0
    for p, d in drafts():
        if d["id"] in SENT and not d.get("skip"):
            d["skip"] = True
            d["skip_reason"] = "already emailed: " + SENT[d["id"]]
            save(p, d)
            n += 1
    print("marked skip", n)


def greeting(d: dict) -> str:
    first = (d.get("body") or "").split(NL)[0].strip()
    if first.startswith("Hi ") and first.endswith(","):
        return first
    return "Hi %s," % (d.get("name") or "").split()[0]


def export(k: int) -> None:
    live = [d for _, d in drafts() if not d.get("skip")]
    out = HERE / "restyle"
    out.mkdir(exist_ok=True)
    rows = []
    for d in live:
        paras = [x for x in re.split(r"\n\s*\n", d.get("body", "")) if x.strip()]
        rows.append({"id": d["id"], "name": d.get("name"), "firm": d.get("firm"), "seat": d.get("seat"),
                     "level": d.get("level"), "kind": d.get("kind"), "hook": d.get("hook"),
                     "evidence": d.get("evidence"), "evidence_url": d.get("evidence_url"),
                     "current_opener": paras[1] if len(paras) > 1 else ""})
    for i in range(k):
        part = rows[i::k]
        (out / ("in-%d.json" % (i + 1))).write_text(json.dumps(part, indent=1, ensure_ascii=False), encoding="utf-8")
        print("in-%d.json" % (i + 1), len(part))


def build(closer: str) -> None:
    lines, notes = {}, {}
    for p in sorted(glob.glob(str(HERE / "restyle" / "lines-*.json"))):
        for row in json.loads(Path(p).read_text(encoding="utf-8-sig")):
            lines[row["id"]] = row["line"].strip()
            notes[row["id"]] = (row.get("note") or "").strip()
    built = missing = 0
    # Two people at one firm may compare notes: give each a different identity / ask / closer wording.
    firm_of = lambda d: re.sub(r"[^a-z]", "", (d.get("firm") or "").lower().split(",")[0])[:14]
    groups: dict[str, list[str]] = {}
    for _, d in drafts():
        if not d.get("skip"):
            groups.setdefault(firm_of(d), []).append(d["id"])
    slot = {}
    for ids in groups.values():
        if len(ids) > 1:
            for k, i in enumerate(sorted(ids)):
                slot[i] = k
    for p, d in drafts():
        if d.get("skip"):
            continue
        line = lines.get(d["id"])
        if not line:
            missing += 1
            print("NO LINE", d["id"])
            continue
        if "body_v1" not in d:
            d["body_v1"] = d.get("body", "")
        key = d["id"]
        cl = CLOSER[closer]
        if key in slot:
            k = slot[key]
            ident, ask, close = IDENTITY[k % 3], ASK[(k + 1) % 3], cl[(k + 2) % len(cl)]
        else:
            ident, ask, close = pick(IDENTITY, key, "id"), pick(ASK, key, "ask"), pick(cl, key, "close")
        body = NL.join([
            greeting(d), "",
            ident + " " + line, "",
            ask + " " + close, "",
            SIGNOFF,
        ])
        d["line_note"] = notes.get(d["id"], "")
        if body != d.get("body"):
            d["body"] = body
            d["style"] = "oct20-brief/" + closer
            d.setdefault("jarvis_edits", []).append({"at": "2026-11-10", "what": "restyled to Oct 20 brief shape (%s closer)" % closer})
            save(p, d)
            built += 1
    print("rebuilt", built, "| missing line", missing)


# Subjects changed on disk 2026-11-10 for drafts already in Outlook: the Outlook copy keeps the old subject
# until subjects.js replaces it, so the in-place editor must find the row by the old one.
OUTLOOK_SUBJECT = {
    "owen-engbretson": "A question on your repo paper",
    "christopher-gerne": "One credit question for Hudson Edge",
}


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", s or "").strip()


def loaded_ids() -> list[str]:
    out = []
    lp = HERE / "loaded.jsonl"
    for line in lp.read_text(encoding="utf-8").splitlines():
        try:
            r = json.loads(line)
            if r.get("saved") and r["id"] not in out:
                out.append(r["id"])
        except Exception:  # noqa: BLE001
            pass
    return out


def edited_ids() -> set[str]:
    ep = HERE / "edited.jsonl"
    if not ep.exists():
        return set()
    return {json.loads(x)["id"] for x in ep.read_text(encoding="utf-8").splitlines() if x.strip()}


def edit_queue(start: int, n: int) -> None:
    """Drafts already in Outlook (loaded.jsonl) whose body must be replaced in place. `pv` = the start of the
    body that is in Outlook now (body_v1 after the greeting), which the list row's preview shows; it tells a
    loaded draft apart from Kenneth's older draft with the same subject."""
    plan = {x["id"]: x for x in json.loads((HERE / "load-plan.json").read_text(encoding="utf-8"))["drafts"]}
    done = edited_ids()
    todo = []
    for i in loaded_ids():
        if i in done:
            continue
        d = load(str(HERE / "drafts" / (i + ".json")))
        if d.get("skip") or i not in plan:
            print("NOT IN PLAN (held or skipped):", i, file=sys.stderr)
            continue
        v1 = d.get("body_v1") or ""
        after = v1.split(NL, 1)[1] if NL in v1 else v1
        # the row in Outlook still carries the subject it was loaded with until subjects.js runs
        subj = OUTLOOK_SUBJECT.get(i, d["subject"])
        todo.append({"id": i, "subject": subj, "pv": norm(after)[:45], "body": plan[i]["body"]})
    part = todo[start:start + n]
    print(json.dumps(part, ensure_ascii=True, separators=(",", ":")))
    print("CHECK count=%d bodychars=%d remaining_after=%d" % (len(part), sum(len(x["body"]) for x in part), max(0, len(todo) - start - n)))


def mark_edited(ids: str) -> None:
    from datetime import datetime
    with (HERE / "edited.jsonl").open("a", encoding="utf-8") as f:
        for i in [x for x in ids.split(",") if x]:
            f.write(json.dumps({"id": i, "edited": True, "at": datetime.now().isoformat(timespec="seconds"),
                                "via": "outlook drafts list click + insertText + Draft saved"}) + NL)
    print("marked edited", len([x for x in ids.split(",") if x]))


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        print(__doc__)
    elif a[0] == "edit-queue":
        edit_queue(int(a[1]), int(a[2]))
    elif a[0] == "mark-edited":
        mark_edited(a[1])
    elif a[0] == "skip-sent":
        skip_sent()
    elif a[0] == "export":
        export(int(a[1]) if len(a) > 1 else 4)
    elif a[0] == "build":
        build(a[a.index("--closer") + 1] if "--closer" in a else "desk")
    else:
        print(__doc__)
