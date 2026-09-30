"use client";

import { useEffect, useRef, useState } from "react";

/**
 * Cockpit command box — the two-way "talk to JARVIS" path. Type an utterance,
 * it POSTs to the same-origin /api/handle route, which proxies to the
 * jarvis-voice HTTP channel and returns the orchestrator's reply. Works at the
 * desk and, over Tailscale (which serves this :3001 origin), from a phone.
 *
 * Text-only on purpose: no mic here. Voice from the phone is a separate path
 * (the orb backend on :8001 isn't exposed over the tunnel). The transcript
 * keeps the last few exchanges so a reply has context.
 */
interface Turn {
  role: "you" | "jarvis";
  text: string;
}

interface HandleResult {
  ok: boolean;
  action?: string;
  spoken?: string;
  detail?: Record<string, unknown>;
  error?: string;
}

// Pick the user-visible reply: the spoken line, else a brief/resume script,
// else a generic ack keyed off the action so silence never reads as failure.
function replyText(r: HandleResult): string {
  if (r.spoken && r.spoken.trim()) return r.spoken.trim();
  const script = r.detail?.script;
  if (typeof script === "string" && script.trim()) return script.trim();
  if (r.action === "vault_write") {
    const p = r.detail?.path;
    return typeof p === "string" ? `Filed to ${p}.` : "Filed.";
  }
  if (r.action) return `(${r.action})`;
  return "Done.";
}

export function CommandBox({ scope }: { scope?: string } = {}) {
  // OS bridges pass their codename. The tag rides IN the utterance ("[TORQUE] …")
  // so /api/handle and the daemon contract stay untouched; home sends raw text.
  const tag = scope ? `[${scope}] ` : "";
  const who = scope ?? "JARVIS";
  const [text, setText] = useState("");
  const [busy, setBusy] = useState(false);
  const [log, setLog] = useState<Turn[]>([]);
  const logRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    logRef.current?.scrollTo({ top: logRef.current.scrollHeight });
  }, [log]);

  const onSend = async () => {
    const t = text.trim();
    if (!t || busy) return;
    setBusy(true);
    setText("");
    setLog((l) => [...l, { role: "you", text: t }]);
    try {
      const res = await fetch("/api/handle", {
        method: "POST",
        // x-jarvis-cockpit forces a CORS preflight so a cross-origin page can't
        // drive this route (CSRF defense — see the route handler).
        headers: { "content-type": "application/json", "x-jarvis-cockpit": "1" },
        body: JSON.stringify({ text: tag + t }),
      });
      const data = (await res.json()) as HandleResult;
      const reply = data.ok ? replyText(data) : data.error || "Something went wrong.";
      setLog((l) => [...l, { role: "jarvis", text: reply }]);
    } catch {
      setLog((l) => [
        ...l,
        { role: "jarvis", text: "Couldn't reach the cockpit API." },
      ]);
    } finally {
      setBusy(false);
    }
  };

  return (
    <div className="flex w-[min(92vw,560px)] flex-col gap-2">
      {log.length > 0 ? (
        <div
          ref={logRef}
          className="max-h-40 overflow-y-auto rounded-lg border px-3 py-2 text-[12px] leading-relaxed"
          style={{ background: "var(--bg-raised)", borderColor: "var(--accent-edge)" }}
        >
          {log.map((turn, i) => (
            <div key={i} className="mb-1 last:mb-0">
              <span
                style={{
                  color:
                    turn.role === "you" ? "var(--text-dim)" : "var(--accent)",
                }}
              >
                {turn.role === "you" ? "you" : who.toLowerCase()}
              </span>
              <span className="mx-1.5 text-[var(--text-faint)]">·</span>
              <span className="whitespace-pre-wrap text-[var(--text)]">
                {turn.text}
              </span>
            </div>
          ))}
        </div>
      ) : null}

      <div className="flex items-center gap-2">
        <input
          value={text}
          onChange={(e) => setText(e.target.value)}
          onKeyDown={(e) => {
            if (e.key === "Enter") onSend();
          }}
          placeholder={`talk to ${who}…`}
          aria-label={`Talk to ${who}`}
          className="flex-1 rounded-lg border bg-transparent px-3 py-2 text-[13px] text-[var(--text)] outline-none placeholder:text-[var(--text-faint)]"
          style={{ background: "var(--bg-raised)", borderColor: "var(--accent-edge)" }}
        />
        <button
          type="button"
          onClick={onSend}
          disabled={busy || !text.trim()}
          className="rounded-lg px-4 py-2 text-[13px] font-medium text-[var(--bg)] transition-opacity disabled:opacity-40"
          style={{ background: "var(--accent)" }}
        >
          {busy ? "…" : "send"}
        </button>
      </div>
    </div>
  );
}
