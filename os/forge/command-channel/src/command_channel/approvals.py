"""Hash-bound approval queue. The thing that gates every send lane.

Contract (vision 2026-08-02 HITL trust contract + decisions/2026-10-21-send-authority-override.md):
  1. Rendered bytes == queued bytes == consumed bytes. One source: the canonical
     envelope bytes stored at stage time. render, decide and claim all decode
     those same bytes; nothing is re-derived from a summary.
  2. The approval covers EVERY parameter the executor acts on: lane, verb
     (action_type), recipient / target URL, sending identity, subject, text.
     Unknown fields are refused at stage time. Parameters are strict ASCII
     value types; untrusted text may be payload (body/text), never parameter.
  3. No model in this module or in the executor that consumes the claim.

Approval hash = sha256 of canonical_bytes({"v":1,"lane","action_type","payload"}):
JSON, sorted keys, separators (",", ":"), UTF-8, ensure_ascii False, no Unicode
normalization. Invisible / bidi / format characters are KEPT in the bytes and
SHOWN escaped (<U+202E>) in every render, so the card cannot hide a byte the
hash covers.

WHO approved (ultron P1-1). The hash binds WHAT; the step-up binds WHO, as far
as one Windows account allows. decide() takes `step_up`, a 6-digit TOTP code,
and verifies it in-module on the counter shared with the Teams unlock
(stepup.py). Required for approve and edit on every surface, and for every
decision on the Seton Hall tenant. A fresh code is needed even inside an open
Teams unlock window: the window's code is already spent. The consumed step is
written into the .decided marker with an HMAC under the seed, and _claim()
refuses unless that evidence verifies, the step is <= the persisted counter,
and the step's single-use file names this item. A hand-written item + marker
now needs the seed. Ceiling: code running as Kenneth that reads the seed can
still forge; principal separation (a service account owning state, seed and
executors) is the M fix before day 30.

decide() also refuses unless: approver in the lane's allowlist (fail closed when
empty), tenant is the configured one and not refused, recomputed hash ==
stored == submitted, not expired, not already decided (O_EXCL marker), lane not
killed, and (for approve) the card rendered every field in full. Edit never
approves: it stages a NEW item with a new hash that needs its own tap.

execute() is the ONLY door to a side effect (ultron P1-2). Under one lane-group
lock it runs _claim() (which re-runs lanes.check()) and appends the CLICKING
ledger line, so the cap check and the row it counts can't interleave with
another executor. The slow side effect runs after the lock drops; CLICKING
already counts. Phase B's policy-approved auto-send path goes through
execute() too, never a second door.
"""
from __future__ import annotations

import base64
import datetime as dt
import hmac
import json
import re
import secrets
import urllib.parse
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Optional

from . import common as c
from . import lanes
from . import ledger
from . import stepup

ENVELOPE_VERSION = 1
MAX_TTL = dt.timedelta(days=7)
MAX_FIELD_CHARS = 20000            # stage refuses beyond this outright
MAX_RENDER_FIELD_CHARS = 4000      # a field longer than this (escaped) can't be shown in full
MAX_CARD_BYTES = 26000             # Teams caps a card payload at ~28 KB; leave headroom
DECISIONS = ("approve", "skip", "edit")
STEPUP_DECISIONS = ("approve", "edit")
MIN_PREFIX_HEX = 16                # 64 bits: out of reach of grinding a colliding payload (ultron P10)
# Surfaces that authenticate the approver before calling decide(). There is no
# CLI surface on purpose: a shell on this box can't prove it is Kenneth, and every
# agent has a shell.
SURFACES = ("teams", "cockpit")

# Same GUID as os/forge/teams-front-door/src/teams_channel.py REFUSED_TENANT_IDS
# (the Seton Hall tenant). Config may add to this set; it can never remove from
# it, and it can never remove the step-up requirement that lets a decision
# through on it.
BUILTIN_REFUSED_TENANTS = frozenset({"51f07c22-53b7-44df-b97c-a13261d71075"})

ACTION_TYPES = {
    "email.reply": "autoreply-email",
    "teams.reply": "autoreply-teams",
    "linkedin.connect": "linkedin-exec",
    "linkedin.message": "linkedin-exec",
    "linkedin.comment": "linkedin-exec",
}

# Per channel: required fields, optional fields, and the display order.
SCHEMAS = {
    "email": (("channel", "to", "as_identity", "subject", "body"), ("in_reply_to",)),
    "teams": (("channel", "conversation_id", "as_identity", "body"), ("reply_to_id",)),
    "linkedin": (("channel", "action", "target_url", "as_identity", "text"), ()),
}
TEXT_FIELDS = {"email": "body", "teams": "body", "linkedin": "text"}
RECIPIENT_FIELDS = {"email": "to", "teams": "conversation_id", "linkedin": "target_url"}

EMAIL_RE = re.compile(r"^[A-Za-z0-9._%+-]{1,64}@[A-Za-z0-9-]{1,63}(\.[A-Za-z0-9-]{1,63})*\.[A-Za-z]{2,24}$")
TEAMS_ID_RE = re.compile(r"^[A-Za-z0-9:@._;=-]{1,256}$")
IDENTITY_RE = re.compile(r"^[A-Za-z0-9._@+:-]{1,128}$")
MSGID_RE = re.compile(r"^[\x21-\x7e]{1,512}$")
LINKEDIN_HOSTS = ("www.linkedin.com", "linkedin.com")
LINKEDIN_PATH_RE = re.compile(r"^/(in|company|posts|feed/update)/[A-Za-z0-9%_.:-]+/?$")
_ID_RE = re.compile(r"^ap-[0-9]{14}-[0-9a-f]{12}$")
STUCK_EXECUTING = dt.timedelta(minutes=15)


class Refused(Exception):
    """A gate said no. The reason is recorded before this is raised."""


class InvalidPayload(Exception):
    pass


# ------------------------------------------------------------------ paths/config


def _items() -> Path:
    return c.sub("approvals") / "items"


def _item_path(item_id: str) -> Path:
    if not isinstance(item_id, str) or not _ID_RE.match(item_id):
        raise Refused(f"malformed approval id {item_id!r}")
    return _items() / f"{item_id}.json"


def _marker(item_id: str, kind: str) -> Path:
    return _items() / f"{item_id}.{kind}"


def _step_file(step: int) -> Path:
    return c.sub("approvals") / "steps" / f"{int(step)}.step"


def _step_binding(item_id: str, sha256: str) -> bytes:
    """What a spent step file holds: the item id AND the sha256 of the bytes approved."""
    return f"{item_id}:{sha256}".encode("ascii")


def load_config() -> dict:
    p = c.state_dir() / "config.json"
    if not p.exists():
        return {}
    return json.loads(p.read_text(encoding="utf-8-sig"))


def tenant_class(tenant_id: Any, cfg: Optional[dict] = None) -> str:
    """'owned' only for the configured tenant when it is neither built-in nor
    config refused. Everything else (Seton Hall even with its override, unknown,
    missing) is 'restricted': pointer cards and skeleton briefs only (ultron P2-7)."""
    cfg = load_config() if cfg is None else cfg
    t = c.norm_guid(tenant_id)
    refused = BUILTIN_REFUSED_TENANTS | {c.norm_guid(x) for x in cfg.get("refused_tenant_ids", [])}
    if not t or t in refused or t != c.norm_guid(cfg.get("tenant_id")):
        return "restricted"
    return "owned"


# ------------------------------------------------------------------ validation


def _ascii_param(name: str, v: Any, rx: re.Pattern) -> None:
    if not isinstance(v, str) or not rx.match(v):
        raise InvalidPayload(f"{name} must match {rx.pattern}")


def validate(lane: str, action_type: str, payload: Any) -> None:
    """Complete mediation. Runs at stage AND again at claim."""
    if action_type not in ACTION_TYPES:
        raise InvalidPayload(f"action_type {action_type!r} not in {sorted(ACTION_TYPES)}")
    if ACTION_TYPES[action_type] != lane:
        raise InvalidPayload(f"action_type {action_type} belongs to lane {ACTION_TYPES[action_type]}, not {lane}")
    if not isinstance(payload, dict):
        raise InvalidPayload("payload must be an object")
    channel = c.LANE_CHANNEL[lane]
    if payload.get("channel") != channel:
        raise InvalidPayload(f"payload.channel must be {channel!r} for lane {lane}")
    required, optional = SCHEMAS[channel]
    missing = [k for k in required if k not in payload]
    unknown = [k for k in payload if k not in required and k not in optional]
    if missing:
        raise InvalidPayload(f"missing fields: {missing}")
    if unknown:
        raise InvalidPayload(f"unknown fields (every parameter must be in the schema): {unknown}")
    for k, v in payload.items():
        if not isinstance(v, str):
            raise InvalidPayload(f"{k} must be a string")
        if len(v) > MAX_FIELD_CHARS:
            raise InvalidPayload(f"{k} is {len(v)} chars; the hard limit is {MAX_FIELD_CHARS}")
    if channel == "email":
        _ascii_param("to", payload["to"], EMAIL_RE)
        _ascii_param("as_identity", payload["as_identity"], EMAIL_RE)
        subj = payload["subject"]
        if any(ch in subj for ch in "\r\n") or not subj.strip():
            raise InvalidPayload("subject must be one non-empty line")
        if "in_reply_to" in payload:
            _ascii_param("in_reply_to", payload["in_reply_to"], MSGID_RE)
    elif channel == "teams":
        _ascii_param("conversation_id", payload["conversation_id"], TEAMS_ID_RE)
        _ascii_param("as_identity", payload["as_identity"], IDENTITY_RE)
        if "reply_to_id" in payload:
            _ascii_param("reply_to_id", payload["reply_to_id"], TEAMS_ID_RE)
    else:
        kind = action_type.split(".", 1)[1]
        if payload["action"] != kind:
            raise InvalidPayload(f"payload.action must be {kind!r} for {action_type}")
        _ascii_param("as_identity", payload["as_identity"], IDENTITY_RE)
        _validate_linkedin_url(payload["target_url"])
    text = payload[TEXT_FIELDS[channel]]
    if not text.strip():
        raise InvalidPayload("outbound text is empty")


def _validate_linkedin_url(u: str) -> None:
    if not isinstance(u, str) or not u.isascii() or any(ord(ch) < 0x21 or ord(ch) == 0x7F for ch in u):
        raise InvalidPayload("target_url must be printable ASCII with no spaces")
    p = urllib.parse.urlsplit(u)
    if p.scheme != "https":
        raise InvalidPayload("target_url must be https")
    if p.username or p.password or p.port is not None:
        raise InvalidPayload("target_url must not carry credentials or a port")
    if (p.hostname or "") not in LINKEDIN_HOSTS or p.netloc not in LINKEDIN_HOSTS:
        raise InvalidPayload(f"target_url host must be one of {LINKEDIN_HOSTS}")
    if p.query or p.fragment:
        raise InvalidPayload("target_url must not carry a query or fragment")
    if not LINKEDIN_PATH_RE.match(p.path):
        raise InvalidPayload("target_url path must be /in/, /company/, /posts/ or /feed/update/<id>")
    for seg in p.path.split("/"):
        dec = urllib.parse.unquote(seg)
        if seg and (set(dec) <= {"."} or "/" in dec or "\\" in dec):
            raise InvalidPayload("target_url path segments must not be dot segments or encode a slash")


def _check_identity(lane: str, payload: dict, cfg: dict) -> None:
    """Stage-time allowlist of sending identities per lane, in <state>/config.json
    "identities" (ultron P3-6 / Q8). Missing list = refuse."""
    allow = {str(x) for x in ((cfg.get("identities") or {}).get(lane) or []) if str(x).strip()}
    if not allow:
        raise InvalidPayload(f"no sending identities configured for {lane} (config.json identities); refusing")
    if payload.get("as_identity") not in allow:
        raise InvalidPayload(f"as_identity is not an allowed sending identity for {lane}")


def envelope(lane: str, action_type: str, payload: dict) -> dict:
    return {"v": ENVELOPE_VERSION, "lane": lane, "action_type": action_type, "payload": payload}


# ------------------------------------------------------------------ item io


def _read_item(item_id: str) -> dict:
    p = _item_path(item_id)
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise Refused(f"no such approval {item_id}") from None
    except Exception as exc:
        raise Refused(f"approval {item_id} unreadable: {exc}") from None


def _write_item(item: dict) -> None:
    c.atomic_write_json(_item_path(item["id"]), item)


def _stored_bytes(item: dict) -> bytes:
    try:
        return base64.b64decode(item["envelope_b64"], validate=True)
    except Exception:
        raise Refused("stored envelope bytes are not valid base64") from None


def _decode_envelope(raw: bytes) -> dict:
    try:
        env = json.loads(raw.decode("utf-8"))
    except Exception as exc:
        raise Refused(f"stored envelope is not JSON: {exc}") from None
    if c.canonical_bytes(env) != raw:
        raise Refused("stored envelope is not in canonical form (duplicate keys or edited bytes)")
    return env


def _same(a: Any, b: Any) -> bool:
    return isinstance(a, str) and isinstance(b, str) and len(a) == 64 and hmac.compare_digest(a, b)


# ------------------------------------------------------------------ stage


def stage(lane: str, action_type: str, payload: dict, origin_agent: str,
          expires_at: Any) -> dict:
    """Queue one outbound action for a human tap. Returns {id, sha256, ...}."""
    if lane not in c.LANES:
        raise InvalidPayload(f"unknown lane {lane!r}")
    if not c.is_slug(origin_agent):
        raise InvalidPayload("origin_agent must be a slug")
    validate(lane, action_type, payload)
    _check_identity(lane, payload, load_config())
    now = c.now_utc()
    exp = expires_at if isinstance(expires_at, dt.datetime) else c.parse_ts(expires_at)
    if exp.tzinfo is None:
        raise InvalidPayload("expires_at needs a zone")
    if exp <= now:
        raise InvalidPayload("expires_at is in the past")
    if exp - now > MAX_TTL:
        raise InvalidPayload(f"expires_at is more than {MAX_TTL.days} days out")
    try:
        raw = c.canonical_bytes(envelope(lane, action_type, payload))
    except (UnicodeEncodeError, ValueError) as exc:
        raise InvalidPayload(f"payload cannot be encoded canonically (lone surrogate?): {exc}") from None
    sha = c.sha256_hex(raw)
    item_id = f"ap-{now.strftime('%Y%m%d%H%M%S')}-{secrets.token_hex(6)}"
    problems = render_problems(json.loads(raw.decode("utf-8")))
    item = {"id": item_id, "lane": lane, "action_type": action_type, "origin_agent": origin_agent,
            "created_at": c.iso(now), "expires_at": c.iso(exp), "sha256": sha,
            "envelope_b64": base64.b64encode(raw).decode("ascii"), "status": "pending",
            "renderable": not problems, "render_problems": problems}
    _write_item(item)
    return {"id": item_id, "sha256": sha, "lane": lane, "renderable": not problems,
            "render_problems": problems}


# ------------------------------------------------------------------ render


def _field_order(payload: dict) -> list[str]:
    required, optional = SCHEMAS[payload["channel"]]
    return [k for k in required if k in payload] + [k for k in optional if k in payload]


def render_problems(env: dict) -> list[str]:
    problems = []
    for k in _field_order(env["payload"]):
        shown, _ = c.escape_hidden(env["payload"][k])
        if len(shown) > MAX_RENDER_FIELD_CHARS:
            problems.append(f"field '{k}' is {len(shown)} characters as rendered; the card shows at most "
                            f"{MAX_RENDER_FIELD_CHARS}, so it cannot be shown in full and cannot be approved")
    return problems


def _load(item_id: str) -> tuple[dict, bytes, dict]:
    item = _read_item(item_id)
    raw = _stored_bytes(item)
    env = _decode_envelope(raw)
    return item, raw, env


def render_card(item_id: str) -> dict:
    """ON-BOX / owned-tenant render. -> {"card": AdaptiveCard 1.5 dict, "text":
    plain-text render, "approvable": bool, "problems": [...]}. Every outbound
    field is shown verbatim with hidden characters escaped. Payload text goes in
    RichTextBlock TextRuns (not markdown-parsed), never in a markdown TextBlock.
    Never send this to a restricted tenant: use teams_card()."""
    item, raw, env = _load(item_id)
    sha = c.sha256_hex(raw)
    payload = env["payload"]
    problems = render_problems(env)
    if sha != item.get("sha256"):
        problems.append("stored bytes do not hash to the recorded sha256")
    if _marker(item["id"], "decided").exists():
        # ultron P3-6: a crash between the marker and the item write must not
        # leave a card that still looks approvable.
        problems.append("a decision is already recorded for this item")
    approvable = not problems and item.get("status") == "pending"
    escapes_total = 0
    rendered: list[tuple[str, str, int, bool]] = []
    mixed: list[str] = []
    for k in _field_order(payload):
        shown, n = c.escape_hidden(payload[k])
        escapes_total += n
        mixed += c.mixed_script_tokens(payload[k])
        truncated = len(shown) > MAX_RENDER_FIELD_CHARS
        if truncated:
            shown = shown[:MAX_RENDER_FIELD_CHARS]
        rendered.append((k, shown, n, truncated))

    exp_et = c.to_eastern(c.parse_ts(item["expires_at"])).strftime("%Y-%m-%d %H:%M ET")
    facts = [("Lane", env["lane"]), ("Action", env["action_type"]), ("Approval id", item["id"]),
             ("From agent (self-reported)", item["origin_agent"]), ("Expires", exp_et),
             ("Status", item.get("status", "?")), ("sha256", sha)]
    body: list[dict] = [
        {"type": "TextBlock", "text": f"Approve {env['action_type']} as you?", "weight": "Bolder",
         "size": "Medium", "wrap": True},
        {"type": "FactSet", "facts": [{"title": t, "value": v} for t, v in facts]},
    ]
    if escapes_total:
        body.append({"type": "TextBlock", "wrap": True, "color": "Warning",
                     "text": f"{escapes_total} hidden or special character(s) are shown as <U+XXXX>. "
                             f"They are in the bytes you are approving."})
    mixed_note = ""
    if mixed:
        mixed_note = (f"{len(mixed)} word(s) mix alphabets (possible look-alike letters): "
                      + ", ".join(mixed[:5]))
        body.append({"type": "RichTextBlock", "inlines": [{"type": "TextRun", "text": mixed_note,
                                                           "color": "Warning"}]})
    for k, shown, n, truncated in rendered:
        body.append({"type": "TextBlock", "text": k.upper().replace("_", " "), "weight": "Bolder",
                     "spacing": "Medium", "wrap": True})
        runs = [{"type": "TextRun", "text": shown, "fontType": "Monospace"}]
        if truncated:
            runs.append({"type": "TextRun", "text": "\n[TRUNCATED: not shown in full]", "color": "Attention"})
        body.append({"type": "RichTextBlock", "inlines": runs})
    for p in problems:
        body.append({"type": "TextBlock", "text": f"Approve is disabled: {p}", "color": "Attention",
                     "wrap": True})

    data = lambda d: {"id": item["id"], "sha256": sha, "decision": d}  # noqa: E731
    text_field = TEXT_FIELDS[payload["channel"]]
    approve: dict[str, Any] = {"type": "Action.Submit", "title": "Approve", "style": "positive"}
    if approvable:
        approve["data"] = data("approve")
    else:
        approve["isEnabled"] = False
        approve["title"] = "Approve (disabled)"
        approve["data"] = {"id": item["id"], "decision": "none"}
    edit = {"type": "Action.ShowCard", "title": "Edit",
            "card": {"type": "AdaptiveCard", "version": "1.5", "body": [
                {"type": "TextBlock", "wrap": True,
                 "text": "Editing stages a NEW item with its own card. Nothing is sent from here."},
                # Prefilled with the ESCAPED text: what the edit box shows is what
                # gets submitted, so no hidden character rides along unseen.
                {"type": "Input.Text", "id": "edited_text", "isMultiline": True,
                 "maxLength": MAX_RENDER_FIELD_CHARS,
                 "value": c.escape_hidden(payload[text_field])[0][:MAX_RENDER_FIELD_CHARS]}],
                "actions": [{"type": "Action.Submit", "title": "Stage edited version", "data": data("edit")}]}}
    card = {"type": "AdaptiveCard", "$schema": "http://adaptivecards.io/schemas/adaptive-card.json",
            "version": "1.5", "body": body,
            "actions": [approve, {"type": "Action.Submit", "title": "Skip", "data": data("skip")}, edit]}
    if len(c.canonical_bytes(card)) > MAX_CARD_BYTES:
        problems.append(f"card is larger than {MAX_CARD_BYTES} bytes; Teams may not render it whole")
        approve.pop("data", None)
        approve.update({"isEnabled": False, "title": "Approve (disabled)",
                        "data": {"id": item["id"], "decision": "none"}})
        body.append({"type": "TextBlock", "text": f"Approve is disabled: {problems[-1]}",
                     "color": "Attention", "wrap": True})
        approvable = False

    lines = [f"APPROVAL {item['id']}  ({'approvable' if approvable else 'NOT approvable'})"]
    lines += [f"{t}: {v}" for t, v in facts]
    if escapes_total:
        lines.append(f"NOTE: {escapes_total} hidden/special character(s) shown as <U+XXXX>; they are in the bytes.")
    if mixed_note:
        lines.append(f"WARNING: {mixed_note}")
    for k, shown, n, truncated in rendered:
        lines.append(f"[{k}]")
        # Every value line is prefixed so a value can never imitate a field header.
        lines += ["| " + ln for ln in shown.split("\n")]
        if truncated:
            lines.append("[TRUNCATED: not shown in full]")
    for p in problems:
        lines.append(f"APPROVE DISABLED: {p}")
    return {"card": card, "text": "\n".join(lines), "approvable": approvable, "problems": problems}


def teams_card(item_id: str, tenant_id: Any) -> dict:
    """What may go to Teams for this item. Owned tenant: the full card. Any
    restricted tenant (Seton Hall today): a POINTER only. Lane, action type,
    item id, expiry; no text, no recipient, no hash (ultron P2-7). Kenneth reads
    the exact bytes on the tailnet cockpit and replies `approve <hash16> <code>`,
    so the approval binds to the render he actually read."""
    if tenant_class(tenant_id) == "owned":
        return render_card(item_id)["card"]
    item = _read_item(item_id)
    try:
        exp = c.to_eastern(c.parse_ts(item.get("expires_at"))).strftime("%a %H:%M ET")
    except Exception:
        exp = "unknown"
    lane = item.get("lane") if item.get("lane") in c.LANES else "unknown"
    action = item.get("action_type") if item.get("action_type") in ACTION_TYPES else "unknown"
    return {"type": "AdaptiveCard", "$schema": "http://adaptivecards.io/schemas/adaptive-card.json",
            "version": "1.5", "body": [
                {"type": "TextBlock", "weight": "Bolder", "wrap": True, "text": "Approval waiting"},
                {"type": "FactSet", "facts": [{"title": "Lane", "value": lane},
                                              {"title": "Action", "value": action},
                                              {"title": "Item", "value": item["id"]},
                                              {"title": "Expires", "value": exp}]},
                {"type": "TextBlock", "wrap": True, "isSubtle": True,
                 "text": "Read the exact text on the cockpit (tailnet). To approve, reply here with "
                         "approve <first 16 of the hash> <fresh 6-digit code>."}]}


# ------------------------------------------------------------------ decide


def _log_decision(rec: dict) -> None:
    rec = {"ts_utc": c.iso(c.now_utc()), **rec}
    c.append_line_locked(c.sub("approvals") / "decisions.jsonl", json.dumps(rec, ensure_ascii=False, sort_keys=True))


def _refuse(reason: str, **ctx: Any) -> None:
    _log_decision({"result": "REFUSED", "reason": reason, **ctx})
    raise Refused(reason)


def _evidence_fields(item_id: str, sha: str, decision: str, approver: str, tenant: str, step: int) -> dict:
    return {"id": item_id, "sha256": sha, "decision": decision, "approver": approver, "tenant": tenant,
            "totp_step": step}


def decide(item_id: str, sha256: str, decision: str, approver_id: str, tenant_id: str,
           surface: str, edited_text: Optional[str] = None, step_up: Optional[str] = None) -> dict:
    ctx = {"id": str(item_id)[:80], "decision": str(decision)[:16], "approver": str(approver_id)[:80],
           "tenant": str(tenant_id)[:80], "surface": str(surface)[:16], "submitted_sha256": str(sha256)[:64]}
    try:
        item, raw, env = _load(item_id)
    except Refused as exc:
        _refuse(str(exc), **ctx)
    lane = item.get("lane")
    if decision not in DECISIONS:
        _refuse(f"decision must be one of {DECISIONS}", **ctx)
    if surface not in SURFACES:
        _refuse(f"surface must be one of {SURFACES}", **ctx)

    cfg = load_config()
    tenant = c.norm_guid(tenant_id)
    if not tenant or tenant in {c.norm_guid(t) for t in cfg.get("refused_tenant_ids", [])}:
        _refuse("tenant is refused (configured refused list)", **ctx)
    builtin_refused = tenant in BUILTIN_REFUSED_TENANTS
    if builtin_refused and c.norm_guid(cfg.get("accept_refused_tenant_id")) != tenant:
        _refuse("tenant is refused (Seton Hall); accepted only with accept_refused_tenant_id set to it "
                "AND a verified step-up", **ctx)
    want_tenant = c.norm_guid(cfg.get("tenant_id"))
    if not want_tenant:
        _refuse("no tenant_id configured; approvals fail closed", **ctx)
    if tenant != want_tenant:
        _refuse("tenant does not match the configured tenant", **ctx)

    allow = {c.norm_guid(a) for a in (cfg.get("approvers") or {}).get(lane, []) if c.norm_guid(a)}
    if not allow:
        _refuse(f"approver allowlist for {lane} is empty; approvals fail closed", **ctx)
    approver = c.norm_guid(approver_id)
    if approver not in allow:
        _refuse("approver is not on this lane's allowlist", **ctx)

    actual = c.sha256_hex(raw)
    if not (_same(actual, item.get("sha256")) and _same(actual, sha256)):
        _refuse("hash mismatch: the bytes on file are not the bytes on the card that was tapped", **ctx)

    if c.now_utc() >= c.parse_ts(item["expires_at"]):
        _refuse("approval expired", **ctx)
    if item.get("status") != "pending":
        _refuse(f"already decided (status {item.get('status')})", **ctx)

    killed, why = lanes.is_killed(lane)
    if killed:
        _refuse(f"lane {lane} is killed: {why}", **ctx)

    if decision == "approve":
        problems = render_problems(env)
        if problems:
            _refuse("card could not show every field in full; approve is disabled: " + problems[0], **ctx)
    new_item = None
    if decision == "edit":
        if not isinstance(edited_text, str) or not edited_text.strip():
            _refuse("edit needs the edited text", **ctx)
        payload = dict(env["payload"])
        payload[TEXT_FIELDS[payload["channel"]]] = edited_text
        try:
            validate(lane, env["action_type"], payload)
        except InvalidPayload as exc:
            _refuse(f"edited payload invalid: {exc}", **ctx)

    # Step-up LAST among the checks, so a code is never spent on a request that
    # would be refused anyway. Refusals here count toward the shared Locked tally.
    step: Optional[int] = None
    if decision in STEPUP_DECISIONS or builtin_refused:
        # The spend names the item's sha256, and the spent step is bound to id AND sha256
        # (decision 2026-11-06 condition 2, ultron): claim refuses if either moved.
        try:
            step = lanes.spend_stepup(step_up, f"decide {decision} {actual[:16]}")
        except stepup.StepUpRefused as exc:
            _refuse(f"step-up refused ({exc.outcome}): {exc}", **ctx)
        if not c.create_exclusive(_step_file(step), _step_binding(item["id"], actual)):
            _refuse("step-up step already bound to another decision", **ctx)
    mac = None
    if step is not None:
        mac = stepup.evidence(stepup.load_key(), "approval",
                              _evidence_fields(item["id"], actual, decision, approver, tenant, step))
    marker = json.dumps({"decision": decision, "sha256": actual, "approver": approver, "tenant": tenant,
                         "totp_step": step, "evidence": mac, "ts_utc": c.iso(c.now_utc())}).encode("utf-8")
    if not c.create_exclusive(_marker(item["id"], "decided"), marker):
        _refuse("already decided (single-use marker exists)", **ctx)

    if decision == "edit":
        new_item = stage(lane, env["action_type"], payload, "kenneth-edit", item["expires_at"])
    status = {"approve": "approved", "skip": "skipped", "edit": "edited"}[decision]
    item["status"] = status
    item["decision"] = {"decision": decision, "sha256": actual, "approver": f"aad:{approver}",
                        "tenant": tenant, "surface": surface, "totp_step": step, "ts_utc": c.iso(c.now_utc())}
    if new_item:
        item["superseded_by"] = new_item["id"]
    _write_item(item)
    _log_decision({"result": status.upper(), **ctx, "totp_step": step, "superseded_by": item.get("superseded_by")})
    return {"id": item["id"], "status": status, "sha256": actual, "totp_step": step,
            **({"new_item": new_item} if new_item else {})}


_PREFIX = re.compile(r"^[0-9a-f]{%d,64}$" % MIN_PREFIX_HEX)


def decide_by_prefix(prefix: str, decision: str, approver_id: str, tenant_id: str, surface: str,
                     step_up: Optional[str] = None, edited_text: Optional[str] = None) -> dict:
    """The typed-reply path (`approve <hash16> <code>`). The prefix is at least 16
    hex chars (64 bits) and must match exactly ONE pending, unexpired item;
    then decide() runs the full-hash compare against the bytes on file."""
    p = str(prefix or "").strip().lower()
    ctx = {"id": f"prefix:{p[:64]}", "decision": str(decision)[:16], "approver": str(approver_id)[:80],
           "tenant": str(tenant_id)[:80], "surface": str(surface)[:16], "submitted_sha256": p[:64]}
    if str(surface).strip().lower() == "muse":
        # Option B (Kenneth, 2026-11-06): a Muse approval only STAGES a draft inside the Muse
        # gateway (os/forge/muse-mcp). It never reaches this core, whose lanes send.
        _refuse("Muse approvals never reach the command-channel core: they stage drafts only "
                "(decision 2026-11-06 condition 1, option B)", **ctx)
    if not _PREFIX.match(p):
        _refuse(f"hash prefix must be {MIN_PREFIX_HEX}-64 hex characters", **ctx)
    now = c.now_utc()
    hits = []
    for it in list_items("pending"):
        try:
            live = c.parse_ts(it.get("expires_at")) > now
        except Exception:
            live = False
        if live and isinstance(it.get("sha256"), str) and it["sha256"].startswith(p):
            hits.append(it)
    if len(hits) != 1:
        _refuse(f"hash prefix matched {len(hits)} pending items; it must match exactly one", **ctx)
    return decide(hits[0]["id"], hits[0]["sha256"], decision, approver_id, tenant_id, surface,
                  edited_text=edited_text, step_up=step_up)


# ------------------------------------------------------------------ claim / execute


@dataclass
class Claim:
    id: str
    lane: str
    action_type: str
    payload: dict
    envelope_bytes: bytes
    sha256: str
    approved_by: str
    totp_step: int


def _ledger_ctx(item: dict, env: Optional[dict]) -> dict:
    p = (env or {}).get("payload") or {}
    ch = p.get("channel") or c.LANE_CHANNEL.get(item.get("lane", ""), None)
    return {"lane": item.get("lane") if c.is_slug(item.get("lane")) else "unknown",
            "channel": ch, "as_identity": p.get("as_identity"),
            "recipient": p.get(RECIPIENT_FIELDS.get(ch, ""), None),
            "text": p.get(TEXT_FIELDS.get(ch, ""), None), "kind": (env or {}).get("action_type"),
            "approval_id": item.get("id")}


def _refuse_exec(reason: str, item: dict, env: Optional[dict], actor: str) -> None:
    """Record an execution-time refusal in the ledger, then raise. If the ledger
    itself refuses (broken chain), the refusal still stands."""
    approver = str((item.get("decision") or {}).get("approver", ""))
    try:
        ledger.append({**_ledger_ctx(item, env), "actor": actor,
                       "approved_by": approver if re.match(r"^aad:[0-9a-f-]{36}$", approver) else "none",
                       "outcome": "REFUSED", "trigger": "claim", "note": reason[:500]})
    except Exception as exc:
        raise Refused(f"{reason} (and the ledger could not record it: {exc})") from None
    raise Refused(reason)


def _verify_evidence(item: dict, mk: dict, actual: str) -> Optional[str]:
    """-> None when the stored approval carries valid step-up evidence, else why not."""
    step = mk.get("totp_step")
    if type(step) is not int or step < 0:
        return "approval marker carries no step-up step"
    key = stepup.load_key()
    if key is None:
        return "this executor has no step-up key, so it cannot verify who approved; refusing"
    fields = _evidence_fields(item["id"], actual, "approve", str(mk.get("approver")), str(mk.get("tenant")), step)
    if not stepup.evidence_ok(key, "approval", fields, mk.get("evidence")):
        return "approval evidence does not verify against the step-up seed (forged or re-keyed marker)"
    dec = item.get("decision") or {}
    if dec.get("approver") != f"aad:{mk.get('approver')}" or dec.get("totp_step") != step:
        return "item decision disagrees with the approval marker"
    try:
        last = stepup.read_state()["last_counter"]
    except stepup.StepUpRefused as exc:
        return f"step-up counter unreadable at claim ({exc})"
    if step > last:
        return "approval step is ahead of the spent-step counter (never spent)"
    try:
        bound = _step_file(step).read_text(encoding="ascii").strip()
    except OSError:
        bound = ""
    if bound != _step_binding(item["id"], actual).decode("ascii"):
        return "approval step is not bound to this item and these bytes (reused or forged step)"
    return None


def _claim(item_id: str, actor: str = "executor") -> Claim:
    """PRIVATE. Only execute() calls this, under the lane-group lock."""
    item = _read_item(item_id)
    env = None
    try:
        raw = _stored_bytes(item)
        env = _decode_envelope(raw)
    except Refused as exc:
        _refuse_exec(str(exc), item, None, actor)
    if item.get("status") != "approved":
        _refuse_exec(f"not approved (status {item.get('status')})", item, env, actor)
    try:
        mk = json.loads(_marker(item["id"], "decided").read_text(encoding="utf-8"))
    except Exception:
        mk = {}
    actual = c.sha256_hex(raw)
    if mk.get("decision") != "approve" or not (_same(actual, mk.get("sha256"))
                                               and _same(actual, item.get("sha256"))
                                               and _same(actual, (item.get("decision") or {}).get("sha256"))):
        _refuse_exec("hash mismatch at claim: bytes on file are not the approved bytes", item, env, actor)
    bad = _verify_evidence(item, mk, actual)
    if bad:
        _refuse_exec(bad, item, env, actor)
    if c.now_utc() >= c.parse_ts(item["expires_at"]):
        _refuse_exec("approval expired before execution", item, env, actor)
    try:
        validate(env["lane"], env["action_type"], env["payload"])
    except InvalidPayload as exc:
        _refuse_exec(f"payload failed re-validation at claim: {exc}", item, env, actor)
    if env["lane"] != item.get("lane") or env["action_type"] != item.get("action_type"):
        _refuse_exec("item metadata disagrees with the approved envelope", item, env, actor)
    chk = lanes.check(env["lane"])
    if not chk.allowed:
        _refuse_exec("lane gate refused at execution: " + "; ".join(chk.reasons), item, env, actor)
    if not c.create_exclusive(_marker(item["id"], "claimed"),
                              json.dumps({"actor": actor, "ts_utc": c.iso(c.now_utc())}).encode("utf-8")):
        _refuse_exec("already claimed (single-use)", item, env, actor)
    item["status"] = "executing"
    item["claimed_at"] = c.iso(c.now_utc())
    _write_item(item)          # durable EXECUTING before any side effect
    return Claim(item["id"], env["lane"], env["action_type"], env["payload"], raw, actual,
                 item["decision"]["approver"], mk["totp_step"])


FINAL_OUTCOMES = ("SENT", "UNCONFIRMED", "FAILED")


def exec_lock_path(lane: str) -> Path:
    group = "autoreply" if lane in lanes.AUTOREPLY else lane
    return c.sub("lanes") / f"{group}.exec.lock"


def execute(item_id: str, side_effect: Callable[[Claim], str], actor: str = "executor") -> dict:
    """lock{ claim (cap check inside) -> CLICKING ledger line } -> side_effect(claim) -> outcome line.
    side_effect returns SENT, UNCONFIRMED or FAILED. If it raises, the outcome is
    UNCONFIRMED (it may have gone out) and the item is never retried."""
    first = _read_item(item_id)
    lane = first.get("lane")
    if lane not in c.LANES:
        _refuse_exec(f"unknown lane {lane!r}", first, None, actor)
    with c.FileLock(exec_lock_path(lane), timeout=60.0):
        cl = _claim(item_id, actor)
        item = _read_item(item_id)
        env = _decode_envelope(cl.envelope_bytes)
        base = {**_ledger_ctx(item, env), "actor": actor, "approved_by": cl.approved_by, "trigger": "approval"}
        step_note = f"totp-step={cl.totp_step}"
        ledger.append({**base, "outcome": "CLICKING", "note": step_note})  # INSIDE the lock: counted before it drops
    note = None
    try:
        outcome = side_effect(cl)
        if outcome not in FINAL_OUTCOMES:
            note, outcome = f"side effect returned {outcome!r}", "UNCONFIRMED"
    except Exception as exc:
        note, outcome = f"side effect raised {type(exc).__name__}: {exc}"[:450], "UNCONFIRMED"
    ledger.append({**base, "outcome": outcome, "note": step_note + (f"; {note}" if note else "")})
    item["status"] = "done" if outcome == "SENT" else outcome.lower()
    _write_item(item)
    return {"id": item_id, "outcome": outcome, "note": note}


def list_items(status: Optional[str] = None) -> list[dict]:
    out = []
    d = _items()
    for p in sorted(d.glob("ap-*.json")):
        try:
            it = json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            out.append({"id": p.stem, "status": "UNREADABLE"})
            continue
        if status and it.get("status") != status:
            continue
        out.append({k: it.get(k) for k in ("id", "lane", "action_type", "origin_agent", "created_at",
                                            "expires_at", "status", "sha256", "renderable", "claimed_at")})
    return out


def stuck_executing(now: Optional[dt.datetime] = None) -> list[dict]:
    """Items claimed more than 15 minutes ago with no outcome: the claim->CLICKING
    crash window. They are never re-sent; they need a human look."""
    now = now or c.now_utc()
    out = []
    for it in list_items("executing"):
        try:
            if now - c.parse_ts(it.get("claimed_at")) > STUCK_EXECUTING:
                out.append(it)
        except Exception:
            out.append(it)
    return out
