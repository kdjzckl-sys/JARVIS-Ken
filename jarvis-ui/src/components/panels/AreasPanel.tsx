"use client";

import { Panel } from "../Panel";
import { useMode } from "../ModeProvider";
import type { Area, FocusContract } from "@/lib/vault/types";
import { formatRelative } from "@/lib/utils";
import Link from "next/link";

interface Props {
  areas: Area[];
  contract: FocusContract | null;
}

export function AreasPanel({ areas, contract }: Props) {
  const { mode } = useMode();
  const decorate = mode === "theater";

  const onSet = new Set(
    (contract?.on ?? []).map((r) => normalize(r.area)),
  );
  const offSet = new Set(
    (contract?.off ?? []).map((r) => normalize(r.area)),
  );

  return (
    <Panel
      label="Areas"
      badge={areas.length > 0 ? `${areas.length}` : undefined}
      decorate={decorate}
    >
      {areas.length === 0 ? (
        <p className="text-[13px] text-[color:var(--fg-muted)]">
          No areas detected at <code className="font-mono">areas/</code>.
        </p>
      ) : (
        <ul className="grid grid-cols-2 gap-1.5 md:grid-cols-3 xl:grid-cols-4">
          {areas.map((a) => {
            const state = onSet.has(normalize(a.slug)) || onSet.has(normalize(a.displayName))
              ? "on"
              : offSet.has(normalize(a.slug)) || offSet.has(normalize(a.displayName))
                ? "off"
                : "idle";
            return (
              <li key={a.slug}>
                <Link
                  href={`/area/${encodeURIComponent(a.slug)}`}
                  className="group block rounded-sm border border-[color:var(--line)] bg-[color:var(--bg-2)] px-2.5 py-1.5 transition-colors hover:border-[color:var(--line-strong)] hover:bg-[color:var(--bg-3)]"
                >
                  <div className="flex items-center justify-between">
                    <span className="truncate text-[12.5px] font-medium text-[color:var(--fg)]">
                      {a.displayName}
                    </span>
                    {state === "on" ? (
                      <span className="h-1.5 w-1.5 rounded-full bg-[color:var(--accent)]" />
                    ) : state === "off" ? (
                      <span className="h-1.5 w-1.5 rounded-full bg-[color:var(--warn)]" />
                    ) : (
                      <span className="h-1.5 w-1.5 rounded-full bg-[color:var(--fg-dim)]" />
                    )}
                  </div>
                  <p className="mt-0.5 font-mono text-[10px] uppercase tracking-[0.16em] text-[color:var(--fg-faint)]">
                    {a.lastTouchedAt
                      ? `touched ${formatRelative(a.lastTouchedAt)}`
                      : "untouched"}
                  </p>
                </Link>
              </li>
            );
          })}
        </ul>
      )}
    </Panel>
  );
}

function normalize(s: string): string {
  return s.toLowerCase().replace(/[\s._-]+/g, "");
}
