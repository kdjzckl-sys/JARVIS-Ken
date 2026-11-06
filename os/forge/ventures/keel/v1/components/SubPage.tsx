import type { ReactNode } from "react";
import { Mark } from "./Icons";

// The frame for the secondary screens (Notifications, Connections, Weekly receipt): the brand as a
// way back to the queue, and the same links on every one, so the installed app (no browser back
// button on iOS) never strands the user.

export type SubPageId = "settings" | "connections" | "receipt";

const LINKS: Array<{ id: SubPageId; href: string; label: string }> = [
  { id: "connections", href: "/connections", label: "Connections" },
  { id: "settings", href: "/settings", label: "Notifications" },
  { id: "receipt", href: "/receipt", label: "This week" },
];

export function SubPage({ current, title, lede, children }: { current: SubPageId; title: string; lede?: ReactNode; children: ReactNode }) {
  return (
    <div className="app">
      <header className="topbar">
        <a className="brand" href="/" aria-label="Back to your queue">
          <Mark size={26} />
          <span className="wordmark">Keel</span>
        </a>
        <a className="ghost-btn" href="/">
          Queue
        </a>
      </header>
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
