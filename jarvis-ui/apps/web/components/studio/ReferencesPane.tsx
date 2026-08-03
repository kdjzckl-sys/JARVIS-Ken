"use client";

import { useState } from "react";
import type { Brand, StudioReference } from "@/lib/studio/types";
import { cockpitFetch } from "@/lib/cockpitFetch";

/**
 * Stage 1 — the corpus. "Own" rows teach the engine Kenneth's voice; "reference"
 * rows are material to mine structurally.
 *
 * URL enrichment is best-effort and says so: YouTube gets oEmbed + public
 * captions, most other hosts get universal oEmbed, and Instagram has no free API
 * at all — so IG captions must be pasted. The pane never implies it fetched
 * something it didn't.
 */
export function ReferencesPane({
  brand, refs, loading, onChanged,
}: {
  brand: Brand;
  refs: StudioReference[];
  loading: boolean;
  onChanged: () => void;
}) {
  const [url, setUrl] = useState("");
  const [platform, setPlatform] = useState("youtube");
  const [source, setSource] = useState<"own" | "competitor">("competitor");
  const [content, setContent] = useState("");
  const [busy, setBusy] = useState(false);
  const [msg, setMsg] = useState<string | null>(null);

  const add = async () => {
    if (busy) return;
    if (!url.trim() && !content.trim()) {
      setMsg("need a URL or pasted text");
      return;
    }
    setBusy(true);
    setMsg(null);
    try {
      const r = await cockpitFetch(`/api/studio/references?brand=${brand}`, {
        method: "POST",
        headers: { "content-type": "application/json" },
        body: JSON.stringify({
          source, platform,
          url: url.trim() || null,
          content: content.trim() || null,
        }),
      });
      const d = await r.json();
      if (!d.ok) {
        setMsg(d.error ?? "failed");
      } else {
        setMsg(d.fetched ? "added (enriched from URL)" : "added (no fetch — stored what you gave)");
        setUrl("");
        setContent("");
        onChanged();
      }
    } catch {
      setMsg("request failed");
    } finally {
      setBusy(false);
    }
  };

  const remove = async (id: string) => {
    await cockpitFetch(`/api/studio/references?brand=${brand}&id=${encodeURIComponent(id)}`, {
      method: "DELETE",
    });
    onChanged();
  };

  const own = refs.filter((r) => r.source === "own").length;

  return (
    <div className="flex flex-col gap-3">
      <h2 className="flex items-baseline gap-2 text-[11px] uppercase tracking-wide2 text-accent">
        1 · corpus
        <span className="text-[10px] normal-case tracking-normal text-[var(--text-faint)]">
          {refs.length} refs · {own} own
        </span>
      </h2>

      <div className="flex flex-col gap-2 rounded border p-2.5" style={{ borderColor: "var(--accent-edge)" }}>
        <div className="flex gap-1.5">
          {(["own", "competitor"] as const).map((s) => (
            <button
              key={s}
              onClick={() => setSource(s)}
              className="rounded border px-2 py-0.5 text-[10px] uppercase tracking-wide2"
              style={{
                borderColor: source === s ? "var(--accent)" : "var(--accent-edge)",
                color: source === s ? "var(--accent)" : "var(--text-dim)",
              }}
            >
              {s === "own" ? "my post" : "reference"}
            </button>
          ))}
          <select
            value={platform}
            onChange={(e) => setPlatform(e.target.value)}
            className="ml-auto rounded border bg-transparent px-1.5 py-0.5 text-[10px] text-[var(--text-dim)] outline-none"
            style={{ borderColor: "var(--accent-edge)" }}
          >
            {["youtube", "instagram", "tiktok", "linkedin", "x", "web"].map((p) => (
              <option key={p} value={p} style={{ background: "var(--bg-raised)" }}>{p}</option>
            ))}
          </select>
        </div>

        <input
          value={url}
          onChange={(e) => setUrl(e.target.value)}
          placeholder="https://… (optional)"
          className="rounded border bg-transparent px-2 py-1 text-[11px] text-[var(--text)] outline-none"
          style={{ borderColor: "var(--accent-edge)" }}
        />
        <textarea
          value={content}
          onChange={(e) => setContent(e.target.value)}
          placeholder={
            platform === "instagram"
              ? "Paste the caption — Instagram has no free API, so nothing is fetched automatically."
              : "Paste caption / transcript (optional if the URL can be fetched)"
          }
          rows={4}
          className="resize-y rounded border bg-transparent px-2 py-1 text-[11px] leading-relaxed text-[var(--text)] outline-none"
          style={{ borderColor: "var(--accent-edge)" }}
        />
        <div className="flex items-center gap-2">
          <button
            onClick={add}
            disabled={busy}
            className="rounded border px-2.5 py-1 text-[10px] uppercase tracking-wide2 text-accent disabled:opacity-40"
            style={{ borderColor: "var(--accent)" }}
          >
            {busy ? "adding…" : "add reference"}
          </button>
          {msg && <span className="text-[10px] text-[var(--text-faint)]">{msg}</span>}
        </div>
      </div>

      <div className="flex flex-col gap-1.5">
        {loading ? (
          <span className="text-[11px] text-[var(--text-faint)]">loading…</span>
        ) : refs.length === 0 ? (
          <span className="text-[11px] text-[var(--text-faint)]">
            Empty. Add a few of your own posts (so it learns your voice) plus references worth stealing from.
          </span>
        ) : (
          refs.map((r) => (
            <div
              key={r.id}
              className="group rounded border px-2 py-1.5"
              style={{ borderColor: "var(--accent-edge)" }}
            >
              <div className="flex items-baseline gap-2">
                <span
                  className="shrink-0 text-[9px] uppercase tracking-wide2"
                  style={{ color: r.source === "own" ? "var(--accent)" : "var(--text-faint)" }}
                >
                  {r.source === "own" ? "mine" : "ref"}
                </span>
                <span className="text-[9px] uppercase text-[var(--text-faint)]">{r.platform}</span>
                <button
                  onClick={() => remove(r.id)}
                  className="ml-auto text-[9px] uppercase text-[var(--text-faint)] opacity-0 transition-opacity group-hover:opacity-100 hover:text-[var(--urgent)]"
                >
                  remove
                </button>
              </div>
              <div className="truncate text-[11px] text-[var(--text)]">
                {r.title || r.url || (r.content ?? "").slice(0, 80) || "untitled"}
              </div>
              {r.content && (
                <div className="mt-0.5 line-clamp-2 text-[10px] leading-snug text-[var(--text-faint)]">
                  {r.content.slice(0, 160)}
                </div>
              )}
            </div>
          ))
        )}
      </div>
    </div>
  );
}
