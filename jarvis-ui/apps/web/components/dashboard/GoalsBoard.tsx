"use client";

import { useEffect, useState } from "react";
import type { Goal } from "@/lib/goals";
import type { FleetAgent } from "@/lib/fleet";
import { cockpitFetch } from "@/lib/cockpitFetch";

function fmtAgo(iso: string | null): string {
  if (!iso) return "—";
  const diff = Date.now() - new Date(iso).getTime();
  const h = Math.floor(diff / 3.6e6);
  if (h < 1) return "just now";
  if (h < 24) return `${h}h ago`;
  return `${Math.floor(h / 24)}d ago`;
}

const STATUS_COLOR: Record<string, string> = {
  active: "var(--accent)",
  "blocked-pending-gate": "#f59e0b",
  blocked: "#f59e0b",
  paused: "var(--text-faint)",
  done: "#34d399",
};

/**
 * The morning surface's lead block: every goal-stream the loops are grinding on
 * — now fully manageable. Create a new goal/loop, assign it to any agent on the
 * fleet, pause/resume it, run it now, or archive it. Reads/writes the repo-root
 * goals/ layer via /api/goals (+ /api/fleet for the assign dropdown); every
 * mutation goes through cockpitFetch (CSRF-guarded) and then asks the parent to
 * re-poll so the card reflects the new state within the tick.
 */
export function GoalsBoard({ goals, onChanged }: { goals: Goal[]; onChanged?: () => void }) {
  const [fleet, setFleet] = useState<FleetAgent[]>([]);
  const [creating, setCreating] = useState(false);
  const [busy, setBusy] = useState<Record<string, boolean>>({});
  const [err, setErr] = useState<string | null>(null);

  // Fleet list for the assign dropdowns — fetched once (30s server cache).
  useEffect(() => {
    let cancelled = false;
    fetch("/api/fleet", { cache: "no-store" })
      .then((r) => (r.ok ? r.json() : null))
      .then((d: { agents?: FleetAgent[] } | null) => {
        if (!cancelled && d?.agents) setFleet(d.agents);
      })
      .catch(() => {});
    return () => {
      cancelled = true;
    };
  }, []);

  async function mutate(key: string, fn: () => Promise<Response>): Promise<boolean> {
    setBusy((b) => ({ ...b, [key]: true }));
    setErr(null);
    try {
      const res = await fn();
      const data = (await res.json().catch(() => ({}))) as { ok?: boolean; error?: string };
      if (!res.ok || !data.ok) throw new Error(data.error || `HTTP ${res.status}`);
      onChanged?.();
      return true;
    } catch (e) {
      setErr(e instanceof Error ? e.message : "action failed");
      return false;
    } finally {
      setBusy((b) => ({ ...b, [key]: false }));
    }
  }

  const reassign = (slug: string, owner: string) =>
    mutate(`assign-${slug}`, () =>
      cockpitFetch(`/api/goals/${slug}`, {
        method: "PATCH",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ owner }),
      }),
    );

  const setStatus = (slug: string, status: string) =>
    mutate(`status-${slug}`, () =>
      cockpitFetch(`/api/goals/${slug}`, {
        method: "PATCH",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ status }),
      }),
    );

  const runNow = (slug: string) =>
    mutate(`run-${slug}`, () => cockpitFetch(`/api/goals/${slug}/run`, { method: "POST" }));

  const remove = (slug: string) => {
    if (!window.confirm(`Archive goal "${slug}"? It moves to goals/done/ and can be reopened.`))
      return;
    void mutate(`del-${slug}`, () => cockpitFetch(`/api/goals/${slug}`, { method: "DELETE" }));
  };

  return (
    <div className="mb-6">
      <div className="mb-3 flex items-center justify-between">
        <h2 className="text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">
          goals · loops the fleet grinds on
        </h2>
        <button
          onClick={() => setCreating((c) => !c)}
          className="rounded border px-2 py-0.5 text-[10px] uppercase tracking-wide2 text-accent hover:border-accent"
          style={{ borderColor: "var(--accent-edge)" }}
        >
          {creating ? "close" : "+ new goal"}
        </button>
      </div>

      {err ? (
        <div className="mb-3 rounded border border-red-500/40 bg-red-950/30 px-3 py-2 text-[11px] text-red-200">
          {err}
        </div>
      ) : null}

      {creating ? (
        <NewGoalForm
          fleet={fleet}
          onCreated={() => {
            setCreating(false);
            onChanged?.();
          }}
          onError={setErr}
        />
      ) : null}

      {goals.length === 0 && !creating ? (
        <span className="text-[12px] text-[var(--text-faint)]">
          no goals yet — create one to put the fleet on it.
        </span>
      ) : null}

      <div className="grid grid-cols-1 gap-3 lg:grid-cols-2">
        {goals.map((g) => {
          const pct = Math.round(g.progress * 100);
          const color = STATUS_COLOR[g.status] ?? "var(--text-dim)";
          const isBusy = Object.entries(busy).some(([k, v]) => v && k.endsWith(g.slug));
          return (
            <div
              key={g.slug}
              className="flex flex-col gap-2 rounded-lg border p-4"
              style={{
                background: "var(--bg-raised)",
                borderColor: "var(--accent-edge)",
                opacity: isBusy ? 0.6 : 1,
              }}
            >
              <div className="flex items-baseline justify-between gap-3">
                <span className="text-[13px] leading-tight text-[var(--text)]">{g.title}</span>
                <span className="shrink-0 text-[10px] uppercase tracking-wide2" style={{ color }}>
                  {g.status}
                </span>
              </div>

              <div className="flex items-center gap-2">
                <div
                  className="h-1.5 flex-1 overflow-hidden rounded-full"
                  style={{ background: "var(--accent-edge)" }}
                >
                  <div
                    className="h-full rounded-full transition-all"
                    style={{ width: `${pct}%`, background: color }}
                  />
                </div>
                <span className="shrink-0 text-[11px] tabular-nums text-[var(--text-dim)]">
                  {g.done}/{g.total}
                </span>
              </div>

              <div className="flex items-baseline justify-between text-[10px] text-[var(--text-faint)]">
                <span className="uppercase tracking-wide2">{g.gateMode} gate</span>
                <span>moved {fmtAgo(g.lastModified)}</span>
              </div>

              {/* Controls: reassign owner · run · pause/resume · archive */}
              <div className="mt-1 flex flex-wrap items-center gap-2 border-t pt-2" style={{ borderColor: "var(--accent-edge)" }}>
                <select
                  value={g.owner ?? ""}
                  onChange={(e) => reassign(g.slug, e.target.value)}
                  disabled={isBusy}
                  className="rounded border bg-transparent px-1.5 py-0.5 text-[11px] text-[var(--text)] outline-none focus:border-accent"
                  style={{ borderColor: "var(--accent-edge)" }}
                  title="assign to agent"
                >
                  {g.owner && !fleet.some((a) => a.codename === g.owner) ? (
                    <option value={g.owner}>{g.owner}</option>
                  ) : null}
                  {!g.owner ? <option value="">no owner</option> : null}
                  {fleet.map((a) => (
                    <option key={a.codename} value={a.codename}>
                      {a.label}
                    </option>
                  ))}
                </select>

                <button
                  onClick={() => runNow(g.slug)}
                  disabled={isBusy}
                  className="rounded border px-2 py-0.5 text-[10px] uppercase tracking-wide2 text-accent hover:border-accent disabled:opacity-50"
                  style={{ borderColor: "var(--accent-edge)" }}
                  title="run this loop now"
                >
                  run
                </button>

                {g.status === "paused" ? (
                  <button
                    onClick={() => setStatus(g.slug, "active")}
                    disabled={isBusy}
                    className="rounded border px-2 py-0.5 text-[10px] uppercase tracking-wide2 text-[var(--text-dim)] hover:border-accent disabled:opacity-50"
                    style={{ borderColor: "var(--accent-edge)" }}
                  >
                    resume
                  </button>
                ) : (
                  <button
                    onClick={() => setStatus(g.slug, "paused")}
                    disabled={isBusy}
                    className="rounded border px-2 py-0.5 text-[10px] uppercase tracking-wide2 text-[var(--text-dim)] hover:border-accent disabled:opacity-50"
                    style={{ borderColor: "var(--accent-edge)" }}
                  >
                    pause
                  </button>
                )}

                <button
                  onClick={() => remove(g.slug)}
                  disabled={isBusy}
                  className="ml-auto rounded border border-red-500/40 px-2 py-0.5 text-[10px] uppercase tracking-wide2 text-red-300 hover:border-red-400 disabled:opacity-50"
                  title="archive (move to goals/done/)"
                >
                  remove
                </button>
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
}

/** Inline create form — title, owner (fleet), gate, review, optional checklist. */
function NewGoalForm({
  fleet,
  onCreated,
  onError,
}: {
  fleet: FleetAgent[];
  onCreated: () => void;
  onError: (msg: string) => void;
}) {
  const [title, setTitle] = useState("");
  const [owner, setOwner] = useState("");
  const [gateMode, setGateMode] = useState<"checklist" | "cmd">("checklist");
  const [gateCommand, setGateCommand] = useState("");
  const [review, setReview] = useState<"once" | "weekly">("once");
  const [checklist, setChecklist] = useState("");
  const [saving, setSaving] = useState(false);

  async function submit() {
    if (!title.trim()) return onError("title is required");
    if (!owner) return onError("pick an owner agent");
    if (gateMode === "cmd" && !gateCommand.trim()) return onError("a command gate needs a command");
    setSaving(true);
    onError("");
    try {
      const res = await cockpitFetch("/api/goals", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          title: title.trim(),
          owner,
          gateMode,
          gateCommand: gateCommand.trim(),
          review,
          checklist: checklist
            .split("\n")
            .map((s) => s.trim())
            .filter(Boolean),
        }),
      });
      const data = (await res.json().catch(() => ({}))) as { ok?: boolean; error?: string };
      if (!res.ok || !data.ok) throw new Error(data.error || `HTTP ${res.status}`);
      onCreated();
    } catch (e) {
      onError(e instanceof Error ? e.message : "create failed");
    } finally {
      setSaving(false);
    }
  }

  const inputCls =
    "w-full rounded border bg-transparent px-2 py-1 text-[12px] text-[var(--text)] placeholder-[var(--text-faint)] outline-none focus:border-accent";

  return (
    <div
      className="mb-3 flex flex-col gap-2 rounded-lg border p-4"
      style={{ background: "var(--bg-raised)", borderColor: "var(--accent-edge)" }}
    >
      <input
        type="text"
        value={title}
        onChange={(e) => setTitle(e.target.value)}
        placeholder="Outcome — e.g. Ship the Alt. Ego onboarding flow"
        className={inputCls}
        style={{ borderColor: "var(--accent-edge)" }}
      />
      <div className="flex flex-wrap gap-2">
        <select
          value={owner}
          onChange={(e) => setOwner(e.target.value)}
          className="rounded border bg-transparent px-2 py-1 text-[12px] text-[var(--text)] outline-none focus:border-accent"
          style={{ borderColor: "var(--accent-edge)" }}
        >
          <option value="">owner agent…</option>
          {fleet.map((a) => (
            <option key={a.codename} value={a.codename}>
              {a.label}
            </option>
          ))}
        </select>
        <select
          value={gateMode}
          onChange={(e) => setGateMode(e.target.value as "checklist" | "cmd")}
          className="rounded border bg-transparent px-2 py-1 text-[12px] text-[var(--text)] outline-none focus:border-accent"
          style={{ borderColor: "var(--accent-edge)" }}
        >
          <option value="checklist">checklist gate</option>
          <option value="cmd">command gate</option>
        </select>
        <select
          value={review}
          onChange={(e) => setReview(e.target.value as "once" | "weekly")}
          className="rounded border bg-transparent px-2 py-1 text-[12px] text-[var(--text)] outline-none focus:border-accent"
          style={{ borderColor: "var(--accent-edge)" }}
        >
          <option value="once">review once</option>
          <option value="weekly">review weekly</option>
        </select>
      </div>
      {gateMode === "cmd" ? (
        <input
          type="text"
          value={gateCommand}
          onChange={(e) => setGateCommand(e.target.value)}
          placeholder="Gate command that exits 0 when done — e.g. npm run -s typecheck"
          className={inputCls}
          style={{ borderColor: "var(--accent-edge)" }}
        />
      ) : null}
      <textarea
        value={checklist}
        onChange={(e) => setChecklist(e.target.value)}
        placeholder="Objectives, one per line (optional for command gates)"
        rows={3}
        className={inputCls}
        style={{ borderColor: "var(--accent-edge)" }}
      />
      <div className="flex justify-end">
        <button
          onClick={submit}
          disabled={saving}
          className="rounded border px-3 py-1 text-[11px] uppercase tracking-wide2 text-accent hover:border-accent disabled:opacity-50"
          style={{ borderColor: "var(--accent-edge)" }}
        >
          {saving ? "creating…" : "create goal"}
        </button>
      </div>
    </div>
  );
}
