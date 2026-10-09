"use client";

import { useEffect, useMemo, useState } from "react";
import Link from "next/link";
import type { Reel, ReelStatus, Brand } from "@/lib/reels";
import { qrSvg } from "@/lib/qr";
import { cockpitFetch } from "@/lib/cockpitFetch";

// Brand palette — matches the renderer (jarvis-reels/src/schema.ts).
const BRAND_COLOR: Record<Brand, string> = {
  auctus: "#C8A45C", // muted gold
  altego: "#7C5CFF", // electric violet
};
const BRAND_LABEL: Record<Brand, string> = { auctus: "Auctus", altego: "Alt. Ego" };

const STATUS_META: Record<ReelStatus, { label: string; color: string }> = {
  rendered: { label: "Needs review", color: "#e8b34a" },
  changes_requested: { label: "Changes requested", color: "#d4694a" },
  approved: { label: "Approved", color: "#6fae6f" },
  posted: { label: "Posted", color: "#5c7185" },
};

type Filter = "review" | "all" | ReelStatus;
const FILTERS: { key: Filter; label: string }[] = [
  { key: "review", label: "needs review" },
  { key: "approved", label: "approved" },
  { key: "changes_requested", label: "changes" },
  { key: "posted", label: "posted" },
  { key: "all", label: "all" },
];

function withHash(tags: string[]): string {
  return tags.map((t) => (t.startsWith("#") ? t : `#${t}`)).join(" ");
}

function composerText(reel: Reel): string {
  const tags = withHash(reel.hashtags);
  return [reel.caption.trim(), tags].filter(Boolean).join("\n\n");
}

function linkedInUrl(reel: Reel): string {
  return `https://www.linkedin.com/feed/?shareActive=true&text=${encodeURIComponent(composerText(reel))}`;
}

export function ReelsClient({ initial }: { initial: Reel[] }) {
  const [reels, setReels] = useState<Reel[]>(initial);
  const [filter, setFilter] = useState<Filter>("review");
  const [selectedId, setSelectedId] = useState<string | null>(initial[0]?.id ?? null);
  const [feedback, setFeedback] = useState("");
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [copied, setCopied] = useState<string | null>(null);
  const [origin, setOrigin] = useState("");

  // Resolve origin client-side so the QR/download URLs are reachable from a
  // phone when the cockpit is opened over LAN / Tailscale (not just localhost).
  useEffect(() => {
    setOrigin(window.location.origin);
  }, []);

  const filtered = useMemo(() => {
    if (filter === "all") return reels;
    if (filter === "review") return reels.filter((r) => r.status === "rendered");
    return reels.filter((r) => r.status === filter);
  }, [reels, filter]);

  const counts = useMemo(() => {
    const c: Record<string, number> = { review: 0, approved: 0, changes_requested: 0, posted: 0, all: reels.length };
    for (const r of reels) {
      if (r.status === "rendered") c.review++;
      else c[r.status]++;
    }
    return c;
  }, [reels]);

  const selected = reels.find((r) => r.id === selectedId) ?? null;

  async function refresh() {
    try {
      const r = await fetch("/api/reels", { cache: "no-store" });
      if (r.ok) {
        const d = (await r.json()) as { ok: boolean; reels: Reel[] };
        if (d.ok) setReels(d.reels);
      }
    } catch {
      /* keep last */
    }
  }

  async function act(action: "approve" | "request_changes" | "mark_posted", platform?: string) {
    if (!selected || busy) return;
    if (action === "request_changes" && !feedback.trim()) {
      setError("Add a note so the agent knows what to change.");
      return;
    }
    setBusy(true);
    setError(null);
    try {
      const r = await cockpitFetch(`/api/reels/${selected.id}`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(
          action === "request_changes"
            ? { action, feedback: feedback.trim() }
            : action === "mark_posted"
              ? { action, platform } // where it was ACTUALLY posted; the API refuses a guess
              : { action },
        ),
      });
      const d = (await r.json()) as { ok: boolean; reel?: Reel; error?: string };
      if (!r.ok || !d.ok || !d.reel) {
        setError(d.error ?? "Action failed.");
      } else {
        setReels((prev) => prev.map((x) => (x.id === d.reel!.id ? d.reel! : x)));
        if (action === "request_changes") setFeedback("");
      }
    } catch {
      setError("Network error.");
    }
    setBusy(false);
  }

  async function copy(label: string, text: string) {
    try {
      await navigator.clipboard.writeText(text);
      setCopied(label);
      window.setTimeout(() => setCopied((c) => (c === label ? null : c)), 1600);
    } catch {
      setError("Clipboard blocked by the browser.");
    }
  }

  return (
    <main className="mx-auto flex h-screen w-full max-w-6xl flex-col overflow-hidden px-8 py-7">
      {/* header */}
      <header className="mb-5 flex shrink-0 items-center justify-between">
        <div className="flex items-baseline gap-3">
          <h1 className="text-[17px] font-medium tracking-tight text-[var(--text)]">Reels</h1>
          <span className="text-[12px] text-[var(--text-faint)]">review · approve · hand off to post</span>
        </div>
        <div className="flex items-center gap-4 text-[12px]">
          <button onClick={() => void refresh()} className="text-[var(--text-dim)] hover:text-accent">
            refresh
          </button>
          <Link href="/dash" className="text-[var(--text-dim)] hover:text-accent">
            dash ›
          </Link>
        </div>
      </header>

      {/* filter tabs */}
      <div className="mb-4 flex shrink-0 flex-wrap items-center gap-2 text-[12px]">
        {FILTERS.map((f) => {
          const on = filter === f.key;
          const n = counts[f.key] ?? 0;
          return (
            <button
              key={f.key}
              onClick={() => setFilter(f.key)}
              className="rounded-full border px-3 py-1 transition-colors"
              style={{
                borderColor: on ? "var(--accent-edge)" : "transparent",
                background: on ? "var(--bg-raised)" : "transparent",
                color: on ? "var(--accent)" : "var(--text-dim)",
              }}
            >
              {f.label}
              <span className="ml-1.5 text-[10px] tabular-nums text-[var(--text-faint)]">{n}</span>
            </button>
          );
        })}
      </div>

      {reels.length === 0 ? (
        <EmptyState />
      ) : (
        <div className="grid min-h-0 flex-1 grid-cols-[minmax(280px,360px)_1fr] gap-5 overflow-hidden">
          {/* ── list ── */}
          <section className="flex min-h-0 flex-col gap-2 overflow-y-auto pr-1">
            {filtered.length === 0 ? (
              <p className="mt-4 text-[12px] text-[var(--text-faint)]">Nothing in this bucket.</p>
            ) : (
              filtered.map((r) => {
                const on = r.id === selectedId;
                const sm = STATUS_META[r.status];
                return (
                  <button
                    key={r.id}
                    onClick={() => {
                      setSelectedId(r.id);
                      setFeedback("");
                      setError(null);
                    }}
                    className="flex flex-col gap-2 rounded-xl border p-3 text-left transition-colors"
                    style={{
                      background: on ? "var(--bg-raised)" : "transparent",
                      borderColor: on ? BRAND_COLOR[r.brand] : "var(--accent-edge)",
                    }}
                  >
                    <div className="flex items-center justify-between gap-2">
                      <BrandChip brand={r.brand} />
                      <span
                        className="text-[10px] uppercase tracking-wide2"
                        style={{ color: sm.color }}
                      >
                        {sm.label}
                      </span>
                    </div>
                    <p className="line-clamp-2 text-[13px] leading-snug text-[var(--text)]">{r.title}</p>
                    <div className="flex flex-wrap items-center gap-1.5">
                      {r.platforms.map((p) => (
                        <PlatformChip key={p} platform={p} />
                      ))}
                      {!r.hasVideo && (
                        <span className="text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">
                          no render
                        </span>
                      )}
                    </div>
                  </button>
                );
              })
            )}
          </section>

          {/* ── detail ── */}
          <section className="flex min-h-0 flex-col overflow-y-auto rounded-2xl border"
            style={{ borderColor: "var(--accent-edge)", background: "var(--bg-raised)" }}>
            {!selected ? (
              <div className="flex flex-1 items-center justify-center p-10 text-center text-[13px] text-[var(--text-faint)]">
                Pick a reel from the list to review it.
              </div>
            ) : (
              <Detail
                reel={selected}
                origin={origin}
                feedback={feedback}
                setFeedback={setFeedback}
                busy={busy}
                error={error}
                copied={copied}
                onAct={act}
                onCopy={copy}
              />
            )}
          </section>
        </div>
      )}
    </main>
  );
}

// ── detail pane ──────────────────────────────────────────────────────────────

function Detail({
  reel,
  origin,
  feedback,
  setFeedback,
  busy,
  error,
  copied,
  onAct,
  onCopy,
}: {
  reel: Reel;
  origin: string;
  feedback: string;
  setFeedback: (s: string) => void;
  busy: boolean;
  error: string | null;
  copied: string | null;
  onAct: (a: "approve" | "request_changes" | "mark_posted", platform?: string) => void;
  onCopy: (label: string, text: string) => void;
}) {
  const accent = BRAND_COLOR[reel.brand];
  const sm = STATUS_META[reel.status];
  const videoUrl = `/api/reels/${reel.id}/video`;
  const downloadUrl = `${videoUrl}?download=1`;
  const absDownload = origin ? `${origin}${downloadUrl}` : downloadUrl;
  const showHandoff = reel.status === "approved" || reel.status === "posted";

  return (
    <div className="flex flex-col gap-5 p-6">
      {/* head */}
      <div className="flex items-start justify-between gap-3">
        <div className="flex flex-col gap-2">
          <BrandChip brand={reel.brand} />
          <h2 className="text-[16px] font-medium leading-snug text-[var(--text)]">{reel.title}</h2>
        </div>
        <span className="shrink-0 text-[11px] uppercase tracking-wide2" style={{ color: sm.color }}>
          {sm.label}
        </span>
      </div>

      {/* platforms */}
      <div className="flex flex-wrap items-center gap-1.5">
        {reel.platforms.map((p) => (
          <PlatformChip key={p} platform={p} />
        ))}
      </div>

      {/* video */}
      <div className="flex justify-center">
        {reel.hasVideo ? (
          <video
            key={reel.id}
            controls
            playsInline
            preload="metadata"
            src={videoUrl}
            className="max-h-[60vh] w-auto rounded-xl border"
            style={{ borderColor: "var(--accent-edge)", background: "#000" }}
          />
        ) : (
          <div
            className="flex h-64 w-full flex-col items-center justify-center gap-2 rounded-xl border text-center"
            style={{ borderColor: "var(--accent-edge)" }}
          >
            <p className="text-[13px] text-[var(--text-dim)]">Not rendered yet.</p>
            <p className="max-w-xs text-[11px] leading-relaxed text-[var(--text-faint)]">
              The Remotion renderer (jarvis-reels/) writes reel.mp4 once the spec is rendered.
            </p>
          </div>
        )}
      </div>

      {/* caption + hashtags */}
      <div className="flex flex-col gap-3">
        <div>
          <div className="mb-1 flex items-center justify-between">
            <span className="text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">caption</span>
            <button onClick={() => onCopy("caption", reel.caption)} className="text-[11px] text-[var(--text-dim)] hover:text-accent">
              {copied === "caption" ? "copied" : "copy"}
            </button>
          </div>
          <p className="whitespace-pre-wrap text-[13px] leading-relaxed text-[var(--text)]">
            {reel.caption || <span className="text-[var(--text-faint)]">No caption.</span>}
          </p>
        </div>
        {reel.hashtags.length > 0 && (
          <div>
            <div className="mb-1 flex items-center justify-between">
              <span className="text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">hashtags</span>
              <button onClick={() => onCopy("hashtags", withHash(reel.hashtags))} className="text-[11px] text-[var(--text-dim)] hover:text-accent">
                {copied === "hashtags" ? "copied" : "copy"}
              </button>
            </div>
            <p className="text-[12px] leading-relaxed" style={{ color: accent }}>
              {withHash(reel.hashtags)}
            </p>
          </div>
        )}
      </div>

      {/* prior feedback */}
      {reel.feedback && reel.status === "changes_requested" && (
        <div className="rounded-lg border px-3 py-2" style={{ borderColor: "rgba(212,105,74,0.35)" }}>
          <span className="text-[10px] uppercase tracking-wide2 text-[#d4694a]">last feedback (re-queued)</span>
          <p className="mt-1 whitespace-pre-wrap text-[12px] leading-relaxed text-[var(--text-dim)]">{reel.feedback}</p>
        </div>
      )}

      {error && <p className="text-[12px] text-[#d4694a]">{error}</p>}

      {/* actions */}
      {!showHandoff && (
        <div className="flex flex-col gap-3">
          <div className="flex gap-3">
            <button
              onClick={() => onAct("approve")}
              disabled={busy}
              className="flex-1 rounded-lg border py-2.5 text-[13px] font-medium transition-colors disabled:opacity-50"
              style={{ borderColor: "rgba(111,174,111,0.4)", color: "#6fae6f" }}
            >
              Approve
            </button>
          </div>
          <textarea
            value={feedback}
            onChange={(e) => setFeedback(e.target.value)}
            placeholder="Feedback for the drafting agent — what to change. Sending this re-queues the reel."
            rows={3}
            className="w-full resize-none rounded-lg border bg-transparent px-3 py-2 text-[12px] text-[var(--text)] outline-none placeholder:text-[var(--text-faint)]"
            style={{ borderColor: "var(--accent-edge)" }}
          />
          <button
            onClick={() => onAct("request_changes")}
            disabled={busy || !feedback.trim()}
            className="rounded-lg border py-2.5 text-[13px] transition-colors disabled:opacity-40"
            style={{ borderColor: "rgba(212,105,74,0.4)", color: "#d4694a" }}
          >
            Request changes → re-queue
          </button>
        </div>
      )}

      {/* publish handoff — semi-manual, no auto-post */}
      {showHandoff && (
        <PublishHandoff
          reel={reel}
          absDownload={absDownload}
          downloadUrl={downloadUrl}
          copied={copied}
          busy={busy}
          onCopy={onCopy}
          onMarkPosted={(platform) => onAct("mark_posted", platform)}
        />
      )}
    </div>
  );
}

// ── publish handoff ──────────────────────────────────────────────────────────

function PublishHandoff({
  reel,
  absDownload,
  downloadUrl,
  copied,
  busy,
  onCopy,
  onMarkPosted,
}: {
  reel: Reel;
  absDownload: string;
  downloadUrl: string;
  copied: string | null;
  busy: boolean;
  onCopy: (label: string, text: string) => void;
  onMarkPosted: (platform: string) => void;
}) {
  // One button per platform the spec planned for, so the click itself records
  // WHERE it went (platform is evidence, not a label). Falls back to the two
  // channels this queue posts to if a spec lists none.
  const postTargets = reel.platforms.length ? reel.platforms : ["linkedin", "instagram"];
  // QR points at the download URL so Kenneth can grab the MP4 on his phone for
  // Instagram. Generated inline (no network, no <img> request, no dependency).
  const qr = useMemo(() => {
    try {
      return qrSvg(absDownload, { size: 150, light: "#0f1014", dark: "#e9e7e1" });
    } catch {
      return "";
    }
  }, [absDownload]);

  return (
    <div className="flex flex-col gap-4 rounded-xl border p-4" style={{ borderColor: "var(--accent-edge)" }}>
      <div className="flex items-center justify-between">
        <span className="text-[10px] uppercase tracking-wide2 text-accent">publish handoff</span>
        {reel.status === "posted" && (
          <span className="text-[10px] uppercase tracking-wide2 text-[#5c7185]">marked posted</span>
        )}
      </div>
      <p className="text-[11px] leading-relaxed text-[var(--text-faint)]">
        Posting is manual by design — no auto-post to LinkedIn or IG (account-ban risk). Open the
        composer (text prefilled, attach the MP4), or grab the file on your phone for Instagram.
      </p>

      <div className="flex gap-4">
        {/* QR */}
        <div className="flex shrink-0 flex-col items-center gap-1.5">
          {qr ? (
            <span
              className="rounded-lg p-1"
              style={{ background: "#0f1014" }}
              // Our own generated SVG; the URL is encoded into modules only, not
              // interpolated into markup — no injection surface.
              // eslint-disable-next-line react/no-danger
              dangerouslySetInnerHTML={{ __html: qr }}
            />
          ) : (
            <div className="grid h-[150px] w-[150px] place-items-center rounded-lg text-[10px] text-[var(--text-faint)]" style={{ background: "#0f1014" }}>
              QR unavailable
            </div>
          )}
          <span className="text-[10px] text-[var(--text-faint)]">scan for the MP4</span>
        </div>

        {/* actions */}
        <div className="flex flex-1 flex-col gap-2">
          <a
            href={linkedInUrl(reel)}
            target="_blank"
            rel="noopener noreferrer"
            className="rounded-lg border py-2 text-center text-[12px] text-accent transition-colors hover:bg-[var(--accent)]/10"
            style={{ borderColor: "var(--accent-edge)" }}
          >
            Open LinkedIn composer ›
          </a>
          <a
            href={downloadUrl}
            download={`${reel.id}.mp4`}
            className="rounded-lg border py-2 text-center text-[12px] text-[var(--text-dim)] transition-colors hover:text-accent"
            style={{ borderColor: "var(--accent-edge)" }}
          >
            Download MP4
          </a>
          <button
            onClick={() => onCopy("handoff-caption", composerText(reel))}
            className="rounded-lg border py-2 text-[12px] text-[var(--text-dim)] transition-colors hover:text-accent"
            style={{ borderColor: "var(--accent-edge)" }}
          >
            {copied === "handoff-caption" ? "copied caption + tags" : "Copy caption + hashtags"}
          </button>
        </div>
      </div>

      {/* copyable URL fallback for the QR */}
      <div className="flex items-center gap-2 text-[10px] text-[var(--text-faint)]">
        <span className="truncate font-mono">{absDownload}</span>
        <button onClick={() => onCopy("url", absDownload)} className="shrink-0 hover:text-accent">
          {copied === "url" ? "copied" : "copy url"}
        </button>
      </div>

      {reel.status !== "posted" && (
        <div className="flex flex-wrap gap-2">
          {postTargets.map((p) => (
            <button
              key={p}
              onClick={() => onMarkPosted(p)}
              disabled={busy}
              className="flex-1 rounded-lg border py-2 text-[12px] transition-colors disabled:opacity-50"
              style={{ borderColor: "rgba(92,113,133,0.4)", color: "#5c7185" }}
            >
              Posted to {p}
            </button>
          ))}
        </div>
      )}
    </div>
  );
}

// ── chips ────────────────────────────────────────────────────────────────────

function BrandChip({ brand }: { brand: Brand }) {
  const c = BRAND_COLOR[brand];
  return (
    <span
      className="inline-flex items-center gap-1.5 rounded-full border px-2 py-0.5 text-[10px] uppercase tracking-wide2"
      style={{ borderColor: c, color: c }}
    >
      <span className="h-1.5 w-1.5 rounded-full" style={{ background: c }} />
      {BRAND_LABEL[brand]}
    </span>
  );
}

function PlatformChip({ platform }: { platform: string }) {
  return (
    <span className="rounded-full border px-2 py-0.5 text-[10px] uppercase tracking-wide2 text-[var(--text-dim)]"
      style={{ borderColor: "var(--accent-edge)" }}>
      {platform}
    </span>
  );
}

// ── empty ────────────────────────────────────────────────────────────────────

function EmptyState() {
  return (
    <div className="flex min-h-0 flex-1 flex-col items-center justify-center gap-3 text-center">
      <p className="text-[14px] text-[var(--text)]">No reels in the queue yet.</p>
      <p className="max-w-md text-[12px] leading-relaxed text-[var(--text-faint)]">
        Drafted reels land here once the overnight reel factory runs. Drafting agents write a
        <span className="text-[var(--text-dim)]"> spec.json</span> per reel and the Remotion renderer
        (<span className="text-[var(--text-dim)]">jarvis-reels/</span>) turns each into an MP4 under
        <span className="text-[var(--text-dim)]"> areas/reels/queue/</span>. Watch, then Approve or send
        Feedback to re-queue.
      </p>
    </div>
  );
}
