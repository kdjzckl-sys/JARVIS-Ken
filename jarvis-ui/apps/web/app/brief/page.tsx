"use client";

import { Suspense, useEffect, useState } from "react";
import Link from "next/link";
import { useSearchParams } from "next/navigation";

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
            className="mx-auto max-w-3xl whitespace-pre-wrap text-[13px] leading-relaxed text-[var(--text)]"
            style={{ fontFamily: "var(--font-mono, ui-monospace, monospace)" }}
          >
            {raw}
          </article>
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
