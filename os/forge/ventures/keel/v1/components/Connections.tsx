"use client";

import { useState } from "react";
import type { ConnectionsView } from "@/lib/connections";

// Connections: Google (Gmail read-only + Calendar read-only, one consent). Status, last read, the
// Testing-mode expiry, the permissions Google actually granted (rendered from the stored scopes,
// never from a hardcoded list), and connect / reconnect / disconnect.

const STATUS: Record<string, { label: string; tone: "ok" | "warn" | "bad" }> = {
  active: { label: "Connected", tone: "ok" },
  needs_reconsent: { label: "Google ended access", tone: "warn" },
  error: { label: "Stopped: needs a reconnect", tone: "bad" },
  revoked: { label: "Revoked", tone: "bad" },
};

function fmt(iso: string | null, tz?: string): string {
  if (!iso) return "Not yet";
  return new Intl.DateTimeFormat(undefined, { weekday: "short", month: "short", day: "numeric", hour: "numeric", minute: "2-digit", timeZone: tz }).format(
    new Date(iso),
  );
}

export function Connections({ initial }: { initial: ConnectionsView }) {
  const [view, setView] = useState(initial);
  const [confirming, setConfirming] = useState(false);
  const [busy, setBusy] = useState(false);
  const [note, setNote] = useState<string | null>(null);
  const g = view.google;

  async function disconnect() {
    setBusy(true);
    setNote(null);
    try {
      const res = await fetch("/api/connections/google/disconnect", {
        method: "POST",
        headers: { "content-type": "application/json" },
        body: JSON.stringify({ confirm: "disconnect" }),
      });
      const r = (await res.json()) as { ok: boolean; revoked?: boolean | null; message?: string };
      if (!r.ok) return setNote(r.message ?? "Nothing changed. Try again.");
      setNote(
        r.revoked === false
          ? "Disconnected. Google didn't confirm the revoke, so also remove Keel at myaccount.google.com/permissions."
          : "Disconnected. Google access is revoked and Keel deleted its tokens. Your queue and profile are still here.",
      );
      const fresh = await fetch("/api/connections", { cache: "no-store" });
      if (fresh.ok) setView(((await fresh.json()) as { connections: ConnectionsView }).connections);
    } catch {
      setNote("Couldn't reach Keel. Nothing changed.");
    } finally {
      setBusy(false);
      setConfirming(false);
    }
  }

  if (view.kind === "fixture") {
    return (
      <article className="conn">
        <h2 className="set-title">Test inbox</h2>
        <p className="set-line">
          This is the local test account. It reads an invented inbox of people at example.com and connects to nothing. Sign in with Google to
          connect a real account.
        </p>
      </article>
    );
  }

  const status = g ? (STATUS[g.status] ?? { label: g.status, tone: "bad" as const }) : null;
  const connectLabel = !g ? "Connect Google" : "Reconnect Google";
  const granted = g?.grant.capabilities.filter((c) => c.via.length > 0) ?? [];
  const notGranted = g?.grant.capabilities.filter((c) => c.via.length === 0) ?? [];

  return (
    <article className="conn" aria-labelledby="conn-google">
      <div className="conn-head">
        <div>
          <h2 id="conn-google" className="set-title">
            Google
          </h2>
          <p className="conn-sub">Gmail and Google Calendar, read-only</p>
        </div>
        {status ? <span className={`conn-status tone-${status.tone}`}>{status.label}</span> : <span className="conn-status tone-warn">Not connected</span>}
      </div>

      {g?.reconsentSoon && g.accessEndsAt && (
        <p className="banner banner-warn" role="status">
          <span>
            <strong>Reconnect before {fmt(g.accessEndsAt)}.</strong> Google test access lasts 7 days, then Keel can&apos;t read new mail until you
            reconnect. Reconnecting takes one consent screen.
          </span>
        </p>
      )}

      {g ? (
        <dl className="conn-facts">
          <div>
            <dt>Account</dt>
            <dd>{g.email}</dd>
          </div>
          <div>
            <dt>Last read</dt>
            <dd>{fmt(g.lastSyncAt)}</dd>
          </div>
          <div>
            <dt>Connected</dt>
            <dd>{fmt(g.consentedAt)}</dd>
          </div>
          {g.accessEndsAt && (
            <div>
              <dt>Google access ends</dt>
              <dd>{fmt(g.accessEndsAt)}</dd>
            </div>
          )}
        </dl>
      ) : (
        <p className="set-line">
          Keel isn&apos;t connected to Google, so it reads nothing. Connecting asks Google for read-only mail and calendar access, and nothing
          more.
        </p>
      )}

      {g && (
        <section className="perm" aria-labelledby="perm-title">
          <h3 id="perm-title" className="set-subtitle">
            Permissions Google granted
          </h3>
          <p className="perm-lead">Read from the access Google gave Keel, not from a description of it.</p>
          <ul className="perm-list">
            {granted.map((c) => (
              <li key={c.id} className="perm-row is-yes">
                <span className="perm-mark" aria-hidden="true">
                  Can
                </span>
                <span>{c.label}</span>
              </li>
            ))}
            {notGranted.map((c) => (
              <li key={c.id} className="perm-row is-no">
                <span className="perm-mark" aria-hidden="true">
                  Can&apos;t
                </span>
                <span>
                  <span className="sr-only">Can&apos;t: </span>
                  {c.label}
                </span>
              </li>
            ))}
          </ul>
          <p className="perm-proof">{g.grant.canSend ? "This grant could send mail. Disconnect it." : "Sent by Keel: 0. It can't send."}</p>
          <details className="perm-raw">
            <summary>The scopes, exactly as Google returned them</summary>
            <ul>
              {g.grant.scopes.map((s) => (
                <li key={s.scope}>
                  <code>{s.scope}</code> <span>{s.label}</span>
                </li>
              ))}
            </ul>
          </details>
        </section>
      )}

      <div className="set-actions">
        {view.googleAvailable ? (
          <a className={`btn ${!g || g.status !== "active" || g.reconsentSoon ? "btn-approve" : "btn-quiet"}`} href="/api/auth/google/start">
            {connectLabel}
          </a>
        ) : (
          <p className="set-note">Google sign-in isn&apos;t switched on for this server.</p>
        )}
        {g && !confirming && (
          <button type="button" className="btn btn-danger" onClick={() => setConfirming(true)} disabled={busy}>
            Disconnect
          </button>
        )}
      </div>
      {g && confirming && (
        <div className="conn-confirm" role="alertdialog" aria-labelledby="disc-title" aria-describedby="disc-body">
          <p id="disc-title" className="set-subtitle">
            Disconnect Google?
          </p>
          <p id="disc-body" className="set-line">
            Keel revokes its access at Google, deletes its tokens and any message text it still holds. Your queue, drafts and profile stay. You
            can reconnect any time.
          </p>
          <div className="set-actions">
            <button type="button" className="btn btn-quiet" onClick={() => setConfirming(false)} autoFocus>
              Keep connected
            </button>
            <button type="button" className="btn btn-danger" onClick={() => void disconnect()} disabled={busy}>
              Disconnect
            </button>
          </div>
        </div>
      )}
      {note && (
        <p className="set-note" role="status">
          {note}
        </p>
      )}
    </article>
  );
}
