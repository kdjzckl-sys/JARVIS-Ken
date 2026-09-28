"use client";

import { useState } from "react";

/** A slash command as a chip; click copies it for pasting into Claude Code. */
export function CopyCommand({ cmd }: { cmd: string }) {
  const [copied, setCopied] = useState(false);
  return (
    <button
      type="button"
      onClick={async () => {
        try {
          await navigator.clipboard.writeText(`/${cmd}`);
          setCopied(true);
          setTimeout(() => setCopied(false), 1200);
        } catch {
          /* clipboard blocked (non-secure origin over Tailscale) -- chip stays readable */
        }
      }}
      title={`Copy /${cmd}`}
      className="rounded-full border border-white/10 px-3 py-1 text-[12.5px] text-[var(--text-dim)] transition-colors hover:border-[var(--os)] hover:text-[var(--text)] focus-visible:outline focus-visible:outline-2 focus-visible:outline-[var(--os)]"
    >
      {copied ? "Copied" : `/${cmd}`}
    </button>
  );
}
