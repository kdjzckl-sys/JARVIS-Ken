"use client";

import { useCallback, useEffect, useRef, useState } from "react";
import { renderMarkdownSafe } from "../../lib/markdown.mjs";
import { cockpitFetch } from "@/lib/cockpitFetch";

/**
 * Belfort's S&T Interview Desk console. Three modes, in the order you should use them:
 *   - Learn: learn ANYTHING in S&T, markets or the basic technicals. Pick one of 20 topics, or type any
 *     subject ("repo", "how CDS work", "the three statements"), at "from scratch" or "interview depth".
 *     Belfort teaches it (idea, worked number, how desks use it, how it's really asked, the trap), then
 *     checks you with one question and coaches the answer.
 *   - Quiz:  real S&T interview questions from the 390-question bank (each reported by public sources),
 *     by topic, subject, type or desk. When the bank has nothing for a subject, Belfort writes a practice
 *     question and says so. A hint if you're stuck, then a grade. Every graded rep lands on your
 *     spaced-rep deck, so misses come back (the same deck /learn drills).
 *   - Mock:  a full S&T superday with no feedback until the end, then an offer / no-offer debrief.
 *
 * Every call POSTs to /api/interview/prep. Streamed text re-renders through renderMarkdownSafe (the
 * XSS-safe path), so no raw model HTML reaches the DOM. This file must not import lib/stDesk.mjs: it
 * loads node:fs, and a Node builtin in a client bundle breaks the build (the 2026-09-17 incident).
 */

const ENDPOINT = "/api/interview/prep";
const MOCK_TARGET = 5;
const SUBJECT_MAX = 120;

type Group = { key: string; name: string };
type Topic = { key: string; name: string; desk: string; group: string; questions: number; due: number };
type Question = {
  id: string;
  q: string;
  topic: string;
  topicName: string;
  desk: string | null;
  category: string | null;
  sources: number;
  fromDeck: boolean;
  fromWorkbook?: boolean;
  difficulty?: string | null;
  practice?: boolean;
  misses?: number;
  poolSize?: number;
};
type WorkbookInfo = { questions: number; exported: string | null; firms: string[] };
const NO_WORKBOOK: WorkbookInfo = { questions: 0, exported: null, firms: [] };
type MockEntry = { question: string; answer: string };
/** What a lesson or a quiz is about: one of the curated topics, or anything Kenneth typed. */
type Focus = { topic: string; subject: string };
const NO_FOCUS: Focus = { topic: "", subject: "" };
const focusBody = (f: Focus) => (f.topic ? { topic: f.topic } : f.subject ? { subject: f.subject } : {});

const CATEGORIES: { key: string; label: string }[] = [
  { key: "", label: "any type" },
  { key: "technical", label: "technical" },
  { key: "markets", label: "markets" },
  { key: "desk-scenario", label: "desk scenario" },
  { key: "trade-pitch", label: "trade pitch" },
  { key: "math", label: "math" },
  { key: "brainteaser", label: "teaser" },
  { key: "fit", label: "fit" },
];
const DESKS: { key: string; label: string }[] = [
  { key: "", label: "any desk" },
  { key: "rates", label: "rates" },
  { key: "equity-derivatives", label: "eq derivs" },
  { key: "cash-equities", label: "cash eq" },
  { key: "delta-one", label: "delta one" },
  { key: "commodities", label: "commods" },
  { key: "general-markets", label: "general" },
];

const PROSE =
  "text-[13px] leading-relaxed text-[var(--text)] [&_h1]:mt-2 [&_h1]:mb-1 [&_h1]:text-[15px] [&_h1]:font-semibold [&_h2]:mt-3 [&_h2]:mb-1 [&_h2]:text-[12px] [&_h2]:font-semibold [&_h2]:uppercase [&_h2]:tracking-wide2 [&_h2]:text-[var(--text-dim)] [&_p]:my-1.5 [&_ul]:my-1.5 [&_ul]:list-disc [&_ul]:pl-4 [&_ol]:my-1.5 [&_ol]:list-decimal [&_ol]:pl-4 [&_li]:my-0.5 [&_a]:text-accent [&_a]:underline [&_strong]:text-[var(--text)] [&_code]:rounded [&_code]:bg-white/10 [&_code]:px-1 [&_em]:text-[var(--text-dim)] [&_hr]:my-2 [&_hr]:border-white/10 [&_table]:my-2 [&_table]:w-full [&_table]:border-collapse [&_th]:border [&_th]:border-white/10 [&_th]:px-2 [&_th]:py-0.5 [&_th]:text-left [&_td]:border [&_td]:border-white/10 [&_td]:px-2 [&_td]:py-0.5";

/** The lesson's closing "**Check:** ..." line. (Client-side twin of stDesk.parseCheck; see header.) */
function parseCheck(lesson: string): string {
  const m = lesson.match(/\*\*\s*Check\s*:?\s*\*\*\s*:?\s*([\s\S]+?)\s*$/i);
  return m ? m[1].trim().slice(0, 600) : "";
}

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

type Result<T> = { ok: true; data: T } | { ok: false; error: string; practice?: boolean };

async function readError(r: Response): Promise<{ error: string; practice?: boolean }> {
  try {
    const j = (await r.json()) as { error?: string; practice?: boolean };
    if (j.error) return { error: j.error, practice: j.practice === true };
  } catch {
    /* keep default */
  }
  return { error: `Belfort couldn't respond (${r.status}).` };
}

async function postStream(body: unknown, onChunk: (acc: string) => void, signal: AbortSignal): Promise<Result<string>> {
  const r = await cockpitFetch(ENDPOINT, {
    method: "POST",
    headers: { "content-type": "application/json" },
    body: JSON.stringify(body),
    signal,
  });
  const ctype = r.headers.get("content-type") ?? "";
  if (!r.ok || ctype.includes("application/json")) return { ok: false, ...(await readError(r)) };
  const text = await streamInto(r, onChunk);
  if (!text.trim()) return { ok: false, error: "Belfort came back empty. Try again." };
  return { ok: true, data: text };
}

async function postJson<T>(body: unknown, signal?: AbortSignal): Promise<Result<T>> {
  const r = await cockpitFetch(ENDPOINT, {
    method: "POST",
    headers: { "content-type": "application/json" },
    body: JSON.stringify(body),
    signal,
  });
  if (!r.ok) return { ok: false, ...(await readError(r)) };
  return { ok: true, data: (await r.json()) as T };
}

const isAbort = (e: unknown) => (e as { name?: string }).name === "AbortError";

function useAbort() {
  const ref = useRef<AbortController | null>(null);
  useEffect(() => () => ref.current?.abort(), []);
  return () => {
    ref.current?.abort();
    const c = new AbortController();
    ref.current = c;
    return c.signal;
  };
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

function Chip({ on, onClick, disabled, children }: { on: boolean; onClick: () => void; disabled?: boolean; children: React.ReactNode }) {
  return (
    <button
      type="button"
      onClick={onClick}
      disabled={disabled}
      className="rounded px-2.5 py-1 text-[11px] uppercase tracking-wide2 transition-opacity disabled:opacity-40"
      style={
        on
          ? { background: "var(--accent)", color: "var(--bg)" }
          : { background: "var(--bg-raised)", color: "var(--text-dim)", border: "1px solid var(--accent-edge)" }
      }
    >
      {children}
    </button>
  );
}

function Primary({ onClick, disabled, children }: { onClick: () => void; disabled?: boolean; children: React.ReactNode }) {
  return (
    <button
      type="button"
      onClick={onClick}
      disabled={disabled}
      className="self-start rounded-md px-4 py-2 text-[13px] font-medium text-[var(--bg)] transition-opacity disabled:opacity-40"
      style={{ background: "var(--accent)" }}
    >
      {children}
    </button>
  );
}

function Secondary({ onClick, disabled, children }: { onClick: () => void; disabled?: boolean; children: React.ReactNode }) {
  return (
    <button
      type="button"
      onClick={onClick}
      disabled={disabled}
      className="self-start rounded-md border px-3 py-2 text-[12px] text-[var(--text-dim)] transition-opacity hover:text-accent disabled:opacity-40"
      style={{ borderColor: "var(--accent-edge)" }}
    >
      {children}
    </button>
  );
}

function AnswerBox({
  value,
  onChange,
  onSubmit,
  disabled,
  placeholder,
}: {
  value: string;
  onChange: (v: string) => void;
  onSubmit: () => void;
  disabled?: boolean;
  placeholder: string;
}) {
  return (
    <textarea
      value={value}
      onChange={(e) => onChange(e.target.value)}
      onKeyDown={(e) => {
        if (e.key === "Enter" && (e.metaKey || e.ctrlKey)) {
          e.preventDefault();
          onSubmit();
        }
      }}
      placeholder={placeholder}
      disabled={disabled}
      rows={5}
      className="w-full resize-y rounded-md border bg-transparent px-3 py-2 text-[13px] text-[var(--text)] outline-none placeholder:text-[var(--text-faint)] disabled:opacity-60"
      style={{ background: "var(--bg-raised)", borderColor: "var(--accent-edge)" }}
    />
  );
}

/** One-line free-text subject input; Enter submits. */
function SubjectInput({
  value,
  onChange,
  onSubmit,
  disabled,
  placeholder,
}: {
  value: string;
  onChange: (v: string) => void;
  onSubmit: () => void;
  disabled?: boolean;
  placeholder: string;
}) {
  return (
    <input
      type="text"
      value={value}
      maxLength={SUBJECT_MAX}
      onChange={(e) => onChange(e.target.value)}
      onKeyDown={(e) => {
        if (e.key === "Enter") {
          e.preventDefault();
          onSubmit();
        }
      }}
      placeholder={placeholder}
      disabled={disabled}
      className="min-w-0 flex-1 rounded-md border bg-transparent px-3 py-2 text-[13px] text-[var(--text)] outline-none placeholder:text-[var(--text-faint)] disabled:opacity-60"
      style={{ background: "var(--bg-raised)", borderColor: "var(--accent-edge)" }}
    />
  );
}

function Section({ label, children }: { label: string; children: React.ReactNode }) {
  return (
    <div className="flex flex-col gap-1 border-t pt-3" style={{ borderColor: "var(--accent-edge)" }}>
      <span className="text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">{label}</span>
      {children}
    </div>
  );
}

const Faint = ({ children }: { children: React.ReactNode }) => <p className="text-[12px] text-[var(--text-faint)]">{children}</p>;
const Err = ({ msg }: { msg: string | null }) => (msg ? <p className="text-[12px] text-red-400">{msg}</p> : null);

/** Topic chips, grouped (S&T desks & markets / Basic technicals / Fit). */
function TopicPicker({
  topics,
  groups,
  selected,
  onPick,
  disabled,
  showDue,
}: {
  topics: Topic[];
  groups: Group[];
  selected: string;
  onPick: (key: string) => void;
  disabled?: boolean;
  showDue?: boolean;
}) {
  if (!topics.length) return <Faint>Loading topics…</Faint>;
  return (
    <div className="flex flex-col gap-2">
      {groups.map((g) => {
        const list = topics.filter((t) => t.group === g.key);
        if (!list.length) return null;
        return (
          <div key={g.key} className="flex flex-col gap-1">
            <span className="text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">{g.name}</span>
            <div className="flex flex-wrap gap-1.5">
              {list.map((t) => (
                <Chip key={t.key} on={selected === t.key} onClick={() => onPick(t.key)} disabled={disabled}>
                  {t.name}
                  {showDue && t.due ? <span className="ml-1 opacity-70">· {t.due} due</span> : null}
                </Chip>
              ))}
            </div>
          </div>
        );
      })}
    </div>
  );
}

/* --------------------------------- Learn ---------------------------------- */

function LearnPane({
  topics,
  groups,
  onQuiz,
  refresh,
}: {
  topics: Topic[];
  groups: Group[];
  onQuiz: (f: Focus) => void;
  refresh: () => void;
}) {
  const [focus, setFocus] = useState<Focus>(NO_FOCUS);
  const [typed, setTyped] = useState("");
  const [level, setLevel] = useState<"scratch" | "desk">("desk");
  const [lesson, setLesson] = useState("");
  const [check, setCheck] = useState("");
  const [answer, setAnswer] = useState("");
  const [feedback, setFeedback] = useState("");
  const [phase, setPhase] = useState<"idle" | "teaching" | "answering" | "checking" | "checked">("idle");
  const [error, setError] = useState<string | null>(null);
  const fresh = useAbort();
  const busy = phase === "teaching" || phase === "checking";
  const label = focus.topic ? (topics.find((t) => t.key === focus.topic)?.name ?? focus.topic) : focus.subject;

  // `lvl` is explicit so "re-teach from scratch" can't read a stale level from this render's closure.
  const teach = async (f: Focus, lvl: "scratch" | "desk" = level) => {
    if (busy || (!f.topic && !f.subject)) return;
    const signal = fresh();
    setLevel(lvl);
    setFocus(f);
    setLesson("");
    setCheck("");
    setAnswer("");
    setFeedback("");
    setError(null);
    setPhase("teaching");
    try {
      const res = await postStream({ intent: "learn", level: lvl, ...focusBody(f) }, setLesson, signal);
      if (!res.ok) {
        setError(res.error);
        setPhase("idle");
        return;
      }
      const c = parseCheck(res.data);
      setCheck(c);
      setPhase(c ? "answering" : "checked");
      if (!c) setError("The lesson came back without a check question. Quiz yourself on it instead.");
    } catch (e) {
      if (!isAbort(e)) {
        setError("Lost the connection to Belfort. Try again.");
        setPhase("idle");
      }
    }
  };

  const teachTyped = () => {
    const s = typed.trim().slice(0, SUBJECT_MAX);
    if (s) teach({ topic: "", subject: s });
  };

  const submit = async () => {
    if (phase !== "answering" || !answer.trim()) return;
    const signal = fresh();
    setFeedback("");
    setError(null);
    setPhase("checking");
    try {
      const res = await postStream({ intent: "check", ...focusBody(focus), question: check, answer: answer.trim() }, setFeedback, signal);
      if (!res.ok) {
        setError(res.error);
        setPhase("answering");
        return;
      }
      setPhase("checked");
      refresh();
    } catch (e) {
      if (!isAbort(e)) {
        setError("Lost the connection to Belfort. Try again.");
        setPhase("answering");
      }
    }
  };

  return (
    <div className="flex flex-col gap-3">
      <Faint>Learn anything in S&amp;T, markets or the basic technicals. Belfort teaches it first, then checks you with one question.</Faint>
      <div className="flex flex-wrap items-center gap-2">
        <SubjectInput
          value={typed}
          onChange={setTyped}
          onSubmit={teachTyped}
          disabled={busy}
          placeholder="type anything: repo, how CDS work, the three statements, gamma scalping…"
        />
        <Primary onClick={teachTyped} disabled={busy || !typed.trim()}>
          teach me
        </Primary>
      </div>
      <div className="flex flex-wrap items-center gap-1.5">
        <span className="text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">level</span>
        <Chip on={level === "scratch"} onClick={() => setLevel("scratch")} disabled={busy}>
          from scratch
        </Chip>
        <Chip on={level === "desk"} onClick={() => setLevel("desk")} disabled={busy}>
          interview depth
        </Chip>
      </div>
      <TopicPicker topics={topics} groups={groups} selected={focus.topic} onPick={(k) => teach({ topic: k, subject: "" })} disabled={busy} showDue />
      <Err msg={error} />

      {lesson ? (
        <Section label={`lesson · ${label} · ${level === "scratch" ? "from scratch" : "interview depth"}`}>
          <Article md={lesson} />
        </Section>
      ) : phase === "teaching" ? (
        <Faint>Belfort is writing the lesson…</Faint>
      ) : null}

      {(phase === "answering" || phase === "checking" || phase === "checked") && check ? (
        <div className="flex flex-col gap-2">
          <AnswerBox
            value={answer}
            onChange={setAnswer}
            onSubmit={submit}
            disabled={phase !== "answering"}
            placeholder="answer the check: the idea, the number, the direction…"
          />
          {phase === "answering" ? (
            <Primary onClick={submit} disabled={!answer.trim()}>
              check me ⌘⏎
            </Primary>
          ) : null}
        </div>
      ) : null}

      {phase === "checking" && !feedback ? <Faint>Belfort is reading your answer…</Faint> : null}
      {feedback ? (
        <Section label="coaching">
          <Article md={feedback} />
        </Section>
      ) : null}

      {phase === "checked" && (focus.topic || focus.subject) ? (
        <div className="flex flex-wrap gap-2">
          <Primary onClick={() => onQuiz(focus)}>quiz me on {label}</Primary>
          <Secondary onClick={() => teach(focus)}>teach it again</Secondary>
          {level === "desk" ? (
            <Secondary onClick={() => teach(focus, "scratch")}>re-teach from scratch</Secondary>
          ) : null}
        </div>
      ) : null}
    </div>
  );
}

/* ---------------------------------- Quiz ---------------------------------- */

function QuizPane({
  topics,
  groups,
  focus,
  setFocus,
  dueCount,
  wbCount,
  refresh,
}: {
  topics: Topic[];
  groups: Group[];
  focus: Focus;
  setFocus: (f: Focus) => void;
  dueCount: number;
  wbCount: number;
  refresh: () => void;
}) {
  const [source, setSource] = useState<"bank" | "workbook">("bank");
  const [category, setCategory] = useState("");
  const [desk, setDesk] = useState("");
  const [typed, setTyped] = useState(focus.subject);
  const [dueFirst, setDueFirst] = useState(true);
  const [question, setQuestion] = useState<Question | null>(null);
  const [answer, setAnswer] = useState("");
  const [hint, setHint] = useState("");
  const [grade, setGrade] = useState("");
  const [phase, setPhase] = useState<"idle" | "loading" | "answering" | "hinting" | "grading" | "graded">("idle");
  const [error, setError] = useState<string | null>(null);
  const [seen, setSeen] = useState<string[]>([]);
  const fresh = useAbort();
  const busy = phase === "loading" || phase === "grading" || phase === "hinting";
  const focusName = focus.topic ? (topics.find((t) => t.key === focus.topic)?.name ?? focus.topic) : focus.subject;

  const practice = async (signal: AbortSignal) => {
    // The bank has nothing for this focus: Belfort writes one, and the UI says so.
    let text = "";
    const res = await postStream({ intent: "practice", ...focusBody(focus) }, (acc) => (text = acc), signal);
    if (!res.ok) return res;
    const q: Question = {
      id: "",
      q: res.data.trim(),
      topic: focus.topic,
      topicName: focusName || "practice",
      desk: null,
      category: null,
      sources: 0,
      fromDeck: false,
      practice: true,
    };
    setQuestion(q);
    return { ok: true as const, data: text };
  };

  const next = async () => {
    if (busy) return;
    const signal = fresh();
    setAnswer("");
    setHint("");
    setGrade("");
    setError(null);
    setPhase("loading");
    try {
      const fromBank = source === "bank";
      const res = await postJson<{ ok: boolean; question: Question; due: number }>(
        {
          intent: "ask",
          source,
          ...focusBody(focus),
          category: fromBank ? category || undefined : undefined,
          desk: fromBank ? desk || undefined : undefined,
          exclude: seen,
          due: fromBank && dueFirst && dueCount > 0 && !focus.topic && !focus.subject,
        },
        signal,
      );
      if (res.ok) {
        setQuestion(res.data.question);
        setSeen((s) => [...s.slice(-50), res.data.question.id]);
        setPhase("answering");
        return;
      }
      if (res.practice && (focus.topic || focus.subject) && (source === "workbook" || (!category && !desk))) {
        const p = await practice(signal);
        if (p.ok) {
          setPhase("answering");
          return;
        }
        setError(p.error);
      } else {
        setError(res.error);
      }
      setPhase(question ? "graded" : "idle");
    } catch (e) {
      if (!isAbort(e)) {
        setError("Lost the connection to Belfort. Try again.");
        setPhase("idle");
      }
    }
  };

  const applyTyped = () => {
    const s = typed.trim().slice(0, SUBJECT_MAX);
    setFocus(s ? { topic: "", subject: s } : NO_FOCUS);
    setSeen([]);
  };

  const askHint = async () => {
    if (!question || phase !== "answering") return;
    const signal = fresh();
    setHint("");
    setPhase("hinting");
    try {
      const res = await postStream({ intent: "hint", qid: question.id || undefined, question: question.q }, setHint, signal);
      if (!res.ok) setError(res.error);
    } catch (e) {
      if (!isAbort(e)) setError("Lost the connection to Belfort. Try again.");
    }
    setPhase("answering");
  };

  const submit = async () => {
    if (!question || phase !== "answering" || !answer.trim()) return;
    const signal = fresh();
    setGrade("");
    setError(null);
    setPhase("grading");
    try {
      const res = await postStream(
        { intent: "grade", qid: question.id || undefined, question: question.q, answer: answer.trim() },
        setGrade,
        signal,
      );
      if (!res.ok) {
        setError(res.error);
        setPhase("answering");
        return;
      }
      setPhase("graded");
      refresh();
    } catch (e) {
      if (!isAbort(e)) {
        setError("Lost the connection to Belfort. Try again.");
        setPhase("answering");
      }
    }
  };

  const meta = !question
    ? ""
    : question.practice
      ? `practice question · written by Belfort, not from the bank · ${question.topicName}`
      : question.fromWorkbook
        ? `from your workbook${question.category ? ` · ${question.category}` : ""}${question.difficulty ? ` · difficulty ${question.difficulty}` : ""} · ${question.topicName} · graded against your answer key`
        : question.fromDeck
        ? `from your deck · ${question.topicName}${question.misses ? ` · missed ${question.misses}× before` : ""}`
        : `real question · reported by ${question.sources || 1} public source${question.sources === 1 ? "" : "s"} · ${question.topicName}${question.desk ? ` · ${question.desk}` : ""}${question.category ? ` · ${question.category}` : ""}`;

  return (
    <div className="flex flex-col gap-3">
      <div className="flex flex-wrap items-center gap-1.5">
        <span className="text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">questions from</span>
        <Chip
          on={source === "bank"}
          onClick={() => {
            setSource("bank");
            setSeen([]);
          }}
          disabled={busy}
        >
          reported (390)
        </Chip>
        <Chip
          on={source === "workbook"}
          onClick={() => {
            setSource("workbook");
            setSeen([]);
          }}
          disabled={busy || wbCount === 0}
        >
          my workbook ({wbCount})
        </Chip>
      </div>
      <div className="flex flex-wrap items-center gap-2">
        <SubjectInput value={typed} onChange={setTyped} onSubmit={applyTyped} disabled={busy} placeholder="quiz me on anything: repo, CDS, DV01…" />
        <Secondary onClick={applyTyped} disabled={busy}>
          {typed.trim() ? "use subject" : "clear subject"}
        </Secondary>
      </div>
      {focus.subject ? <Faint>Quizzing on: {focus.subject}</Faint> : null}
      <div className="flex flex-wrap gap-1.5">
        <Chip on={!focus.topic && !focus.subject} onClick={() => setFocus(NO_FOCUS)} disabled={busy}>
          any topic
        </Chip>
      </div>
      <TopicPicker
        topics={topics}
        groups={groups}
        selected={focus.topic}
        onPick={(k) => {
          setTyped("");
          setFocus({ topic: k, subject: "" });
          setSeen([]);
        }}
        disabled={busy}
      />
      {source === "bank" ? (
        <>
          <div className="flex flex-wrap gap-1.5">
            {CATEGORIES.map((c) => (
              <Chip key={c.key || "any"} on={category === c.key} onClick={() => setCategory(c.key)} disabled={busy}>
                {c.label}
              </Chip>
            ))}
          </div>
          <div className="flex flex-wrap items-center gap-1.5">
            {DESKS.map((d) => (
              <Chip key={d.key || "any"} on={desk === d.key} onClick={() => setDesk(d.key)} disabled={busy}>
                {d.label}
              </Chip>
            ))}
            <label className="ml-2 flex items-center gap-1.5 text-[11px] uppercase tracking-wide2 text-[var(--text-dim)]">
              <input type="checkbox" checked={dueFirst} onChange={(e) => setDueFirst(e.target.checked)} disabled={busy} />
              due cards first ({dueCount})
            </label>
          </div>
        </>
      ) : (
        <Faint>Your own 83 hand-written questions. Every one is graded against its answer key: what they&apos;re testing, what a strong answer hits, the red flags.</Faint>
      )}

      <Primary onClick={next} disabled={busy}>
        {phase === "loading" ? "pulling…" : question ? "next question" : "start quiz"}
      </Primary>
      <Err msg={error} />

      {question ? (
        <Section label={meta}>
          <Article md={question.q} />
        </Section>
      ) : phase === "idle" ? (
        <Faint>Real S&amp;T interview questions, each one reported by public sources. Answer, get graded, and misses come back on your deck.</Faint>
      ) : null}

      {question && phase !== "loading" ? (
        <div className="flex flex-col gap-2">
          <AnswerBox
            value={answer}
            onChange={setAnswer}
            onSubmit={submit}
            disabled={phase === "grading" || phase === "graded"}
            placeholder="answer like you're on the desk: the number, the direction, your view…"
          />
          {phase === "answering" || phase === "hinting" ? (
            <div className="flex flex-wrap gap-2">
              <Primary onClick={submit} disabled={!answer.trim() || phase === "hinting"}>
                grade me ⌘⏎
              </Primary>
              <Secondary onClick={askHint} disabled={phase === "hinting" || !!hint}>
                {phase === "hinting" ? "thinking…" : hint ? "hint given" : "hint"}
              </Secondary>
            </div>
          ) : null}
        </div>
      ) : null}

      {hint ? (
        <Section label="hint">
          <Article md={hint} />
        </Section>
      ) : null}
      {phase === "grading" && !grade ? <Faint>Belfort is grading…</Faint> : null}
      {grade ? (
        <Section label="grade">
          <Article md={grade} />
        </Section>
      ) : null}
    </div>
  );
}

/* ---------------------------------- Mock ---------------------------------- */

function MockPane({ firms }: { firms: string[] }) {
  const [firm, setFirm] = useState("");
  const [phase, setPhase] = useState<"idle" | "asking" | "answering" | "debriefing" | "done">("idle");
  const [transcript, setTranscript] = useState<MockEntry[]>([]);
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");
  const [debrief, setDebrief] = useState("");
  const [error, setError] = useState<string | null>(null);
  const fresh = useAbort();
  const busy = phase === "asking" || phase === "debriefing";
  const asked = transcript.length;

  const askNext = async (history: MockEntry[], signal: AbortSignal) => {
    setQuestion("");
    setAnswer("");
    setPhase("asking");
    const res = await postStream(
      { intent: "mock_next", transcript: history, target: MOCK_TARGET, firm: firm || undefined },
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
      if (!isAbort(e)) {
        setError("Lost the connection to Belfort. Try again.");
        setPhase("idle");
      }
    }
  };

  const submit = async () => {
    if (phase !== "answering" || !answer.trim()) return;
    const signal = fresh();
    const next = [...transcript, { question, answer: answer.trim() }];
    setTranscript(next);
    setError(null);
    try {
      if (next.length < MOCK_TARGET) {
        await askNext(next, signal);
      } else {
        setPhase("debriefing");
        setDebrief("");
        const res = await postStream(
          { intent: "mock_debrief", transcript: next, target: MOCK_TARGET, firm: firm || undefined },
          setDebrief,
          signal,
        );
        if (!res.ok) setError(res.error);
        setPhase("done");
      }
    } catch (e) {
      if (!isAbort(e)) {
        setError("Lost the connection to Belfort. Try again.");
        setPhase(next.length >= MOCK_TARGET ? "done" : "answering");
      }
    }
  };

  return (
    <div className="flex flex-col gap-3">
      {phase === "idle" ? (
        <>
          <Faint>
            A full S&amp;T superday: {MOCK_TARGET} questions (a markets view, a desk technical, mental math, a trade pitch, fit), no
            feedback until the end, then an offer / no-offer debrief. Use it once Learn and Quiz feel solid.
          </Faint>
          {firms.length ? (
            <label className="flex flex-wrap items-center gap-2 text-[11px] uppercase tracking-wide2 text-[var(--text-dim)]">
              superday at
              <select
                value={firm}
                onChange={(e) => setFirm(e.target.value)}
                className="rounded-md border px-2 py-1.5 text-[12px] normal-case tracking-normal text-[var(--text)] outline-none"
                style={{ background: "var(--bg-raised)", borderColor: "var(--accent-edge)" }}
              >
                <option value="">any firm (generic)</option>
                {firms.map((f) => (
                  <option key={f} value={f}>
                    {f}
                  </option>
                ))}
              </select>
            </label>
          ) : null}
          {firm ? <Faint>Fit questions and the debrief use your workbook&apos;s intel on {firm}; anything marked &quot;verify&quot; is treated as unconfirmed.</Faint> : null}
          <Primary onClick={start}>start superday{firm ? ` at ${firm}` : ""}</Primary>
        </>
      ) : (
        <div className="flex items-center justify-between">
          <span className="text-[11px] uppercase tracking-wide2 text-[var(--text-faint)]">
            {phase === "done" || phase === "debriefing" ? "debrief" : `question ${Math.min(asked + 1, MOCK_TARGET)} of ${MOCK_TARGET}`}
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
      <Err msg={error} />

      {phase !== "idle" && phase !== "debriefing" && phase !== "done" && question ? (
        <Section label="interviewer">
          <Article md={question} />
        </Section>
      ) : phase === "asking" && !question ? (
        <Faint>The interviewer is thinking…</Faint>
      ) : null}

      {phase === "answering" && question ? (
        <div className="flex flex-col gap-2">
          <AnswerBox value={answer} onChange={setAnswer} onSubmit={submit} placeholder="answer: no feedback till the end, just like the real thing…" />
          <Primary onClick={submit} disabled={!answer.trim()}>
            {asked + 1 >= MOCK_TARGET ? "finish & get graded ⌘⏎" : "next ⌘⏎"}
          </Primary>
        </div>
      ) : null}

      {phase === "debriefing" && !debrief ? <Faint>Belfort is scoring the superday…</Faint> : null}
      {debrief ? (
        <Section label="debrief">
          <Article md={debrief} />
          {phase === "done" ? <Primary onClick={start}>run another</Primary> : null}
        </Section>
      ) : null}
    </div>
  );
}

/* --------------------------------- Shell ---------------------------------- */

type Mode = "learn" | "quiz" | "mock";
const MODES: { key: Mode; label: string }[] = [
  { key: "learn", label: "learn · anything" },
  { key: "quiz", label: "quiz · real questions" },
  { key: "mock", label: "mock · full superday" },
];
const FALLBACK_GROUPS: Group[] = [
  { key: "desk", name: "S&T desks & markets" },
  { key: "basics", name: "Basic technicals" },
  { key: "fit", name: "Fit" },
];

export function InterviewConsole() {
  const [mode, setMode] = useState<Mode>("learn");
  const [topics, setTopics] = useState<Topic[]>([]);
  const [groups, setGroups] = useState<Group[]>(FALLBACK_GROUPS);
  const [due, setDue] = useState(0);
  const [quizFocus, setQuizFocus] = useState<Focus>(NO_FOCUS);
  const [workbook, setWorkbook] = useState<WorkbookInfo>(NO_WORKBOOK);
  const [loadError, setLoadError] = useState<string | null>(null);

  const refresh = useCallback(() => {
    postJson<{ ok: boolean; topics: Topic[]; groups?: Group[]; due: number; workbook?: WorkbookInfo }>({ intent: "topics" })
      .then((r) => {
        if (r.ok) {
          setTopics(r.data.topics);
          if (Array.isArray(r.data.groups) && r.data.groups.length) setGroups(r.data.groups);
          if (r.data.workbook && Array.isArray(r.data.workbook.firms)) setWorkbook(r.data.workbook);
          setDue(r.data.due);
          setLoadError(null);
        } else {
          setLoadError(r.error);
        }
      })
      .catch(() => setLoadError("Couldn't load the S&T topics."));
  }, []);

  useEffect(() => {
    refresh();
  }, [refresh]);

  return (
    <div className="flex flex-col gap-4">
      <div className="flex flex-wrap items-center gap-1.5">
        {MODES.map((m) => (
          <Chip key={m.key} on={mode === m.key} onClick={() => setMode(m.key)}>
            {m.label}
          </Chip>
        ))}
        <span className="ml-auto text-[11px] uppercase tracking-wide2 text-[var(--text-faint)]">
          {due ? `${due} due on your deck today` : "deck clear today"}
        </span>
      </div>
      <Err msg={loadError} />

      {mode === "learn" ? (
        <LearnPane
          topics={topics}
          groups={groups}
          refresh={refresh}
          onQuiz={(f) => {
            setQuizFocus(f);
            setMode("quiz");
          }}
        />
      ) : mode === "quiz" ? (
        <QuizPane
          topics={topics}
          groups={groups}
          focus={quizFocus}
          setFocus={setQuizFocus}
          dueCount={due}
          wbCount={workbook.questions}
          refresh={refresh}
        />
      ) : (
        <MockPane firms={workbook.firms} />
      )}
    </div>
  );
}
