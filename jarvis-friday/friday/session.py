"""The meeting session — everything that has to be true at once.

Capture → transcribe → transcript → (trigger | auto-assist | on-demand ask) → HUD.

States:
    idle    — listening only for the arm phrase, nothing recorded, no tokens spent
    armed   — transcribing, HUD up, answers on demand
    ended   — recap written, transcript saved

Cost posture: idle costs nothing but CPU. Armed costs nothing until an answer is
requested. Auto-assist is the only path that spends tokens without a keypress,
it is off by default, it is rate-limited, and it runs a free local cue check
before it spends anything.
"""
from __future__ import annotations

import json
import threading
import time
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

from . import overlay as ov
from .audio import ME, THEM, Capture
from .brain import Brain, looks_like_cue
from .config import REPO, Config
from .connectors import MeetingNow, calendar_snapshot
from .fastbrain import FastBrain, needs_lookup
from .overlay import Hud
from .stt import Transcriber
from .transcript import Transcript

IDLE, ARMED, ENDED = "idle", "armed", "ended"


@dataclass
class SessionMeta:
    title: str = "Meeting"
    source: str = "manual"          # manual | phrase | calendar | control
    started_at: float = 0.0


class Session:
    def __init__(self, cfg: Config, hud: Hud):
        self.cfg = cfg
        self.hud = hud
        self.state = IDLE
        self.meta = SessionMeta()
        self.transcript = Transcript()
        self.capture = Capture(cfg.audio)
        self.stt = Transcriber(cfg.whisper)
        self.brain = Brain(cfg.brain)          # deep lane: connectors, ~30s
        self.fast = FastBrain()                # fast lane: no tools, sub-second
        self.auto = cfg.assist.auto
        self.calendar: MeetingNow | None = None
        # Last answer, mirrored for /status so the cockpit (or a phone on
        # Tailscale) can read what the HUD is showing without a screen share.
        self.last_answer: dict | None = None

        self._stop = threading.Event()
        self._last_auto = 0.0
        self._busy = threading.Lock()
        self._threads: list[threading.Thread] = []

    # ── lifecycle ────────────────────────────────────────────────────────────

    def start(self) -> None:
        """Boot capture + workers. Runs from idle; arming is a separate step."""
        status = self.capture.start()
        self._spawn(self._stt_worker, "friday-stt")
        self._spawn(self._warmup, "friday-warmup")
        if self.cfg.trigger.calendar_autoarm:
            self._spawn(self._calendar_worker, "friday-calendar")
        self.hud.set_banner(self.capture.banner())
        self._paint()
        listening = [k for k, v in status.items() if v.live]
        if not listening:
            self.hud.set_answer(
                "No audio input opened. FRIDAY cannot hear anything.\n\n"
                "Check Windows Sound settings, then restart.", "bad")
            self.hud.show()

    def _spawn(self, fn, name: str) -> None:
        t = threading.Thread(target=fn, name=name, daemon=True)
        t.start()
        self._threads.append(t)

    def _warmup(self) -> None:
        try:
            self.stt.warmup()
        except Exception as e:
            self.hud.set_banner(f"whisper failed to load: {e}")

    def shutdown(self) -> None:
        self._stop.set()
        self.brain.cancel()
        self.capture.stop()

    # ── arm / disarm ─────────────────────────────────────────────────────────

    def arm(self, source: str = "manual", title: str | None = None) -> None:
        if self.state == ARMED:
            return
        self.state = ARMED
        self.transcript = Transcript()
        self.meta = SessionMeta(title=title or "Meeting", source=source,
                                started_at=time.time())
        self.hud.show()
        self.hud.set_answer(
            f"Armed — {source}.\n\nListening. "
            f"{self._key('ask')} for an answer, {self._key('end')} to close out.", "dim")
        self._paint()

    def disarm(self) -> None:
        if self.state != ARMED:
            return
        self.state = IDLE
        self.brain.cancel()
        self._paint()
        self.hud.set_answer("Disarmed. Transcript kept in memory until you end the session.", "dim")

    def toggle_arm(self) -> None:
        self.arm("hotkey") if self.state != ARMED else self.disarm()

    def toggle_auto(self) -> None:
        self.auto = not self.auto
        self._paint()
        self.hud.set_answer(
            "Auto-assist ON — FRIDAY will speak up on its own when the other side "
            "asks something. Each fire is a real Claude call."
            if self.auto else
            "Auto-assist OFF — answers only when you press the key.", "dim")

    # ── audio → text ─────────────────────────────────────────────────────────

    def _stt_worker(self) -> None:
        while not self._stop.is_set():
            try:
                chunk = self.capture.chunks.get(timeout=0.5)
            except Exception:
                continue
            try:
                text = self.stt.transcribe(chunk.audio)
            except Exception as e:
                self.hud.set_banner(f"transcription error: {e}")
                continue
            if not text:
                continue

            if self.state != ARMED:
                # Idle: the only thing we look for is the arm phrase, spoken by you.
                if chunk.speaker == ME and self._is_arm_phrase(text):
                    self.arm("phrase")
                continue

            turn = self.transcript.add(chunk.speaker, text, chunk.started_at, chunk.seconds)
            if not turn:
                continue
            self.hud.set_heard(f"{turn.label()}: {turn.text[-160:]}")
            self._paint()

            if chunk.speaker == ME and self._is_end_phrase(text):
                self.end()
                continue
            if self.auto and chunk.speaker == THEM:
                self._maybe_auto(turn.text)

    def _is_arm_phrase(self, text: str) -> bool:
        t = text.lower()
        if any(p in t for p in self.cfg.trigger.phrases):
            return True
        return self.cfg.trigger.bare_meeting_word and "meeting" in t

    @staticmethod
    def _is_end_phrase(text: str) -> bool:
        t = text.lower()
        return "friday end meeting" in t or "friday, end meeting" in t

    # ── answering ────────────────────────────────────────────────────────────

    def _maybe_auto(self, their_text: str) -> None:
        if time.time() - self._last_auto < self.cfg.assist.min_interval_seconds:
            return
        if not looks_like_cue(their_text, self.cfg.assist.cues):
            return
        self._last_auto = time.time()
        self.ask(kind="auto")

    def ask(self, kind: str = "ask", question: str | None = None,
            deep: bool | None = None) -> None:
        """deep=None routes automatically: anything that turns on a real record
        (calendar, a note, what was agreed) goes to the connector lane; anything
        that is reasoning goes to the fast lane, which answers in under a second."""
        if self.state != ARMED and kind != "recap":
            self.arm("hotkey")
        if deep is None:
            tail = " ".join(t.text for t in self.transcript.last(2))
            deep = kind == "recap" or needs_lookup(question, tail)
        threading.Thread(target=self._ask_blocking, args=(kind, question, deep),
                         name="friday-ask", daemon=True).start()

    def _ask_blocking(self, kind: str, question: str | None, deep: bool) -> None:
        if not self._busy.acquire(blocking=False):
            self.brain.cancel()                      # newest question wins
            self._busy.acquire()
        try:
            self.hud.show()
            lane = "deep" if deep else "fast"
            self.hud.set_state(f"thinking · {lane}", ov.ACCENT, self._meta_line())
            if kind != "auto":
                self.hud.set_answer("…", "dim")

            transcript_text = self.transcript.render(
                self.cfg.brain.context_seconds, self.cfg.brain.context_max_chars)
            prompt = self.brain.build_prompt(
                kind, transcript_text, question,
                self.calendar.note() if self.calendar else None,
            )
            # Auto-assist does not stream: it may conclude "(nothing needed)", and a
            # half-written answer flashing on the HUD mid-sentence is worse than silence.
            stream = None if kind == "auto" else (lambda t: self.hud.set_answer(t))

            tools_used: list[str] = []
            if deep:
                ans = self.brain.ask(kind, prompt, on_delta=stream)
                tools_used = ans.tools_used
                source = f"claude/{self.cfg.brain.model}"
            else:
                ans = self.fast.ask(prompt, on_delta=stream)
                source = f"{ans.provider}/{ans.model}" if ans.provider else "fast"
                # The fast lane knows when it is out of its depth. Escalate rather
                # than leave "unverified" sitting on the HUD as if it were an answer.
                if not ans.error and "unverified" in ans.text.lower()[:60] and kind != "auto":
                    self.hud.set_state("thinking · deep", ov.ACCENT, self._meta_line())
                    ans = self.brain.ask(kind, prompt, on_delta=stream)
                    tools_used = ans.tools_used
                    source = f"claude/{self.cfg.brain.model} (escalated)"
                    deep = True

            text = (ans.text or "").strip()
            if ans.error:
                self.hud.set_answer(f"FRIDAY could not answer.\n\n{ans.error}", "bad")
            elif kind == "auto" and text.lower().startswith("(nothing needed)"):
                pass          # auto-assist decided there was nothing worth saying — leave the panel alone
            else:
                suffix = ""
                if tools_used:
                    used = ", ".join(sorted({t.split("__")[-1] for t in tools_used}))
                    suffix = f"\n\n— checked: {used}"
                self.hud.set_answer(text + suffix)
            self.last_answer = {
                "kind": kind, "question": question, "lane": "deep" if deep else "fast",
                "source": source, "text": text, "error": ans.error,
                "tools_used": tools_used, "seconds": round(ans.elapsed, 1),
                "at": time.time(),
            }
            self._paint(extra=f"{lane} {ans.elapsed:.1f}s")
        finally:
            self._busy.release()

    # ── end + recap ──────────────────────────────────────────────────────────

    def end(self) -> None:
        if self.state != ARMED:
            self.hud.set_answer("Nothing armed — nothing to close out.", "dim")
            return
        self.state = ENDED
        self._paint()
        threading.Thread(target=self._end_blocking, name="friday-recap", daemon=True).start()

    def _end_blocking(self) -> None:
        stats = self.transcript.stats()
        stamp = datetime.now().strftime("%Y-%m-%d-%H%M")
        out_dir = self.cfg.session.dir_path()
        base = f"{stamp}-{_slug(self.meta.title)}"

        (out_dir / f"{base}.transcript.md").write_text(
            f"# {self.meta.title} — transcript\n\n"
            f"Started {datetime.fromtimestamp(self.meta.started_at):%Y-%m-%d %H:%M} "
            f"· {stats['minutes']} min · {stats['turns']} turns · armed by {self.meta.source}\n\n"
            f"{self.transcript.full()}\n",
            encoding="utf-8")
        (out_dir / f"{base}.meta.json").write_text(
            json.dumps({**stats, "title": self.meta.title, "source": self.meta.source,
                        "started_at": self.meta.started_at,
                        "heard_them": self.capture.hearing_them()}, indent=2),
            encoding="utf-8")

        if not self.cfg.session.write_recap or stats["turns"] == 0:
            self.hud.set_answer(
                f"Session closed. Transcript saved.\n{out_dir / (base + '.transcript.md')}"
                + ("\n\nNo speech was captured, so there is no recap to write." if not stats["turns"] else ""),
                "dim")
            self.state = IDLE
            self._paint()
            return

        self.hud.set_state("writing recap", ov.ACCENT, self._meta_line())
        prompt = self.brain.build_prompt(
            "recap",
            self.transcript.render(24 * 3600, self.cfg.brain.context_max_chars * 3),
            None,
            self.calendar.note() if self.calendar else None,
        )
        ans = self.brain.ask("recap", prompt, on_delta=lambda t: self.hud.set_answer(t))

        if ans.error:
            self.hud.set_answer(f"Transcript saved, recap failed.\n\n{ans.error}", "bad")
        else:
            recap_path = out_dir / f"{base}.recap.md"
            recap_path.write_text(
                f"# {self.meta.title} — recap\n\n"
                f"{datetime.fromtimestamp(self.meta.started_at):%Y-%m-%d %H:%M} · "
                f"{stats['minutes']} min · {stats['you']} turns you / {stats['them']} them"
                + ("" if self.capture.hearing_them()
                   else "\n\n> System audio was not captured — this recap reflects only Kenneth's side of the call.")
                + f"\n\n{ans.text.strip()}\n\n---\nTranscript: `{base}.transcript.md`\n",
                encoding="utf-8")
            if self.cfg.session.recap_to_inbox:
                _append_inbox(self.meta.title, recap_path, stats)
            self.hud.set_answer(f"{ans.text.strip()}\n\n— saved to {recap_path.name}")

        self.state = IDLE
        self._paint()

    # ── HUD painting ─────────────────────────────────────────────────────────

    _KEY_DEFAULTS = {"ask": "ctrl+alt+space", "deep": "ctrl+alt+d", "arm": "ctrl+alt+m",
                     "auto": "ctrl+alt+a", "hide": "ctrl+alt+h", "end": "ctrl+alt+x"}

    def _key(self, name: str) -> str:
        raw = (self.cfg.raw.get("hotkeys") or {})
        spec = str(raw.get(name) or self._KEY_DEFAULTS.get(name, name))
        return spec.replace("ctrl+alt+", "^A-").replace("ctrl+", "^").replace("alt+", "A-")

    def _meta_line(self) -> str:
        s = self.transcript.stats()
        bits = [f"{s['minutes']}m", f"{s['turns']} turns"]
        if self.auto:
            bits.append("auto")
        if not self.capture.hearing_them():
            bits.append("mic-only")
        return " · ".join(bits)

    def _paint(self, extra: str = "") -> None:
        color = {IDLE: ov.DIM, ARMED: ov.GOOD, ENDED: ov.ACCENT}.get(self.state, ov.DIM)
        label = {IDLE: "idle — say the arm phrase", ARMED: "live", ENDED: "closing"}.get(self.state, self.state)
        meta = self._meta_line() + (f" · {extra}" if extra else "")
        self.hud.set_state(label, color, meta)
        self.hud.set_footer(
            f"{self._key('ask')} answer  ·  {self._key('deep')} deep  ·  "
            f"{self._key('auto')} auto  ·  {self._key('hide')} hide  ·  {self._key('end')} end"
        )

    # ── calendar auto-arm ────────────────────────────────────────────────────

    def _calendar_worker(self) -> None:
        mcp = self.cfg.brain.mcp_config_path()
        if not mcp:
            return
        lead = self.cfg.trigger.calendar_lead_minutes
        while not self._stop.wait(5):
            try:
                snap = calendar_snapshot(mcp, grace_minutes=max(1, lead))
            except Exception:
                snap = None
            if snap:
                self.calendar = snap
                if snap.ok and self.state == IDLE and snap.current:
                    # unfenced: this becomes a window title and a filename
                    self.arm("calendar", title=snap.title() or "Meeting")
            self._stop.wait(max(30, self.cfg.trigger.calendar_poll_seconds))


def _slug(text: str) -> str:
    keep = [c.lower() if c.isalnum() else "-" for c in (text or "meeting")]
    out = "".join(keep).strip("-")
    while "--" in out:
        out = out.replace("--", "-")
    return (out or "meeting")[:48]


def _append_inbox(title: str, recap_path: Path, stats: dict) -> None:
    """One line into JARVIS's inbox so /morning routes it like anything else.
    Failure here is never allowed to lose the recap — the file is already on disk."""
    try:
        inbox = REPO / "inbox.md"
        line = (f"- Meeting recap — {title} ({stats['minutes']}m, {stats['turns']} turns) "
                f"→ `{recap_path.relative_to(REPO) if recap_path.is_relative_to(REPO) else recap_path}`\n")
        with inbox.open("a", encoding="utf-8") as f:
            f.write(line)
    except Exception:
        pass
