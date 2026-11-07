"""Record one real AI run for episode t01, verbatim, with timestamp and duration.

    py -3 -I episodes/t01/tools/run_ai.py --step l2-1 --prompt episodes/t01/ai-runs/l2-1.prompt.txt
    py -3 -I episodes/t01/tools/run_ai.py --step l3 --prompt episodes/t01/ai-runs/l3.prompt.txt \
        --input episodes/t01/data/sales_q1.csv --tools Read,Write,Edit,Bash \
        --allowed "Read,Write,Edit,Bash(python:*),Bash(py:*)" --out-dir episodes/t01/ai-output --timeout 1500

What it does, in order:
 1. Forge preflight (py -3 -I os/forge/bench/preflight.py --json). GO or DEGRADED proceeds; HOLD waits 60 s and
    retries for up to 20 minutes, then stops (exit 4).
 2. Takes the run lock: mkdir %LOCALAPPDATA%/jarvis/ajs-ai-run.lock (retry every 30 s). Removed in `finally`.
 3. Makes a fresh, empty temp dir OUTSIDE the repo and copies in only the --input files.
 4. Runs `claude -p --model claude-opus-5-5` there with --safe-mode (no CLAUDE.md, hooks, plugins, MCP, skills),
    --setting-sources local (no user or project settings), --no-session-persistence, the prompt on stdin, and
    --output-format stream-json --verbose. The parent Claude session's env vars are removed so the child is a
    clean top-level session.
 5. Saves the prompt, the full stream transcript, stderr, the final reply text (verbatim) and a meta file.
    With --out-dir, copies every file the run left in its temp dir (plus the transcript) there.
Nothing is posted or sent. The only network call is the model call itself.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

EP = Path(__file__).resolve().parents[1]
REPO = EP.parents[5]
assert (REPO / "os" / "forge" / "bench" / "preflight.py").is_file(), f"repo root not found from {EP}"
MODEL = "claude-opus-5-5"
LOCK = Path(os.environ.get("LOCALAPPDATA", str(Path.home() / "AppData" / "Local"))) / "jarvis" / "ajs-ai-run.lock"
STRIP_ENV = ("CLAUDECODE", "CLAUDE_CODE_CHILD_SESSION", "CLAUDE_CODE_SESSION_ID", "CLAUDE_PID", "CLAUDE_EFFORT",
             "CLAUDE_CODE_MESSAGING_SOCKET", "CLAUDE_CODE_MESSAGING_TOKEN", "CLAUDE_CODE_SESSION_ATTENDED",
             "CLAUDE_CODE_ENTRYPOINT", "CLAUDE_CODE_EXECPATH")


def now() -> str:
    return dt.datetime.now().astimezone().isoformat(timespec="seconds")


def preflight() -> dict:
    deadline = time.time() + 20 * 60
    while True:
        r = subprocess.run([sys.executable, "-I", str(REPO / "os" / "forge" / "bench" / "preflight.py"), "--json"],
                           cwd=REPO, capture_output=True, text=True)
        try:
            pf = json.loads(r.stdout.strip().splitlines()[-1])
        except Exception:
            pf = {"verdict": "ERROR", "raw": r.stdout[-400:], "stderr": r.stderr[-400:]}
        print(f"[preflight] {pf.get('verdict')} free_mb={pf.get('free_mb')} at {now()}", flush=True)
        if pf.get("verdict") in ("GO", "DEGRADED"):
            return pf
        if time.time() + 60 > deadline:
            print("[preflight] still not GO after 20 minutes; stopping", flush=True)
            sys.exit(4)
        time.sleep(60)


def take_lock() -> None:
    LOCK.parent.mkdir(parents=True, exist_ok=True)
    waited = 0
    while True:
        try:
            os.mkdir(LOCK)
            print(f"[lock] took {LOCK}", flush=True)
            return
        except FileExistsError:
            if waited >= 45 * 60:
                sys.exit(f"[lock] {LOCK} held for 45 minutes; stopping")
            print("[lock] busy, waiting 30 s", flush=True)
            time.sleep(30)
            waited += 30


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--step", required=True)
    ap.add_argument("--prompt", required=True, help="file holding the exact prompt")
    ap.add_argument("--input", action="append", default=[], help="file copied into the empty run dir")
    ap.add_argument("--tools", default="", help='built-in tools available to the run; "" = none (a plain chat)')
    ap.add_argument("--allowed", default="", help="--allowedTools value")
    ap.add_argument("--out-dir", default="", help="copy the run dir's files here afterwards")
    ap.add_argument("--timeout", type=int, default=600)
    ap.add_argument("--budget", default="", help="--max-budget-usd value")
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    prompt = Path(a.prompt).read_text(encoding="utf-8")
    runs = EP / "ai-runs"
    runs.mkdir(exist_ok=True)
    pf = preflight()
    take_lock()
    try:
        run_dir = Path(tempfile.mkdtemp(prefix=f"ajs-t01-{a.step}-"))
        assert REPO not in run_dir.parents, "run dir must be outside the repo"
        assert not any(run_dir.iterdir()), "run dir must start empty"
        for f in a.input:
            shutil.copy2(f, run_dir / Path(f).name)
        before = sorted(p.name for p in run_dir.iterdir())

        cmd = [shutil.which("claude") or "claude", "-p", "--model", MODEL, "--safe-mode", "--setting-sources", "local",
               "--no-session-persistence", "--output-format", "stream-json", "--verbose", "--tools", a.tools]
        if a.allowed:
            cmd += ["--allowedTools", a.allowed, "--permission-mode", "dontAsk", "--permission-prompts", "none"]
        if a.budget:
            cmd += ["--max-budget-usd", a.budget]
        env = {k: v for k, v in os.environ.items() if k not in STRIP_ENV}

        started = now()
        t0 = time.time()
        print(f"[run] {a.step} in {run_dir} with {before} at {started}", flush=True)
        try:
            p = subprocess.run(cmd, input=prompt, cwd=run_dir, env=env, capture_output=True, text=True,
                               encoding="utf-8", errors="replace", timeout=a.timeout)
            code, out, err = p.returncode, p.stdout, p.stderr
        except subprocess.TimeoutExpired as e:
            code = "timeout"
            out = (e.stdout.decode("utf-8", "replace") if isinstance(e.stdout, bytes) else (e.stdout or ""))
            err = (e.stderr.decode("utf-8", "replace") if isinstance(e.stderr, bytes) else (e.stderr or ""))
        dur = round(time.time() - t0, 1)
        ended = now()

        tdir = Path(a.out_dir) if a.out_dir else runs
        tdir.mkdir(parents=True, exist_ok=True)
        transcript = tdir / f"{a.step}.transcript.stream.jsonl"
        transcript.write_text(out, encoding="utf-8")
        (runs / f"{a.step}.stderr.txt").write_text(err, encoding="utf-8")

        init, result, models = {}, {}, set()
        for line in out.splitlines():
            try:
                m = json.loads(line)
            except Exception:
                continue
            if m.get("type") == "system" and m.get("subtype") == "init":
                init = m
            if m.get("type") == "assistant":
                mid = (m.get("message") or {}).get("model")
                if mid:
                    models.add(mid)
            if m.get("type") == "result":
                result = m
        reply = result.get("result", "")
        (runs / f"{a.step}.response.txt").write_text(reply, encoding="utf-8")

        produced = []
        if a.out_dir:
            for f in sorted(run_dir.rglob("*")):
                if f.is_file():
                    rel = f.relative_to(run_dir)
                    dest = Path(a.out_dir) / rel
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(f, dest)
                    produced.append(str(rel).replace("\\", "/"))

        meta = {
            "step": a.step, "model_requested": MODEL, "models_in_transcript": sorted(models),
            "init_model": init.get("model"), "init_tools": init.get("tools"), "cwd": str(run_dir).replace("\\", "/"),
            "run_dir_files_before": before, "run_dir_files_after": produced or None,
            "started_at": started, "ended_at": ended, "duration_s": dur, "exit_code": code,
            "result_subtype": result.get("subtype"), "is_error": result.get("is_error"), "num_turns": result.get("num_turns"),
            "duration_ms_reported": result.get("duration_ms"), "total_cost_usd_reported": result.get("total_cost_usd"),
            "command": cmd, "prompt_file": str(Path(a.prompt).resolve().relative_to(EP)).replace("\\", "/"),
            "transcript": str(transcript.resolve().relative_to(EP)).replace("\\", "/"),
            "preflight": {k: pf.get(k) for k in ("verdict", "free_mb", "commit_pct", "at")},
            "env_removed": [k for k in STRIP_ENV if k in os.environ],
        }
        (runs / f"{a.step}.meta.json").write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")
        print(json.dumps({k: meta[k] for k in ("step", "models_in_transcript", "duration_s", "exit_code", "result_subtype", "num_turns", "total_cost_usd_reported")}), flush=True)
        print("----- reply -----")
        print(reply)
    finally:
        try:
            os.rmdir(LOCK)
            print(f"[lock] released", flush=True)
        except FileNotFoundError:
            pass


if __name__ == "__main__":
    main()
