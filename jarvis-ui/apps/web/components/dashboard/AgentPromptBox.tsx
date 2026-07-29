"use client";

import { useState } from "react";
import { respond, transcribe, float32ToWav } from "@/lib/orbBackend";
import { captureOneUtterance } from "@/lib/oneShotMic";
interface AgentOption {
  /** Bare codename — a string, not the orb-only `AgentCodename` union. The
   *  dashboards now list the FULL fleet (support agents like stark / dyno /
   *  chairman / pirate included), and the orchestrator routes by name, so any
   *  dispatchable persona is a valid selection here. */
  codename: string;
  label: string;
}

/**
 * Per-dashboard prompt box. Pick one of this business's agents, type or speak a
 * task, and dispatch it through the local brain (`/respond`) — the same
 * orchestrator the voice loop uses. The codename is prefixed onto the utterance
 * so the orchestrator routes straight to that agent.
 *
 * Speak path: one-shot Silero VAD → local `/transcribe` → fills the field for
 * review (never auto-sends a possibly-misheard command).
 */
export function AgentPromptBox({ agents }: { agents: AgentOption[] }) {
  const [selected, setSelected] = useState<string>(
    agents[0]?.codename ?? "mercedes",
  );
  const [task, setTask] = useState("");
  const [listening, setListening] = useState(false);
  const [busy, setBusy] = useState(false);
  const [status, setStatus] = useState<string | null>(null);

  const onMic = async () => {
    if (listening || busy) return;
    setListening(true);
    setStatus("listening…");
    try {
      const audio = await captureOneUtterance();
      if (!audio) {
        setStatus("didn't catch that");
        return;
      }
      const text = await transcribe(float32ToWav(audio));
      if (text) {
        setTask((prev) => (prev ? `${prev} ${text}` : text));
        setStatus(null);
      } else {
        setStatus("didn't catch that");
      }
    } catch {
      setStatus("mic / transcribe failed");
    } finally {
      setListening(false);
    }
  };

  const onSend = async () => {
    const t = task.trim();
    if (!t || busy) return;
    setBusy(true);
    setStatus(`dispatching ${selected}…`);
    try {
      const res = await respond(`${selected} ${t}`);
      setStatus(res.spoken || "on it.");
      setTask("");
    } catch {
      setStatus("brain offline — is jarvis-tts running on :8001?");
    } finally {
      setBusy(false);
    }
  };

  return (
    <div
      className="flex flex-col gap-2 rounded-lg border p-3"
      style={{ background: "var(--bg-raised)", borderColor: "var(--accent-edge)" }}
    >
      <div className="flex items-center gap-2">
        <select
          value={selected}
          onChange={(e) => setSelected(e.target.value)}
          className="rounded border bg-transparent px-2 py-1.5 text-[12px] text-[var(--text)] outline-none"
          style={{ borderColor: "var(--accent-edge)" }}
        >
          {agents.map((a) => (
            <option
              key={a.codename}
              value={a.codename}
              style={{ background: "var(--bg)" }}
            >
              {a.label}
            </option>
          ))}
        </select>

        <input
          value={task}
          onChange={(e) => setTask(e.target.value)}
          onKeyDown={(e) => {
            if (e.key === "Enter") onSend();
          }}
          placeholder={`task for ${selected}…`}
          className="flex-1 rounded border bg-transparent px-3 py-1.5 text-[13px] text-[var(--text)] outline-none placeholder:text-[var(--text-faint)]"
          style={{ borderColor: "var(--accent-edge)" }}
        />

        <button
          type="button"
          onClick={onMic}
          disabled={busy}
          aria-label="Speak a task"
          className="rounded border px-3 py-1.5 text-[13px] transition-colors disabled:opacity-40"
          style={{
            borderColor: "var(--accent-edge)",
            color: listening ? "#ff7070" : "var(--accent)",
          }}
        >
          {listening ? "● rec" : "🎤"}
        </button>

        <button
          type="button"
          onClick={onSend}
          disabled={busy || !task.trim()}
          className="rounded px-4 py-1.5 text-[13px] font-medium text-[var(--bg)] transition-opacity disabled:opacity-40"
          style={{ background: "var(--accent)" }}
        >
          {busy ? "…" : "send"}
        </button>
      </div>

      {status ? (
        <div className="px-1 text-[11px] text-[var(--text-dim)]">{status}</div>
      ) : null}
    </div>
  );
}
