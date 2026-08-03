"use client";

import { useState } from "react";
import type { Brand, StudioHook, StudioReference, StudioStyleProfile } from "@/lib/studio/types";
import { cockpitFetch } from "@/lib/cockpitFetch";

/**
 * Stage 2 — what the engine learned. The style profile is derived from Kenneth's
 * OWN posts only (deriving his voice from competitors would train the brand
 * toward someone else). Hooks are mined from the whole corpus, since a hook that
 * worked for someone else is exactly the structure worth stealing.
 *
 * Both are deterministic — `mode: heuristic` means no model key was used, not
 * that the result is a placeholder.
 */
export function LearnPane({
  brand, refs, hooks, profile, onChanged,
}: {
  brand: Brand;
  refs: StudioReference[];
  hooks: StudioHook[];
  profile: StudioStyleProfile | null;
  onChanged: () => void;
}) {
  const [busy, setBusy] = useState<string | null>(null);
  const [msg, setMsg] = useState<string | null>(null);

  const run = async (what: "profile" | "hooks") => {
    setBusy(what);
    setMsg(null);
    try {
      const r = await cockpitFetch(`/api/studio/${what}?brand=${brand}`, { method: "POST" });
      const d = await r.json();
      setMsg(
        d.ok
          ? what === "profile"
            ? `profile rebuilt from ${d.refs_used} of your posts`
            : `mined ${d.hooks?.length ?? 0} hooks from ${d.refs_processed} refs`
          : (d.error ?? "failed"),
      );
      if (d.ok) onChanged();
    } catch {
      setMsg("request failed");
    } finally {
      setBusy(null);
    }
  };

  const ownCount = refs.filter((r) => r.source === "own").length;
  const top = hooks.slice().sort((a, b) => (b.score ?? 0) - (a.score ?? 0)).slice(0, 12);

  return (
    <div className="flex flex-col gap-3">
      <h2 className="text-[11px] uppercase tracking-wide2 text-accent">2 · what it learned</h2>

      <div className="flex gap-1.5">
        <button
          onClick={() => run("profile")}
          disabled={busy !== null || ownCount === 0}
          className="rounded border px-2.5 py-1 text-[10px] uppercase tracking-wide2 text-accent disabled:opacity-40"
          style={{ borderColor: "var(--accent)" }}
          title={ownCount === 0 ? "add at least one of your own posts first" : ""}
        >
          {busy === "profile" ? "building…" : "rebuild profile"}
        </button>
        <button
          onClick={() => run("hooks")}
          disabled={busy !== null || refs.length === 0}
          className="rounded border px-2.5 py-1 text-[10px] uppercase tracking-wide2 text-accent disabled:opacity-40"
          style={{ borderColor: "var(--accent)" }}
        >
          {busy === "hooks" ? "mining…" : "mine hooks"}
        </button>
      </div>
      {msg && <span className="text-[10px] text-[var(--text-faint)]">{msg}</span>}

      <div className="rounded border p-2.5" style={{ borderColor: "var(--accent-edge)" }}>
        <div className="mb-1 flex items-baseline gap-2">
          <span className="text-[10px] uppercase tracking-wide2 text-[var(--text-dim)]">style profile</span>
          {profile && (
            <span className="text-[9px] uppercase text-[var(--text-faint)]">{profile.mode}</span>
          )}
        </div>
        {!profile ? (
          <span className="text-[11px] text-[var(--text-faint)]">
            Not built yet — add your own posts, then rebuild.
          </span>
        ) : (
          <div className="flex flex-col gap-1 text-[11px] text-[var(--text)]">
            <div><span className="text-[var(--text-faint)]">tone:</span> {profile.tone}</div>
            <div><span className="text-[var(--text-faint)]">pacing:</span> {profile.pacing}</div>
            <div><span className="text-[var(--text-faint)]">captions:</span> {profile.caption_style}</div>
            {profile.dos_donts && (
              <div className="mt-1 grid grid-cols-2 gap-2">
                <ul className="list-disc pl-4 text-[10px] leading-snug text-[var(--text-dim)]">
                  {profile.dos_donts.dos.slice(0, 4).map((d, i) => <li key={i}>{d}</li>)}
                </ul>
                <ul className="list-disc pl-4 text-[10px] leading-snug text-[var(--text-faint)]">
                  {profile.dos_donts.donts.slice(0, 4).map((d, i) => <li key={i}>{d}</li>)}
                </ul>
              </div>
            )}
          </div>
        )}
      </div>

      <div>
        <div className="mb-1 text-[10px] uppercase tracking-wide2 text-[var(--text-dim)]">
          hook library {hooks.length > 0 && `(${hooks.length})`}
        </div>
        {top.length === 0 ? (
          <span className="text-[11px] text-[var(--text-faint)]">No hooks mined yet.</span>
        ) : (
          <div className="flex flex-col gap-1">
            {top.map((h) => (
              <div key={h.id} className="rounded border px-2 py-1" style={{ borderColor: "var(--accent-edge)" }}>
                <div className="flex items-baseline gap-2">
                  <span className="text-[9px] uppercase tracking-wide2 text-accent">{h.pattern}</span>
                  <span className="ml-auto text-[9px] text-[var(--text-faint)]">{h.score?.toFixed(1)}</span>
                </div>
                <div className="text-[11px] leading-snug text-[var(--text)]">{h.hook_text}</div>
                {h.why_it_works && (
                  <div className="mt-0.5 text-[10px] leading-snug text-[var(--text-faint)]">{h.why_it_works}</div>
                )}
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}
