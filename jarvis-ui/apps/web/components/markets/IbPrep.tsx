"use client";

import { useRef, useState } from "react";
import { renderMarkdownSafe } from "../../lib/markdown.mjs";
import { cockpitFetch } from "@/lib/cockpitFetch";

/**
 * "IB Prep" — Morgan's Investment Banking interview coach on the markets
 * terminal. Two modes:
 *   - Drill: pick a category, Morgan fires ONE question, you answer, he grades
 *     it hard and hands back the model answer + the follow-up. Then "next".
 *   - Mock:  a full superday — Morgan asks N questions in sequence with NO
 *     mid-interview feedback, then a scored hire / no-hire debrief at the end.
 *
 * Every call POSTs to /api/markets/ib-prep and streams plain text; each chunk
 * re-renders as markdown via renderMarkdownSafe — the same XSS-safe path as Ask
 * Kenny and the read panel, so no raw model HTML reaches the DOM.
 */

const CATEGORIES = [
  { key: "random", label: "random" },
  { key: "technicals", label: "technicals" },
  { key: "fit", label: "fit" },
  { key: "brainteaser", label: "teaser" },
  { key: "markets", label: "markets" },
] as const;

type CatKey = (typeof CATEGORIES)[number]["key"];
type MockEntry = { question: string; answer: string };

const MOCK_TARGET = 5;

// Shared markdown class list (matches Ask Kenny's rendered article).
const PROSE =
  "text-[12px] leading-relaxed text-[var(--text)] [&_h1]:mt-2 [&_h1]:mb-1 [&_h1]:text-[14px] [&_h1]:font-semibold [&_h2]:mt-2 [&_h2]:mb-1 [&_h2]:text-[12px] [&_h2]:font-semibold [&_h2]:uppercase [&_h2]:tracking-wide2 [&_h2]:text-[var(--text-dim)] [&_p]:my-1 [&_ul]:my-1 [&_ul]:list-disc [&_ul]:pl-4 [&_ol]:my-1 [&_ol]:list-decimal [&_ol]:pl-4 [&_li]:my-0.5 [&_a]:text-accent [&_a]:underline [&_strong]:text-[var(--text)] [&_code]:rounded [&_code]:bg-white/10 [&_code]:px-1 [&_table]:my-2 [&_table]:w-full [&_table]:border-collapse [&_th]:border [&_th]:border-white/10 [&_th]:px-2 [&_th]:py-0.5 [&_th]:text-left [&_td]:border [&_td]:border-white/10 [&_td]:px-2 [&_td]:py-0.5";

/** Read a streaming text response body into `onChunk`, accumulating. */
async function streamInto(r: Response, onChunk: (acc: string) => void): Promise<string> {
  const reader = r.body?.getReader();
  if (!reader) throw new Error("no-stream");
  const decoder = new TextDecoder();
  let acc = "";
  for (;;) {
    const { done, value } = await reader.read();
    if (done) break;
    acc += decoder.decode(value, { stream: true });
    onChunk(acc);
  }
  return acc;
}

type StreamResult = { ok: true; text: string } | { ok: false; error: string };

/** POST a body, stream the answer into `onChunk`. Errors come back as JSON. */
async function postStream(
  body: unknown,
  onChunk: (acc: string) => void,
  signal: AbortSignal,
): Promise<StreamResult> {
  const r = await cockpitFetch("/api/markets/ib-prep", {
    method: "POST",
    headers: { "content-type": "application/json" },
    body: JSON.stringify(body),
    signal,
  });
  const ctype = r.headers.get("content-type") ?? "";
  if (!r.ok || ctype.includes("application/json")) {
    let error = `Morgan couldn't respond (${r.status}).`;
    try {
      const j = (await r.json()) as { error?: string };
      if (j.error) error = j.error;
    } catch {
      /* keep default */
    }
    return { ok: false, error };
  }
  const text = await streamInto(r, onChunk);
  if (!text.trim()) return { ok: false, error: "Morgan came back empty — try again." };
  return { ok: true, text };
}

function Article({ md }: { md: string }) {
  return (
    <article
      className={PROSE}
      // renderMarkdownSafe escapes source and emits only a safe-tag whitelist.
      // eslint-disable-next-line react/no-danger
      dangerouslySetInnerHTML={{ __html: renderMarkdownSafe(md) }}
    />
  );
}

/* ------------------------------- Drill mode ------------------------------- */

function DrillPane() {
  const [category, setCategory] = useState<CatKey>("random");
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");
  const [grade, setGrade] = useState("");
  const [phase, setPhase] = useState<"idle" | "asking" | "answering" | "grading" | "graded">("idle");
  const [error, setError] = useState<string | null>(null);
  const abortRef = useRef<AbortController | null>(null);
  const busy = phase === "asking" || phase === "grading";

  const fresh = () => {
    abortRef.current?.abort();
    const ctrl = new AbortController();
    abortRef.current = ctrl;
    return ctrl.signal;
  };

  const newQuestion = async () => {
    if (busy) return;
    const signal = fresh();
    setQuestion("");
    setAnswer("");
    setGrade("");
    setError(null);
    setPhase("asking");
    try {
      const res = await postStream({ intent: "ask", category }, setQuestion, signal);
      if (!res.ok) {
        setError(res.error);
        setPhase("idle");
        return;
      }
      setPhase("answering");
    } catch (e) {
      if ((e as { name?: string }).name !== "AbortError") {
        setError("Lost the connection to Morgan. Try again.");
        setPhase("idle");
      }
    }
  };

  const gradeAnswer = async () => {
    if (busy || phase !== "answering") return;
    const a = answer.trim();
    if (!a) return;
    const signal = fresh();
    setGrade("");
    setError(null);
    setPhase("grading");
    try {
      const res = await postStream({ intent: "grade", category, question, answer: a }, setGrade, signal);
      if (!res.ok) {
        setError(res.error);
        setPhase("answering");
        return;
      }
      setPhase("graded");
    } catch (e) {
      if ((e as { name?: string }).name !== "AbortError") {
        setError("Lost the connection to Morgan. Try again.");
        setPhase("answering");
      }
    }
  };

  return (
    <div className="flex flex-col gap-2">
      <div className="flex flex-wrap gap-1">
        {CATEGORIES.map((c) => (
          <button
            key={c.key}
            type="button"
            onClick={() => setCategory(c.key)}
            disabled={busy}
            className="rounded px-2 py-0.5 text-[10px] uppercase tracking-wide2 transition-opacity disabled:opacity-40"
            style={
              category === c.key
                ? { background: "var(--accent)", color: "var(--bg)" }
                : { background: "var(--bg-raised)", color: "var(--text-dim)", border: "1px solid var(--accent-edge)" }
            }
          >
            {c.label}
          </button>
        ))}
      </div>

      <button
        type="button"
        onClick={newQuestion}
        disabled={busy}
        className="self-start rounded-md px-3 py-1.5 text-[12px] font-medium text-[var(--bg)] transition-opacity disabled:opacity-40"
        style={{ background: "var(--accent)" }}
      >
        {phase === "asking" ? "pulling…" : phase === "idle" ? "start drill" : "next question"}
      </button>

      {error ? <p className="text-[11px] text-red-400">{error}</p> : null}

      {question ? (
        <div className="flex flex-col gap-1 border-t pt-2" style={{ borderColor: "var(--accent-edge)" }}>
          <span className="text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">question</span>
          <Article md={question} />
        </div>
      ) : phase === "asking" ? (
        <p className="text-[11px] text-[var(--text-faint)]">Morgan is writing a question…</p>
      ) : phase === "idle" ? (
        <p className="text-[11px] text-[var(--text-faint)]">
          Pick a category and start the drill — Morgan fires a desk-realistic question, then grades your answer hard.
        </p>
      ) : null}

      {(phase === "answering" || phase === "grading" || phase === "graded") && question ? (
        <div className="flex flex-col gap-1">
          <textarea
            value={answer}
            onChange={(e) => setAnswer(e.target.value)}
            onKeyDown={(e) => {
              if (e.key === "Enter" && (e.metaKey || e.ctrlKey)) {
                e.preventDefault();
                gradeAnswer();
              }
            }}
            placeholder="answer out loud — type the walk, the number, the why…"
            disabled={phase === "grading" || phase === "graded"}
            rows={4}
            className="w-full resize-y rounded-md border bg-transparent px-3 py-1.5 text-[12px] text-[var(--text)] outline-none placeholder:text-[var(--text-faint)] disabled:opacity-60"
            style={{ background: "var(--bg-raised)", borderColor: "var(--accent-edge)" }}
          />
          {phase === "answering" ? (
            <button
              type="button"
              onClick={gradeAnswer}
              disabled={!answer.trim()}
              className="self-start rounded-md px-3 py-1.5 text-[12px] font-medium text-[var(--bg)] transition-opacity disabled:opacity-40"
              style={{ background: "var(--accent)" }}
            >
              grade me ⌘⏎
            </button>
          ) : null}
        </div>
      ) : null}

      {phase === "grading" && !grade ? (
        <p className="text-[11px] text-[var(--text-faint)]">Morgan is grading…</p>
      ) : null}
      {grade ? (
        <div className="flex flex-col gap-1 border-t pt-2" style={{ borderColor: "var(--accent-edge)" }}>
          <span className="text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">grade</span>
          <Article md={grade} />
        </div>
      ) : null}
    </div>
  );
}

/* -------------------------------- Mock mode -------------------------------- */

function MockPane() {
  const [phase, setPhase] = useState<"idle" | "asking" | "answering" | "debriefing" | "done">("idle");
  const [transcript, setTranscript] = useState<MockEntry[]>([]);
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");
  const [debrief, setDebrief] = useState("");
  const [error, setError] = useState<string | null>(null);
  const abortRef = useRef<AbortController | null>(null);
  const busy = phase === "asking" || phase === "debriefing";
  const asked = transcript.length;

  const fresh = () => {
    abortRef.current?.abort();
    const ctrl = new AbortController();
    abortRef.current = ctrl;
    return ctrl.signal;
  };

  const askNext = async (history: MockEntry[], signal: AbortSignal) => {
    setQuestion("");
    setAnswer("");
    setPhase("asking");
    const res = await postStream(
      { intent: "mock_next", transcript: history, target: MOCK_TARGET },
      setQuestion,
      signal,
    );
    if (!res.ok) {
      setError(res.error);
      setPhase(history.length === 0 ? "idle" : "answering");
      return;
    }
    setPhase("answering");
  };

  const start = async () => {
    if (busy) return;
    const signal = fresh();
    setTranscript([]);
    setDebrief("");
    setError(null);
    try {
      await askNext([], signal);
    } catch (e) {
      if ((e as { name?: string }).name !== "AbortError") {
        setError("Lost the connection to Morgan. Try again.");
        setPhase("idle");
      }
    }
  };

  const submit = async () => {
    if (phase !== "answering") return;
    const a = answer.trim();
    if (!a) return;
    const signal = fresh();
    const next = [...transcript, { question, answer: a }];
    setTranscript(next);
    setError(null);
    try {
      if (next.length < MOCK_TARGET) {
        await askNext(next, signal);
      } else {
        setPhase("debriefing");
        setDebrief("");
        const res = await postStream(
          { intent: "mock_debrief", transcript: next, target: MOCK_TARGET },
          setDebrief,
          signal,
        );
        if (!res.ok) {
          setError(res.error);
          setPhase("done");
          return;
        }
        setPhase("done");
      }
    } catch (e) {
      if ((e as { name?: string }).name !== "AbortError") {
        setError("Lost the connection to Morgan. Try again.");
        setPhase(next.length >= MOCK_TARGET ? "done" : "answering");
      }
    }
  };

  return (
    <div className="flex flex-col gap-2">
      {phase === "idle" ? (
        <>
          <p className="text-[11px] text-[var(--text-faint)]">
            A full superday — {MOCK_TARGET} questions across the canon, no feedback until the end, then a scored
            hire / no-hire debrief.
          </p>
          <button
            type="button"
            onClick={start}
            className="self-start rounded-md px-3 py-1.5 text-[12px] font-medium text-[var(--bg)]"
            style={{ background: "var(--accent)" }}
          >
            start mock interview
          </button>
        </>
      ) : (
        <div className="flex items-center justify-between">
          <span className="text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">
            {phase === "done" || phase === "debriefing"
              ? "debrief"
              : `question ${Math.min(asked + 1, MOCK_TARGET)} of ${MOCK_TARGET}`}
          </span>
          {phase !== "debriefing" ? (
            <button
              type="button"
              onClick={start}
              disabled={busy}
              className="text-[10px] uppercase tracking-wide2 text-[var(--text-dim)] hover:text-accent disabled:opacity-40"
            >
              restart
            </button>
          ) : null}
        </div>
      )}

      {error ? <p className="text-[11px] text-red-400">{error}</p> : null}

      {/* Current question (hidden once we're on the debrief) */}
      {phase !== "idle" && phase !== "debriefing" && phase !== "done" && question ? (
        <div className="flex flex-col gap-1 border-t pt-2" style={{ borderColor: "var(--accent-edge)" }}>
          <Article md={question} />
        </div>
      ) : phase === "asking" && !question ? (
        <p className="text-[11px] text-[var(--text-faint)]">Morgan is asking…</p>
      ) : null}

      {phase === "answering" && question ? (
        <div className="flex flex-col gap-1">
          <textarea
            value={answer}
            onChange={(e) => setAnswer(e.target.value)}
            onKeyDown={(e) => {
              if (e.key === "Enter" && (e.metaKey || e.ctrlKey)) {
                e.preventDefault();
                submit();
              }
            }}
            placeholder="answer — no feedback till the end, just like the real thing…"
            rows={4}
            className="w-full resize-y rounded-md border bg-transparent px-3 py-1.5 text-[12px] text-[var(--text)] outline-none placeholder:text-[var(--text-faint)]"
            style={{ background: "var(--bg-raised)", borderColor: "var(--accent-edge)" }}
          />
          <button
            type="button"
            onClick={submit}
            disabled={!answer.trim()}
            className="self-start rounded-md px-3 py-1.5 text-[12px] font-medium text-[var(--bg)] transition-opacity disabled:opacity-40"
            style={{ background: "var(--accent)" }}
          >
            {asked + 1 >= MOCK_TARGET ? "finish & get graded ⌘⏎" : "next ⌘⏎"}
          </button>
        </div>
      ) : null}

      {phase === "debriefing" && !debrief ? (
        <p className="text-[11px] text-[var(--text-faint)]">Morgan is scoring the interview…</p>
      ) : null}
      {debrief ? (
        <div className="flex flex-col gap-1 border-t pt-2" style={{ borderColor: "var(--accent-edge)" }}>
          <Article md={debrief} />
          {phase === "done" ? (
            <button
              type="button"
              onClick={start}
              className="mt-1 self-start rounded-md px-3 py-1.5 text-[12px] font-medium text-[var(--bg)]"
              style={{ background: "var(--accent)" }}
            >
              run another
            </button>
          ) : null}
        </div>
      ) : null}
    </div>
  );
}

/* --------------------------------- Shell ---------------------------------- */

export function IbPrep() {
  const [mode, setMode] = useState<"drill" | "mock">("drill");

  return (
    <div className="flex flex-col gap-2">
      <div className="flex items-center justify-between">
        <h3 className="text-[10px] uppercase tracking-wide2 text-accent">Morgan · IB prep</h3>
        <div className="flex gap-1">
          {(["drill", "mock"] as const).map((m) => (
            <button
              key={m}
              type="button"
              onClick={() => setMode(m)}
              className="rounded px-2 py-0.5 text-[10px] uppercase tracking-wide2 transition-opacity"
              style={
                mode === m
                  ? { background: "var(--accent)", color: "var(--bg)" }
                  : { background: "var(--bg-raised)", color: "var(--text-dim)", border: "1px solid var(--accent-edge)" }
              }
            >
              {m === "drill" ? "drill" : "mock"}
            </button>
          ))}
        </div>
      </div>

      {mode === "drill" ? <DrillPane /> : <MockPane />}
    </div>
  );
}
