"use client";

import { cn } from "@/lib/utils";
import { MessageSquare } from "lucide-react";
import { usePathname } from "next/navigation";

const TITLES: Record<string, string> = {
  "/": "Dashboard",
  "/today": "Today",
  "/compass": "Compass",
  "/cadence": "Cadence",
  "/areas": "Areas",
  "/inbox": "Inbox",
  "/decisions": "Decisions",
  "/journal": "Journal",
  "/memory": "Memory",
  "/settings": "Settings",
};

function deriveTitle(pathname: string | null): string {
  if (!pathname) return "JARVIS";
  if (TITLES[pathname]) return TITLES[pathname];
  const top = "/" + (pathname.split("/")[1] ?? "");
  return TITLES[top] ?? "JARVIS";
}

export function Topbar() {
  const pathname = usePathname();
  const title = deriveTitle(pathname);
  const today = new Date().toLocaleDateString("en-US", {
    weekday: "short",
    month: "short",
    day: "numeric",
  });

  return (
    <header
      className={cn(
        "sticky top-0 z-10 flex h-12 shrink-0 items-center justify-between border-b border-border bg-bg/80 px-6 backdrop-blur",
      )}
    >
      <div className="flex items-center gap-2 text-[13px]">
        <span className="font-medium text-text">{title}</span>
        <span className="text-text-dim">·</span>
        <span className="text-text-muted">{today}</span>
      </div>
      <div className="flex items-center gap-2">
        <button
          disabled
          title="Chat with JARVIS (v2)"
          className="flex items-center gap-1.5 rounded-md border border-dashed border-border px-2 py-1 text-xs text-text-faint"
        >
          <MessageSquare className="h-3.5 w-3.5" />
          Chat
          <span className="kbd">v2</span>
        </button>
      </div>
    </header>
  );
}
