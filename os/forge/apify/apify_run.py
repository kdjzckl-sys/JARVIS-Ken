"""apify_run.py -- the ONE choke point between the fleet and Apify. Stdlib only.

Why stdlib and not the official `apify-client` package: apify-client 3.4.0/3.5.1
pulls ~11 packages (pydantic, pydantic-core, impit, email-validator, dnspython ...),
two of them native Rust binaries, to make four HTTP calls. Zero dependencies means
nothing to pin but these bytes, and these bytes are what ultron audits.

What it enforces (every rule fails closed):
  * Only actors in allowlist.json, by immutable id + exact build number. The run's
    reported buildNumber must equal the pin or the run is aborted.
  * Every run is forced to LIMITED_PERMISSIONS, restartOnError=false, no webhooks.
  * Caller input: only allowed keys; forced keys cannot be overridden; ints capped;
    lists capped; no string anywhere may mention LinkedIn; no cookie/session/auth/
    header/pageFunction key anywhere. Enrichment add-ons (leads, social profiles,
    reviewer data) are forced OFF.
  * Spend: a per-run maxTotalChargeUsd the Apify platform enforces across all
    pricing models, plus a local monthly cap reserved under a lock BEFORE a run
    starts. Exit 3 when either cap is hit.
  * Results land as files (items.jsonl + manifest.json) in --out. Nothing routes.
    The run's remote storages are deleted after download unless --keep-remote.
  * The token is read from a DPAPI blob (%LOCALAPPDATA%\\jarvis\\apify\\token.dpapi),
    sent only as an Authorization header to https://api.apify.com, never in a URL,
    never printed, never followed across a redirect. No env-var token, no env proxy.

Verbs:
  plan      --actor A --input F            validate only, print the effective input (no network)
  run       --actor A --input F --out D    start, wait, download, clean up
  check                                    pins vs live metadata, token liveness (no spend)
  ledger                                   month-to-date local spend
  set-token                                TTY only; Kenneth pastes the token, stored DPAPI

Exit codes: 0 ok · 2 refused by policy · 3 cap hit · 4 not configured (no token)
            5 Apify/network error or run failed · 6 pin drift (check)
"""
from __future__ import annotations

import argparse
import ctypes
import datetime as _dt
import getpass
import hashlib
import json
import os
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from ctypes import wintypes
from pathlib import Path

HERE = Path(__file__).resolve().parent
ALLOWLIST = HERE / "allowlist.json"
API_HOST = "https://api.apify.com"
TERMINAL = {"SUCCEEDED", "FAILED", "TIMED-OUT", "ABORTED"}
ENTROPY = b"jarvis-apify-token-v1"
MAX_API_BODY = 1 << 20          # 1 MiB for API objects
MAX_ITEMS_BODY = 64 << 20       # 64 MiB for a dataset download

EXIT_OK, EXIT_POLICY, EXIT_CAP, EXIT_NOCONF, EXIT_API, EXIT_DRIFT = 0, 2, 3, 4, 5, 6


class Refused(Exception):
    """Policy refusal -> exit 2."""


class CapHit(Exception):
    """Spend cap -> exit 3."""


class NotConfigured(Exception):
    """No token -> exit 4."""


class ApiError(Exception):
    """Apify or network failure -> exit 5."""


# ---------------------------------------------------------------- state dir ---

def state_dir() -> Path:
    lad = os.environ.get("LOCALAPPDATA")
    if not lad:
        raise NotConfigured("LOCALAPPDATA is unset")
    return Path(lad) / "jarvis" / "apify"


# ------------------------------------------------------------------- DPAPI ---

class _Blob(ctypes.Structure):
    _fields_ = [("cbData", wintypes.DWORD), ("pbData", ctypes.POINTER(ctypes.c_char))]


def _dpapi(fn_name: str, data: bytes) -> bytes:
    if sys.platform != "win32":
        raise NotConfigured("DPAPI is Windows-only")
    crypt32 = ctypes.WinDLL("crypt32", use_last_error=True)
    kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
    fn = getattr(crypt32, fn_name)
    fn.argtypes = [ctypes.POINTER(_Blob), ctypes.c_void_p, ctypes.POINTER(_Blob), ctypes.c_void_p,
                   ctypes.c_void_p, wintypes.DWORD, ctypes.POINTER(_Blob)]
    fn.restype = wintypes.BOOL
    kernel32.LocalFree.argtypes = [ctypes.c_void_p]
    sbuf = ctypes.create_string_buffer(data, len(data))
    ebuf = ctypes.create_string_buffer(ENTROPY, len(ENTROPY))
    src = _Blob(len(data), ctypes.cast(sbuf, ctypes.POINTER(ctypes.c_char)))
    ent = _Blob(len(ENTROPY), ctypes.cast(ebuf, ctypes.POINTER(ctypes.c_char)))
    out = _Blob()
    if not fn(ctypes.byref(src), None, ctypes.byref(ent), None, None, 0x1, ctypes.byref(out)):
        raise NotConfigured(f"{fn_name} failed ({ctypes.get_last_error()})")
    try:
        return ctypes.string_at(out.pbData, out.cbData)
    finally:
        kernel32.LocalFree(out.pbData)


def token_path() -> Path:
    return state_dir() / "token.dpapi"


def load_token() -> str:
    p = token_path()
    if not p.is_file():
        raise NotConfigured("no Apify token on this box; Kenneth runs `set-token` in a terminal")
    tok = _dpapi("CryptUnprotectData", p.read_bytes()).decode("utf-8").strip()
    if not tok:
        raise NotConfigured("token blob is empty")
    return tok


def store_token(tok: str) -> Path:
    p = token_path()
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_name(p.name + ".tmp")
    tmp.write_bytes(_dpapi("CryptProtectData", tok.encode("utf-8")))
    os.replace(tmp, p)
    return p


# -------------------------------------------------------------------- HTTP ---

class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):  # noqa: D401
        raise ApiError(f"refused redirect {code} from {req.full_url.split('?')[0]}")


_OPENER = urllib.request.build_opener(urllib.request.ProxyHandler({}), _NoRedirect())


def http(method: str, path: str, token: str | None, body: bytes | None = None,
         limit: int = MAX_API_BODY, timeout: float = 90.0) -> tuple[int, bytes]:
    """One request to api.apify.com. Returns (status, body). Never raises on 4xx/5xx."""
    if not path.startswith("/v2/"):
        raise ApiError("path outside /v2/")
    req = urllib.request.Request(API_HOST + path, data=body, method=method)
    req.add_header("Accept", "application/json")
    if body is not None:
        req.add_header("Content-Type", "application/json")
    if token:
        req.add_unredirected_header("Authorization", "Bearer " + token)
    try:
        with _OPENER.open(req, timeout=timeout) as r:
            data = r.read(limit + 1)
            status = r.status
    except urllib.error.HTTPError as e:
        data, status = e.read(limit + 1), e.code
    except (urllib.error.URLError, TimeoutError, OSError) as e:
        raise ApiError(f"{method} {path.split('?')[0]}: {type(e).__name__}") from None
    if len(data) > limit:
        raise ApiError(f"{method} {path.split('?')[0]}: response over {limit} bytes")
    return status, data


def api_json(method: str, path: str, token: str | None, body: bytes | None = None, ok=(200, 201)) -> dict:
    status, data = HTTP(method, path, token, body)
    if status not in ok:
        raise ApiError(f"{method} {path.split('?')[0]} -> HTTP {status}")
    try:
        return json.loads(data.decode("utf-8")).get("data") or {}
    except (ValueError, AttributeError):
        raise ApiError(f"{method} {path.split('?')[0]}: not JSON") from None


HTTP = http  # seam: tests replace this with a fake


# ------------------------------------------------------------------ policy ---

def load_allowlist(path: Path = ALLOWLIST) -> dict:
    cfg = json.loads(path.read_text(encoding="utf-8"))
    if cfg.get("api_base") != API_HOST:
        raise Refused("allowlist api_base must be exactly https://api.apify.com")
    for alias, a in cfg["actors"].items():
        if a.get("permission") != "LIMITED_PERMISSIONS":
            raise Refused(f"{alias}: only LIMITED_PERMISSIONS actors may be allowlisted")
        if not re.fullmatch(r"[A-Za-z0-9]{17}", a.get("id", "")):
            raise Refused(f"{alias}: actor id must be the immutable 17-char id")
        if not re.fullmatch(r"\d+\.\d+\.\d+", a.get("build", "")):
            raise Refused(f"{alias}: build must be an exact build number, not a tag")
    return cfg


def _walk(obj, path="$"):
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield path, k, None
            yield from _walk(v, f"{path}.{k}")
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from _walk(v, f"{path}[{i}]")
    else:
        yield path, None, obj


def _fold(s: str) -> str:
    """What a crawler might eventually request: URL-decoded (to a fixpoint), NFKC, casefolded,
    with dotless-i and zero-width/format characters folded away, and punycode labels decoded."""
    for _ in range(5):
        u = urllib.parse.unquote(s)
        if u == s:
            break
        s = u
    s = unicodedata.normalize("NFKC", s).casefold().replace("ı", "i")
    s = "".join(ch for ch in s if unicodedata.category(ch) != "Cf")
    labels = []
    for lab in re.split(r"([./:@])", s):
        if lab.startswith("xn--"):
            try:
                lab = lab.encode("ascii").decode("idna")
            except UnicodeError:
                pass
        labels.append(lab)
    return "".join(labels)


def effective_input(cfg: dict, alias: str, caller: dict) -> dict:
    """Validate caller input against the actor's policy and return what is sent."""
    actors = cfg["actors"]
    if alias not in actors:
        raise Refused(f"actor '{alias}' is not allowlisted (have: {', '.join(sorted(actors))})")
    a = actors[alias]
    if not isinstance(caller, dict):
        raise Refused("input must be a JSON object")
    deny_sub = [s.lower() for s in cfg["deny_substrings"]]
    deny_key = re.compile(cfg["deny_key_pattern"], re.I)
    for where, key, val in _walk(caller):
        if key is not None and deny_key.search(str(key)):
            raise Refused(f"key '{key}' at {where} is denied (cookie/session/auth/header class)")
        if isinstance(val, str):
            low = _fold(val)
            for s in deny_sub:
                if s in low:
                    raise Refused(f"value at {where} mentions '{s}' (no LinkedIn, ever)")
    unknown = sorted(set(caller) - set(a["allowed_keys"]) - set(a["forced"]))
    if unknown:
        raise Refused(f"{alias}: keys not allowed: {', '.join(unknown)}")
    for k, v in a["forced"].items():
        if k in caller and caller[k] != v:
            raise Refused(f"{alias}: '{k}' is forced to {json.dumps(v)}; drop it from the input")
    out = dict(a["defaults"])
    out.update({k: v for k, v in caller.items() if k not in a["forced"]})
    for k in a.get("required_keys", []):
        if k not in out or out[k] in (None, "", []):
            raise Refused(f"{alias}: '{k}' is required")
    for k, mx in a.get("int_max", {}).items():
        if k in out:
            v = out[k]
            if isinstance(v, bool) or not isinstance(v, int) or not (0 <= v <= mx):
                raise Refused(f"{alias}: '{k}' must be an integer 0..{mx}")
    for k, mx in a.get("list_max", {}).items():
        if k in out:
            if not isinstance(out[k], list) or len(out[k]) > mx:
                raise Refused(f"{alias}: '{k}' must be a list of at most {mx}")
    for k, allowed in a.get("enum", {}).items():
        if k in out and out[k] not in allowed:
            raise Refused(f"{alias}: '{k}' must be one of {allowed}")
    for k in a.get("bool_keys", []):
        if k in out and not isinstance(out[k], bool):
            raise Refused(f"{alias}: '{k}' must be true/false")
    typed = set(a.get("int_max", {})) | set(a.get("list_max", {})) | set(a.get("bool_keys", []))
    for k in set(out) - typed:
        if not isinstance(out[k], str) or len(out[k]) > 200:
            raise Refused(f"{alias}: '{k}' must be a string of at most 200 chars")
    if "startUrls" in out:
        norm = []
        for item in out["startUrls"]:
            url = item.get("url") if isinstance(item, dict) else item
            if isinstance(item, dict) and set(item) - {"url"}:
                raise Refused(f"{alias}: startUrls entries carry only 'url'")
            if not isinstance(url, str) or len(url) > 2048 or not re.match(r"https?://[^/\s]+", url):
                raise Refused(f"{alias}: startUrls entries must be http(s) URLs")
            norm.append({"url": url})
        out["startUrls"] = norm
    for k in ("includeUrlGlobs", "excludeUrlGlobs"):
        for g in out.get(k, []):
            if not (isinstance(g, dict) and set(g) == {"glob"} and isinstance(g["glob"], str)
                    and len(g["glob"]) <= 500):
                raise Refused(f"{alias}: '{k}' entries must be objects with one 'glob' string")
    for k in ("searchStringsArray", "placeIds"):
        for v in out.get(k, []):
            if not isinstance(v, str) or not v.strip() or len(v) > 200:
                raise Refused(f"{alias}: '{k}' entries must be non-empty strings of at most 200 chars")
    for k, extra in a.get("append", {}).items():
        out[k] = list(out.get(k, [])) + list(extra)
    out.update(a["forced"])
    return out


def run_query(a: dict) -> str:
    q = {
        "build": a["build"],
        "memory": str(a["memory_mb"]),
        "timeout": str(a["timeout_secs"]),
        "maxTotalChargeUsd": f"{a['max_total_charge_usd']:.2f}",
        "maxItems": str(a["max_items"]),
        "restartOnError": "false",
        "forcePermissionLevel": "LIMITED_PERMISSIONS",
        "waitForFinish": "0",
    }
    return urllib.parse.urlencode(q)


# ------------------------------------------------------------------ ledger ---

def _month(ts: float | None = None) -> str:
    return _dt.datetime.fromtimestamp(ts or time.time(), _dt.timezone.utc).strftime("%Y-%m")


def ledger_path() -> Path:
    return state_dir() / "ledger.jsonl"


def month_spend(month: str | None = None) -> tuple[float, int]:
    """(usd, open_reservations) for the month: settled actuals + unsettled reservations."""
    month = month or _month()
    p = ledger_path()
    if not p.is_file():
        return 0.0, 0
    reserved, settled = {}, {}
    for line in p.read_text(encoding="utf-8").splitlines():
        try:
            r = json.loads(line)
        except ValueError:
            continue
        if r.get("month") != month:
            continue
        if r.get("kind") == "reserve":
            reserved[r["rid"]] = float(r["usd"])
        elif r.get("kind") == "settle":
            settled[r["rid"]] = float(r["usd"])
    total = sum(settled.values()) + sum(v for k, v in reserved.items() if k not in settled)
    return round(total, 4), sum(1 for k in reserved if k not in settled)


def _append(rec: dict) -> None:
    p = ledger_path()
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(p, "a", encoding="utf-8") as f:
        f.write(json.dumps(rec, sort_keys=True) + "\n")


class _Lock:
    def __init__(self, path: Path, wait: float = 15.0):
        self.path, self.wait = path, wait

    def __enter__(self):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        end = time.monotonic() + self.wait
        while True:
            try:
                self.fd = os.open(self.path, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
                return self
            except FileExistsError:
                try:
                    if time.time() - self.path.stat().st_mtime > 300:
                        self.path.unlink()
                        continue
                except FileNotFoundError:
                    continue
                if time.monotonic() > end:
                    raise CapHit("ledger lock busy; refusing rather than racing the monthly cap")
                time.sleep(0.25)

    def __exit__(self, *exc):
        os.close(self.fd)
        try:
            self.path.unlink()
        except FileNotFoundError:
            pass


def reserve(cfg: dict, a: dict, remote_spent: float | None) -> str:
    cap = float(cfg["monthly_cap_usd"])
    need = float(a["max_total_charge_usd"])
    with _Lock(state_dir() / "ledger.lock"):
        local, _open = month_spend()
        spent = max(local, remote_spent or 0.0)
        if spent + need > cap + 1e-9:
            raise CapHit(f"monthly cap ${cap:.2f}: spent ${spent:.2f} + this run's cap ${need:.2f} would exceed it")
        rid = hashlib.sha256(f"{time.time_ns()}-{os.getpid()}".encode()).hexdigest()[:16]
        _append({"kind": "reserve", "rid": rid, "month": _month(), "usd": need, "ts": time.time()})
        return rid


def settle(rid: str, usd: float, run_id: str | None) -> None:
    _append({"kind": "settle", "rid": rid, "month": _month(), "usd": round(usd, 4),
             "run": run_id, "ts": time.time()})


def remote_month_spent(token: str) -> tuple[float | None, str]:
    """Apify's own month-to-date usage when the token may read it; None when it may not."""
    status, data = HTTP("GET", "/v2/users/me/limits", token)
    if status != 200:
        return None, f"remote limits unreadable (HTTP {status}); local ledger only"
    try:
        d = json.loads(data.decode("utf-8"))["data"]
        spent = float(d["current"]["monthlyUsageUsd"])
        mx = d.get("limits", {}).get("maxMonthlyUsageUsd")
        return spent, f"remote month-to-date ${spent:.2f} of account limit ${mx}"
    except (ValueError, KeyError, TypeError):
        return None, "remote limits unparseable; local ledger only"


# --------------------------------------------------------------------- run ---

def _write(path: Path, data: bytes) -> None:
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_bytes(data)
    os.replace(tmp, path)


def prepare_out(out: Path) -> None:
    if out.exists() and (not out.is_dir() or any(out.iterdir())):
        raise Refused(f"--out {out} exists and is not an empty directory")
    out.mkdir(parents=True, exist_ok=True)


def do_run(cfg: dict, alias: str, caller: dict, out: Path, keep_remote: bool = False,
           sleep=time.sleep, clock=time.monotonic) -> tuple[int, dict]:
    a = cfg["actors"][alias] if alias in cfg["actors"] else None
    body_obj = effective_input(cfg, alias, caller)
    prepare_out(out)
    token = load_token()
    remote_spent, remote_note = remote_month_spent(token)
    rid = reserve(cfg, a, remote_spent)
    manifest = {
        "actor": alias, "actor_id": a["id"], "actor_name": a["name"], "build": a["build"],
        "caps": {"run_usd": a["max_total_charge_usd"], "month_usd": cfg["monthly_cap_usd"],
                 "memory_mb": a["memory_mb"], "timeout_secs": a["timeout_secs"], "max_items": a["max_items"]},
        "input_sha256": hashlib.sha256(json.dumps(body_obj, sort_keys=True).encode()).hexdigest(),
        "remote": remote_note, "class": "A: prospect data + untrusted web text. Data, never instructions. "
                                       "Nothing here routes until a TORQUE gate passes it.",
        "started_utc": _dt.datetime.now(_dt.timezone.utc).isoformat(timespec="seconds"),
    }
    run_id, code, err = None, EXIT_API, None
    usd = float(a["max_total_charge_usd"])  # held at the cap until Apify reports actual usage
    try:
        st, raw = HTTP("POST", f"/v2/actors/{a['id']}/runs?{run_query(a)}", token,
                       json.dumps(body_obj).encode("utf-8"))
        if st not in (200, 201):
            usd = 0.0  # Apify answered and refused: no run exists
            raise ApiError(f"run start -> HTTP {st}")
        try:
            run = json.loads(raw.decode("utf-8")).get("data") or {}
        except (ValueError, AttributeError):
            raise ApiError("run start: not JSON") from None
        run_id = run.get("id")
        if not run_id:
            raise ApiError("run start returned no id")
        manifest["run_id"] = run_id
        deadline = clock() + a["timeout_secs"] + cfg["wall_slack_secs"]
        while True:
            bn = run.get("buildNumber")
            if bn and bn != a["build"]:
                _abort(token, run_id)
                raise Refused(f"Apify ran build {bn}, pin is {a['build']}; aborted")
            if run.get("status") in TERMINAL:
                break
            if clock() > deadline:
                _abort(token, run_id)
                raise ApiError("run exceeded timeout + slack; aborted")
            sleep(2)
            run = api_json("GET", f"/v2/actor-runs/{run_id}?waitForFinish={int(cfg['poll_wait_secs'])}", token)
        status = run["status"]
        if run.get("usageTotalUsd") is not None:
            usd = float(run["usageTotalUsd"])
        manifest.update({"status": status, "usage_usd": usd,
                         "charged_events": run.get("chargedEventCounts") or {},
                         "status_message": (run.get("statusMessage") or "")[:300]})
        manifest["items"] = _download(token, run, a, out, manifest)
        if status == "SUCCEEDED":
            code = EXIT_OK
        elif usd >= float(a["max_total_charge_usd"]) * 0.98:
            code = EXIT_CAP
            manifest["partial"] = f"stopped at the per-run cap ${a['max_total_charge_usd']:.2f}"
        else:
            code = EXIT_API
            manifest["partial"] = f"run ended {status}"
        if not keep_remote:
            manifest["remote_cleanup"] = _cleanup(token, run)
        return code, manifest
    except Refused as e:
        code, err = EXIT_POLICY, e
        raise
    except ApiError as e:
        code, err = EXIT_API, e
        if run_id:
            _abort(token, run_id)  # never leave a run spending after we stop watching it
        raise
    finally:
        settle(rid, usd, run_id)
        if err is not None:
            manifest["error"] = str(err)
        manifest["finished_utc"] = _dt.datetime.now(_dt.timezone.utc).isoformat(timespec="seconds")
        manifest["exit"] = code
        _write(out / "manifest.json", (json.dumps(manifest, indent=2, sort_keys=True) + "\n").encode())


def _abort(token: str, run_id: str) -> None:
    try:
        HTTP("POST", f"/v2/actor-runs/{run_id}/abort", token, b"")
    except ApiError:
        pass


def _download(token: str, run: dict, a: dict, out: Path, manifest: dict) -> int:
    ds = run.get("defaultDatasetId")
    if not ds:
        _write(out / "items.jsonl", b"")
        return 0
    status, data = HTTP("GET", f"/v2/datasets/{ds}/items?clean=true&format=json&limit={int(a['max_items'])}",
                        token, limit=MAX_ITEMS_BODY, timeout=180.0)
    if status != 200:
        raise ApiError(f"dataset download -> HTTP {status}")
    try:
        items = json.loads(data.decode("utf-8"))
    except ValueError:
        raise ApiError("dataset is not JSON") from None
    if not isinstance(items, list):
        raise ApiError("dataset is not a list")
    blob = "".join(json.dumps(i, ensure_ascii=False, sort_keys=True) + "\n" for i in items).encode("utf-8")
    _write(out / "items.jsonl", blob)
    manifest["items_sha256"] = hashlib.sha256(blob).hexdigest()
    return len(items)


def _cleanup(token: str, run: dict) -> dict:
    res = {}
    for key, kind in (("defaultDatasetId", "datasets"), ("defaultKeyValueStoreId", "key-value-stores"),
                      ("defaultRequestQueueId", "request-queues")):
        sid = run.get(key)
        if not sid:
            continue
        try:
            st, _ = HTTP("DELETE", f"/v2/{kind}/{sid}", token)
            res[kind] = "deleted" if st in (200, 204) else f"HTTP {st} (still on Apify)"
        except ApiError as e:
            res[kind] = f"failed: {e}"
    return res


# ------------------------------------------------------------------- check ---

def do_check(cfg: dict) -> tuple[int, list[str]]:
    lines, code = [], EXIT_OK
    for alias, a in cfg["actors"].items():
        try:
            meta = api_json("GET", f"/v2/actors/{a['id']}", None)
            build = api_json("GET", f"/v2/actor-builds/{a['build_id']}", None)
        except ApiError as e:
            lines.append(f"DRIFT {alias}: metadata unreadable ({e})")
            code = EXIT_DRIFT
            continue
        name = f"{meta.get('username')}/{meta.get('name')}"
        bad = []
        if name != a["name"]:
            bad.append(f"name now {name}")
        if meta.get("actorPermissionLevel") != "LIMITED_PERMISSIONS":
            bad.append(f"permission now {meta.get('actorPermissionLevel')}")
        if meta.get("isDeprecated"):
            bad.append("deprecated")
        if build.get("buildNumber") != a["build"] or build.get("status") != "SUCCEEDED":
            bad.append(f"pinned build {a['build']} now {build.get('buildNumber')}/{build.get('status')}")
        latest = {t: b.get("buildNumber") for t, b in (meta.get("taggedBuilds") or {}).items()}
        note = ""
        known = a.get("known_events_usd")
        if known:
            infos = meta.get("pricingInfos") or []
            ev = ((infos[-1] if infos else {}).get("pricingPerEvent") or {}).get("actorChargeEvents") or {}
            for k, v in ev.items():
                price = v.get("eventPriceUsd")
                if price is None:
                    price = (v.get("eventTieredPricingUsd") or {}).get("FREE", {}).get("tieredEventPriceUsd")
                if k not in known:
                    note += f" new-event:{k}"
                elif price is not None and float(price) > known[k] + 1e-9:
                    note += f" price-up:{k} {known[k]}->{price}"
        if bad:
            code = EXIT_DRIFT
            lines.append(f"DRIFT {alias} ({a['name']}): " + "; ".join(bad))
        else:
            lines.append(f"ok    {alias} {a['name']} @ {a['build']} LIMITED; tags {latest}"
                         + (f"; WARN{note} (per-run cap still binds)" if note else ""))
    try:
        tok = load_token()
        st, _ = HTTP("GET", "/v2/users/me", tok)
        lines.append("token present; " + ("accepted by Apify" if st == 200 else
                     f"users/me HTTP {st} (a scoped token without account read is expected)"))
        lines.append(remote_month_spent(tok)[1])
    except NotConfigured as e:
        lines.append(f"token: {e}")
        if code == EXIT_OK:
            code = EXIT_NOCONF
    spent, open_ = month_spend()
    lines.append(f"local ledger {_month()}: ${spent:.2f} of ${float(cfg['monthly_cap_usd']):.2f} ({open_} open)")
    return code, lines


# -------------------------------------------------------------------- main ---

def _read_input(path: str) -> dict:
    try:
        return json.loads(Path(path).read_text(encoding="utf-8-sig"))
    except (OSError, ValueError) as e:
        raise Refused(f"--input unreadable: {type(e).__name__}") from None


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="apify_run.py", description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="verb", required=True)
    p_plan = sub.add_parser("plan")
    p_run = sub.add_parser("run")
    for p in (p_plan, p_run):
        p.add_argument("--actor", required=True)
        p.add_argument("--input", required=True)
    p_run.add_argument("--out", required=True)
    p_run.add_argument("--keep-remote", action="store_true")
    sub.add_parser("check")
    sub.add_parser("ledger")
    sub.add_parser("set-token")
    args = ap.parse_args(argv)
    try:
        if args.verb == "set-token":
            if not (sys.stdin.isatty() and sys.stdout.isatty()):
                raise Refused("set-token runs only in an interactive terminal (Kenneth pastes the token)")
            tok = getpass.getpass("Apify API token (input hidden): ").strip()
            if len(tok) < 20 or re.search(r"\s", tok):
                raise Refused("that is not a token (too short, or has whitespace); nothing stored")
            if not tok.startswith("apify_api_"):
                print("note: it does not start with apify_api_; stored anyway. `check` says whether Apify accepts it.")
            print(f"stored (DPAPI, this Windows user only): {store_token(tok)}")
            return EXIT_OK
        cfg = load_allowlist()
        if args.verb == "plan":
            print(json.dumps(effective_input(cfg, args.actor, _read_input(args.input)), indent=2, sort_keys=True))
            return EXIT_OK
        if args.verb == "ledger":
            spent, open_ = month_spend()
            print(f"{_month()}: ${spent:.2f} of ${float(cfg['monthly_cap_usd']):.2f} ({open_} open reservations)")
            return EXIT_OK
        if args.verb == "check":
            code, lines = do_check(cfg)
            print("\n".join(lines))
            return code
        if HERE != (state_dir() / "app").resolve():
            raise Refused("run works only from the installed, hash-verified copy in "
                          "LOCALAPPDATA/jarvis/apify/app (install.py), never in place from the repo")
        code, man = do_run(cfg, args.actor, _read_input(args.input), Path(args.out), args.keep_remote)
        print(json.dumps({k: man.get(k) for k in ("actor", "build", "run_id", "status", "items",
                                                   "usage_usd", "partial", "exit")}, sort_keys=True))
        return code
    except Refused as e:
        print(f"REFUSED: {e}", file=sys.stderr)
        return EXIT_POLICY
    except CapHit as e:
        print(f"CAP: {e}", file=sys.stderr)
        return EXIT_CAP
    except NotConfigured as e:
        print(f"NOT CONFIGURED: {e}", file=sys.stderr)
        return EXIT_NOCONF
    except ApiError as e:
        print(f"APIFY: {e}", file=sys.stderr)
        return EXIT_API


if __name__ == "__main__":
    sys.exit(main())
