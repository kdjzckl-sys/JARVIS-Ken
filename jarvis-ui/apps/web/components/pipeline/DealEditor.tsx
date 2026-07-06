"use client";

import { useEffect, useState } from "react";
import {
  PIPELINES,
  scoreOf,
  bandFor,
  BAND_COLOR,
  type Deal,
  type PipelineKey,
} from "@/config/pipelines";

/** Turn a stored channel handle into a clickable href. */
function urlFor(kind: string, raw: string): string {
  const s = raw.trim();
  if (kind === "email") return `mailto:${s}`;
  if (kind === "phone") return `tel:${s.replace(/[^\d+]/g, "")}`;
  if (/^https?:\/\//i.test(s)) return s;
  const handle = s.replace(/^@/, "");
  if (kind === "twitter") return `https://twitter.com/${handle}`;
  if (kind === "instagram") return `https://instagram.com/${handle}`;
  return `https://${s}`; // linkedin / generic
}

const REACH_FIELDS: { key: "email" | "phone" | "linkedin" | "twitter" | "instagram"; label: string }[] = [
  { key: "email", label: "Email" },
  { key: "phone", label: "Phone" },
  { key: "linkedin", label: "LinkedIn" },
  { key: "twitter", label: "X / Twitter" },
  { key: "instagram", label: "Instagram" },
];

/**
 * Right-side editor drawer for one deal. Edits every field including the
 * qualification: Fit + Intent sliders drive a live score/band, the BANT/D2D
 * checklist toggles, and a disqualify switch with a reason. The server is the
 * authority on score (recomputed on save), but we mirror the formula here so the
 * band updates as Kenneth drags the sliders.
 */
export function DealEditor({
  pipeline,
  deal,
  onClose,
  onSave,
  onDelete,
}: {
  pipeline: PipelineKey;
  deal: Deal;
  onClose: () => void;
  onSave: (deal: Deal) => Promise<void>;
  onDelete: (id: string) => Promise<void>;
}) {
  const cfg = PIPELINES[pipeline];
  const [d, setD] = useState<Deal>(deal);
  const [saving, setSaving] = useState(false);
  const [saveError, setSaveError] = useState<string | null>(null);
  const isNew = deal.id === "";

  useEffect(() => setD(deal), [deal]);

  const score = scoreOf(d.qual.fit, d.qual.intent);
  const band = bandFor(score);

  function patch(p: Partial<Deal>) {
    setD((cur) => ({ ...cur, ...p }));
  }
  function patchQual(p: Partial<Deal["qual"]>) {
    setD((cur) => ({ ...cur, qual: { ...cur.qual, ...p } }));
  }

  async function handleSave() {
    if (!d.title.trim()) return;
    setSaving(true);
    setSaveError(null);
    try {
      // onSave resolves only on a confirmed server write and throws otherwise —
      // so a dropped save keeps the drawer open with the typed note intact rather
      // than closing as if it persisted.
      await onSave({ ...d, qual: { ...d.qual, score, band } });
    } catch {
      setSaveError("Save failed — your note is still here. Try again.");
    } finally {
      setSaving(false);
    }
  }

  const inputCls =
    "w-full rounded border bg-transparent px-2 py-1 text-[12.5px] text-[var(--text)] outline-none focus:border-[var(--accent)]";
  const labelCls = "text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]";

  return (
    <div className="fixed inset-0 z-50 flex justify-end" onClick={onClose}>
      <div className="absolute inset-0 bg-black/40" />
      <div
        className="relative flex h-full w-full max-w-md flex-col gap-3 overflow-y-auto border-l p-5"
        style={{ background: "var(--bg)", borderColor: "var(--accent-edge)" }}
        onClick={(e) => e.stopPropagation()}
      >
        <div className="flex items-center justify-between">
          <h2 className="text-[13px] font-medium uppercase tracking-wide2 text-accent">
            {isNew ? "New deal" : "Edit deal"}
          </h2>
          <button onClick={onClose} className="text-[12px] text-[var(--text-dim)] hover:text-accent">
            close ✕
          </button>
        </div>

        <label className="flex flex-col gap-1">
          <span className={labelCls}>{cfg.titleLabel}</span>
          <input className={inputCls} value={d.title} onChange={(e) => patch({ title: e.target.value })} autoFocus={isNew} />
        </label>

        <div className="grid grid-cols-2 gap-2">
          <label className="flex flex-col gap-1">
            <span className={labelCls}>{cfg.subtitleLabel}</span>
            <input className={inputCls} value={d.subtitle} onChange={(e) => patch({ subtitle: e.target.value })} />
          </label>
          <label className="flex flex-col gap-1">
            <span className={labelCls}>{cfg.sourceLabel}</span>
            <input className={inputCls} value={d.source} onChange={(e) => patch({ source: e.target.value })} />
          </label>
        </div>

        {/* Ways to reach — every channel dyno has on file, clickable. */}
        <div className="flex flex-col gap-2 rounded-md border p-3" style={{ borderColor: "var(--accent-edge)" }}>
          <div className="flex items-center justify-between">
            <span className={labelCls}>Ways to reach</span>
            {d.channels?.sms_consent ? (
              <span
                className="rounded px-1.5 py-0.5 text-[10px] font-medium"
                style={{ color: "var(--accent)", background: "color-mix(in srgb, var(--accent) 14%, transparent)" }}
                title="Explicit SMS consent on file — spark may follow up"
              >
                SMS consent ✓
              </span>
            ) : null}
          </div>
          {REACH_FIELDS.some((f) => d.channels?.[f.key]) ? (
            <div className="flex flex-col gap-1.5">
              {REACH_FIELDS.map((f) => {
                const val = d.channels?.[f.key];
                if (!val) return null;
                const external = f.key !== "email" && f.key !== "phone";
                return (
                  <div key={f.key} className="flex items-center gap-2 text-[12px]">
                    <span className="w-20 shrink-0 text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">
                      {f.label}
                    </span>
                    <a
                      href={urlFor(f.key, val)}
                      target={external ? "_blank" : undefined}
                      rel={external ? "noopener noreferrer" : undefined}
                      className="truncate text-accent hover:underline"
                      title={val}
                    >
                      {val}
                    </a>
                  </div>
                );
              })}
            </div>
          ) : (
            <span className="text-[11px] text-[var(--text-faint)]">
              No contact channels on file yet — dyno can&apos;t reach this lead until BMW enriches one.
            </span>
          )}
          {d.channels?.referral ? (
            <div className="flex items-start gap-2 text-[12px]">
              <span className="w-20 shrink-0 text-[10px] uppercase tracking-wide2 text-[var(--text-faint)]">
                Referral
              </span>
              <span className="text-[var(--text-dim)]">{d.channels.referral}</span>
            </div>
          ) : null}
        </div>

        <div className="grid grid-cols-2 gap-2">
          <label className="flex flex-col gap-1">
            <span className={labelCls}>Stage</span>
            <select
              className={inputCls}
              value={d.stage}
              onChange={(e) => patch({ stage: e.target.value })}
            >
              {cfg.stages.map((s) => (
                <option key={s.key} value={s.key} style={{ background: "var(--bg)" }}>
                  {s.label}
                </option>
              ))}
            </select>
          </label>
          <label className="flex flex-col gap-1">
            <span className={labelCls}>{cfg.valueLabel} ($)</span>
            <input
              className={inputCls}
              type="number"
              value={d.acv ?? ""}
              onChange={(e) => patch({ acv: e.target.value === "" ? null : Number(e.target.value) })}
            />
          </label>
        </div>

        <div className="grid grid-cols-2 gap-2">
          <label className="flex flex-col gap-1">
            <span className={labelCls}>Next action</span>
            <input className={inputCls} value={d.next_action} onChange={(e) => patch({ next_action: e.target.value })} />
          </label>
          <label className="flex flex-col gap-1">
            <span className={labelCls}>Next touch</span>
            <input
              className={inputCls}
              type="date"
              value={d.next_touch}
              onChange={(e) => patch({ next_touch: e.target.value })}
            />
          </label>
        </div>

        {/* Qualification */}
        <div className="mt-1 flex flex-col gap-3 rounded-md border p-3" style={{ borderColor: "var(--accent-edge)" }}>
          <div className="flex items-center justify-between">
            <span className={labelCls}>Qualification</span>
            <span className="text-[12px] font-semibold tabular-nums" style={{ color: BAND_COLOR[band] }}>
              {score} · {band}
            </span>
          </div>

          <label className="flex flex-col gap-1">
            <span className="flex justify-between text-[10.5px] text-[var(--text-dim)]">
              <span>Fit (right buyer)</span>
              <span className="tabular-nums">{d.qual.fit}/50</span>
            </span>
            <input
              type="range"
              min={0}
              max={50}
              value={d.qual.fit}
              onChange={(e) => patchQual({ fit: Number(e.target.value) })}
              className="accent-[var(--accent)]"
            />
          </label>
          <label className="flex flex-col gap-1">
            <span className="flex justify-between text-[10.5px] text-[var(--text-dim)]">
              <span>Intent (are they moving)</span>
              <span className="tabular-nums">{d.qual.intent}/50</span>
            </span>
            <input
              type="range"
              min={0}
              max={50}
              value={d.qual.intent}
              onChange={(e) => patchQual({ intent: Number(e.target.value) })}
              className="accent-[var(--accent)]"
            />
          </label>

          <div className="flex flex-wrap gap-1.5">
            {cfg.checklist.map((c) => {
              const on = d.qual.checklist[c.key];
              return (
                <button
                  key={c.key}
                  onClick={() => patchQual({ checklist: { ...d.qual.checklist, [c.key]: !on } })}
                  className="rounded px-2 py-1 text-[10.5px] transition-colors"
                  style={{
                    color: on ? "var(--bg)" : "var(--text-dim)",
                    background: on ? "var(--accent)" : "transparent",
                    border: `1px solid ${on ? "var(--accent)" : "var(--accent-edge)"}`,
                  }}
                >
                  {c.label}
                </button>
              );
            })}
          </div>

          <label className="flex items-center gap-2 text-[11px] text-[var(--text-dim)]">
            <input
              type="checkbox"
              checked={d.qual.disqualified}
              onChange={(e) => patchQual({ disqualified: e.target.checked })}
            />
            Disqualified
          </label>
          {d.qual.disqualified ? (
            <input
              className={inputCls}
              placeholder="kill reason — e.g. no budget"
              value={d.qual.reason}
              onChange={(e) => patchQual({ reason: e.target.value })}
            />
          ) : null}
        </div>

        <label className="flex flex-col gap-1">
          <span className={labelCls}>Notes</span>
          <textarea
            className={inputCls + " min-h-[60px] resize-y"}
            value={d.notes}
            onChange={(e) => patch({ notes: e.target.value })}
          />
        </label>

        {saveError ? (
          <p className="text-[11px]" style={{ color: "#fb7185" }}>
            {saveError}
          </p>
        ) : null}

        <div className="mt-auto flex items-center justify-between gap-2 pt-2">
          {!isNew ? (
            <button
              onClick={() => onDelete(d.id)}
              className="text-[11px] text-[var(--text-faint)] hover:text-[#fb7185]"
            >
              delete
            </button>
          ) : (
            <span />
          )}
          <button
            onClick={handleSave}
            disabled={saving || !d.title.trim()}
            className="rounded px-4 py-1.5 text-[12px] font-medium disabled:opacity-40"
            style={{ background: "var(--accent)", color: "var(--bg)" }}
          >
            {saving ? "saving…" : "save"}
          </button>
        </div>
      </div>
    </div>
  );
}
