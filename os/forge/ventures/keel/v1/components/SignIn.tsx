"use client";

import { useState } from "react";
import { Mark } from "./Icons";

const SIGNIN_ERRORS: Record<string, string> = {
  denied: "Google sign-in was cancelled.",
  state_missing: "That sign-in link expired. Start again.",
  state_mismatch: "That sign-in didn't match this browser. Start again.",
  token_exchange_failed: "Google didn't complete the sign-in. Try again.",
  id_token_invalid: "Google's answer didn't check out. Try again.",
  email_unverified: "That Google account's email isn't verified.",
  missing_scopes: "Keel needs read access to both mail and calendar. Sign in again and leave every box ticked.",
  excess_scopes:
    "Google gave Keel more access than it asks for (left over from an earlier sign-in), so Keel ended that grant and kept nothing. Sign in again.",
  not_allowed: "This pilot is limited to invited accounts, and that one isn't on the list.",
  account_conflict: "That email already belongs to a Keel account that isn't linked to this Google sign-in.",
};

export function SignIn({ devLogin, google, error }: { devLogin: boolean; google: boolean; error: string | null }) {
  const [busy, setBusy] = useState(false);
  const [message, setMessage] = useState<string | null>(error ? (SIGNIN_ERRORS[error] ?? "Sign-in didn't complete.") : null);

  async function devSignIn() {
    setBusy(true);
    try {
      const res = await fetch("/api/auth/dev-login", { method: "POST", headers: { "content-type": "application/json" }, body: "{}" });
      if (res.ok) window.location.replace("/");
      else setMessage("Dev sign-in is switched off on this server.");
    } catch {
      setMessage("Couldn't reach Keel.");
    } finally {
      setBusy(false);
    }
  }

  return (
    <div className="app">
      <main className="signin">
        <div className="brand">
          <Mark size={30} />
          <span className="wordmark">Keel</span>
        </div>
        <h1>Decisions drafted while you were away.</h1>
        <p>
          Keel reads your Gmail and Calendar on a schedule, read-only, drafts the replies, moves and follow-ups that need you, and pushes
          when they are ready. Approve opens a draft in Gmail and you send it there. Keel never sends anything.
        </p>
        <div className="actions">
          {google && (
            <a className="btn btn-approve" href="/api/auth/google/start">
              Sign in with Google
            </a>
          )}
          {devLogin && (
            <button type="button" className="btn btn-quiet" onClick={devSignIn} disabled={busy}>
              Sign in as the test user
            </button>
          )}
        </div>
        {!google && !devLogin && <p className="note">Sign-in isn't switched on for this server yet.</p>}
        <p className="note">
          <a className="inline-link" href="/privacy">
            What Keel reads, keeps and deletes
          </a>
        </p>
        {devLogin && (
          <p className="note">The test user is Rae Calder, an invented person whose inbox and calendar are a fixture on example.com.</p>
        )}
        {message && (
          <p className="note" role="alert">
            {message}
          </p>
        )}
      </main>
    </div>
  );
}
