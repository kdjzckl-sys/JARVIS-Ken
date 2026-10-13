"""The rolling meeting transcript — the only state the brain reads from.

Turns are append-only, tagged by channel (me / them), and rendered into a
bounded window so a two-hour call still produces a prompt that fits.
"""
from __future__ import annotations

import threading
import time
from dataclasses import dataclass, field


NOTHING_YET = "(nothing transcribed yet)"


@dataclass
class Turn:
    speaker: str            # "me" | "them"
    text: str
    at: float               # unix seconds
    seconds: float = 0.0

    def label(self) -> str:
        return "YOU" if self.speaker == "me" else "THEM"


@dataclass
class Transcript:
    started_at: float = field(default_factory=time.time)
    turns: list[Turn] = field(default_factory=list)
    _lock: threading.Lock = field(default_factory=threading.Lock, repr=False)

    def add(self, speaker: str, text: str, at: float | None = None, seconds: float = 0.0) -> Turn | None:
        text = (text or "").strip()
        if not text:
            return None
        t = Turn(speaker, text, at or time.time(), seconds)
        with self._lock:
            # Same channel, <2s apart → the VAD split one sentence. Stitch it.
            if self.turns and self.turns[-1].speaker == speaker and t.at - self.turns[-1].at < 2.0:
                self.turns[-1].text = f"{self.turns[-1].text} {text}".strip()
                self.turns[-1].at = t.at
                return self.turns[-1]
            self.turns.append(t)
        return t

    def recent(self, seconds: int) -> list[Turn]:
        cutoff = time.time() - seconds
        with self._lock:
            return [t for t in self.turns if t.at >= cutoff]

    def last(self, n: int = 1) -> list[Turn]:
        with self._lock:
            return list(self.turns[-n:])

    def last_from(self, speaker: str) -> Turn | None:
        with self._lock:
            for t in reversed(self.turns):
                if t.speaker == speaker:
                    return t
        return None

    def render(self, seconds: int, max_chars: int) -> str:
        """Newest-biased window. Drops from the FRONT when it overflows — the
        end of a meeting matters more than the start."""
        lines = [f"[{time.strftime('%H:%M:%S', time.localtime(t.at))}] {t.label()}: {t.text}"
                 for t in self.recent(seconds)]
        out: list[str] = []
        total = 0
        for line in reversed(lines):
            if total + len(line) + 1 > max_chars:
                break
            out.append(line)
            total += len(line) + 1
        out.reverse()
        if not out:
            return NOTHING_YET
        return "\n".join(out)

    def full(self) -> str:
        with self._lock:
            return "\n".join(
                f"[{time.strftime('%H:%M:%S', time.localtime(t.at))}] {t.label()}: {t.text}"
                for t in self.turns
            )

    def stats(self) -> dict:
        with self._lock:
            mine = sum(1 for t in self.turns if t.speaker == "me")
            theirs = len(self.turns) - mine
            words = sum(len(t.text.split()) for t in self.turns)
        return {
            "turns": mine + theirs,
            "you": mine,
            "them": theirs,
            "words": words,
            "minutes": round((time.time() - self.started_at) / 60, 1),
        }
