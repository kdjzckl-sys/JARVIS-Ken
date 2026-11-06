import type { ReactNode } from "react";
import { Lockup } from "./Icons";

// The bar every screen shares: the drawn lockup (a way back to the queue on every screen but the
// queue itself, so the installed app never strands the user: iOS has no back button), the actions
// on the right, and the waterline under it, full bleed. No hooks: server and client screens use it.

export function TopBar({ linkHome = false, children }: { linkHome?: boolean; children?: ReactNode }) {
  return (
    <>
      <header className="topbar">
        {linkHome ? (
          <a className="brand" href="/" aria-label="Keel: back to your queue">
            <Lockup height={24} label={null} />
          </a>
        ) : (
          <div className="brand">
            <Lockup height={24} />
          </div>
        )}
        {children ? <div className="top-actions">{children}</div> : null}
      </header>
      <div className="waterline" aria-hidden="true" />
    </>
  );
}
