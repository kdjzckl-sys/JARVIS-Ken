"use client";

import { useEffect, useMemo, useRef, useState } from "react";
import { cockpitFetch } from "@/lib/cockpitFetch";
import { renderMarkdownSafe } from "@/lib/markdown.mjs";

/**
 * The live rep console. Kenneth picks a persona, the phone is answered, and he
 * types what he'd say out loud. Maverick answers in character until the call
 * ends.
 *
 * THE ORDER OF OPERATIONS ON "END REP" IS DELIBERATE:
 *   log (which scores)  ->  debrief (handed that score)
 *
 * Logging is not a button he can forget. It happens first, and the debrief is
 * built from what logging returned. An unlogged rep teaches the learning layer
 * nothing — its posteriors stay frozen at their priors forever, which is the
 * exact dead-seam failure this whole system was built to fix. Making the log a
 * structural precondition of the feedback he actually wants is worth more than
 * any reminder.
 */

type Speaker = "rep" | "prospect";
interface Turn {
  speaker: Speaker;
  text: string;
}

export interface Persona {
  id: string;
  role: string;
  segment: string;
  segment_label: string;
  size_band: string;
  demeanor: string;
  demeanor_brief: string;
  difficulty: number;
  objection_profile: string[];
}

type Phase = "idle" | "ringing" | "live" | "waiting" | "ending" | "debriefed";

const CALL_ENDS = /\[call ends\]/i;

function Article({ md }: { md: string }) {
  return (
    <article
      className="prose-invert max-w-none text-[13px] leading-relaxed text-[var(--text)]
                 [&_h2]:mt-3 [&_h2]:text-[13px] [&_h2]:uppercase [&_h2]:tracking-wide2 [&_h2]:text-accent
                 [&_li]:my-0.5 [&_p]:my-1.5 [&_strong]:text-accent"
      // renderMarkdownSafe escapes the source and emits only a fixed safe-tag
      // whitelist — the same documented resolution of the react/no-danger
      // tripwire as InterviewConsole and the markets panels (see
      // lib/markdown.mjs, 2026-06-09 audit). Missing here since 0746be70
      // (2026-09-16), which failed `next build` while tsc and per-file lint
      // both stayed green.
      // eslint-disable-next-line react/no-danger
      dangerouslySetInnerHTML={{ __html: renderMarkdownSafe(md) }}
    />
  );
}

export function RepConsole({ personas }: { personas: Persona[] }) {
  const [personaId, setPersonaId] = useState<string>("");
  const [phase, setPhase] = useState<Phase>("idle");
  const [turns, setTurns] = useState<Turn[]>([]);
  const [draft, setDraft] = useState("");
  const [streaming, setStreaming] = useState("");
  const [debrief, setDebrief] = useState("");
  const [scoreReport, setScoreReport] = useState("");
  const [error, setError] = useState<string | null>(null);
  const abort = useRef<AbortController | null>(null);
  const scrollRef = useRef<HTMLDivElement | null>(null);

  const persona = useMemo(
    () => personas.find((p) => p.id === personaId) ?? null,
    [personas, personaId],
  );

  useEffect(() => {
    if (!personaId && personas.length) setPersonaId(personas[0].id);
  }, [personas, personaId]);

  useEffect(() => {
    scrollRef.current?.scrollTo({ top: scrollRef.current.scrollHeight, behavior: "smooth" });
  }, [turns, streaming]);

  const busy = phase === "ringing" || phase === "waiting" || phase === "ending";

  /** Stream one prospect turn. Returns the full line. */
  const pullProspect = async (history: Turn[]): Promise<string> => {
    abort.current?.abort();
    const ctrl = new AbortController();
    abort.current = ctrl;
    setStreaming("");

    const res = await cockpitFetch("/api/trainer/rep", {
      method: "POST",
      headers: { "content-type": "application/json" },
      body: JSON.stringify({ intent: "turn", persona, turns: history }),
      signal: ctrl.signal,
    });
    if (!res.ok || !res.body) {
      const j = (await res.json().catch(() => null)) as { error?: string } | null;
      throw new Error(j?.error || `the line dropped (${res.status})`);
    }
    const reader = res.body.getReader();
    const dec = new TextDecoder();
    let acc = "";
    for (;;) {
      const { done, value } = await reader.read();
      if (done) break;
      acc += dec.decode(value, { stream: true });
      setStreaming(acc);
    }
    setStreaming("");
    return acc.trim();
  };

  const start = async () => {
    if (!persona) return;
    setError(null);
    setDebrief("");
    setScoreReport("");
    setTurns([]);
    setPhase("ringing");
    try {
      const line = await pullProspect([]);
      setTurns([{ speaker: "prospect", text: line.replace(CALL_ENDS, "").trim() }]);
      setPhase("live");
    } catch (e) {
      if ((e as Error).name !== "AbortError") {
        setError((e as Error).message);
        setPhase("idle");
      }
    }
  };

  const send = async () => {
    const text = draft.trim();
    if (!text || !persona) return;
    const next: Turn[] = [...turns, { speaker: "rep", text }];
    setTurns(next);
    setDraft("");
    setPhase("waiting");
    try {
      const line = await pullProspect(next);
      const ended = CALL_ENDS.test(line);
      const clean = line.replace(CALL_ENDS, "").trim();
      setTurns(clean ? [...next, { speaker: "prospect", text: clean }] : next);
      setPhase("live");
      // The persona hung up. Say so plainly rather than letting him keep typing
      // into a dead line — an honest early ending is the useful signal.
      if (ended) setError("[call ends] — they hung up. End the rep to see the score.");
    } catch (e) {
      if ((e as Error).name !== "AbortError") {
        setError((e as Error).message);
        setPhase("live");
      }
    }
  };

  const endRep = async () => {
    if (!persona || turns.length === 0) return;
    setError(null);
    setPhase("ending");
    try {
      // 1. Log + score. This must succeed before anything else happens.
      const logRes = await cockpitFetch("/api/trainer/log", {
        method: "POST",
        headers: { "content-type": "application/json" },
        body: JSON.stringify({ persona, turns, mode: "rep", note: `${persona.id} via cockpit` }),
      });
      const logJson = (await logRes.json().catch(() => null)) as
        | { ok?: boolean; report?: string; error?: string }
        | null;
      if (!logRes.ok || !logJson?.ok) {
        throw new Error(logJson?.error || `the rep could not be logged (${logRes.status})`);
      }
      const report = logJson.report ?? "";
      setScoreReport(report);

      // 2. Debrief, handed the score it is not allowed to change.
      const ctrl = new AbortController();
      abort.current = ctrl;
      const res = await cockpitFetch("/api/trainer/rep", {
        method: "POST",
        headers: { "content-type": "application/json" },
        body: JSON.stringify({ intent: "debrief", persona, turns, score: report }),
        signal: ctrl.signal,
      });
      if (!res.ok || !res.body) {
        const j = (await res.json().catch(() => null)) as { error?: string } | null;
        throw new Error(j?.error || `debrief failed (${res.status})`);
      }
      const reader = res.body.getReader();
      const dec = new TextDecoder();
      let acc = "";
      for (;;) {
        const { done, value } = await reader.read();
        if (done) break;
        acc += dec.decode(value, { stream: true });
        setDebrief(acc);
      }
      setPhase("debriefed");
    } catch (e) {
      if ((e as Error).name !== "AbortError") {
        setError((e as Error).message);
        setPhase("live");
      }
    }
  };

  if (!personas.length) {
    return (
      <p className="text-[12px] text-[var(--text-dim)]">
        No persona deck. Build one:{" "}
        <code className="text-accent">python bin/trainer/personas.py --write</code>
      </p>
    );
  }

  return (
    <div className="flex flex-col gap-3">
      {/* persona picker */}
      <div className="flex flex-col gap-2">
        <span className="text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">who picks up</span>
        <select
          value={personaId}
          onChange={(e) => setPersonaId(e.target.value)}
          disabled={phase !== "idle" && phase !== "debriefed"}
          className="rounded px-2.5 py-1.5 text-[12px] disabled:opacity-40"
          style={{
            background: "var(--bg-raised)",
            color: "var(--text)",
            border: "1px solid var(--accent-edge)",
          }}
        >
          {personas.map((p) => (
            <option key={p.id} value={p.id}>
              {p.segment_label} — {p.demeanor} ({"★".repeat(p.difficulty)})
            </option>
          ))}
        </select>
        {persona ? (
          <p className="text-[11px] leading-relaxed text-[var(--text-dim)]">
            {persona.demeanor_brief}{" "}
            <span className="text-[var(--text-faint)]">
              Holds: {persona.objection_profile.join(" · ")}.
            </span>
          </p>
        ) : null}
      </div>

      <button
        type="button"
        onClick={start}
        disabled={busy}
        className="self-start rounded-md px-4 py-2 text-[13px] font-medium text-[var(--bg)] transition-opacity disabled:opacity-40"
        style={{ background: "var(--accent)" }}
      >
        {phase === "ringing" ? "ringing…" : phase === "idle" ? "dial" : "new rep"}
      </button>

      {error ? <p className="text-[12px] text-[var(--urgent)]">{error}</p> : null}

      {/* transcript */}
      {turns.length || streaming ? (
        <div
          ref={scrollRef}
          className="flex max-h-[380px] flex-col gap-2.5 overflow-y-auto border-t pt-3"
          style={{ borderColor: "var(--accent-edge)" }}
        >
          {turns.map((t, i) => (
            <div key={i} className="flex flex-col gap-0.5">
              <span className="text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">
                {t.speaker === "rep" ? "you" : "them"}
              </span>
              <p
                className="text-[13px] leading-relaxed"
                style={{ color: t.speaker === "rep" ? "var(--text)" : "var(--accent)" }}
              >
                {t.text}
              </p>
            </div>
          ))}
          {streaming ? (
            <div className="flex flex-col gap-0.5">
              <span className="text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">them</span>
              <p className="text-[13px] leading-relaxed text-accent opacity-70">{streaming}</p>
            </div>
          ) : null}
        </div>
      ) : null}

      {/* input */}
      {/* The input stays mounted through "ending" so the buttons disable in place
          rather than vanishing mid-score. */}
      {phase === "live" || phase === "waiting" || phase === "ending" ? (
        <div className="flex flex-col gap-2">
          <textarea
            value={draft}
            onChange={(e) => setDraft(e.target.value)}
            onKeyDown={(e) => {
              if (e.key === "Enter" && (e.metaKey || e.ctrlKey)) void send();
            }}
            rows={3}
            placeholder="say it the way you'd say it out loud…  (⌘/ctrl + enter)"
            disabled={phase === "waiting"}
            className="w-full rounded px-3 py-2 text-[13px] leading-relaxed disabled:opacity-50"
            style={{
              background: "var(--bg-raised)",
              color: "var(--text)",
              border: "1px solid var(--accent-edge)",
            }}
          />
          <div className="flex items-center gap-2">
            <button
              type="button"
              onClick={send}
              disabled={phase === "waiting" || !draft.trim()}
              className="rounded-md px-3.5 py-1.5 text-[12px] font-medium text-[var(--bg)] transition-opacity disabled:opacity-40"
              style={{ background: "var(--accent)" }}
            >
              {phase === "waiting" ? "…" : "say it"}
            </button>
            <button
              type="button"
              onClick={endRep}
              disabled={busy || turns.length === 0}
              className="rounded-md px-3.5 py-1.5 text-[12px] transition-opacity disabled:opacity-40"
              style={{
                background: "transparent",
                color: "var(--text-dim)",
                border: "1px solid var(--accent-edge)",
              }}
            >
              {phase === "ending" ? "scoring…" : "end rep + score"}
            </button>
          </div>
        </div>
      ) : null}

      {/* the arithmetic, first */}
      {scoreReport ? (
        <div className="flex flex-col gap-1 border-t pt-3" style={{ borderColor: "var(--accent-edge)" }}>
          <span className="text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">
            the score — deterministic, logged
          </span>
          <pre className="overflow-x-auto whitespace-pre-wrap text-[11px] leading-relaxed text-[var(--text-dim)]">
            {scoreReport}
          </pre>
        </div>
      ) : null}

      {/* the read, second */}
      {debrief ? (
        <div className="flex flex-col gap-1 border-t pt-3" style={{ borderColor: "var(--accent-edge)" }}>
          <span className="text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">
            maverick&apos;s read
          </span>
          <Article md={debrief} />
        </div>
      ) : phase === "ending" ? (
        <p className="text-[12px] text-[var(--text-dim)]">scoring the rep…</p>
      ) : null}
    </div>
  );
}
