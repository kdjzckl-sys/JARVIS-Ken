"""The meeting session — everything that has to be true at once.

Capture → transcribe → transcript → (trigger | auto-assist | on-demand ask) → HUD.

States:
    idle    — listening only for the arm phrase, nothing recorded, no tokens spent.
              If a session is still OPEN (it was disarmed, not ended) it is
              "paused": arming resumes it with its transcript, ending closes it out.
    armed   — transcribing, HUD up, answers on demand
    ended   — the recap is being written from a snapshot; a new session may
              already be armed while it finishes

Cost posture: idle costs nothing but CPU. Armed costs nothing until an answer is
requested. Auto-assist is the only path that spends tokens without a keypress,
it is off by default, it is rate-limited, and it runs a free local cue check
before it spends anything.
"""
from __future__ import annotations

import json
import re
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
from .fastbrain import FastBrain, flags_unverified, needs_lookup
from .overlay import Hud
from .stt import Transcriber
from .transcript import NOTHING_YET, Transcript
from .warmbrain import FAILED as WARM_FAILED
from .warmbrain import READY as WARM_READY
from .warmbrain import WarmBrain

IDLE, ARMED, ENDED = "idle", "armed", "ended"


@dataclass
class SessionMeta:
    title: str = "Meeting"
    source: str = "manual"          # manual | phrase | calendar | control
    started_at: float = 0.0


_MD_EMPH = re.compile(r"\*\*|__")
# *italic*: a pair hugging non-space text, not touching a word or another star,
# so "2*3", "a*b*c" and a "* bullet" survive.
_MD_ITAL = re.compile(r"(?<![\w*])\*(?=[^\s*])([^*\n]+?)(?<=[^\s*])\*(?![\w*])")
_MD_HEAD = re.compile(r"(?m)^[ \t]{0,3}#{1,6}[ \t]+")


def hud_text(text: str) -> str:
    """The HUD is a plain Tk text box: markdown bold, italics and headings
    render as literal asterisks and pound signs — noise when read at a glance
    mid-call. (Recaps stay markdown: they are saved as .md files.)"""
    out = _MD_EMPH.sub("", text or "")
    return _MD_HEAD.sub("", _MD_ITAL.sub(r"\1", out))


def _norm(text: str) -> str:
    """Lowercase, punctuation to spaces, whitespace collapsed. Whisper renders
    the same spoken words as "Friday, end meeting.", "Friday. End meeting!" or
    "friday end-meeting"; phrase matching has to see them as one thing."""
    return " ".join(re.sub(r"[^a-z0-9]+", " ", (text or "").lower()).split())


# Whisper base.en hears "end" as "and" — measured: "Friday, end meeting." came
# back "Friday, and meeting." So the "and" form is accepted, but ONLY as the
# whole utterance: matched anywhere it would close a meeting on "...free Friday
# and meeting Tuesday works".
_END_ANYWHERE = ("friday end meeting", "friday end the meeting")
_END_WHOLE = {"friday and meeting", "friday and the meeting",
              "ok friday and meeting", "okay friday and meeting", "hey friday and meeting"}


def is_end_phrase(text: str) -> bool:
    t = _norm(text)
    return any(p in t for p in _END_ANYWHERE) or t in _END_WHOLE


def is_arm_phrase(text: str, phrases: list[str], bare_meeting_word: bool = False) -> bool:
    t = _norm(text)
    if any(_norm(p) and _norm(p) in t for p in phrases):
        return True
    return bare_meeting_word and "meeting" in t.split()


class Session:
    def __init__(self, cfg: Config, hud: Hud):
        self.cfg = cfg
        self.hud = hud
        self.state = IDLE
        self.meta = SessionMeta()
        self.transcript = Transcript()
        self.capture = Capture(cfg.audio)
        self.stt = Transcriber(cfg.whisper)
        self.brain = Brain(cfg.brain)          # deep lane: connectors, ~10-30s
        # The recap gets its own CLI handle. A Brain kills its previous process
        # when asked again ("newest question wins"); sharing one meant a question
        # asked while the recap was being written silently killed the recap.
        self.recap_brain = Brain(cfg.brain)
        # Warm lane: one persistent `claude -p` (Anthropic, no tools), booted on
        # arm. What the answer key and auto-assist hit first, ~1.5s.
        self.warm = WarmBrain(cfg.fast, cli=cfg.brain.cli)
        self.warm.on_change = self._on_warm
        # Third-party fast lane: no tools. Consulted ONLY when the warm lane is
        # disabled in config, and gated to an empty chain today (Ultron P0-1/P1-1).
        self.fast = FastBrain()
        self.auto = cfg.assist.auto
        self.calendar: MeetingNow | None = None
        # Last answer, mirrored for /status so the cockpit (or a phone on
        # Tailscale) can read what the HUD is showing without a screen share.
        self.last_answer: dict | None = None

        self._open = False                     # a session exists and has not been ended
        self._lock = threading.RLock()         # every state transition
        self._stop = threading.Event()
        self._last_auto = 0.0
        self._busy = threading.Lock()          # one answer computed at a time
        self._recap_lock = threading.Lock()    # one recap written at a time
        self._ask_gen = 0                      # bumps on every ask; older asks go quiet
        self._cal_seen: set[str] = set()       # calendar events already handled
        self._threads: list[threading.Thread] = []
        self._last_extra = ""

    @property
    def paused(self) -> bool:
        return self.state == IDLE and self._open

    # ── lifecycle ────────────────────────────────────────────────────────────

    def start(self) -> None:
        """Boot capture + workers. Runs from idle; arming is a separate step."""
        status = self.capture.start()
        self._spawn(self._stt_worker, "friday-stt")
        self._spawn(self._warmup, "friday-warmup")
        if self.cfg.trigger.calendar_autoarm:
            self._spawn(self._calendar_worker, "friday-calendar")
        self.hud.set_banner(self._banner())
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
        """close(), not cancel(): a recap thread that is still spawning its CLI
        must not start one after FRIDAY is gone. A recap in flight is dropped;
        its transcript is already on disk."""
        self._stop.set()
        self.warm.shutdown()
        self.brain.close()
        self.recap_brain.close()
        self.capture.stop()

    def status_dict(self) -> dict:
        cap = self.capture
        cal = self.calendar
        return {
            "state": self.state,
            "paused": self.paused,
            "auto_assist": self.auto,
            "title": self.meta.title,
            "armed_by": self.meta.source,
            "transcript": self.transcript.stats(),
            "audio": {k: {"device": v.device_name, "live": v.live, "detail": v.detail}
                      for k, v in cap.status.items()},
            "hearing_other_side": cap.hearing_them(),
            "last_answer": self.last_answer,
            "warm": self.warm.status(),
            "calendar": (None if cal is None else {
                "ok": cal.ok, "reason": cal.reason, "note": cal.note(),
            }),
        }

    # ── arm / disarm ─────────────────────────────────────────────────────────

    def arm(self, source: str = "manual", title: str | None = None) -> None:
        title = str(title).strip()[:120] if title not in (None, "") else None
        with self._lock:
            if self.state == ARMED:
                return
            resumed = self._open and self.state == IDLE
            if resumed:
                if title:
                    self.meta.title = title
            else:
                # Fresh session. If a recap is still being written (ENDED), it
                # works from its own snapshot, so replacing these is safe.
                self.transcript = Transcript()
                self.meta = SessionMeta(title=title or "Meeting", source=source,
                                        started_at=time.time())
            self._open = True
            self.state = ARMED
        self.warm.start()                      # background boot; arming never waits on it
        self.hud.show()
        self.hud.set_answer(
            (f"Resumed — {source}. Transcript kept.\n\n" if resumed else f"Armed — {source}.\n\nListening. ")
            + f"{self._key('ask')} for an answer, {self._key('end')} to close out.", "dim")
        self._paint()

    def disarm(self) -> None:
        with self._lock:
            if self.state != ARMED:
                return
            self.state = IDLE                  # paused: _open stays True
            # An answer still in flight goes quiet, as it does on end(). Killing
            # the deep CLI without this painted "FRIDAY could not answer" over
            # the "Paused" message.
            self._ask_gen += 1
        self.brain.cancel()
        self.warm.close()                      # no warm process outlives the armed state
        self._paint()
        self.hud.set_answer(
            f"Paused. Transcript kept — {self._key('arm')} resumes, {self._key('end')} closes out.", "dim")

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
            self.on_text(chunk.speaker, text, chunk.started_at, chunk.seconds)

    def on_text(self, speaker: str, text: str, at: float | None = None, seconds: float = 0.0) -> None:
        """One transcribed utterance. Split out of the worker so it is testable
        without audio."""
        if self.state != ARMED:
            # Idle: the only thing we look for is the arm phrase, spoken by you.
            if speaker == ME and self._is_arm_phrase(text):
                self.arm("phrase")
            return

        turn = self.transcript.add(speaker, text, at, seconds)
        if not turn:
            return
        self.hud.set_heard(f"{turn.label()}: {turn.text[-160:]}")
        self._paint()

        if speaker == ME and is_end_phrase(text):
            self.end()
            return
        if self.auto and speaker == THEM:
            self._maybe_auto(turn.text)

    def _is_arm_phrase(self, text: str) -> bool:
        return is_arm_phrase(text, self.cfg.trigger.phrases, self.cfg.trigger.bare_meeting_word)

    @staticmethod
    def _is_end_phrase(text: str) -> bool:
        return is_end_phrase(text)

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
        that is reasoning goes to the fast lane, which answers in about a second.

        Newest question wins: an ask supersedes every earlier one. A superseded
        ask stops streaming, paints nothing, and records nothing."""
        if self.state != ARMED:
            self.arm("hotkey")
        if deep is None:
            tail = " ".join(t.text for t in self.transcript.last(2))
            deep = needs_lookup(question, tail)
        with self._lock:
            self._ask_gen += 1
            gen = self._ask_gen
        self.brain.cancel()                    # a deep answer in flight is now stale
        threading.Thread(target=self._ask_blocking, args=(kind, question, bool(deep), gen),
                         name="friday-ask", daemon=True).start()

    def _ask_blocking(self, kind: str, question: str | None, deep: bool, gen: int) -> None:
        def stale() -> bool:
            return gen != self._ask_gen

        with self._busy:
            if stale():
                return
            self.hud.show()
            # deep: connectors. warm: the persistent Anthropic process. fast: the
            # gated third-party chain, reached only with the warm lane disabled.
            lane = "deep" if deep else ("warm" if self.warm.enabled else "fast")
            self.hud.set_state(f"thinking · {lane}", ov.ACCENT, self._meta_line())
            if kind != "auto":
                self.hud.set_answer("…", "dim")

            transcript_text = self.transcript.render(
                self.cfg.brain.context_seconds, self.cfg.brain.context_max_chars)
            if transcript_text == NOTHING_YET and not question:
                # Nothing heard and nothing typed: there is no question to answer.
                # A model handed an empty transcript answered anyway (2026-10-13,
                # it told Kenneth to say "No transcript yet" to the other side).
                msg = (f"Nothing heard yet, so there is nothing to answer.\n\n"
                       f"{self._key('ask')} again once they have asked something.")
                self.hud.set_answer(msg, "dim")
                self.last_answer = {
                    "kind": kind, "question": question, "lane": "none", "source": "local",
                    "text": msg, "error": None, "tools_used": [], "seconds": 0.0,
                    "fallback": None, "at": time.time(),
                }
                self._paint()
                return
            # Two prompts (Ultron P0-1, 2026-10-14). The calendar title is the most
            # counterparty-identifying string FRIDAY holds, so the THIRD-PARTY fast
            # prompt is built WITHOUT it. The deep and warm lanes are both Anthropic
            # under the subscription auth, so they keep the note.
            prompt = self.brain.build_prompt(
                kind, transcript_text, question,
                self.calendar.note() if self.calendar else None,
            )
            fast_prompt = self.brain.build_prompt(kind, transcript_text, question, None)

            # Auto-assist does not stream: it may conclude "(nothing needed)", and a
            # half-written answer flashing on the HUD mid-sentence is worse than silence.
            def stream(t: str) -> None:
                if kind != "auto" and not stale():
                    self.hud.set_answer(hud_text(t))

            tools_used: list[str] = []
            fallback = None
            if deep:
                ans = self.brain.ask(kind, prompt, on_delta=stream, stop=stale)
                tools_used = ans.tools_used
                source = f"claude/{self.cfg.brain.model}"
            elif lane == "warm":
                # Not streamed, for the same reason as the fast lane below: the
                # "unverified — hit deep" hand-off can arrive after an invented
                # number. The warm answer lands in ~1.5s; painting it once, after
                # the check, costs ~0.5s against first-token streaming.
                ans = self.warm.ask(prompt, on_delta=None, stop=stale)
                source = f"claude/{self.warm.model} (warm)"
                if stale():
                    return
                if kind != "auto":
                    if ans.error:
                        fallback = f"warm lane down: {ans.error[:160]}"
                    elif flags_unverified(ans.text):
                        fallback = "escalated"
                if fallback:
                    self.hud.set_answer(
                        "Warm lane can't verify that. Checking with the connector lane…"
                        if fallback == "escalated" else
                        f"Warm lane unavailable ({ans.error[:80]}). Asking the connector lane…", "dim")
                    self.hud.set_state("thinking · deep", ov.ACCENT, self._meta_line())
                    ans = self.brain.ask(kind, prompt, on_delta=stream, stop=stale)
                    tools_used = ans.tools_used
                    source = (f"claude/{self.cfg.brain.model} "
                              f"({'escalated' if fallback == 'escalated' else 'warm lane down'})")
                    deep = True
            else:
                # Not streamed. The fast lane can put its "unverified" hand-off at
                # the END of an answer, after an invented number; streamed, that
                # number was on the HUD before the flag arrived. The whole answer
                # takes 1-3s, so painting it once, after the check, costs little.
                ans = self.fast.ask(fast_prompt, on_delta=None, stop=stale)
                source = f"{ans.provider}/{ans.model}" if ans.provider else "fast"
                if stale():
                    return
                # The fast lane knows when it is out of its depth — escalate rather
                # than leave "unverified" on the HUD as if it were an answer. And if
                # every free provider is down, the deep lane answers instead of an
                # error: the whole chain died once already (2026-10).
                if kind != "auto":
                    if ans.error:
                        fallback = f"fast lane down: {ans.error[:160]}"
                    elif flags_unverified(ans.text):
                        fallback = "escalated"
                if fallback:
                    self.hud.set_answer(
                        "Fast lane can't verify that. Checking with the connector lane…"
                        if fallback == "escalated" else "Fast lane down. Asking the connector lane…", "dim")
                    self.hud.set_state("thinking · deep", ov.ACCENT, self._meta_line())
                    ans = self.brain.ask(kind, prompt, on_delta=stream, stop=stale)
                    tools_used = ans.tools_used
                    source = (f"claude/{self.cfg.brain.model} "
                              f"({'escalated' if fallback == 'escalated' else 'fast lane down'})")
                    deep = True

            if stale():
                return                         # superseded mid-flight: say nothing

            text = hud_text((ans.text or "").strip())
            lane = "deep" if deep else lane
            if kind == "auto" and not deep and not ans.error and flags_unverified(text):
                # Auto-assist does not escalate on its own (each deep call is a real
                # spend). It must not paint an answer the fast lane itself flagged.
                text = f"That needs a real lookup. {self._key('deep')} checks it."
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
                "kind": kind, "question": question, "lane": lane,
                "source": source, "text": text, "error": ans.error,
                "tools_used": tools_used, "seconds": round(ans.elapsed, 1),
                "fallback": fallback, "at": time.time(),
            }
            self._paint(extra=f"{lane} {ans.elapsed:.1f}s")

    # ── end + recap ──────────────────────────────────────────────────────────

    def end(self) -> None:
        """Close out the open session — armed OR paused. The recap is written
        from a snapshot, so arming a new meeting while it is still being written
        cannot clobber it, and it cannot clobber the new meeting."""
        with self._lock:
            if not self._open or self.state == ENDED:
                self.hud.set_answer("Nothing armed — nothing to close out.", "dim")
                return
            snap = {
                "transcript": self.transcript,
                "meta": self.meta,
                "heard_them": self.capture.hearing_them(),
                "note": self.calendar.note() if self.calendar else None,
            }
            self._open = False
            self.state = ENDED
            self._ask_gen += 1                 # any answer still in flight is moot
        self.brain.cancel()
        self.warm.close()
        self._paint()
        threading.Thread(target=self._end_blocking, args=(snap,),
                         name="friday-recap", daemon=True).start()

    def _end_blocking(self, snap: dict) -> None:
        transcript: Transcript = snap["transcript"]
        meta: SessionMeta = snap["meta"]
        try:
            self._write_closeout(transcript, meta, snap)
        except Exception as e:
            # Never strand the session in "ended": that state blocks nothing
            # else, but it lies on the HUD and in /status forever.
            self.hud.set_answer(f"Close-out failed: {type(e).__name__}: {e}", "bad")
        finally:
            with self._lock:
                if self.state == ENDED:        # a new session may already be armed
                    self.state = IDLE
            self._paint()

    def _write_closeout(self, transcript: Transcript, meta: SessionMeta, snap: dict) -> None:
        stats = transcript.stats()
        stamp = datetime.now().strftime("%Y-%m-%d-%H%M")
        out_dir = self.cfg.session.dir_path()
        base = _claim_base(
            out_dir, f"{stamp}-{_slug(meta.title)}",
            f"# {meta.title} — transcript\n\n"
            f"Started {datetime.fromtimestamp(meta.started_at):%Y-%m-%d %H:%M} "
            f"· {stats['minutes']} min · {stats['turns']} turns · armed by {meta.source}\n\n"
            f"{transcript.full()}\n")
        (out_dir / f"{base}.meta.json").write_text(
            json.dumps({**stats, "title": meta.title, "source": meta.source,
                        "started_at": meta.started_at,
                        "heard_them": snap["heard_them"]}, indent=2),
            encoding="utf-8")

        if not self.cfg.session.write_recap or stats["turns"] == 0:
            self.hud.set_answer(
                f"Session closed. Transcript saved.\n{out_dir / (base + '.transcript.md')}"
                + ("\n\nNo speech was captured, so there is no recap to write." if not stats["turns"] else ""),
                "dim")
            return

        self.hud.set_state("writing recap", ov.ACCENT, self._meta_line())
        prompt = self.recap_brain.build_prompt(
            "recap",
            transcript.render(24 * 3600, self.cfg.brain.context_max_chars * 3),
            None,
            snap["note"],
        )
        # Serialized: end -> arm -> end in quick succession must queue the second
        # recap, not let it kill the first one's CLI process.
        with self._recap_lock:
            ans = self.recap_brain.ask("recap", prompt, on_delta=lambda t: self.hud.set_answer(hud_text(t)))

        if ans.error:
            self.hud.set_answer(f"Transcript saved, recap failed.\n\n{ans.error}", "bad")
            return
        recap_path = out_dir / f"{base}.recap.md"
        recap_path.write_text(
            f"# {meta.title} — recap\n\n"
            f"{datetime.fromtimestamp(meta.started_at):%Y-%m-%d %H:%M} · "
            f"{stats['minutes']} min · {stats['you']} turns you / {stats['them']} them"
            + ("" if snap["heard_them"]
               else "\n\n> System audio was not captured — this recap reflects only Kenneth's side of the call.")
            + f"\n\n{ans.text.strip()}\n\n---\nTranscript: `{base}.transcript.md`\n",
            encoding="utf-8")
        if self.cfg.session.recap_to_inbox:
            _append_inbox(meta.title, recap_path, stats)
        self.hud.set_answer(f"{hud_text(ans.text.strip())}\n\n— saved to {recap_path.name}")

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
        warm = self._warm_bit()
        if warm:
            bits.append(warm)
        return " · ".join(bits)

    def _warm_bit(self) -> str:
        """Which lane fast questions will actually hit, said on the HUD."""
        w = self.warm
        if not w.enabled:
            return ""
        if w.state == WARM_READY and w.boot_seconds is not None:
            return f"warm (boot {w.boot_seconds:.1f}s)"
        if w.state == WARM_FAILED:
            return "warm DOWN → deep"
        return "warm booting" if self.state == ARMED else ""

    def _banner(self) -> str | None:
        """Capture problems, plus a warm lane that could not start. Never silent:
        a dead warm lane means every fast question waits on the deep lane."""
        parts = [self.capture.banner()]
        w = self.warm
        if w.enabled and w.state == WARM_FAILED:
            parts.append(f"WARM LANE DOWN — {(w.last_error or 'unknown')[:90]}. "
                         f"Fast questions go to the deep lane (~30s).")
        parts = [x for x in parts if x]
        return "  ·  ".join(parts) if parts else None

    def _on_warm(self) -> None:
        """Warm-lane state changed (booted, failed, respawned): repaint."""
        try:
            self.hud.set_banner(self._banner())
            if self.state == ARMED:
                self._paint(extra=self._last_extra)
        except Exception:
            pass

    def _paint(self, extra: str = "") -> None:
        self._last_extra = extra
        if self.paused:
            color, label = ov.WARN, f"paused — {self._key('arm')} resumes"
        else:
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
                self.on_calendar(snap)
            self._stop.wait(max(30, self.cfg.trigger.calendar_poll_seconds))

    def on_calendar(self, snap: MeetingNow) -> None:
        """Auto-arm once per calendar event. An event that is already being
        handled — auto-armed, or covered by a session Kenneth opened himself —
        is remembered, so ending or pausing that session is not undone two
        minutes later by the next poll while the event is still on the clock."""
        self.calendar = snap
        if not snap.ok or not snap.current:
            return
        keys = snap.current_keys()
        with self._lock:
            fresh = [k for k in keys if k not in self._cal_seen]
            self._cal_seen.update(keys)
            if len(self._cal_seen) > 512:
                self._cal_seen = set(keys)
            should_arm = bool(fresh) and self.state == IDLE and not self._open
        if should_arm:
            # unfenced: this becomes a window title and a filename
            self.arm("calendar", title=snap.title() or "Meeting")


def _claim_base(out_dir: Path, stem: str, transcript_body: str) -> str:
    """Write the transcript under the first free name and return its base.

    Exclusive create, not exists-then-write: names are minute-stamped, so two
    sessions with the same title closed in the same minute (end, an accidental
    re-arm, end) used to share one name, and the second, near-empty transcript
    overwrote the first. Two close-outs can also race each other on threads."""
    for n in range(1, 1000):
        base = stem if n == 1 else f"{stem}-{n}"
        try:
            with (out_dir / f"{base}.transcript.md").open("x", encoding="utf-8") as f:
                f.write(transcript_body)
            return base
        except FileExistsError:
            continue
    raise OSError(f"no free transcript name for {stem!r} in {out_dir}")


def _slug(text: str) -> str:
    keep = [c.lower() if c.isalnum() else "-" for c in str(text or "meeting")]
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
