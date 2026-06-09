"use client";

import { useState } from "react";
import { DealCard } from "./DealCard";
import type { Deal, PipelineConfig } from "@/config/pipelines";

/** Sort: hottest first, then soonest next-touch. Disqualified sink to the bottom. */
function sortDeals(deals: Deal[]): Deal[] {
  return [...deals].sort((a, b) => {
    if (a.qual.disqualified !== b.qual.disqualified) return a.qual.disqualified ? 1 : -1;
    if (b.qual.score !== a.qual.score) return b.qual.score - a.qual.score;
    const at = a.next_touch || "9999-99-99";
    const bt = b.next_touch || "9999-99-99";
    return at.localeCompare(bt);
  });
}

/**
 * The Kanban: one column per stage, cards sorted by qualification. Native HTML5
 * drag-and-drop — drop a card on a column to move it (optimistic, persisted via
 * onMove). Each column header shows count and, where it matters, summed ACV.
 */
export function PipelineBoard({
  config,
  deals,
  onMove,
  onEdit,
}: {
  config: PipelineConfig;
  deals: Deal[];
  onMove: (id: string, toStage: string) => void;
  onEdit: (deal: Deal) => void;
}) {
  const [draggingId, setDraggingId] = useState<string | null>(null);
  const [overStage, setOverStage] = useState<string | null>(null);

  function dealsIn(stageKey: string): Deal[] {
    return sortDeals(deals.filter((d) => d.stage === stageKey));
  }

  return (
    <div className="flex h-full gap-3 overflow-x-auto pb-2">
      {config.stages.map((stage) => {
        const col = dealsIn(stage.key);
        const acvSum = col.reduce((s, d) => s + (d.acv || 0), 0);
        const isOver = overStage === stage.key;
        return (
          <div
            key={stage.key}
            onDragOver={(e) => {
              e.preventDefault();
              e.dataTransfer.dropEffect = "move";
              if (overStage !== stage.key) setOverStage(stage.key);
            }}
            onDragLeave={() => setOverStage((s) => (s === stage.key ? null : s))}
            onDrop={(e) => {
              e.preventDefault();
              const id = e.dataTransfer.getData("text/plain") || draggingId;
              setOverStage(null);
              setDraggingId(null);
              if (id) onMove(id, stage.key);
            }}
            className="flex w-60 shrink-0 flex-col rounded-lg border transition-colors"
            style={{
              borderColor: isOver ? "var(--accent)" : "var(--accent-edge)",
              background: isOver ? "color-mix(in srgb, var(--accent) 7%, transparent)" : "transparent",
            }}
          >
            <div className="flex items-center justify-between px-3 py-2">
              <span
                className="text-[11px] font-medium uppercase tracking-wide2"
                style={{ color: stage.terminal === "lost" ? "var(--text-faint)" : "var(--text-dim)" }}
              >
                {stage.label}
              </span>
              <span className="text-[10px] tabular-nums text-[var(--text-faint)]">
                {col.length}
                {acvSum > 0 ? ` · $${(acvSum / 1000).toFixed(acvSum >= 10000 ? 0 : 1)}k` : ""}
              </span>
            </div>
            <div className="flex flex-1 flex-col gap-2 overflow-y-auto px-2 pb-2">
              {col.map((d) => (
                <DealCard
                  key={d.id}
                  deal={d}
                  config={config}
                  onEdit={onEdit}
                  onDragStart={setDraggingId}
                />
              ))}
              {col.length === 0 ? (
                <div className="px-1 py-3 text-center text-[10px] text-[var(--text-faint)]">—</div>
              ) : null}
            </div>
          </div>
        );
      })}
    </div>
  );
}
