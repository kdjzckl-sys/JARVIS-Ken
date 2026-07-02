"use client";

import { useRef, useState } from "react";
import { renderMarkdownSafe } from "../../lib/markdown.mjs";
import { cockpitFetch } from "@/lib/cockpitFetch";

/**
 * "Ask Kenny" — the learn-more box on the markets terminal. Kenneth types
 * whatever caught his eye (a ticker, a headline, an economic print, a deal, a
 * concept) and Kenny teaches it, grounded in today's tape.
 *
 * POSTs to /api/markets/ask and reads the plain-text stream, re-rendering the
 * accumulated answer as markdown via renderMarkdownSafe each chunk — the same
 * XSS-safe path as the read panel, so no raw model HTML reaches the DOM.
 */
export function AskKenny() {
  const [question, setQuestion] = useState("");
  const [asked, setAsked] = useState<string | null>(null);
  const [answer, setAnswer] = useState("");
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const abortRef = useRef<AbortController | null>(null);

  const ask = async () => {
    const q = question.trim();
    if (!q || busy) return;

    // Cancel any in-flight answer before starting a new one.
    abortRef.current?.abort();
    const ctrl = new AbortController();
    abortRef.current = ctrl;

    setAsked(q);
    setAnswer("");
    setError(null);
    setBusy(true);
    setQuestion("");

    try {
      const r = await cockpitFetch("/api/markets/ask", {
        method: "POST",
        headers: { "content-type": "application/json" },
        body: JSON.stringify({ question: q }),
        signal: ctrl.signal,
      });

      // Errors come back as JSON; a good answer comes back as a text stream.
      const ctype = r.headers.get("content-type") ?? "";
      if (!r.ok || ctype.includes("application/json")) {
        let msg = `Kenny couldn't answer (${r.status}).`;
        try {
          const j = (await r.json()) as { error?: string };
          if (j.error) msg = j.error;
        } catch {
          /* keep default */
        }
        setError(msg);
        setBusy(false);
        return;
      }

      const reader = r.body?.getReader();
      if (!reader) {
        setError("No response stream from Kenny.");
        setBusy(false);
        return;
      }
      const decoder = new TextDecoder();
      let acc = "";
      for (;;) {
        const { done, value } = await reader.read();
        if (done) break;
        acc += decoder.decode(value, { stream: true });
        setAnswer(acc);
      }
      if (!acc.trim()) setError("Kenny came back empty — try rephrasing.");
    } catch (e) {
      if ((e as { name?: string }).name !== "AbortError") {
        setError("Lost the connection to Kenny. Try again.");
      }
    } finally {
      setBusy(false);
    }
  };

  return (
    <div className="flex flex-col gap-2">
      <h3 className="text-[10px] uppercase tracking-wide2 text-accent">Kenny · ask</h3>

      <div className="flex items-center gap-2">
        <input
          value={question}
          onChange={(e) => setQuestion(e.target.value)}
          onKeyDown={(e) => {
            if (e.key === "Enter") ask();
          }}
          placeholder="a ticker, headline, print, concept…"
          disabled={busy}
          className="flex-1 rounded-md border bg-transparent px-3 py-1.5 text-[12px] text-[var(--text)] outline-none placeholder:text-[var(--text-faint)] disabled:opacity-50"
          style={{ background: "var(--bg-raised)", borderColor: "var(--accent-edge)" }}
        />
        <button
          type="button"
          onClick={ask}
          disabled={busy || !question.trim()}
          className="rounded-md px-3 py-1.5 text-[12px] font-medium text-[var(--bg)] transition-opacity disabled:opacity-40"
          style={{ background: "var(--accent)" }}
        >
          {busy ? "…" : "ask"}
        </button>
      </div>

      {asked ? (
        <div className="flex flex-col gap-1">
          <p className="text-[11px] italic text-[var(--text-dim)]">“{asked}”</p>
          {error ? (
            <p className="text-[11px] text-red-400">{error}</p>
          ) : answer ? (
            <article
              className="text-[12px] leading-relaxed text-[var(--text)] [&_h1]:mt-2 [&_h1]:mb-1 [&_h1]:text-[14px] [&_h1]:font-semibold [&_h2]:mt-2 [&_h2]:mb-1 [&_h2]:text-[12px] [&_h2]:font-semibold [&_h2]:uppercase [&_h2]:tracking-wide2 [&_h2]:text-[var(--text-dim)] [&_p]:my-1 [&_ul]:my-1 [&_ul]:list-disc [&_ul]:pl-4 [&_ol]:my-1 [&_ol]:list-decimal [&_ol]:pl-4 [&_li]:my-0.5 [&_a]:text-accent [&_a]:underline [&_strong]:text-[var(--text)] [&_code]:rounded [&_code]:bg-white/10 [&_code]:px-1 [&_table]:my-2 [&_table]:w-full [&_table]:border-collapse [&_th]:border [&_th]:border-white/10 [&_th]:px-2 [&_th]:py-0.5 [&_th]:text-left [&_td]:border [&_td]:border-white/10 [&_td]:px-2 [&_td]:py-0.5"
              // renderMarkdownSafe escapes the source and emits only a fixed safe-tag
              // whitelist — same vault-markdown path the read panel uses.
              // eslint-disable-next-line react/no-danger
              dangerouslySetInnerHTML={{ __html: renderMarkdownSafe(answer) }}
            />
          ) : (
            <p className="text-[11px] text-[var(--text-faint)]">Kenny is reading the tape…</p>
          )}
        </div>
      ) : (
        <p className="text-[11px] text-[var(--text-faint)]">
          Ask Kenny to break down anything on the screen — grounded in today’s tape.
        </p>
      )}
    </div>
  );
}
