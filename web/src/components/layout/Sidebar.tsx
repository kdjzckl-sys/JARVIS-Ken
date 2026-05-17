"use client";

import { cn } from "@/lib/utils";
import {
  Calendar,
  Compass,
  FileText,
  Folder,
  GitBranch,
  Inbox,
  LayoutDashboard,
  ListChecks,
  NotebookText,
  Settings,
  Target,
} from "lucide-react";
import Link from "next/link";
import { usePathname } from "next/navigation";

const NAV = [
  { href: "/", label: "Dashboard", icon: LayoutDashboard, shortcut: "G D" },
  { href: "/today", label: "Today", icon: Target, shortcut: "G T" },
  { href: "/compass", label: "Compass", icon: Compass, shortcut: "G C" },
  { href: "/cadence", label: "Cadence", icon: Calendar, shortcut: "G K" },
  { href: "/areas", label: "Areas", icon: Folder, shortcut: "G A" },
  { href: "/inbox", label: "Inbox", icon: Inbox, shortcut: "G I" },
  { href: "/decisions", label: "Decisions", icon: GitBranch, shortcut: "G E" },
  { href: "/journal", label: "Journal", icon: NotebookText, shortcut: "G J" },
  { href: "/memory", label: "Memory", icon: FileText, shortcut: "G M" },
] as const;

const FOOTER = [
  { href: "/settings", label: "Settings", icon: Settings },
] as const;

export function Sidebar() {
  const pathname = usePathname();

  const isActive = (href: string) =>
    href === "/" ? pathname === "/" : pathname?.startsWith(href);

  return (
    <aside className="flex h-screen w-56 shrink-0 flex-col border-r border-border bg-bg-surface">
      <div className="flex items-center gap-2 px-4 py-3.5">
        <div className="flex h-6 w-6 items-center justify-center rounded-md bg-accent text-[11px] font-bold text-accent-fg">
          J
        </div>
        <div className="flex flex-col leading-tight">
          <span className="text-[13px] font-semibold tracking-tight text-text">
            JARVIS
          </span>
          <span className="text-[10.5px] text-text-faint">Life OS</span>
        </div>
      </div>

      <div className="px-3 pb-2">
        <button className="flex w-full items-center justify-between rounded-md border border-border bg-bg-elevated px-2 py-1.5 text-left text-xs text-text-muted hover:text-text">
          <ListChecks className="h-3.5 w-3.5" />
          <span className="flex-1 pl-2">Quick capture</span>
          <span className="kbd">⌘K</span>
        </button>
      </div>

      <nav className="flex-1 overflow-y-auto px-2 pb-3">
        <p className="px-2 py-1.5 text-[10.5px] font-medium uppercase tracking-wider text-text-faint">
          Workspace
        </p>
        <ul className="flex flex-col gap-0.5">
          {NAV.map((item) => {
            const Icon = item.icon;
            const active = isActive(item.href);
            return (
              <li key={item.href}>
                <Link
                  href={item.href}
                  className={cn(
                    "group flex items-center gap-2 rounded-md px-2 py-1.5 text-[13px] transition-colors",
                    active
                      ? "bg-bg-elevated text-text"
                      : "text-text-muted hover:bg-bg-hover hover:text-text",
                  )}
                >
                  <Icon
                    className={cn(
                      "h-4 w-4 shrink-0",
                      active ? "text-accent" : "text-text-faint",
                    )}
                  />
                  <span className="flex-1 truncate">{item.label}</span>
                  <span className="hidden font-mono text-[10px] text-text-dim group-hover:inline">
                    {item.shortcut}
                  </span>
                </Link>
              </li>
            );
          })}
        </ul>
      </nav>

      <div className="border-t border-border px-2 py-2">
        {FOOTER.map((item) => {
          const Icon = item.icon;
          const active = isActive(item.href);
          return (
            <Link
              key={item.href}
              href={item.href}
              className={cn(
                "flex items-center gap-2 rounded-md px-2 py-1.5 text-[13px] transition-colors",
                active
                  ? "bg-bg-elevated text-text"
                  : "text-text-muted hover:bg-bg-hover hover:text-text",
              )}
            >
              <Icon className="h-4 w-4 text-text-faint" />
              <span>{item.label}</span>
            </Link>
          );
        })}
      </div>
    </aside>
  );
}
