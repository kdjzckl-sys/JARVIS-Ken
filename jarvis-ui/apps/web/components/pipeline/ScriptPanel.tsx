"use client";

import { useEffect, useState } from "react";
import type { Deal, PipelineKey } from "@/config/pipelines";
import { cockpitFetch } from "@/lib/cockpitFetch";

type Channel = "call" | "email" | "sms";
const CHANNEL_TABS: { key: Channel; label: string }[] = [
  { key: "call", label: "☎ Call" },
  { key: "email", label: "✉ Email" },
  { key: "sms", label: "💬 SMS" },
];
const CHANNEL_HINT: Record<Channel, string> = {
  call: "Read-aloud · grounded + quantified",
  email: "Cold email to the DM · draft-only, you send it",
  sms: "Cold SMS to the DM · consent-gated, you send it",
};

/**
 * Right-side drawer that shows Lambo's generated cold-call script for one deal.
 * Mirrors DealEditor's drawer shell (overlay + right panel + HUD theme vars).
 * Fetches POST /api/lambo/script on open, renders the returned script as plain
 * text — never HTML, so a model-authored string can't inject markup. Handles the
 * loading, error, and refusal (disqualified / do-not-contact) cases.
 */
export function ScriptPanel({
  pipeline,
  deal,
  onClose,
}: {
  pipeline: PipelineKey;
  deal: Deal;
  onClose: () => void;
}) {
  const [channel, setChannel] = useState<Channel>("call");
  const [loading, setLoading] = useState(true);
  const [script, setScript] = useState<string>("");
  const [error, setError] = useState<string>("");
  const [refused, setRefused] = useState(false);
  const [copied, setCopied] = useState(false);

  useEffect(() => {
    let cancelled = false;
    setLoading(true);
    setScript("");
    setError("");
    setRefused(false);
    setCopied(false);

    const run = async () => {
      try {
        const res = await cockpitFetch("/api/lambo/script", {
          method: "POST",
          headers: { "content-type": "application/json" },
          body: JSON.stringify({ pipeline, id: deal.id, channel }),
          cache: "no-store",
        });

        // JSON => a pre-flight error or refusal (no key, disqualified, do-not-contact…).
        const ctype = res.headers.get("content-type") || "";
        if (ctype.includes("application/json")) {
          const data = (await res.json().catch(() => null)) as
            | { ok?: boolean; script?: string; error?: string; refused?: boolean }
            | null;
          if (cancelled) return;
          if (data?.ok && typeof data.script === "string") {
            setScript(data.script);
          } else {
            setRefused(Boolean(data?.refused));
            setError(data?.error || `Couldn't draft a script (HTTP ${res.status}).`);
          }
          return;
        }

        // Otherwise it's the streamed script — render it as it arrives.
        if (!res.ok || !res.body) {
          if (!cancelled) setError(`Couldn't draft a script (HTTP ${res.status}).`);
          return;
        }
        const reader = res.body.getReader();
        const dec = new TextDecoder();
        let acc = "";
        if (!cancelled) setLoading(false); // first byte ends the spinner; text fills in live
        for (;;) {
          const { done, value } = await reader.read();
          if (done) break;
          acc += dec.decode(value, { stream: true });
          if (cancelled) {
            reader.cancel().catch(() => {});
            return;
          }
          setScript(acc);
        }
        if (!cancelled && !acc.trim()) setError("The model returned an empty script. Try again.");
      } catch {
        if (!cancelled) setError("Network error reaching the script generator.");
      } finally {
        if (!cancelled) setLoading(false);
      }
    };
    run();
    return () => {
      cancelled = true;
    };
  }, [pipeline, deal.id, channel]);

  async function copy() {
    try {
      await navigator.clipboard.writeText(script);
      setCopied(true);
      window.setTimeout(() => setCopied(false), 1500);
    } catch {
      // clipboard blocked — leave the button as-is
    }
  }

  return (
    <div className="fixed inset-0 z-50 flex justify-end" onClick={onClose}>
      <div className="absolute inset-0 bg-black/40" />
      <div
        className="relative flex h-full w-full max-w-md flex-col gap-3 overflow-y-auto border-l p-5"
        style={{ background: "var(--bg)", borderColor: "var(--accent-edge)" }}
        onClick={(e) => e.stopPropagation()}
      >
        <div className="flex items-start justify-between gap-3">
          <div className="min-w-0">
            <h2 className="text-[13px] font-medium uppercase tracking-wide2 text-accent">
              Outreach
            </h2>
            <div className="mt-0.5 truncate text-[12.5px] text-[var(--text)]">{deal.title || "—"}</div>
            {deal.subtitle ? (
              <div className="truncate text-[10.5px] text-[var(--text-faint)]">{deal.subtitle}</div>
            ) : null}
          </div>
          <button
            onClick={onClose}
            className="shrink-0 text-[12px] text-[var(--text-dim)] hover:text-accent"
            aria-label="Close"
          >
            close ✕
          </button>
        </div>

        <div className="flex gap-1" role="tablist" aria-label="Outreach channel">
          {CHANNEL_TABS.map((t) => (
            <button
              key={t.key}
              role="tab"
              aria-selected={channel === t.key}
              onClick={() => setChannel(t.key)}
              className="rounded px-2.5 py-1 text-[11px] uppercase tracking-wide2 transition-colors"
              style={{
                color: channel === t.key ? "var(--bg)" : "var(--text-dim)",
                background: channel === t.key ? "var(--accent)" : "transparent",
                border: `1px solid ${channel === t.key ? "var(--accent)" : "var(--accent-edge)"}`,
              }}
            >
              {t.label}
            </button>
          ))}
        </div>

        {loading ? (
          <div className="flex flex-1 items-center justify-center text-[12px] text-[var(--text-faint)]">
            <span className="animate-pulse">
              Drafting {channel === "call" ? "a script" : channel === "email" ? "an email" : "a text"} for{" "}
              {deal.title || "this lead"}…
            </span>
          </div>
        ) : error ? (
          <div
            className="rounded-md border p-3 text-[12px] leading-relaxed"
            style={{
              borderColor: refused ? "var(--accent-edge)" : "#f87171",
              color: refused ? "var(--text-dim)" : "#fca5a5",
              background: "var(--bg-raised)",
            }}
          >
            {error}
          </div>
        ) : (
          <>
            {channel === "sms" ? (
              <div
                className="rounded-md border px-2.5 py-1.5 text-[10.5px] leading-snug"
                style={{ borderColor: "#fbbf24", color: "#fbbf24", background: "color-mix(in srgb, #fbbf24 10%, transparent)" }}
              >
                ⚠ Cold text — send only to a mobile with prior consent on file (spark&apos;s TCPA
                rule). No consent? Use this as a call opener instead. You send it; nothing auto-sends.
              </div>
            ) : null}
            <div className="flex items-center justify-between">
              <span className="text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">
                {CHANNEL_HINT[channel]}
              </span>
              <button
                onClick={copy}
                className="rounded px-2.5 py-1 text-[11px] font-medium transition-colors"
                style={{ border: "1px solid var(--accent-edge)", color: "var(--text-dim)" }}
              >
                {copied ? "copied ✓" : "copy"}
              </button>
            </div>
            <pre
              className="flex-1 whitespace-pre-wrap rounded-md border p-3 text-[12px] leading-relaxed text-[var(--text)]"
              style={{
                background: "var(--bg-raised)",
                borderColor: "var(--accent-edge)",
                fontFamily: "inherit",
              }}
            >
              {script}
            </pre>
          </>
        )}
      </div>
    </div>
  );
}
