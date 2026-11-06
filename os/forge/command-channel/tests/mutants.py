"""Mutation check: remove each security check one at a time and show the suite fails.

    python -I -B tests/mutants.py --check                 # validate every FIND (no suite runs)
    python -I -B tests/mutants.py --baseline-only         # unmutated suite against a copy
    python -I -B tests/mutants.py                         # baseline + all mutants
    python -I -B tests/mutants.py --ids M03,M42           # some
    python -I -B tests/mutants.py --slice 0:20 --jobs 8 --no-baseline   # a chunk, in parallel

For each mutant: copy src/ to a temp tree, apply ONE exact-once text
replacement (refuse if the FIND text doesn't occur exactly once, so a stale
mutant can't silently pass), run the whole unittest suite against the copy
(CC_SRC), time-boxed per mutant. KILLED = the suite failed. SURVIVED = a check
can be deleted without any test noticing. TIMEOUT is reported on its own and
is NOT counted as killed (a slow box must not inflate the score). Exit 0 only
if every selected mutant is killed (and the baseline, when run, passes).
Each result line is printed as soon as it lands, so a chunk cut short by an
outer time-box keeps everything it finished.
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
CC = HERE.parent
TIMEOUT_S = 240

# (id, file under src/command_channel, FIND, REPLACE, what the mutant removes)
MUTANTS = [
    # ---------------------------------------------------------------- Phase A originals (FINDs refreshed)
    ("M01", "approvals.py",
     "    if not (_same(actual, item.get(\"sha256\")) and _same(actual, sha256)):",
     "    if False:",
     "decide: recomputed hash == stored == submitted"),
    ("M02", "approvals.py",
     "    if mk.get(\"decision\") != \"approve\" or not (_same(actual, mk.get(\"sha256\"))",
     "    if False and not (_same(actual, mk.get(\"sha256\"))",
     "claim: hash compare against the approved hash"),
    ("M03", "approvals.py",
     "    if not c.create_exclusive(_marker(item[\"id\"], \"decided\"), marker):",
     "    if False:",
     "decide: single-use marker"),
    ("M04", "approvals.py",
     "    if not c.create_exclusive(_marker(item[\"id\"], \"claimed\"),",
     "    if False and c.create_exclusive(_marker(item[\"id\"], \"claimed\"),",
     "claim: single-use claim marker"),
    ("M05", "approvals.py",
     "    if approver not in allow:",
     "    if False:",
     "decide: approver allowlist membership"),
    ("M06", "approvals.py",
     "    if not allow:\n        _refuse(f\"approver allowlist",
     "    if False:\n        _refuse(f\"approver allowlist",
     "decide: empty allowlist fails closed"),
    ("M07", "approvals.py",
     "    if not tenant or tenant in {c.norm_guid(t) for t in cfg.get(\"refused_tenant_ids\", [])}:",
     "    if not tenant:",
     "decide: configured refused-tenant list"),
    ("M08", "approvals.py",
     "BUILTIN_REFUSED_TENANTS = frozenset({\"51f07c22-53b7-44df-b97c-a13261d71075\"})",
     "BUILTIN_REFUSED_TENANTS = frozenset()",
     "decide: built-in Seton Hall tenant refusal"),
    ("M09", "approvals.py",
     "    if tenant != want_tenant:",
     "    if False:",
     "decide: tenant must equal the configured tenant"),
    ("M10", "approvals.py",
     "    if c.now_utc() >= c.parse_ts(item[\"expires_at\"]):\n        _refuse(\"approval expired\", **ctx)",
     "    if False:\n        _refuse(\"approval expired\", **ctx)",
     "decide: expiry"),
    ("M11", "approvals.py",
     "    if c.now_utc() >= c.parse_ts(item[\"expires_at\"]):\n        _refuse_exec(",
     "    if False:\n        _refuse_exec(",
     "claim: expiry"),
    ("M12", "approvals.py",
     "    killed, why = lanes.is_killed(lane)\n    if killed:\n        _refuse(",
     "    killed, why = False, \"\"\n    if killed:\n        _refuse(",
     "decide: lane kill check"),
    ("M13", "lanes.py",
     "    if killed:\n        return Check(lane, False, _killed_mode(lane), [why])",
     "    if False:\n        return Check(lane, False, _killed_mode(lane), [why])",
     "lanes.check: kill switch"),
    ("M14", "lanes.py",
     "    except OSError:\n        return None",
     "    except OSError:\n        return False",
     "lanes: unreadable kill state = killed (fail closed)"),
    ("M15", "lanes.py",
     "    if n >= cap:",
     "    if False:",
     "lanes.check: daily cap"),
    ("M16", "lanes.py",
     "    if n > cap:\n        if not enforce:",
     "    if False:\n        if not enforce:",
     "lanes.check: over-cap day trips the lane"),
    ("M17", "lanes.py",
     "        return min(want, AUTOREPLY_HARD_CAP), []",
     "        return want, []",
     "lanes: auto-reply hard ceiling of 10"),
    ("M18", "lanes.py",
     "    return min(ceiling, base), []",
     "    return ceiling, []",
     "lanes: linkedin never above manual baseline"),
    ("M19", "lanes.py",
     "    ramp = first is None or (now - first) < dt.timedelta(days=LINKEDIN_RAMP_DAYS)",
     "    ramp = False",
     "lanes: 30-day ramp at <=5/day"),
    ("M20", "lanes.py",
     "    if not v.ok:\n        return Check(",
     "    if False:\n        return Check(",
     "lanes.check: refuse on a broken ledger chain"),
    ("M21", "lanes.py",
     "        if m.group(1) < trip_day:",
     "        if False:",
     "clear: board decision dated before the trip"),
    ("M22", "lanes.py",
     "        if mtime <= after:",
     "        if False:",
     "clear: board decision written before the trip"),
    ("M23", "lanes.py",
     "        if not confirmed_by_kenneth:",
     "        if False:",
     "clear: auto-reply kill needs Kenneth's confirmation"),
    ("M24", "ledger.py",
     "        if rec.get(\"prev_sha256\") != prev:",
     "        if False:",
     "ledger.verify: chain link"),
    ("M25", "ledger.py",
     "        if rec.get(\"sha256\") != line_sha(rec):",
     "        if False:",
     "ledger.verify: line self-hash"),
    ("M26", "ledger.py",
     "        rec[\"prev_sha256\"] = _last_sha(p)",
     "        rec[\"prev_sha256\"] = GENESIS",
     "ledger.append: link to the previous line"),
    ("M27", "common.py",
     "    if unicodedata.category(ch) in _ESCAPE_CATEGORIES:\n        return True",
     "    if False:\n        return True",
     "render: escape Cc/Cf/Cs/Co/Cn/Z* characters"),
    ("M28", "common.py",
     "    return any(lo <= cp <= hi for lo, hi in _DEFAULT_IGNORABLE)",
     "    return False",
     "render: escape default-ignorable code points"),
    ("M29", "common.py",
     "        elif ch == \"<\" and s.startswith(\"<U+\", i):",
     "        elif False:",
     "render: injective escaping of a literal '<U+'"),
    ("M30", "approvals.py",
     "    _write_item(item)          # durable EXECUTING before any side effect",
     "    pass",
     "claim: durable EXECUTING before the side effect"),
    ("M31", "approvals.py",
     "        ledger.append({**base, \"outcome\": \"CLICKING\", \"note\": step_note})  # INSIDE the lock: counted before it drops",
     "        pass",
     "execute: CLICKING ledger line before the side effect"),
    ("M32", "approvals.py",
     "    if not chk.allowed:",
     "    if False:",
     "claim: the lane gate still runs at execution"),
    ("M33", "approvals.py",
     "        problems = render_problems(env)\n        if problems:",
     "        problems = render_problems(env)\n        if False:",
     "decide: approve refused when the card couldn't show every field"),
    ("M34", "approvals.py",
     "        _ascii_param(\"to\", payload[\"to\"], EMAIL_RE)",
     "        pass",
     "stage: recipient is exactly one plain address"),
    ("M35", "approvals.py",
     "    if unknown:\n        raise InvalidPayload",
     "    if False:\n        raise InvalidPayload",
     "stage: every parameter must be in the schema"),
    ("M36", "approvals.py",
     "        lines += [\"| \" + ln for ln in shown.split(\"\\n\")]",
     "        lines += [ln for ln in shown.split(\"\\n\")]",
     "render: plain-text value lines can't forge a field header"),
    ("M37", "ping.py",
     "    if event[\"kind\"] in UNCONDITIONAL:\n        return {\"action\": PING",
     "    if False:\n        return {\"action\": PING",
     "ping: kill trips and step-up lockouts always ping"),
    ("M38", "ping.py",
     "            if rule[\"action\"] == PING and in_quiet_hours(pol, now) \\",
     "            if False \\",
     "ping: quiet hours"),
    ("M39", "ping.py",
     "            decision = {\"action\": PING, \"rule\": \"evaluator-error\", \"reason\": str(exc)}",
     "            decision = {\"action\": BATCH, \"rule\": \"evaluator-error\", \"reason\": str(exc)}",
     "ping: a broken policy still pings"),
    ("M40", "common.py",
     "        raise StateError(f\"state dir {base} is inside the repo; Class A state must live outside it\")",
     "        pass",
     "state dir: refuse a path inside the repo"),
    ("M41", "approvals.py",
     "                 \"value\": c.escape_hidden(payload[text_field])[0][:MAX_RENDER_FIELD_CHARS]}],",
     "                 \"value\": payload[text_field][:MAX_RENDER_FIELD_CHARS]}],",
     "render: Edit box prefill is escaped too"),

    # ---------------------------------------------------------------- P1-1 step-up (approvals + stepup)
    ("M42", "approvals.py",
     "    if decision in STEPUP_DECISIONS or builtin_refused:",
     "    if False:",
     "P1-1 decide: step-up required for approve/edit and on SHU"),
    ("M43", "approvals.py",
     "    if bound != _step_binding(item[\"id\"], actual).decode(\"ascii\"):",
     "    if False:",
     "P1-1 claim: spent step must be bound to THIS item"),
    ("M43b", "approvals.py",
     "    if bound != _step_binding(item[\"id\"], actual).decode(\"ascii\"):",
     "    if bound.split(\":\")[0] != item[\"id\"]:",
     "fix 3 (11-06): the spent step is bound to the sha256 too, not only the id"),
    ("M43c", "approvals.py",
     "    return f\"{item_id}:{sha256}\".encode(\"ascii\")",
     "    return f\"{item_id}\".encode(\"ascii\")",
     "fix 3 (11-06): decide() writes id AND sha256 into the spent step"),
    ("M43d", "approvals.py",
     "    if str(surface).strip().lower() == \"muse\":",
     "    if False:",
     "option B (11-06): a Muse approval never reaches the core"),
    ("M44", "approvals.py",
     "    if not stepup.evidence_ok(key, \"approval\", fields, mk.get(\"evidence\")):",
     "    if False:",
     "P1-1 claim: approval evidence HMAC verifies under the seed"),
    ("M45", "approvals.py",
     "    if step > last:",
     "    if False:",
     "P1-1 claim: approval step <= the persisted counter"),
    ("M46", "approvals.py",
     "    if dec.get(\"approver\") != f\"aad:{mk.get('approver')}\" or dec.get(\"totp_step\") != step:",
     "    if False:",
     "P1-1 claim: item attribution matches the evidenced marker"),
    ("M47", "approvals.py",
     "    if builtin_refused and c.norm_guid(cfg.get(\"accept_refused_tenant_id\")) != tenant:",
     "    if False:",
     "SHU ruling: Seton Hall needs the explicit override (plus step-up)"),
    ("M48", "approvals.py",
     "_PREFIX = re.compile(r\"^[0-9a-f]{%d,64}$\" % MIN_PREFIX_HEX)",
     "_PREFIX = re.compile(r\"^[0-9a-f]{1,64}$\")",
     "decide_by_prefix: at least 16 hex characters"),
    ("M49", "approvals.py",
     "    if len(hits) != 1:",
     "    if not hits:",
     "decide_by_prefix: exactly one match"),
    ("M50", "approvals.py",
     "            live = c.parse_ts(it.get(\"expires_at\")) > now",
     "            live = True",
     "decide_by_prefix: pending and unexpired only"),
    ("M51", "approvals.py",
     "        if not c.create_exclusive(_step_file(step), _step_binding(item[\"id\"], actual)):",
     "        if False:",
     "P1-1 decide: bind the spent step to the item (single use across items)"),
    ("M52", "stepup.py",
     "        if step <= st[\"last_counter\"]:",
     "        if False:",
     "stepup: single use (strictly above last_counter)"),
    ("M53", "stepup.py",
     "        if st[\"locked_day\"] == eastern_date(now) and st[\"locked_count\"] >= HARD_LOCK_AT:",
     "        if False:",
     "stepup: hard lock after 10 refusals in an ET day"),
    ("M54", "stepup.py",
     "            _save(p, st)                  # spend BEFORE reporting success",
     "            pass",
     "stepup: the spent step is persisted before success"),
    ("M55", "stepup.py",
     "    with _FileLock(p.with_name(p.name + \".lock\")):\n        st = _load(p)",
     "    if True:\n        st = _load(p)",
     "stepup: cross-process lock around read-modify-write"),
    ("M56", "stepup.py",
     "SKEW_STEPS = 1",
     "SKEW_STEPS = 3",
     "stepup: +-1 step skew, same as TotpGate"),
    ("M57", "stepup.py",
     "    body = json.dumps({\"purpose\": purpose, \"v\": 1, **fields}",
     "    body = json.dumps({\"v\": 1, **fields}",
     "stepup: evidence is bound to its purpose"),

    # ---------------------------------------------------------------- P1-2 lock
    ("M59", "approvals.py",
     "    with c.FileLock(exec_lock_path(lane), timeout=60.0):",
     "    if True:",
     "P1-2 execute: claim + CLICKING under the lane-group lock"),
    ("M60", "approvals.py",
     "        ledger.append({**base, \"outcome\": \"CLICKING\", \"note\": step_note})  # INSIDE the lock: counted before it drops\n    note = None",
     "    ledger.append({**base, \"outcome\": \"CLICKING\", \"note\": step_note})\n    note = None",
     "P1-2 execute: CLICKING moved after the lock drops"),

    # ---------------------------------------------------------------- P1-3 brief
    ("M61", "brief.py",
     "        body = s.lines if s.uncapped else s.lines[:SECTION_MAX_LINES]",
     "        body = s.lines[:SECTION_MAX_LINES]",
     "P1-3 SENT AS YOU is exempt from the section cap"),
    ("M62", "brief.py",
     "    start = min(last, now - SENT_MIN_WINDOW)",
     "    start = now - SENT_MIN_WINDOW",
     "P1-3 window starts at the previous brief (missed run)"),
    ("M63", "brief.py",
     "    start = min(last, now - SENT_MIN_WINDOW)",
     "    start = last",
     "P1-3 window is never shorter than 24h"),
    ("M64", "brief.py",
     "            key = ((\"ap\", r[\"approval_id\"]) if r.get(\"approval_id\")",
     "            key = ((\"ap\", i) if r.get(\"approval_id\")",
     "P1-3 one line per approval, not per ledger row"),
    ("M65", "brief.py",
     "        final = finals[-1] if finals else \"UNCONFIRMED? (CLICKING, no outcome recorded)\"",
     "        final = finals[-1] if finals else \"CLICKING\"",
     "P1-3 CLICKING with no outcome is flagged UNCONFIRMED?"),
    ("M66", "approvals.py",
     "            if now - c.parse_ts(it.get(\"claimed_at\")) > STUCK_EXECUTING:",
     "            if False:",
     "P1-3 items stuck executing > 15 min are listed"),
    ("M67", "brief.py",
     "        s.lines.append(f\"{head}: {text}\")",
     "        s.lines.append(clip(f\"{head}: {text}\"))",
     "P1-3 full text in the markdown, not 220 chars"),
    ("M68", "brief.py",
     "        start = now - SENT_FALLBACK_WINDOW",
     "        start = now - SENT_MIN_WINDOW",
     "P1-3 no previous brief: 7-day fallback"),

    # ---------------------------------------------------------------- P2-1 kill from the ledger
    ("M69", "lanes.py",
     "        return _ledger_kill(lane)",
     "        return False, \"\"",
     "P2-1 killed when the ledger says so even with no .kill file"),
    ("M70", "lanes.py",
     "            if stepup.evidence_ok(key, \"kill-clear\",",
     "            if True or stepup.evidence_ok(key, \"kill-clear\",",
     "P2-1 a KILL_CLEAR needs step-up evidence"),
    ("M71", "lanes.py",
     "            if not m or m.group(\"clears\") != last_trip[1].get(\"sha256\"):",
     "            if not m:",
     "P2-1 a KILL_CLEAR clears only the exact trip it names"),
    ("M72", "lanes.py",
     "        step = spend_stepup(step_up, f\"kill-clear {lane}\")",
     "        step = 0",
     "P2-1/Q2 clearing a kill spends a step-up code"),

    # ---------------------------------------------------------------- P2-2 anchors
    ("M73", "ledger.py",
     "    return _check_anchors(v, shas) if anchored else v",
     "    return v",
     "P2-2 verify() checks the off-box anchors"),
    ("M74", "ledger.py",
     "        if want != a[\"head_sha256\"]:",
     "        if False:",
     "P2-2 anchor head must match (rewritten prefix)"),
    ("M75", "lanes.py",
     "        ledger.anchor(now)\n    except Exception as exc:\n        errors.append(f\"anchor: {exc}\")",
     "        pass\n    except Exception as exc:\n        errors.append(f\"anchor: {exc}\")",
     "P2-2 every KILL_TRIP anchors the chain"),
    ("M76", "brief.py",
     "        anchored: Any = ledger.anchor(now)",
     "        anchored: Any = {}",
     "P2-2 every brief build anchors the chain"),

    # ---------------------------------------------------------------- P2-3 enable binding
    ("M78", "lanes.py",
     "    if (lane, live) not in lines:",
     "    if not lines:",
     "P2-3 enable needs cc-enable for THIS lane and THIS build"),
    ("M79", "lanes.py",
     "    if live is None or rec.get(\"manifest_sha256\") != live:",
     "    if live is None:",
     "P2-3 check refuses when the manifest changed since enable"),
    ("M80", "lanes.py",
     "        if actual != parts[0].lower():",
     "        if False:",
     "P2-3 a drifted pinned file breaks the manifest"),
    ("M81", "lanes.py",
     "    if not any(_under(p, d) for d in AUDIT_DIRS):",
     "    if False:",
     "P2-3 the enabling audit lives in an ultron audit folder"),

    # ---------------------------------------------------------------- P2-4 Gate 1 is one gate
    ("M82", "lanes.py",
     "    for ln in group_of(lane):\n        info = ",
     "    for ln in (lane,):\n        info = ",
     "P2-4 a Gate 1 trip kills email AND Teams"),
    ("M83", "lanes.py",
     "    for ln in group:\n        r = _last_trip(ln)",
     "    for ln in (lane,):\n        r = _last_trip(ln)",
     "P2-4 a Gate 1 clear clears email AND Teams"),

    # ---------------------------------------------------------------- P2-5 ratchets
    ("M84", "lanes.py",
     "    if not _under(p, BASELINE_ROOT):",
     "    if False:",
     "P2-5 baseline log must be inside the repo"),
    ("M85", "lanes.py",
     "    return int(statistics.median(active)), \"\"",
     "    return max(active), \"\"",
     "P2-5 baseline is the median per active day"),
    ("M86", "lanes.py",
     "        base = min(base, typed)",
     "        base = typed",
     "P2-5 a typed baseline can only lower the measured one"),
    ("M87", "lanes.py",
     "    if not _under(run, BOARD_RUNS) or not run.is_dir():",
     "    if False:",
     "P2-5 the board run directory must exist"),
    ("M88", "lanes.py",
     "    if not RATIFIED_LINE.search(text):",
     "    if False:",
     "P2-5 the decision must be ratified by Kenneth"),
    ("M89", "lanes.py",
     "        if m and stepup.evidence_ok(",
     "        if m and True or stepup.evidence_ok(",
     "P2-5 a CAP_RAISE needs step-up evidence"),
    ("M90", "lanes.py",
     "    if not ramp:\n        raised = raised_cap(lane)",
     "    if True:\n        raised = raised_cap(lane)",
     "P2-5 a raise takes effect only after the 30-day ramp"),
    ("M91", "lanes.py",
     "    end = c.to_eastern(first or now).date()",
     "    end = c.to_eastern(now).date()",
     "P2-5 baseline window pinned before the first live action"),

    # ---------------------------------------------------------------- P2-6 ping
    ("M93", "ping.py",
     "            return str(ev.get(\"from\", \"\")).strip().lower() in [s.lower() for s in when[\"from_in\"]]",
     "            return True",
     "P2-6 only from_in senders match p0-security"),
    ("M94", "ping.py",
     "            if bid and bid in seen[\"bus_ids\"]:",
     "            if False:",
     "P2-6 a bus id routes once ever"),
    ("M95", "ping.py",
     "            if decision[\"action\"] == PING and dh and last is not None and now - last < _dt.timedelta(hours=dh):",
     "            if False:",
     "P2-6 (from, surface) dedupe per 24h"),
    ("M96", "ping.py",
     "            elif isinstance(per, int) and _sender_count(recent, _sender(event)) >= per:",
     "            elif False:",
     "P2-6 2 pings/hour per sender"),
    ("M97", "ping.py",
     "            if isinstance(cap, int) and len(recent) >= cap:",
     "            if False:",
     "ping: global 6 pings/hour"),
    ("M98", "ping.py",
     "                    and now - sent_at > _dt.timedelta(hours=STALE_ESCALATION_H):",
     "                    and False:",
     "P2-6 replayed (stale) escalations are batched"),
    ("M99", "ping.py",
     "            raise PolicyError(f\"state dir {base} is inside the repo; refusing\")",
     "            pass",
     "P3-4 cc_ping refuses a state dir inside the repo"),
    ("M100", "ping.py",
     "    with _Lock(base / \"outbox.lock\"):",
     "    if True:",
     "P3-2 route() holds the outbox lock"),
    ("M101", "ping.py",
     "                    and rule[\"id\"] not in pol[\"quiet_hours\"][\"breakthrough_rules\"]:",
     "                    and False:",
     "P2-6 only breakthrough rules page in quiet hours"),

    # ---------------------------------------------------------------- P2-7 tenant awareness
    ("M102", "approvals.py",
     "    if tenant_class(tenant_id) == \"owned\":\n        return render_card(item_id)[\"card\"]",
     "    if True:\n        return render_card(item_id)[\"card\"]",
     "P2-7 restricted tenant gets a pointer card"),
    ("M103", "approvals.py",
     "    if not t or t in refused or t != c.norm_guid(cfg.get(\"tenant_id\")):",
     "    if not t or t != c.norm_guid(cfg.get(\"tenant_id\")):",
     "P2-7 a refused tenant is never 'owned'"),
    ("M104", "brief.py",
     "        full = approvals.tenant_class(approvals.load_config().get(\"tenant_id\")) == \"owned\"",
     "        full = True",
     "P2-7 brief card is a skeleton unless the tenant is owned"),
    ("M105", "ping.py",
     "    if restricted or not detail:",
     "    if not detail:",
     "P2-7 no ping headline on a restricted tenant"),
    ("M106", "brief.py",
     "        s.card_lines.append(f\"{head}: {text[:CARD_TEXT_CHARS]}\"",
     "        s.card_lines.append(f\"{head}: {text}\"",
     "P1-3/P2-7 owned card shows 200 chars + a pointer"),

    # ---------------------------------------------------------------- P3
    ("M107", "common.py",
     "        if is_hidden(ch) or unicodedata.category(ch) == \"Me\" or i in runs:",
     "        if is_hidden(ch) or i in runs:",
     "P3-1 enclosing marks (Me) escaped"),
    ("M108", "common.py",
     "            if j - i > MAX_COMBINING_RUN:",
     "            if False:",
     "P3-1 combining-mark runs > 2 escaped"),
    ("M109", "common.py",
     "        if len(scripts) > 1:",
     "        if False:",
     "P3-1 mixed-script warning"),
    ("M110", "common.py",
     "    with FileLock(path.with_name(path.name + \".lock\")):\n        append_line_fsync(path, line)",
     "    if True:\n        append_line_fsync(path, line)",
     "P3-2 decisions/history appends are locked"),
    ("M111", "ledger.py",
     "        if off > MAX_CLOCK_SKEW:",
     "        if False:",
     "P3-3 a caller can't backdate a ledger row"),
    ("M113", "brief.py",
     "            s.manifest_only = True         # a north star is a constant, not a recap",
     "            pass",
     "P3-5 NO RECAP when only the manifest exists"),
    ("M114", "brief.py",
     "    if missing:\n        return \"PARTIAL\", lines",
     "    if False:\n        return \"PARTIAL\", lines",
     "P3-5 PARTIAL when a non-live source is missing"),
    ("M115", "brief.py",
     r'    return s.replace("![", "!\\[").replace("](", "]\\(")',
     "    return s",
     "P3-5 agent lines can't render as images or links"),
    ("M116", "approvals.py",
     r'        if seg and (set(dec) <= {"."} or "/" in dec or "\\" in dec):',
     "        if False:",
     "P3-6 LinkedIn dot segments / encoded slashes refused"),
    ("M117", "approvals.py",
     "    if payload.get(\"as_identity\") not in allow:",
     "    if False:",
     "P3-6 sending identity allowlist at stage"),
    ("M118", "approvals.py",
     "    if _marker(item[\"id\"], \"decided\").exists():",
     "    if False:",
     "P3-6 a decided marker disables Approve on the card"),

    # ---------------------------------------------------------------- five-OS auto-reply context
    ("M120", "autoreply_context.py",
     "        if not isinstance(b, dict) or set(b) != {\"start\", \"end\"}:",
     "        if not isinstance(b, dict) or not {\"start\", \"end\"} <= set(b):",
     "context: busy rows are start/end only (no titles)"),
    ("M121", "autoreply_context.py",
     "        if self._token is not _ASSEMBLER:",
     "        if False:",
     "context: only assemble_narrow() builds a NarrowContext"),
    ("M122", "autoreply_context.py",
     "        return self.kind != CONTEXT_NARROW or bool(self.os_sources)",
     "        return self.kind != CONTEXT_NARROW",
     "taint: any OS source taints"),
    ("M123", "autoreply_context.py",
     "    if reply.stamp.tainted:",
     "    if False:",
     "taint: a tainted reply is DRAFT whatever its class"),
    ("M124", "autoreply_context.py",
     "    if reasons or current != ELIGIBLE:",
     "    if reasons:",
     "gate: OS lookups only move toward DRAFT"),
    ("M125", "autoreply_context.py",
     "    if tuple(x.strip().lower() for x in reply.to) != (sender,):",
     "    if False:",
     "egress: recipient is exactly the inbound sender"),
    ("M126", "autoreply_context.py",
     "    if any(unicodedata.numeric(ch, None) is not None for ch in rest):",
     "    if False:",
     "egress: only dates and times may carry digits"),
    ("M127", "autoreply_context.py",
     "    if _URL.search(n):",
     "    if False:",
     "egress: no URL or domain"),
    ("M128", "autoreply_context.py",
     "    if len(body) > MAX_REPLY_CHARS:",
     "    if False:",
     "egress: <= 600 chars"),
    ("M129", "autoreply_context.py",
     "        if len(nm) >= 3 and re.search(",
     "        if False and re.search(",
     "egress: CRM / client names force DRAFT"),
    ("M130", "autoreply_context.py",
     "        if e <= now or s >= horizon:",
     "        if e <= now:",
     "context: 10-business-day horizon"),
    ("M131", "autoreply_context.py",
     "    if \"<<<UNTRUSTED\" in text or \"<<<END-UNTRUSTED\" in text:",
     "    if False:",
     "fence: inbound can't close the fence"),
    ("M132", "autoreply_context.py",
     "    if not inbound.sender_verified:",
     "    if False:",
     "egress: DMARC-aligned / authenticated sender"),
    ("M133", "autoreply_context.py",
     "    if reply.cc or reply.bcc:",
     "    if False:",
     "egress: no added recipients"),
    ("M134", "autoreply_context.py",
     "    if not isinstance(ctx, NarrowContext) or ctx.stamp.tainted:",
     "    if False:",
     "verdict: context must be the narrow assembler's output"),
    ("M135", "autoreply_context.py",
     "    if cls not in AUTOSEND_CLASSES:",
     "    if False:",
     "verdict: only scheduling/logistics classes"),
    ("M136", "autoreply_context.py",
     "    if _MONEY.search(n):",
     "    if False:",
     "egress: no money"),
    ("M137", "autoreply_context.py",
     "    if reply.thread_id != inbound.thread_id or reply.in_reply_to != inbound.message_id:",
     "    if False:",
     "egress: same thread"),
    ("M138", "autoreply_context.py",
     "    if inbound.channel == \"email\" and inbound.reply_to and inbound.reply_to.strip().lower() != sender:",
     "    if False:",
     "egress: Reply-To absent or equal to From"),
    ("M139", "autoreply_context.py",
     r'    if any(c.is_hidden(ch) and ch not in "\n\t " for ch in body):',
     "    if False:",
     "egress: no hidden or format characters"),
    ("M140", "autoreply_context.py",
     "    if reply.channel != inbound.channel:",
     "    if False:",
     "egress: same channel as the inbound"),
]


# Equivalent mutants: the code they delete is unreachable, so no test can kill
# them. Listed with the reason, skipped by default, runnable with --include-equivalent.
EQUIVALENT = {
    "M20": "since P2-1, is_killed() reads the verified ledger first and returns killed on a broken chain, "
           "so _check() never reaches its own `if not v.ok` refusal (kept as defense in depth)",
}


def run_suite(src: Path) -> tuple[str, float, str]:
    env = dict(os.environ, CC_SRC=str(src), PYTHONIOENCODING="utf-8")
    t = time.monotonic()
    try:
        p = subprocess.run([sys.executable, "-I", "-B", "-m", "unittest", "discover", "-s", str(HERE)],
                           env=env, capture_output=True, text=True, encoding="utf-8", errors="replace",
                           timeout=TIMEOUT_S, cwd=str(CC))
        tail = (p.stderr or "").strip().splitlines()[-1:] or [""]
        return ("PASS" if p.returncode == 0 else "FAIL"), time.monotonic() - t, tail[0]
    except subprocess.TimeoutExpired:
        return "TIMEOUT", time.monotonic() - t, f"TIMEOUT after {TIMEOUT_S}s (not counted as killed)"


def check_finds(selected) -> list[str]:
    bad = []
    for mid, fname, find, _rep, what in selected:
        f = CC / "src" / "command_channel" / fname
        n = f.read_text(encoding="utf-8").count(find)
        if n != 1:
            bad.append(f"{mid}  BROKEN MUTANT: FIND occurs {n} times in {fname} ({what})")
    return bad


def run_one(tmp: Path, m) -> tuple[str, str]:
    mid, fname, find, rep, what = m
    work = tmp / f"m-{mid}" / "os" / "forge" / "command-channel" / "src"
    shutil.copytree(CC / "src", work)
    f = work / "command_channel" / fname
    text = f.read_text(encoding="utf-8")
    if text.count(find) != 1:
        return "BROKEN", f"{mid}  BROKEN MUTANT: FIND occurs {text.count(find)} times in {fname} ({what})"
    f.write_text(text.replace(find, rep, 1), encoding="utf-8", newline="\n")
    status, secs, tail = run_suite(work)
    shutil.rmtree(tmp / f"m-{mid}", ignore_errors=True)
    label = {"FAIL": "KILLED  ", "PASS": "SURVIVED", "TIMEOUT": "TIMEOUT "}[status]
    return {"FAIL": "KILLED", "PASS": "SURVIVED", "TIMEOUT": "TIMEOUT"}[status], \
        f"{mid}  {label} {secs:5.1f}s  {what}  [{tail}]"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", help="one mutant id")
    ap.add_argument("--ids", help="comma-separated mutant ids")
    ap.add_argument("--slice", help="START:END over the mutant list (python slice)")
    ap.add_argument("--jobs", type=int, default=1)
    ap.add_argument("--check", action="store_true", help="validate every FIND; run nothing")
    ap.add_argument("--no-baseline", action="store_true")
    ap.add_argument("--baseline-only", action="store_true")
    ap.add_argument("--include-equivalent", action="store_true")
    a = ap.parse_args(argv)

    ids = {x.strip() for x in (a.ids or "").split(",") if x.strip()} | ({a.only} if a.only else set())
    selected = [m for m in MUTANTS if not ids or m[0] in ids]
    if not a.include_equivalent and not a.check:
        for mid in sorted({m[0] for m in selected} & set(EQUIVALENT)):
            print(f"{mid}  EQUIVALENT (skipped): {EQUIVALENT[mid]}")
        selected = [m for m in selected if m[0] not in EQUIVALENT]
    if a.slice:
        s, e = (int(x) if x else None for x in a.slice.split(":"))
        selected = selected[s:e]
    dup = {m[0] for m in MUTANTS if [x[0] for x in MUTANTS].count(m[0]) > 1}
    if dup:
        print(f"duplicate mutant ids: {sorted(dup)}")
        return 2

    if a.check:
        bad = check_finds(selected)
        for b in bad:
            print(b)
        print(f"{len(selected) - len(bad)}/{len(selected)} mutants apply exactly once")
        return 0 if not bad else 1

    tmp = Path(tempfile.mkdtemp(prefix="cc-mut-"))
    try:
        if not a.no_baseline:
            base = tmp / "base" / "os" / "forge" / "command-channel" / "src"
            shutil.copytree(CC / "src", base)
            status, secs, tail = run_suite(base)
            print(f"BASELINE  {status} {secs:5.1f}s  {tail}", flush=True)
            if status != "PASS":
                print("baseline suite fails; mutants are meaningless")
                return 2
            if a.baseline_only:
                return 0
        counts = {"KILLED": 0, "SURVIVED": 0, "TIMEOUT": 0, "BROKEN": 0}
        with cf.ThreadPoolExecutor(max_workers=max(1, a.jobs)) as ex:
            futs = [ex.submit(run_one, tmp, m) for m in selected]
            for fut in cf.as_completed(futs):
                kind, line = fut.result()
                counts[kind] += 1
                print(line, flush=True)
        print(f"\n{counts['KILLED']} killed, {counts['SURVIVED']} survived, {counts['TIMEOUT']} timeout, "
              f"{counts['BROKEN']} broken (of {len(selected)})", flush=True)
        return 0 if counts["KILLED"] == len(selected) else 1
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    raise SystemExit(main())
