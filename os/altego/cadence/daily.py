"""Alt. Ego three-lane daily cadence: plan, log, measure, read out.

Decisions: decisions/2026-10-08-altego-unflinching-and-three-lane-daily.md
           decisions/2026-10-09-altego-founder-lane-personal-account.md (founder lane on @kenneth;
           cross-account pairs never count toward a verdict)
Class C. Deterministic, stdlib only, no model call, nothing leaves the box.

Run (from the repo root):
  python -I os/altego/cadence/daily.py plan
  python -I os/altego/cadence/daily.py post --lane meme --hook "first caption line" --duration 15
  python -I os/altego/cadence/daily.py due
  python -I os/altego/cadence/daily.py metrics --id <id> --age 72h --views 1200 --shares 14 --saves 9
  python -I os/altego/cadence/daily.py readout

Writes:
  areas/content/altego/performance.jsonl   one row per reel; the 72h numbers land on the row,
                                           which is what startup-reels-lab/analyze.py scores
  os/altego/cadence/snapshots.jsonl        every snapshot at every age (24h / 72h / 7d)
  os/altego/startup-reels-lab/altego-labels.json   lane + face labels per reel, for analyze.py

Nothing is invented: a metric not given is stored as null, and a lane with fewer than
MIN_N paired days is reported as "not evidence", never as a lean.
"""
import argparse, json, math, os, random, re, sys, tempfile
from datetime import date, datetime, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
DEF_CONFIG = os.path.join(HERE, "config.json")
DEF_STORE = os.path.join(ROOT, "areas", "content", "altego", "performance.jsonl")
DEF_SNAPS = os.path.join(HERE, "snapshots.jsonl")
DEF_LABELS = os.path.join(ROOT, "os", "altego", "startup-reels-lab", "altego-labels.json")

LANES = ("d2c", "meme", "founder")
AGES = {"24h": 24, "72h": 72, "7d": 168}
AGE_TOLERANCE_H = {"24h": 6, "72h": 12, "7d": 24}
METRICS = ("views", "reach", "likes", "comments", "shares", "saves", "avg_watch_s", "follows", "starts")
MIN_N = 5          # same floor as the reels lab: n<5 is not evidence
LEAN = 0.90        # same as the lab's "holding" bar on bootstrap P(direction)
BOOT = 5000
VIA_RE = re.compile(r"^([a-z0-9]{2,16})-ep([1-9][0-9]{0,2})$")


# ---------- io ----------

def read_json(path, default):
    if not os.path.exists(path):
        return default
    with open(path, encoding="utf-8-sig") as f:
        return json.load(f)

def write_json(path, obj):
    atomic_write(path, json.dumps(obj, indent=2, ensure_ascii=False) + "\n")

def read_jsonl(path):
    rows = []
    if not os.path.exists(path):
        return rows
    with open(path, encoding="utf-8-sig") as f:
        for ln in f:
            ln = ln.strip()
            if not ln:
                continue
            try:
                rows.append(json.loads(ln))
            except ValueError:
                continue
    return rows

def append_jsonl(path, row):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "a", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")

def atomic_write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(path), suffix=".tmp")
    with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.replace(tmp, path)

def rewrite_store(path, rows_before, mutate_id, fields):
    """Update one row by id. Re-reads the live file right before writing so a row appended
    by another writer since our read is kept, and refuses if the row count moved."""
    live = read_jsonl(path)
    if len(live) < len(rows_before):
        sys.exit(f"store shrank under us ({len(rows_before)} -> {len(live)} rows); not writing")
    hit = 0
    for r in live:
        if r.get("id") == mutate_id:
            r.update(fields)
            hit += 1
    if hit != 1:
        sys.exit(f"expected exactly one store row with id {mutate_id}, found {hit}; not writing")
    atomic_write(path, "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in live))


# ---------- helpers ----------

def cadence_rows(store):
    return [r for r in read_jsonl(store) if r.get("lane") in LANES and r.get("cadence") == "three-lane"]

def posted_at(r):
    return datetime.strptime(f"{r['posted']} {r.get('post_time') or '12:00'}", "%Y-%m-%d %H:%M")

def day_index(cfg, d):
    start = cfg.get("start")
    if not start:
        return 0
    return (d - date.fromisoformat(start)).days

def slot_order(cfg, d):
    """Lane -> slot for day d. Rotates by one each day, so over any 3 days every lane
    sits in every slot once and time of day can't masquerade as a lane effect."""
    slots = cfg["slots"]
    k = day_index(cfg, d)
    return {lane: slots[(i + k) % len(slots)] for i, lane in enumerate(LANES)}

def lane_account(cfg, lane):
    return (cfg.get("lane_accounts") or {}).get(lane, cfg["account"])

def lane_source(cfg, lane):
    return (cfg.get("lane_via_source") or {}).get(lane, cfg["via_source"])

def accounts_by_lane(rows, cfg):
    """The account each lane actually posted on (from the rows), else its configured one."""
    out = {}
    for l in LANES:
        seen = {r.get("account") for r in rows if r["lane"] == l and r.get("account")}
        out[l] = seen.pop() if len(seen) == 1 else ("MIXED" if seen else lane_account(cfg, l))
    return out

def next_via(rows, source):
    used = [int(m.group(2)) for r in rows for m in [VIA_RE.match(r.get("via") or "")] if m and m.group(1) == source]
    n = max(used, default=0) + 1
    if n > 999:
        sys.exit("via episode numbers are capped at 999 by the site's pattern; pick a new source")
    return f"{source}-ep{n}"

def num(x):
    return x if isinstance(x, (int, float)) and not isinstance(x, bool) else None

def median(xs):
    xs = sorted(x for x in xs if x is not None)
    if not xs:
        return None
    m = len(xs) // 2
    return xs[m] if len(xs) % 2 else (xs[m - 1] + xs[m]) / 2

def fmt(x, nd=0):
    if x is None:
        return "-"
    return f"{x:,.{nd}f}"

def snap_at(snaps, pid, age):
    hits = [s for s in snaps if s.get("id") == pid and s.get("age") == age]
    return hits[-1] if hits else None


# ---------- commands ----------

def cmd_plan(a, cfg):
    rows = cadence_rows(a.store)
    d = date.fromisoformat(a.date) if a.date else date.today()
    order = slot_order(cfg, d)
    done = {r["lane"] for r in rows if r.get("posted") == d.isoformat()}
    every = read_jsonl(a.store)
    print(f"# {d.isoformat()}  (day {day_index(cfg, d) + 1 if cfg.get('start') else 1} of the cadence)")
    if not cfg.get("start"):
        print("cadence not started: the first `post` sets day 1")
    for slot in cfg["slots"]:
        lane = next(l for l, s in order.items() if s == slot)
        print(f"  {slot:<8} {lane:<8} @{lane_account(cfg, lane):<10} {'posted' if lane in done else 'to post'}"
              f"  next tag {next_via(every, lane_source(cfg, lane))}")
    print("\ntags are assigned when you run `post`, in the order you post (founder: you pass the episode's tag)")
    print("per reel: post by hand -> run `post` (prints the tag) -> point the bio link / Story sticker at it. Then `due` daily.")

def cmd_post(a, cfg):
    rows_all = read_jsonl(a.store)
    rows = cadence_rows(a.store)
    d = date.fromisoformat(a.date) if a.date else date.today()
    t = a.time or datetime.now().strftime("%H:%M")
    if not re.match(r"^\d{2}:\d{2}$", t):
        sys.exit("--time must be HH:MM")
    same = [r for r in rows if r.get("posted") == d.isoformat() and r.get("lane") == a.lane]
    if same and not a.allow_second:
        sys.exit(f"a {a.lane} reel is already logged for {d}: {same[0]['id']}. One per lane per day keeps the "
                 f"days paired. Pass --allow-second only if you really posted two.")
    if not cfg.get("start"):
        cfg["start"] = d.isoformat()
        write_json(a.config, cfg)
    src = lane_source(cfg, a.lane)
    if a.lane == "founder" and not a.via and src != cfg["via_source"]:
        sys.exit(f"founder episodes are numbered on camera, so the tag must match the episode: pass "
                 f"--via {src}-ep<N> (next free: {next_via(rows_all, src)})")
    via = a.via or next_via(rows_all, src)
    if not VIA_RE.match(via):
        sys.exit(f"via tag {via!r} doesn't match the site's pattern <source>-ep<N>; it would count 0")
    if any(r.get("via") == via for r in rows_all):
        sys.exit(f"via tag {via} is already used by another reel")
    pid = f"{d.isoformat()}-{a.lane}-{via.split('-')[-1]}"
    if any(r.get("id") == pid for r in rows_all):
        sys.exit(f"id {pid} already in the store; not registering twice")
    slot = slot_order(cfg, d)[a.lane]
    on_cam = True if a.lane == "founder" else bool(a.on_camera)
    face = True if a.lane == "founder" else bool(a.face)
    row = {
        "id": pid, "posted": d.isoformat(), "post_time": t, "platform": "instagram",
        "account": a.account or lane_account(cfg, a.lane), "cadence": "three-lane", "lane": a.lane, "slot": slot,
        "via": via, "hook": a.hook, "duration_s": a.duration, "file": a.file, "url": a.url,
        "status": "posted", "views": None, "reach": None, "likes": None, "comments": None,
        "shares": None, "saves": None, "avg_watch_s": None, "follows": None,
        "outcome_value": None, "outcome_source": None,
        # `due` owns this row's reminders (with the right command); gt-status's nag would print
        # log-post.ps1 -Calls, which is the wrong outcome for a reel. "auto" keeps it off the nag.
        "resolver": "auto",
        "decision": "2026-10-08-altego-unflinching-and-three-lane-daily",
    }
    append_jsonl(a.store, row)
    labels = read_json(a.labels, {})
    labels[pid] = {"format": a.lane, "founder_on_camera": on_cam, "face_in_first_second": face,
                   "duration_s": a.duration, "hook_text": a.hook}
    write_json(a.labels, labels)
    planned = slot_order(cfg, d)
    print(f"registered {pid}  lane={a.lane} slot={slot} via={via} at {d} {t}")
    print(f"bio link / Story sticker: https://www.alt-ego.org/?via={via}")
    print(f"metrics due: 24h {(posted_at(row) + timedelta(hours=24)):%m-%d %H:%M} | "
          f"72h {(posted_at(row) + timedelta(hours=72)):%m-%d %H:%M} | 7d {(posted_at(row) + timedelta(hours=168)):%m-%d %H:%M}")
    left = [l for l in LANES if l != a.lane and not any(r.get("posted") == d.isoformat() and r.get("lane") == l for r in rows)]
    if left:
        print("still to post today: " + ", ".join(f"{l} ({planned[l]})" for l in left))

def cmd_due(a, cfg):
    rows = cadence_rows(a.store)
    snaps = read_jsonl(a.snaps)
    now = datetime.strptime(a.now, "%Y-%m-%d %H:%M") if a.now else datetime.now()
    out = []
    for r in rows:
        for age, h in AGES.items():
            due = posted_at(r) + timedelta(hours=h)
            if now >= due and not snap_at(snaps, r["id"], age):
                late = (now - due).total_seconds() / 3600
                out.append((due, r["id"], age, late))
    if not out:
        print("nothing due")
        return
    for due, pid, age, late in sorted(out):
        flag = "  (late: record anyway, it gets flagged)" if late > AGE_TOLERANCE_H[age] else ""
        extra = " --starts <n>" if age == "7d" else ""
        print(f"{pid}  {age} due {due:%m-%d %H:%M}{flag}\n  python -I os/altego/cadence/daily.py metrics --id {pid} --age {age} "
              f"--views <n> --reach <n> --likes <n> --comments <n> --shares <n> --saves <n> --avg-watch <s> --follows <n>{extra}")

def cmd_metrics(a, cfg):
    rows_before = read_jsonl(a.store)
    row = next((r for r in rows_before if r.get("id") == a.id), None)
    if not row:
        sys.exit(f"no reel with id {a.id}; run `due` for the ids")
    if a.views is None:
        sys.exit("--views is required: a snapshot without views can't be scored")
    snaps = read_jsonl(a.snaps)
    if snap_at(snaps, a.id, a.age) and not a.replace:
        sys.exit(f"{a.id} already has a {a.age} snapshot; pass --replace to supersede it")
    now = datetime.strptime(a.now, "%Y-%m-%d %H:%M") if a.now else datetime.now()
    actual_h = (now - posted_at(row)).total_seconds() / 3600
    off = actual_h - AGES[a.age]
    snap = {"id": a.id, "age": a.age, "recorded": now.strftime("%Y-%m-%d %H:%M"),
            "actual_age_h": round(actual_h, 1), "off_target_h": round(off, 1),
            "in_window": abs(off) <= AGE_TOLERANCE_H[a.age]}
    for m in METRICS:
        snap[m] = getattr(a, m)
    append_jsonl(a.snaps, snap)
    fields = {}
    if a.age == cfg["score_age"]:
        fields.update({m: getattr(a, m) for m in METRICS if m != "starts"})
    if a.age == "7d" and a.starts is not None:
        fields.update({"outcome_value": a.starts, "outcome_source": "via-starts-7d"})
    if fields:
        rewrite_store(a.store, rows_before, a.id, fields)
    print(f"{a.id} {a.age}: views {fmt(a.views)} at {actual_h:.1f}h"
          + ("" if snap["in_window"] else f"  [OFF WINDOW by {off:+.1f}h: kept, flagged in the readout]"))
    if a.age == cfg["score_age"]:
        print("72h numbers written to the store row (analyze.py scores these).")

def boot_p(diffs, seed=7):
    """Bootstrap P(mean paired log-difference > 0), resampling days. Ties count half."""
    rng = random.Random(seed)
    n = len(diffs)
    above = 0.0
    for _ in range(BOOT):
        s = sum(diffs[rng.randrange(n)] for _ in range(n))
        above += 1.0 if s > 0 else 0.5 if s == 0 else 0.0
    return above / BOOT

def friedman(blocks):
    """blocks: list of {lane: views}, all three lanes present. Returns (chi2, p) with df=2,
    where the chi-square survival function is exactly exp(-x/2)."""
    n, k = len(blocks), len(LANES)
    R = {l: 0.0 for l in LANES}
    for b in blocks:
        vals = sorted(LANES, key=lambda l: b[l])
        i = 0
        while i < k:
            j = i
            while j + 1 < k and b[vals[j + 1]] == b[vals[i]]:
                j += 1
            avg = (i + j) / 2 + 1
            for q in range(i, j + 1):
                R[vals[q]] += avg
            i = j + 1
    chi2 = 12.0 / (n * k * (k + 1)) * sum(r * r for r in R.values()) - 3 * n * (k + 1)
    return chi2, math.exp(-max(chi2, 0) / 2), {l: R[l] / n for l in LANES}

def cmd_readout(a, cfg):
    rows = cadence_rows(a.store)
    snaps = read_jsonl(a.snaps)
    age = a.age or cfg["score_age"]
    today = date.fromisoformat(a.today) if a.today else date.today()
    if not rows:
        print("no cadence reels logged yet. First one: `post --lane ... --hook ...`")
        return
    start = date.fromisoformat(cfg["start"])
    days = (today - start).days + 1
    planned = days * len(LANES)
    print(f"# Alt. Ego three-lane cadence: readout at {age}  ({start} -> {today}, day {days})\n")

    # adherence
    by_day = {}
    for r in rows:
        by_day.setdefault(r["posted"], set()).add(r["lane"])
    full = sum(1 for s in by_day.values() if set(LANES) <= s)
    kept = len(rows) / planned if planned else 0
    print(f"## Kept the cadence?\nposted {len(rows)} of {planned} planned ({kept:.0%}) | full 3-lane days {full} of {days}")
    for l in LANES:
        n = sum(1 for r in rows if r["lane"] == l)
        slots = {}
        for r in rows:
            if r["lane"] == l:
                slots[r.get("slot")] = slots.get(r.get("slot"), 0) + 1
        print(f"  {l:<8} {n:>3} posted | slots " + ", ".join(f"{s} {c}" for s, c in sorted(slots.items())))

    # per lane at the scoring age
    meas = {}
    flagged = 0
    for r in rows:
        s = snap_at(snaps, r["id"], age)
        if s and num(s.get("views")):
            meas[r["id"]] = (r, s)
            flagged += 0 if s.get("in_window") else 1
    print(f"\n## Per lane at {age}  (measured {len(meas)} of {len(rows)}"
          + (f"; {flagged} recorded off-window" if flagged else "") + ")")
    acct = accounts_by_lane(rows, cfg)
    print(f"  {'lane':<8} {'account':<11} {'n':>3} {'med views':>10} {'share %':>8} {'save %':>7} {'watch s':>8} {'follows/1k':>11}")
    for l in LANES:
        S = [s for r, s in meas.values() if r["lane"] == l]
        def rate(key):
            v = [s[key] / s["views"] for s in S if num(s.get(key)) is not None and s["views"]]
            return median(v)
        sr, sv, fo = rate("shares"), rate("saves"), rate("follows")
        print(f"  {l:<8} {'@' + acct[l]:<11} {len(S):>3} {fmt(median([s['views'] for s in S])):>10} "
              f"{fmt(sr * 100 if sr is not None else None, 2):>8} {fmt(sv * 100 if sv is not None else None, 2):>7} "
              f"{fmt(median([s.get('avg_watch_s') for s in S]), 1):>8} {fmt(fo * 1000 if fo is not None else None, 2):>11}")

    # conversion, from 7d snapshots
    print("\n## Conversion (7d, from ?via= intake starts)")
    any_starts = False
    for l in LANES:
        S = [s for r in rows if r["lane"] == l for s in [snap_at(snaps, r["id"], "7d")] if s and num(s.get("starts")) is not None and num(s.get("views"))]
        if S:
            any_starts = True
            st, vw = sum(s["starts"] for s in S), sum(s["views"] for s in S)
            print(f"  {l:<8} {st} starts / {fmt(vw)} views = {st / vw * 1000:.2f} per 1k views (n={len(S)})")
    if not any_starts:
        print("  none recorded. Needs the web deploy (live ?via= capture) and `--starts` on each 7d snapshot.")

    # paired comparison
    blocks = []
    for d0 in sorted(by_day):
        b = {}
        for r, s in meas.values():
            if r["posted"] == d0:
                b.setdefault(r["lane"], s["views"])
        if set(LANES) <= set(b):
            blocks.append(b)
    n = len(blocks)
    print(f"\n## Head to head, same-day pairs at {age}  (paired days: {n})")
    pairs = [("founder", "meme"), ("founder", "d2c"), ("meme", "d2c")]
    verdicts = {}
    same = lambda x, y: acct[x] == acct[y] and acct[x] != "MIXED"
    for x, y in pairs:
        diffs = [math.log(b[x]) - math.log(b[y]) for b in blocks]
        if not same(x, y):
            note = f"{math.exp(sum(diffs) / n):.2f}x" if n else "no paired days"
            print(f"  {x} vs {y}: CROSS-ACCOUNT (@{acct[x]} vs @{acct[y]}), {note}. Account size is in this "
                  f"number, so it is not a format test and never counts toward a verdict.")
            continue
        if n < MIN_N:
            print(f"  {x} vs {y}: not evidence (n={n} < {MIN_N})")
            continue
        ratio = math.exp(sum(diffs) / n)
        p = boot_p(diffs)
        status = f"{x} leads" if p >= LEAN else f"{y} leads" if p <= 1 - LEAN else "open"
        verdicts[(x, y)] = (p, status)
        print(f"  {x} vs {y}: {ratio:.2f}x (geometric mean, {x}/{y}) | P({x} ahead) {p:.3f} | {status}")
    if n >= MIN_N and len(set(acct.values())) == 1:
        chi2, p, mr = friedman(blocks)
        print(f"  Friedman across all three: chi2 {chi2:.2f}, p {p:.3f} | mean rank (3 = top) "
              + ", ".join(f"{l} {mr[l]:.2f}" for l in LANES))

    # week over week
    def wk(r):
        return (date.fromisoformat(r["posted"]) - start).days // 7 + 1
    weeks = {}
    for r, s in meas.values():
        weeks.setdefault(wk(r), []).append(s["views"])
    if weeks:
        print("\n## Week over week, median views at " + age + "  (all accounts pooled; (c) reads each account)")
        for w in sorted(weeks):
            print(f"  week {w}: {fmt(median(weeks[w]))} (n={len(weeks[w])})")

    # kill condition, mechanically
    if days >= 14:
        print("\n## Kill condition (decision 2026-10-08, restated 2026-10-09)")
        win = rows if days == 14 else [r for r in rows if (date.fromisoformat(r["posted"]) - start).days < 14]
        a_hit = len(win) < 34
        print(f"  (a) adherence: {len(win)} of 42 in the first 14 days -> {'HIT' if a_hit else 'clear'}")
        b_hit = []
        if n >= 10:
            for l in LANES:
                others = [m for m in LANES if m != l and same(l, m)]
                if not others:
                    continue
                trails = 0
                for o in others:
                    key = (l, o) if (l, o) in verdicts else (o, l)
                    p, _ = verdicts.get(key, (0.5, ""))
                    p_l_ahead = p if key[0] == l else 1 - p
                    if p_l_ahead <= 1 - LEAN:
                        trails += 1
                if trails == len(others):
                    b_hit.append(l)
            alone = [l for l in LANES if not any(same(l, m) for m in LANES if m != l)]
            print(f"  (b) a lane trailing every same-account lane: {', '.join(b_hit) if b_hit else 'none'} -> "
                  f"{'HIT' if b_hit else 'clear'}" + (f"  [{', '.join(alone)}: no same-account rival, so (b) "
                  f"can't cut it; (a) and (c) still apply]" if alone else ""))
        else:
            print(f"  (b) needs >= 10 paired days, have {n} -> not readable yet")
        ids = {r["id"] for r in rows}
        starts_total = sum(s.get("starts") or 0 for s in snaps if s.get("age") == "7d" and s.get("id") in ids)
        flat, readable = [], True
        for ac in sorted(set(acct.values())):
            wk_ac = {}
            for r, s in meas.values():
                if r.get("account") == ac:
                    wk_ac.setdefault(wk(r), []).append(s["views"])
            w1, w2 = median(wk_ac.get(1, [])), median(wk_ac.get(2, []))
            if w1 is None or w2 is None:
                readable = False
                print(f"  (c) @{ac}: needs measured reels in both weeks -> not readable yet")
                continue
            flat.append(w2 <= w1)
            print(f"  (c) @{ac}: week 2 median {fmt(w2)} vs week 1 {fmt(w1)} -> {'flat/falling' if w2 <= w1 else 'rising'}")
        if readable and flat:
            c_hit = all(flat) and starts_total == 0
            print(f"  (c) every account flat/falling and via starts {starts_total} -> {'HIT' if c_hit else 'clear'}")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--config", default=DEF_CONFIG)
    p.add_argument("--store", default=DEF_STORE)
    p.add_argument("--snaps", default=DEF_SNAPS)
    p.add_argument("--labels", default=DEF_LABELS)
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("plan", help="today's lane -> slot rotation and the next via tags")
    s.add_argument("--date")

    s = sub.add_parser("post", help="register a reel you just posted by hand")
    s.add_argument("--lane", required=True, choices=LANES)
    s.add_argument("--hook", required=True, help="the on-screen hook or first caption line, verbatim")
    s.add_argument("--duration", type=float, help="seconds")
    s.add_argument("--file")
    s.add_argument("--url")
    s.add_argument("--account", help="defaults to the lane's account in config (lane_accounts), else altdotego")
    s.add_argument("--via", help="override the auto-assigned tag")
    s.add_argument("--date")
    s.add_argument("--time", help="HH:MM posted; default now")
    s.add_argument("--on-camera", action="store_true", help="Kenneth on camera (implied for founder)")
    s.add_argument("--face", action="store_true", help="a face in the first second / on the cover (implied for founder)")
    s.add_argument("--allow-second", action="store_true")

    s = sub.add_parser("due", help="snapshots that are due now")
    s.add_argument("--now", help="YYYY-MM-DD HH:MM (testing)")

    s = sub.add_parser("metrics", help="record one snapshot from IG insights")
    s.add_argument("--id", required=True)
    s.add_argument("--age", required=True, choices=list(AGES))
    for m in ("views", "reach", "likes", "comments", "shares", "saves", "follows", "starts"):
        s.add_argument(f"--{m}", type=int)
    s.add_argument("--avg-watch", dest="avg_watch_s", type=float, help="IG avg watch time, seconds")
    s.add_argument("--replace", action="store_true")
    s.add_argument("--now", help="YYYY-MM-DD HH:MM (testing)")

    s = sub.add_parser("readout", help="the statistics")
    s.add_argument("--age", choices=list(AGES))
    s.add_argument("--today", help="YYYY-MM-DD (testing)")

    a = p.parse_args()
    cfg = read_json(a.config, None)
    if cfg is None:
        sys.exit(f"missing config {a.config}")
    {"plan": cmd_plan, "post": cmd_post, "due": cmd_due, "metrics": cmd_metrics, "readout": cmd_readout}[a.cmd](a, cfg)


if __name__ == "__main__":
    main()
