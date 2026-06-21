"""Agent message bus watcher.

Polls runtime/agent-bus.jsonl every `poll_interval_s` seconds and routes
new messages:

  agent.dispatch  → dispatch_async to the target agent via Hermes
  agent.escalate  → Slack broadcast + WebSocket event + status_bus update
  agent.question  → Slack thread post + pending-questions/<id>.json
                    Kenneth replies in the Slack thread; SlackChannel calls
                    handle_slack_reply() which writes the reply to a file
                    the next agent run can read via Get-AgentReply.

Cursor state is kept in runtime/agent-bus-cursor.json so the watcher
survives restarts without reprocessing old messages.
"""
from __future__ import annotations

import json
import logging
import os
import threading
import time
from pathlib import Path
from typing import TYPE_CHECKING, Any, Optional

if TYPE_CHECKING:
    from .slack_channel import SlackChannel
    from .subagent_client import SubagentClient

log = logging.getLogger("jarvis_voice.agent_bus")

_POLL_INTERVAL_S = 4.0


# Pipeline cascade. When an upstream agent's dispatch completes, the watcher
# fires each downstream spec as a fresh agent.dispatch with the upstream's brief
# as context_brief. The graph is an acyclic DAG (no agent appears both as a key
# and inside its own descendants) so the cascade terminates. engine omitted →
# auto-selected by dispatch_async. Mirrors Rolls/Maybach's chief-of-staff chains:
#   mercedes → ultron(build)+vision   |  bmw → dyno → cruise/apex/paddock/spark
#   ferrari  → midas+pagani
_CHAINS: dict[str, list[dict[str, Any]]] = {
    "mercedes": [
        {"to": "ultron", "engine": "claude",
         "task": "Build mode — full autonomous build-loop. From the attached Mercedes "
                 "RE gap research, pick the single highest-leverage productizable gap and "
                 "build the product: plan, code, test, iterate until enterprise-ready. You "
                 "have Read/Write/Edit/Bash. HARD GATE: do NOT deploy or git-push to prod — "
                 "stop at the deploy gate and surface the plan for Kenneth."},
        {"to": "vision", "engine": "claude",
         "task": "Assist Ultron's build from the attached Mercedes RE gap research: "
                 "secure-coding review, CVE/pattern checks for the chosen stack, and fill "
                 "knowledge gaps as the build proceeds. Flag anything Ultron should harden."},
    ],
    "ferrari": [
        {"to": "midas",
         "task": "Execute the attached Ferrari strategy into posting-ready content across "
                 "Instagram/TikTok/YouTube Shorts/X/Reddit via the approved FREE stack "
                 "(Pollinations/Cloudflare images, Colab-LTX video — NO Higgsfield), faceless, "
                 "premium/cinematic/minimal dark. Kenneth posts manually. Write your brief."},
        {"to": "pagani",
         "task": "Assist Midas executing the attached Ferrari strategy — design/visual assets "
                 "via the Canva path. Write your brief."},
    ],
    "bmw": [
        {"to": "dyno", "engine": "claude",
         "task": "Verify each lead in the attached BMW batch (ICP fit, email deliverable, "
                 "social identity match, referral path real, phone valid, compliance/DNC + SMS "
                 "consent) and route each cleared lead to the channels it clears. Write a "
                 "routing record. NEVER send outreach yourself."},
    ],
    "dyno": [
        {"to": "cruise", "engine": "claude",
         "task": "Draft + stage approval-ready cold-email sequences for the dyno-cleared, "
                 "email-deliverable leads in the attached routing record, in Kenneth's voice. "
                 "NEVER auto-send. Write your brief."},
        {"to": "apex", "engine": "claude",
         "task": "Draft human-paced connection requests + first-touch DMs for the dyno-cleared, "
                 "social-matched leads in the attached routing record, in Kenneth's voice. "
                 "NEVER auto-send, never headless LinkedIn. Write your brief."},
        {"to": "paddock", "engine": "claude",
         "task": "Draft ask-for-intro messages to the mutual connections for dyno-cleared leads "
                 "in the attached routing record that carry a real referral path. Never "
                 "fabricate a relationship; never auto-send. Write your brief."},
        {"to": "spark", "engine": "claude",
         "task": "Draft compliant SMS follow-ups ONLY for dyno-cleared leads in the attached "
                 "routing record with a valid phone AND logged prior consent. No consent, no "
                 "message. Never auto-send. Write your brief."},
    ],
}


def append_dispatch(
    bus_file: Path,
    *,
    to: str,
    task: str,
    engine: Optional[str] = None,
    context_brief: str = "",
    from_: str = "_chain",
    priority: str = "normal",
) -> bool:
    """Append one agent.dispatch line to the bus file. Used by the chain cascade
    and by the in-daemon scheduler so scheduled runs flow through the same watcher
    path (status.json + chaining). Returns True on success."""
    ts = time.strftime("%Y-%m-%dT%H:%M:%S")
    obj: dict[str, Any] = {
        "id": f"{ts}-{from_}-{to}",
        "ts": ts,
        "from": from_,
        "type": "agent.dispatch",
        "to": to,
        "task": task,
        "priority": priority,
    }
    if engine:
        obj["engine"] = engine
    if context_brief:
        obj["context_brief"] = context_brief
    try:
        with open(bus_file, "a", encoding="utf-8") as f:
            f.write(json.dumps(obj) + "\n")
        return True
    except OSError:
        log.warning("agent-bus: failed to append dispatch to %s", to)
        return False


class AgentBusWatcher:
    """Daemon thread that tails runtime/agent-bus.jsonl and routes messages."""

    def __init__(
        self,
        repo_root: Path,
        slack_channel: Optional["SlackChannel"],
        subagent_client: Optional["SubagentClient"],
        poll_interval_s: float = _POLL_INTERVAL_S,
    ) -> None:
        self._repo_root = Path(repo_root)
        self._bus_file = self._repo_root / "runtime" / "agent-bus.jsonl"
        self._cursor_file = self._repo_root / "runtime" / "agent-bus-cursor.json"
        self._replies_dir = self._repo_root / "runtime" / "agent-replies"
        self._pending_dir = self._repo_root / "runtime" / "pending-questions"
        self._slack = slack_channel
        self._subagent = subagent_client
        self._poll = poll_interval_s
        self._stop_event = threading.Event()
        self._thread: Optional[threading.Thread] = None
        # Ref to the StatusBus singleton (imported lazily to avoid circular imports).
        self._status_bus = None

        # Ensure dirs exist.
        self._replies_dir.mkdir(parents=True, exist_ok=True)
        self._pending_dir.mkdir(parents=True, exist_ok=True)
        self._bus_file.touch(exist_ok=True)

    # ------------------------------------------------------------------
    # Lifecycle
    # ------------------------------------------------------------------

    def start(self) -> None:
        self._thread = threading.Thread(
            target=self._loop, name="agent-bus-watcher", daemon=True
        )
        self._thread.start()
        log.info("AgentBusWatcher started (poll=%.1fs, bus=%s)", self._poll, self._bus_file)

    def stop(self) -> None:
        self._stop_event.set()
        if self._thread is not None:
            self._thread.join(timeout=10)

    # ------------------------------------------------------------------
    # Main loop
    # ------------------------------------------------------------------

    def _loop(self) -> None:
        while not self._stop_event.is_set():
            try:
                self._tick()
            except Exception:
                log.exception("AgentBusWatcher tick failed.")
            self._stop_event.wait(self._poll)

    def _tick(self) -> None:
        # Process any new bus lines, then reconcile the question projection.
        self._drain_bus()
        self._reconcile_questions()

    def _drain_bus(self) -> None:
        last_line = self._read_cursor()
        try:
            # utf-8-sig strips a leading BOM. PowerShell's `Add-Content -Encoding
            # UTF8` (PS 5.1) writes a BOM when the bus file is fresh/empty; a
            # plain utf-8 read would leave it on line 0 and json.loads would drop
            # that first real message.
            lines = self._bus_file.read_text(encoding="utf-8-sig").splitlines()
        except OSError:
            return
        new_lines = lines[last_line:]
        if not new_lines:
            return
        for i, raw in enumerate(new_lines):
            raw = raw.strip()
            if not raw:
                continue
            try:
                msg = json.loads(raw)
            except json.JSONDecodeError:
                log.warning("agent-bus: bad JSON at line %d: %r", last_line + i, raw[:80])
                continue
            self._process_message(msg)
        self._write_cursor(last_line + len(new_lines))

    def _reconcile_questions(self) -> None:
        """Project the pending-questions/ directory onto status_bus.pending_questions.

        The directory is the single source of truth for open questions: an agent
        creates <id>.json when it asks; the dashboard reply route (or a Slack
        reply) deletes it once answered. status.json is written ONLY by Python's
        StatusBus, so the dashboard list must be derived here rather than edited
        on disk by the Next.js route (which Python would clobber on its next
        flush). Running every tick also restores questions after a daemon
        restart, when StatusBus starts with an empty list.
        """
        bus = self._get_status_bus()
        if bus is None:
            return
        entries: list[dict[str, Any]] = []
        for pending_file in self._pending_dir.glob("*.json"):
            try:
                data = json.loads(pending_file.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                continue
            entries.append({
                "id": data.get("msg_id", pending_file.stem),
                "from": data.get("from", "agent"),
                "question": (data.get("question", "") or "")[:200],
                "brief": data.get("brief", ""),
                "ts": data.get("ts", ""),
            })
        # Newest first, capped at 10 — matches the live-append ordering.
        entries.sort(key=lambda e: e.get("ts", ""), reverse=True)
        entries = entries[:10]
        current = bus.snapshot().get("pending_questions", [])
        if entries != current:
            bus.update(pending_questions=entries)

    # ------------------------------------------------------------------
    # Cursor
    # ------------------------------------------------------------------

    def _read_cursor(self) -> int:
        try:
            data = json.loads(self._cursor_file.read_text(encoding="utf-8"))
            return int(data.get("last_line", 0))
        except (OSError, ValueError, json.JSONDecodeError):
            return 0

    def _write_cursor(self, last_line: int) -> None:
        tmp = self._cursor_file.with_suffix(".json.tmp")
        tmp.write_text(json.dumps({"last_line": last_line}), encoding="utf-8")
        os.replace(tmp, self._cursor_file)

    # ------------------------------------------------------------------
    # Dispatch
    # ------------------------------------------------------------------

    def _process_message(self, msg: dict[str, Any]) -> None:
        msg_type = msg.get("type", "")
        msg_id = msg.get("id", "?")
        log.info("agent-bus: processing %s (id=%s from=%s)", msg_type, msg_id, msg.get("from"))
        try:
            if msg_type == "agent.dispatch":
                self._handle_dispatch(msg)
            elif msg_type == "agent.escalate":
                self._handle_escalate(msg)
            elif msg_type == "agent.question":
                self._handle_question(msg)
            else:
                log.debug("agent-bus: unknown type %r — skipping", msg_type)
        except Exception:
            log.exception("agent-bus: failed to handle message id=%s", msg_id)

    def _handle_dispatch(self, msg: dict[str, Any]) -> None:
        """Route agent.dispatch → dispatch_async to the target agent.

        engine="hermes" (default) shells `hermes --profile`; engine="claude"
        routes to `claude -p --agent` — the heavy, real-tool path for audits
        that Hermes can't actually do.
        """
        to = msg.get("to", "")
        task = msg.get("task", "")
        context_brief = msg.get("context_brief", "")
        priority = msg.get("priority", "normal")
        from_ = msg.get("from", "bus")
        # engine=None → dispatch_async auto-selects (claude for profile-less
        # chiefs/outbound, hermes otherwise). allowed_tools overrides the per-agent
        # claude tool policy (ultron/vision build with Write/Edit by default).
        engine = msg.get("engine") or None
        allowed_tools = msg.get("allowed_tools") or None

        if not to or not task:
            log.warning("agent-bus dispatch missing 'to' or 'task': %s", msg.get("id"))
            return

        # Defense in depth: a profile-less agent (chiefs + outbound team) has no
        # Hermes profile, so an explicit engine="hermes" addressed to one is dead
        # on arrival ("Unknown agent"). The PowerShell helper auto-corrects at the
        # source, but a hand-written or legacy bus line can still arrive wrong —
        # hard-correct it here so the dispatch lands regardless of who fired it.
        from .subagent_client import _CLAUDE_ONLY_AGENTS
        if engine == "hermes" and to in _CLAUDE_ONLY_AGENTS:
            log.warning(
                "agent-bus: '%s' has no Hermes profile; overriding engine hermes -> claude",
                to,
            )
            engine = "claude"

        # Prepend context brief (first 2000 chars) only for the Hermes path —
        # the claude path reads the referenced brief itself via the Read tool,
        # so prepending would just bloat the prompt and dirty the brief slug.
        if context_brief and engine != "claude":
            brief_path = self._repo_root / context_brief
            try:
                ctx = brief_path.read_text(encoding="utf-8")[:2000]
                task = f"[Context from {context_brief}]\n{ctx}\n\n---\n\n{task}"
            except OSError:
                log.warning("agent-bus: context_brief not found: %s", context_brief)
        elif context_brief and engine == "claude":
            # The claude engine has the Read tool — don't inline the brief (bloats
            # the prompt + dirties the slug). Instead name the path so the agent
            # reads the upstream output itself. Without this, chained claude agents
            # (ultron/vision/dyno/outbound) get a task that says "the attached
            # research" with nothing attached.
            task = (
                f"{task}\n\n[Upstream brief — Read this file for the input to build on: "
                f"{context_brief}]"
            )

        if self._subagent is None:
            log.warning("agent-bus: no SubagentClient — cannot dispatch %s", to)
            return

        def _on_done(result, exc):
            if exc:
                log.error("agent-bus: dispatch to %s failed: %s", to, exc)
                self._append_result(msg["id"], to, "error", str(exc))
            else:
                log.info("agent-bus: dispatch to %s complete", to)
                self._append_result(msg["id"], to, "dispatched", "")
                # Pipeline cascade: fire any downstream agents now that this
                # agent's brief exists, passing it as their context_brief.
                self._maybe_chain(to, result)

        from .subagent_client import dispatch_async
        dispatch_async(
            self._subagent, to, task,
            on_done=_on_done, engine=engine, allowed_tools=allowed_tools,
        )

        # Emit handoff event to the WebSocket bus.
        self._emit_event({
            "type": "agent.handoff",
            "from": from_,
            "agent": to,
            "task": task[:120],
            "ts": int(time.time() * 1000),
        })

        # Slack ping for high-priority dispatches.
        if priority == "high" and self._slack is not None:
            self._slack.broadcast(f"[dispatch] {from_} → {to}: {task[:120]}")

    def _handle_escalate(self, msg: dict[str, Any]) -> None:
        """Write urgent finding to inbox.md + WebSocket event + status_bus dashboard card.

        Primary delivery is inbox.md (always works, no credentials). Slack is
        an optional supplement when configured.
        """
        from_ = msg.get("from", "agent")
        severity = msg.get("severity", "P?")
        surface = msg.get("surface", "unknown")
        headline = msg.get("headline", "")
        brief = msg.get("brief", "")
        ts = msg.get("ts", time.strftime("%Y-%m-%dT%H:%M:%S"))

        # Primary: write to inbox.md so Kenneth sees it on /morning or whenever
        # he reads the inbox — no credentials required.
        inbox_line = (
            f"[{ts}] [{severity}] {from_} escalation — {surface}: {headline}  "
            f"Brief: {brief}"
        )
        self._append_inbox(inbox_line)

        # Supplement: Slack if configured (no-op when tokens not set).
        if self._slack is not None:
            slack_text = f"*[{severity}] {from_} — {surface}*\n{headline}\nBrief: `{brief}`"
            self._slack.broadcast(slack_text)

        # WebSocket event for live orb/dashboard reactivity.
        self._emit_event({
            "type": "agent.escalate",
            "from": from_,
            "severity": severity,
            "surface": surface,
            "headline": headline,
            "brief": brief,
            "ts": int(time.time() * 1000),
        })

        # Dashboard notification card via status_bus (polled every 4s).
        bus = self._get_status_bus()
        if bus is not None:
            current = bus.snapshot().get("pending_escalations", [])
            entry = {
                "id": msg.get("id", ""),
                "from": from_,
                "severity": severity,
                "surface": surface,
                "headline": headline,
                "brief": brief,
                "ts": ts,
            }
            bus.update(pending_escalations=[entry] + current[:9])  # keep last 10

    def _handle_question(self, msg: dict[str, Any]) -> None:
        """Write agent question to inbox.md + status_bus; store reply routing state.

        Primary delivery is inbox.md and the dashboard's pending_questions card.
        Kenneth answers via the dashboard reply input → POST /api/agent-reply.
        Slack is an optional supplement when configured.
        """
        from_ = msg.get("from", "agent")
        question = msg.get("question", "")
        reply_file = msg.get("reply_file", "")
        brief = msg.get("brief", "")
        msg_id = msg.get("id", "")
        ts = msg.get("ts", time.strftime("%Y-%m-%dT%H:%M:%S"))

        # Path-traversal guard. reply_file comes from the bus message and is
        # attacker-influenceable (any agent that can append to the bus sets it).
        # The downstream sinks (dashboard /api/agent-reply, Slack reply) write
        # Kenneth's answer text to this path, so an uncontained path is an
        # arbitrary-file-write. Reject anything outside runtime/agent-replies/.
        safe_reply = self._safe_reply_path(reply_file)
        if safe_reply is None:
            log.error("agent-bus: question %s has unsafe/missing reply_file %r — dropping",
                      msg_id, reply_file)
            return
        reply_file = str(safe_reply)

        # Primary: inbox.md. Include the msg_id so Kenneth can reference it
        # if he wants to reply via CLI.
        inbox_line = (
            f"[{ts}] [QUESTION from {from_}] {question}  "
            f"(id: {msg_id} — answer via dashboard or: "
            f"write reply to runtime/agent-replies/{msg_id}.md)  "
            f"Brief: {brief}"
        )
        self._append_inbox(inbox_line)

        # Supplement: Slack when configured.
        if self._slack is not None:
            slack_text = (
                f"*[question from {from_}]*\n{question}"
                f"\n_Reply via dashboard or Slack thread._\nBrief: `{brief}`"
            )
            thread_ts = self._post_question_slack(slack_text)
        else:
            thread_ts = None

        # Store pending state for reply routing (dashboard or Slack thread).
        pending = {
            "msg_id": msg_id,
            "from": from_,
            "question": question,
            "reply_file": reply_file,
            "slack_thread_ts": thread_ts,
            "brief": brief,
            "ts": ts,
        }
        pending_path = self._pending_dir / f"{msg_id}.json"
        tmp = pending_path.with_suffix(".json.tmp")
        tmp.write_text(json.dumps(pending, indent=2), encoding="utf-8")
        os.replace(tmp, pending_path)

        # Dashboard notification card via status_bus.
        bus = self._get_status_bus()
        if bus is not None:
            current = bus.snapshot().get("pending_questions", [])
            entry = {
                "id": msg_id,
                "from": from_,
                "question": question[:200],
                "brief": brief,
                "ts": ts,
            }
            bus.update(pending_questions=[entry] + current[:9])

    # ------------------------------------------------------------------
    # Slack reply routing (called from SlackChannel._on_request)
    # ------------------------------------------------------------------

    def handle_slack_reply(self, thread_ts: str, text: str) -> bool:
        """Try to route a Slack thread reply to a pending question's reply_file.

        Returns True if the reply was routed (caller should NOT pass to orchestrator),
        False if no pending question matches this thread.
        """
        for pending_file in self._pending_dir.glob("*.json"):
            try:
                data = json.loads(pending_file.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                continue
            if data.get("slack_thread_ts") == thread_ts:
                # Re-check containment at the write sink (defense in depth — the
                # pending file is on disk and could have been tampered with).
                reply_file = self._safe_reply_path(data.get("reply_file", ""))
                if reply_file is None:
                    log.error("agent-bus: pending %s has unsafe reply_file — refusing write",
                              pending_file.name)
                    return False
                reply_file.parent.mkdir(parents=True, exist_ok=True)
                reply_file.write_text(text.strip(), encoding="utf-8")
                log.info(
                    "agent-bus: reply from Slack routed to %s (question from %s)",
                    reply_file, data.get("from"),
                )
                pending_file.unlink(missing_ok=True)
                # Ack back in Slack.
                if self._slack is not None:
                    self._slack.broadcast(
                        f"Got it — routing your answer to {data.get('from', 'the agent')}."
                    )
                # Remove from status_bus pending list.
                bus = self._get_status_bus()
                if bus is not None:
                    msg_id = data.get("msg_id", "")
                    current = bus.snapshot().get("pending_questions", [])
                    bus.update(pending_questions=[q for q in current if q.get("id") != msg_id])
                return True
        return False

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------

    def _safe_reply_path(self, reply_file: str) -> Optional[Path]:
        """Resolve reply_file and confirm it stays inside runtime/agent-replies/.

        Returns the resolved Path, or None if empty/unresolvable/escaping. The
        path-traversal guard for the agent-question reply loop: reply_file comes
        from a bus message (attacker-influenceable), and the reply sinks write
        Kenneth's answer text to it, so an uncontained path is an arbitrary-file
        write. Legit reply files (from Send-AgentQuestion) are absolute paths
        already under this dir, so they pass unchanged.
        """
        if not reply_file:
            return None
        base = self._replies_dir.resolve()
        try:
            resolved = Path(reply_file).resolve()
        except (OSError, ValueError, RuntimeError):
            return None
        if resolved == base or base in resolved.parents:
            return resolved
        return None

    def _append_inbox(self, line: str) -> None:
        """Append one line to inbox.md. The primary no-credentials delivery path."""
        inbox = self._repo_root / "inbox.md"
        try:
            # Guard against a missing trailing newline so the new entry can't
            # concatenate onto the last existing line.
            prefix = ""
            try:
                if inbox.exists() and inbox.stat().st_size > 0:
                    with open(inbox, "rb") as fr:
                        fr.seek(-1, os.SEEK_END)
                        if fr.read(1) != b"\n":
                            prefix = "\n"
            except OSError:
                pass
            with open(inbox, "a", encoding="utf-8") as f:
                f.write(prefix + line + "\n")
        except OSError:
            log.warning("agent-bus: failed to append to inbox.md")

    def _post_question_slack(self, text: str) -> Optional[str]:
        """Post to the Slack alerts channel (env JARVIS_ALERTS_CHANNEL) or DM.
        Returns the message ts for thread reply detection."""
        if self._slack is None or self._slack._web is None:
            return None
        alerts_channel = os.environ.get("JARVIS_ALERTS_CHANNEL", "").strip()
        try:
            if alerts_channel:
                resp = self._slack._web.chat_postMessage(channel=alerts_channel, text=text)
                return resp.get("ts")
            else:
                # Fall back to DM broadcast — ts not trackable across multiple DMs,
                # so questions via DM won't get reply-routing. Log a warning.
                log.warning(
                    "JARVIS_ALERTS_CHANNEL not set — question posted as DM broadcast; "
                    "Slack thread reply routing disabled for this question."
                )
                self._slack.broadcast(text)
                return None
        except Exception:
            log.exception("agent-bus: failed to post question to Slack")
            return None

    def _maybe_chain(self, upstream: str, result: Any) -> None:
        """Fire downstream agents in _CHAINS[upstream], passing the just-written
        brief as their context_brief. No-op if the agent has no downstream or the
        run produced no brief (e.g. inline build with no AgentResult)."""
        downstream = _CHAINS.get(upstream)
        if not downstream:
            return
        brief_rel = ""
        brief_path = getattr(result, "brief_path", None)
        if brief_path is not None:
            try:
                brief_rel = str(Path(brief_path).relative_to(self._repo_root)).replace("\\", "/")
            except (ValueError, TypeError):
                brief_rel = ""
        for spec in downstream:
            to = spec.get("to", "")
            task = spec.get("task", "")
            if not to or not task:
                continue
            self._append_dispatch(
                to=to,
                task=task,
                engine=spec.get("engine"),
                context_brief=brief_rel,
                from_=f"chain:{upstream}",
            )
            log.info("agent-bus: chained %s → %s", upstream, to)

    def _append_dispatch(
        self,
        *,
        to: str,
        task: str,
        engine: Optional[str] = None,
        context_brief: str = "",
        from_: str = "_chain",
        priority: str = "normal",
    ) -> None:
        """Append an agent.dispatch line to the bus. The watcher picks it up on
        the next tick — this is how the pipeline self-feeds."""
        append_dispatch(
            self._bus_file, to=to, task=task, engine=engine,
            context_brief=context_brief, from_=from_, priority=priority,
        )

    def _append_result(self, for_id: str, to: str, status: str, detail: str) -> None:
        """Write an agent.dispatch_result line to the bus (informational)."""
        ts = time.strftime("%Y-%m-%dT%H:%M:%S")
        obj = {
            "id": f"{ts}-watcher-result",
            "ts": ts,
            "from": "_watcher",
            "type": "agent.dispatch_result",
            "for_id": for_id,
            "to": to,
            "status": status,
            "detail": detail,
        }
        line = json.dumps(obj)
        try:
            with open(self._bus_file, "a", encoding="utf-8") as f:
                f.write(line + "\n")
        except OSError:
            log.warning("agent-bus: failed to append dispatch_result")

    def _emit_event(self, event: dict[str, Any]) -> None:
        """POST to the local WebSocket event bus (port 8300). Fire-and-forget."""
        import urllib.request
        import urllib.error
        try:
            body = json.dumps(event).encode("utf-8")
            req = urllib.request.Request(
                "http://127.0.0.1:8300/emit",
                data=body,
                headers={"Content-Type": "application/json"},
                method="POST",
            )
            urllib.request.urlopen(req, timeout=2)
        except Exception:
            pass  # event bus may not be running; never block the watcher

    def _get_status_bus(self):
        if self._status_bus is None:
            try:
                from .status_bus import get_bus
                self._status_bus = get_bus()
            except Exception:
                pass
        return self._status_bus


# ------------------------------------------------------------------
# Thin wrapper so _handle_dispatch can call the existing dispatch_async
# pattern without importing the whole subagent_client at module load time.
# ------------------------------------------------------------------

def dispatch_async(client: "SubagentClient", codename: str, task: str, *, on_done=None) -> None:
    """Fire-and-forget agent dispatch. Mirrors orchestrator.py's pattern."""
    import threading

    def _work() -> None:
        try:
            result = client.dispatch(codename, task)
            if on_done:
                on_done(result, None)
        except Exception as exc:
            log.exception("agent_bus dispatch_async %s failed", codename)
            if on_done:
                on_done(None, exc)

    threading.Thread(target=_work, name=f"bus-dispatch-{codename}", daemon=True).start()
