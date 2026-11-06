import type { ReactNode } from "react";
import { TopBar } from "./TopBar";

// The frame for the secondary screens (Notifications, Connections, Weekly receipt): the lockup as a
// way back to the queue, and the same links on every one, so the installed app (no browser back
// button on iOS) never strands the user.

export type SubPageId = "settings" | "connections" | "receipt";

const LINKS: Array<{ id: SubPageId; href: string; label: string }> = [
  { id: "connections", href: "/connections", label: "Connections" },
  { id: "settings", href: "/settings", label: "Notifications" },
  { id: "receipt", href: "/receipt", label: "Weekly receipt" },
];

export function SubPage({ current, title, lede, children }: { current: SubPageId; title: string; lede?: ReactNode; children: ReactNode }) {
  return (
    <div className="app">
      <TopBar linkHome>
        <a className="ghost-btn" href="/">
          Queue
        </a>
      </TopBar>
      <main className="wrap">
        <nav className="subnav" aria-label="Keel settings">
          {LINKS.map((l) => (
            <a key={l.id} href={l.href} className={`subnav-link${l.id === current ? " is-current" : ""}`} aria-current={l.id === current ? "page" : undefined}>
              {l.label}
            </a>
          ))}
        </nav>
        <section className="sub" aria-labelledby="sub-title">
          <h1 id="sub-title" className="sub-title">
            {title}
          </h1>
          {lede ? <p className="sub-lede">{lede}</p> : null}
          {children}
        </section>
      </main>
    </div>
  );
}
