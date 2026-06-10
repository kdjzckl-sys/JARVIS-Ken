"use client";

import { Suspense, useEffect, useState } from "react";
import Link from "next/link";
import { useSearchParams } from "next/navigation";
import { renderMarkdownSafe } from "../../lib/markdown.mjs";

/**
 * Minimal brief viewer. Reads `?path=areas/.../brief.md`, fetches the raw
 * markdown via /api/brief, and renders it as readable pre-wrap text. No
 * markdown lib yet — this is honest v1; upgrade to real rendering later.
 */
function BriefView() {
  const params = useSearchParams();
  const briefPath = params.get("path") ?? "";
  const [raw, setRaw] = useState<string | null>(null);
  const [status, setStatus] = useState<"loading" | "ok" | "missing">("loading");

  useEffect(() => {
    if (!briefPath) {
      setStatus("missing");
      return;
    }
    let cancelled = false;
    (async () => {
      try {
        const r = await fetch(`/api/brief?path=${encodeURIComponent(briefPath)}`, {
          cache: "no-store",
        });
        const data = (await r.json()) as { raw?: string | null };
        if (cancelled) return;
        if (r.ok && data.raw) {
          setRaw(data.raw);
          setStatus("ok");
        } else {
          setStatus("missing");
        }
      } catch {
        if (!cancelled) setStatus("missing");
      }
    })();
    return () => {
      cancelled = true;
    };
  }, [briefPath]);

  const title = briefPath.split("/").slice(-2, -1)[0] ?? "brief";

  return (
    <main className="flex h-screen w-screen flex-col overflow-hidden">
      <header className="flex items-center justify-between px-8 py-4">
        <div className="flex items-baseline gap-3">
          <button
            onClick={() => history.back()}
            className="text-[12px] uppercase tracking-wide2 text-[var(--text-dim)] hover:text-accent"
          >
            ‹ back
          </button>
          <h1 className="text-accent text-[16px] font-medium tracking-wide2 uppercase">
            {title}
          </h1>
        </div>
        <Link
          href="/dash"
          className="text-[12px] uppercase tracking-wide2 text-[var(--text-dim)] hover:text-accent"
        >
          dashboards ›
        </Link>
      </header>

      <section className="flex-1 overflow-y-auto px-8 pb-8">
        {status === "loading" ? (
          <div className="text-[12px] text-[var(--text-faint)]">loading…</div>
        ) : status === "missing" ? (
          <div className="text-[12px] text-[var(--text-faint)]">
            brief not found{briefPath ? `: ${briefPath}` : ""}
          </div>
        ) : (
          <article
            className="brief-prose mx-auto max-w-3xl text-[13px] leading-relaxed text-[var(--text)] [&_h1]:mt-4 [&_h1]:mb-2 [&_h1]:text-[16px] [&_h1]:font-semibold [&_h2]:mt-4 [&_h2]:mb-2 [&_h2]:text-[14px] [&_h2]:font-semibold [&_h3]:mt-3 [&_h3]:mb-1 [&_h3]:font-medium [&_p]:my-2 [&_ul]:my-2 [&_ul]:list-disc [&_ul]:pl-5 [&_ol]:my-2 [&_ol]:list-decimal [&_ol]:pl-5 [&_li]:my-0.5 [&_a]:text-accent [&_a]:underline [&_code]:rounded [&_code]:bg-white/5 [&_code]:px-1 [&_pre]:my-2 [&_pre]:overflow-x-auto [&_pre]:rounded [&_pre]:bg-white/5 [&_pre]:p-3 [&_blockquote]:border-l-2 [&_blockquote]:border-white/20 [&_blockquote]:pl-3 [&_blockquote]:text-[var(--text-dim)] [&_table]:my-3 [&_table]:w-full [&_table]:border-collapse [&_th]:border [&_th]:border-white/10 [&_th]:px-2 [&_th]:py-1 [&_th]:text-left [&_td]:border [&_td]:border-white/10 [&_td]:px-2 [&_td]:py-1"
            // Brief markdown is rendered by renderMarkdownSafe, which escapes the
            // entire source first and emits only a fixed safe-tag whitelist (no raw
            // author HTML reaches the DOM). This is the documented resolution of the
            // react/no-danger tripwire for this surface - see lib/markdown.mjs and
            // the 2026-06-09 Odysseus PART-2 audit.
            // eslint-disable-next-line react/no-danger
            dangerouslySetInnerHTML={{ __html: renderMarkdownSafe(raw ?? "") }}
          />
        )}
        {status === "ok" ? (
          <div className="mx-auto mt-6 max-w-3xl text-[10px] text-[var(--text-faint)]">
            {briefPath}
          </div>
        ) : null}
      </section>
    </main>
  );
}

export default function BriefPage() {
  return (
    <Suspense fallback={null}>
      <BriefView />
    </Suspense>
  );
}
