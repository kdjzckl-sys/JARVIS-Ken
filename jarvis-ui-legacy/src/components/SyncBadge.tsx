"use client";

import { cn } from "@/lib/utils";
import { formatRelative } from "@/lib/utils";
import { useEffect, useState } from "react";

interface Props {
  vaultPath: string;
  readableNow: boolean;
  newestFileMtime: string | null;
}

export function SyncBadge(props: Props) {
  const [tick, setTick] = useState(0);
  useEffect(() => {
    const id = setInterval(() => setTick((t) => t + 1), 30_000);
    return () => clearInterval(id);
  }, []);
  void tick;

  if (!props.readableNow) {
    return (
      <div
        className="flex items-center gap-1.5 font-mono text-[11px] text-[color:var(--bad)]"
        title={`Vault unreadable: ${props.vaultPath}`}
      >
        <span className="h-1.5 w-1.5 rounded-full bg-[color:var(--bad)]" />
        vault offline
      </div>
    );
  }
  return (
    <div
      className="flex items-center gap-1.5 font-mono text-[11px] text-[color:var(--fg-muted)]"
      title={props.vaultPath}
    >
      <span
        className={cn(
          "h-1.5 w-1.5 rounded-full",
          "bg-[color:var(--ok)]",
        )}
      />
      synced · {formatRelative(props.newestFileMtime)}
    </div>
  );
}
