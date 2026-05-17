"use client";

import { Panel } from "../Panel";
import { useMode } from "../ModeProvider";
import type { Compass } from "@/lib/vault/types";

export function CompassPanel({ compass }: { compass: Compass | null }) {
  const { mode } = useMode();
  const decorate = mode === "theater";

  if (!compass) {
    return (
      <Panel label="Compass" decorate={decorate}>
        <div className="flex h-full flex-col justify-center">
          <p className="text-[13px] text-[color:var(--fg-muted)]">
            No compass written yet.
          </p>
          <p className="mt-1 font-mono text-[11px] text-[color:var(--fg-faint)]">
            Run <span className="text-[color:var(--fg)]">/compass refresh</span>{" "}
            in Claude Code CLI to write it.
          </p>
        </div>
      </Panel>
    );
  }

  const dueIn = compass.daysUntilRefresh;
  const dueTone =
    dueIn == null
      ? "text-[color:var(--fg-faint)]"
      : dueIn < 0
        ? "text-[color:var(--bad)]"
        : dueIn < 14
          ? "text-[color:var(--warn)]"
          : "text-[color:var(--fg-muted)]";

  return (
    <Panel
      label="Compass"
      badge={compass.quarter ?? undefined}
      meta={
        dueIn == null ? (
          "—"
        ) : (
          <span className={dueTone}>
            {dueIn < 0 ? `${Math.abs(dueIn)}d overdue` : `${dueIn}d until refresh`}
          </span>
        )
      }
      decorate={decorate}
    >
      <div className="flex h-full flex-col gap-4">
        <div>
          <p className="eyebrow">The bet</p>
          <p className="mt-1.5 text-[20px] font-semibold leading-snug tracking-tightest text-[color:var(--fg)]">
            {compass.theBet || (
              <span className="text-[color:var(--fg-faint)] font-normal">
                Not filled in.
              </span>
            )}
          </p>
        </div>

        {compass.refuseToTrade ? (
          <div>
            <p className="eyebrow">Refuse to trade</p>
            <p className="mt-1.5 line-clamp-3 text-[13px] leading-relaxed text-[color:var(--fg-muted)]">
              {compass.refuseToTrade}
            </p>
          </div>
        ) : null}

        {compass.threeThings90d.length > 0 ? (
          <div>
            <p className="eyebrow">90-day signals</p>
            <ol className="mt-1.5 flex flex-col gap-1">
              {compass.threeThings90d.map((t, i) => (
                <li
                  key={i}
                  className="flex gap-2 text-[12.5px] text-[color:var(--fg)]"
                >
                  <span className="font-mono text-[color:var(--accent)]">
                    {String(i + 1).padStart(2, "0")}
                  </span>
                  <span className="line-clamp-2">{t}</span>
                </li>
              ))}
            </ol>
          </div>
        ) : null}
      </div>
    </Panel>
  );
}
