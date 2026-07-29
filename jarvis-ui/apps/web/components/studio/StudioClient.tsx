"use client";

import { useCallback, useEffect, useState } from "react";
import Link from "next/link";
import { BRAND_LABELS, BRANDS, type Brand, type StudioHook, type StudioReference, type StudioSpec, type StudioStyleProfile } from "@/lib/studio/types";
import { ReferencesPane } from "./ReferencesPane";
import { LearnPane } from "./LearnPane";
import { SpecBuilderPane } from "./SpecBuilderPane";

/**
 * Studio shell — brand switcher + the three stages. Each pane owns its own
 * actions; this component owns the shared state so a rebuild in one pane is
 * reflected in the next (mining hooks changes what the spec builder picks with).
 */
export function StudioClient() {
  const [brand, setBrand] = useState<Brand>("altego");
  const [refs, setRefs] = useState<StudioReference[]>([]);
  const [hooks, setHooks] = useState<StudioHook[]>([]);
  const [profile, setProfile] = useState<StudioStyleProfile | null>(null);
  const [specs, setSpecs] = useState<StudioSpec[]>([]);
  const [loading, setLoading] = useState(true);
  const [err, setErr] = useState<string | null>(null);

  const reload = useCallback(async (b: Brand) => {
    setLoading(true);
    setErr(null);
    try {
      const [r, h, p, s] = await Promise.all([
        fetch(`/api/studio/references?brand=${b}`, { cache: "no-store" }).then((x) => x.json()),
        fetch(`/api/studio/hooks?brand=${b}`, { cache: "no-store" }).then((x) => x.json()),
        fetch(`/api/studio/profile?brand=${b}`, { cache: "no-store" }).then((x) => x.json()),
        fetch(`/api/studio/specs?brand=${b}`, { cache: "no-store" }).then((x) => x.json()),
      ]);
      setRefs(r.references ?? []);
      setHooks(h.hooks ?? []);
      setProfile(p.profile ?? null);
      setSpecs(s.specs ?? []);
    } catch {
      setErr("could not load studio state");
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    void reload(brand);
  }, [brand, reload]);

  return (
    <main className="flex h-screen w-screen flex-col overflow-hidden">
      <header
        className="flex shrink-0 items-center justify-between border-b px-6 py-3"
        style={{ borderColor: "var(--accent-edge)" }}
      >
        <div className="flex items-baseline gap-3">
          <h1 className="text-accent text-[16px] font-medium uppercase tracking-wide2">Studio</h1>
          <span className="text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">
            content intelligence · edit specs
          </span>
        </div>
        <div className="flex items-center gap-4">
          <div className="flex gap-1">
            {BRANDS.map((b) => (
              <button
                key={b}
                onClick={() => setBrand(b)}
                className="rounded border px-2.5 py-1 text-[11px] uppercase tracking-wide2 transition-colors"
                style={{
                  borderColor: brand === b ? "var(--accent)" : "var(--accent-edge)",
                  color: brand === b ? "var(--accent)" : "var(--text-dim)",
                }}
              >
                {BRAND_LABELS[b]}
              </button>
            ))}
          </div>
          <Link href="/reels" className="text-[12px] uppercase tracking-wide2 text-[var(--text-dim)] hover:text-accent">
            reels ›
          </Link>
          <Link href="/dash" className="text-[12px] uppercase tracking-wide2 text-[var(--text-dim)] hover:text-accent">
            dashboards ›
          </Link>
        </div>
      </header>

      {err && (
        <div className="shrink-0 px-6 py-2 text-[11px] text-[var(--urgent)]">{err}</div>
      )}

      <section className="grid min-h-0 flex-1 grid-cols-1 gap-px overflow-hidden lg:grid-cols-[minmax(0,1fr)_minmax(0,1fr)_minmax(0,1.2fr)]">
        <div className="min-h-0 overflow-y-auto border-r px-4 py-3" style={{ borderColor: "var(--accent-edge)" }}>
          <ReferencesPane
            brand={brand}
            refs={refs}
            loading={loading}
            onChanged={() => void reload(brand)}
          />
        </div>
        <div className="min-h-0 overflow-y-auto border-r px-4 py-3" style={{ borderColor: "var(--accent-edge)" }}>
          <LearnPane
            brand={brand}
            refs={refs}
            hooks={hooks}
            profile={profile}
            onChanged={() => void reload(brand)}
          />
        </div>
        <div className="min-h-0 overflow-y-auto px-4 py-3">
          <SpecBuilderPane
            brand={brand}
            specs={specs}
            hookCount={hooks.length}
            hasProfile={!!profile}
            onChanged={() => void reload(brand)}
          />
        </div>
      </section>
    </main>
  );
}
