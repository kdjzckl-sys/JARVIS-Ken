"use client";

import { Panel } from "../Panel";
import { useMode } from "../ModeProvider";
import type { FocusContract } from "@/lib/vault/types";

export function TodayPanel({ contract }: { contract: FocusContract | null }) {
  const { mode } = useMode();
  const decorate = mode === "theater";

  const hasContract = !!contract && (contract.on.length || contract.off.length);

  return (
    <Panel
      label="Today's contract"
      badge={
        hasContract
          ? `${contract!.on.length} on · ${contract!.off.length} off`
          : undefined
      }
      meta={contract?.date ?? undefined}
      decorate={decorate}
    >
      {!hasContract ? (
        <div className="flex h-full flex-col justify-center">
          <p className="text-[13px] text-[color:var(--fg-muted)]">
            No focus contract today.
          </p>
          <p className="mt-1 font-mono text-[11px] text-[color:var(--fg-faint)]">
            Run <span className="text-[color:var(--fg)]">/morning</span> or{" "}
            <span className="text-[color:var(--fg)]">/focus</span>.
          </p>
        </div>
      ) : (
        <div className="grid grid-cols-1 gap-4 lg:grid-cols-[1.4fr_1fr]">
          <div>
            <p className="eyebrow text-[color:var(--accent)]">On</p>
            <ul className="mt-2 flex flex-col gap-1.5">
              {contract!.on.map((row) => (
                <li
                  key={row.area}
                  className="flex flex-col rounded-sm border-l-2 border-[color:var(--accent)] bg-[color:var(--bg-2)] px-2.5 py-1.5"
                >
                  <span className="text-[12.5px] font-medium text-[color:var(--fg)]">
                    {row.area}
                  </span>
                  {row.outcome ? (
                    <span className="text-[11.5px] text-[color:var(--fg-muted)]">
                      {row.outcome}
                    </span>
                  ) : null}
                </li>
              ))}
            </ul>
          </div>
          <div>
            <p className="eyebrow">Off</p>
            <ul className="mt-2 flex flex-col divide-y divide-[color:var(--line)]">
              {contract!.off.map((row) => (
                <li
                  key={row.area}
                  className="flex items-center justify-between py-1.5"
                >
                  <span className="text-[12px] text-[color:var(--fg-muted)]">
                    {row.area}
                  </span>
                  <span className="font-mono text-[10.5px] text-[color:var(--fg-faint)]">
                    → {row.returnsAt ?? "—"}
                  </span>
                </li>
              ))}
            </ul>
          </div>
        </div>
      )}
    </Panel>
  );
}
