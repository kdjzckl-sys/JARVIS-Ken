"use client";

import { useState } from "react";
import type { Brand, StudioSpec } from "@/lib/studio/types";
import { cockpitFetch } from "@/lib/cockpitFetch";

/**
 * Stage 3 — the deliverable. Paste a transcript, get an edit spec: ranked clip
 * picks (EDL), an SRT caption track, title options, per-platform variants and a
 * thumbnail brief.
 *
 * Two honest limits shown in the UI, not buried: there is no ASR here (it
 * consumes an existing transcript, and raw text without timestamps gets clearly
 * ESTIMATED ones), and there is no rendering (the output is the plan; Remotion
 * or a human makes the MP4).
 */
export function SpecBuilderPane({
  brand, specs, hookCount, hasProfile, onChanged,
}: {
  brand: Brand;
  specs: StudioSpec[];
  hookCount: number;
  hasProfile: boolean;
  onChanged: () => void;
}) {
  const [label, setLabel] = useState("");
  const [transcript, setTranscript] = useState("");
  const [busy, setBusy] = useState(false);
  const [msg, setMsg] = useState<string | null>(null);
  const [open, setOpen] = useState<string | null>(null);

  const build = async () => {
    if (busy) return;
    setBusy(true);
    setMsg(null);
    try {
      const r = await cockpitFetch(`/api/studio/specs?brand=${brand}`, {
        method: "POST",
        headers: { "content-type": "application/json" },
        body: JSON.stringify({ episode_label: label.trim(), transcript }),
      });
      const d = await r.json();
      if (!d.ok) setMsg(d.error ?? "failed");
      else {
        setMsg(`built — ${d.spec.edl?.length ?? 0} clips from ${d.segments_count} segments`);
        setTranscript("");
        setLabel("");
        onChanged();
      }
    } catch {
      setMsg("request failed");
    } finally {
      setBusy(false);
    }
  };

  const setStatus = async (id: string, status: string) => {
    await cockpitFetch(`/api/studio/specs?brand=${brand}`, {
      method: "PATCH",
      headers: { "content-type": "application/json" },
      body: JSON.stringify({ id, status }),
    });
    onChanged();
  };

  const queue = async (id: string) => {
    const r = await cockpitFetch(`/api/studio/specs/queue?brand=${brand}`, {
      method: "POST",
      headers: { "content-type": "application/json" },
      body: JSON.stringify({ id }),
    });
    const d = await r.json();
    setMsg(d.ok ? `queued to reel factory: ${d.reelId}` : (d.error ?? "queue failed"));
    onChanged();
  };

  return (
    <div className="flex flex-col gap-3">
      <h2 className="flex items-baseline gap-2 text-[11px] uppercase tracking-wide2 text-accent">
        3 · edit spec
        <span className="text-[10px] normal-case tracking-normal text-[var(--text-faint)]">
          {hookCount} hooks · {hasProfile ? "profile on" : "no profile"}
        </span>
      </h2>

      <div className="flex flex-col gap-2 rounded border p-2.5" style={{ borderColor: "var(--accent-edge)" }}>
        <input
          value={label}
          onChange={(e) => setLabel(e.target.value)}
          placeholder="episode / video label"
          className="rounded border bg-transparent px-2 py-1 text-[11px] text-[var(--text)] outline-none"
          style={{ borderColor: "var(--accent-edge)" }}
        />
        <textarea
          value={transcript}
          onChange={(e) => setTranscript(e.target.value)}
          placeholder="Paste an SRT / VTT transcript (real timestamps), or raw text (timestamps will be ESTIMATED)."
          rows={7}
          className="resize-y rounded border bg-transparent px-2 py-1 font-mono text-[10px] leading-relaxed text-[var(--text)] outline-none"
          style={{ borderColor: "var(--accent-edge)" }}
        />
        <div className="flex items-center gap-2">
          <button
            onClick={build}
            disabled={busy || !transcript.trim() || !label.trim()}
            className="rounded border px-2.5 py-1 text-[10px] uppercase tracking-wide2 text-accent disabled:opacity-40"
            style={{ borderColor: "var(--accent)" }}
          >
            {busy ? "building…" : "build spec"}
          </button>
          {msg && <span className="text-[10px] text-[var(--text-faint)]">{msg}</span>}
        </div>
        <p className="text-[9px] leading-snug text-[var(--text-faint)]">
          No transcription and no rendering happen here. This produces the plan —
          clip picks, captions, titles — for Remotion or a human to render.
        </p>
      </div>

      <div className="flex flex-col gap-1.5">
        {specs.length === 0 ? (
          <span className="text-[11px] text-[var(--text-faint)]">No specs yet.</span>
        ) : (
          specs.map((s) => (
            <div key={s.id} className="rounded border px-2 py-1.5" style={{ borderColor: "var(--accent-edge)" }}>
              <div className="flex items-baseline gap-2">
                <button
                  onClick={() => setOpen(open === s.id ? null : s.id)}
                  className="truncate text-left text-[11px] text-[var(--text)] hover:text-accent"
                >
                  {s.episode_label}
                </button>
                <span className="ml-auto shrink-0 text-[9px] uppercase tracking-wide2 text-[var(--text-faint)]">
                  {s.status}
                </span>
              </div>
              <div className="mt-0.5 text-[9px] text-[var(--text-faint)]">
                {s.edl?.length ?? 0} clips · {s.platform_variants?.length ?? 0} platforms
                {s.queued_reel_id ? ` · queued ${s.queued_reel_id}` : ""}
              </div>

              {open === s.id && (
                <div className="mt-2 flex flex-col gap-2 border-t pt-2" style={{ borderColor: "var(--accent-edge)" }}>
                  {(s.title_options ?? []).length > 0 && (
                    <div>
                      <div className="text-[9px] uppercase tracking-wide2 text-[var(--text-dim)]">titles</div>
                      <ul className="list-disc pl-4 text-[10px] leading-snug text-[var(--text)]">
                        {(s.title_options ?? []).slice(0, 5).map((t, i) => <li key={i}>{t.text}</li>)}
                      </ul>
                    </div>
                  )}
                  {(s.edl ?? []).length > 0 && (
                    <div>
                      <div className="text-[9px] uppercase tracking-wide2 text-[var(--text-dim)]">edl</div>
                      <div className="flex flex-col gap-0.5">
                        {(s.edl ?? []).map((c, i) => (
                          <div key={i} className="text-[10px] leading-snug text-[var(--text-dim)]">
                            <span className="font-mono text-[var(--text-faint)]">{c.in_ts} → {c.out_ts}</span>{" "}
                            {c.rationale}
                          </div>
                        ))}
                      </div>
                    </div>
                  )}
                  {s.thumbnail_brief && (
                    <div>
                      <div className="text-[9px] uppercase tracking-wide2 text-[var(--text-dim)]">thumbnail</div>
                      <div className="text-[10px] leading-snug text-[var(--text-dim)]">{s.thumbnail_brief}</div>
                    </div>
                  )}
                  <div className="flex flex-wrap gap-1.5">
                    {s.status === "draft" && (
                      <button
                        onClick={() => setStatus(s.id, "ready")}
                        className="rounded border px-2 py-0.5 text-[9px] uppercase tracking-wide2 text-accent"
                        style={{ borderColor: "var(--accent)" }}
                      >
                        mark ready
                      </button>
                    )}
                    {s.status === "ready" && !s.queued_reel_id && (
                      <button
                        onClick={() => queue(s.id)}
                        className="rounded border px-2 py-0.5 text-[9px] uppercase tracking-wide2 text-accent"
                        style={{ borderColor: "var(--accent)" }}
                      >
                        send to reel factory
                      </button>
                    )}
                    {s.caption_srt && (
                      <a
                        href={`data:text/plain;charset=utf-8,${encodeURIComponent(s.caption_srt)}`}
                        download={`${s.episode_label.replace(/[^a-z0-9]+/gi, "-")}.srt`}
                        className="rounded border px-2 py-0.5 text-[9px] uppercase tracking-wide2 text-[var(--text-dim)]"
                        style={{ borderColor: "var(--accent-edge)" }}
                      >
                        download srt
                      </a>
                    )}
                    {s.status !== "archived" && (
                      <button
                        onClick={() => setStatus(s.id, "archived")}
                        className="rounded border px-2 py-0.5 text-[9px] uppercase tracking-wide2 text-[var(--text-faint)]"
                        style={{ borderColor: "var(--accent-edge)" }}
                      >
                        archive
                      </button>
                    )}
                  </div>
                </div>
              )}
            </div>
          ))
        )}
      </div>
    </div>
  );
}
