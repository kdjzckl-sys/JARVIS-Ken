"use client";

import { useState } from "react";
import { Lockup } from "./Icons";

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
  const [message, setMessage] = useState<string | null>(error ? (SIGNIN_ERRORS[error] ?? "Sign-in didn't complete. Start again.") : null);

  async function devSignIn() {
    setBusy(true);
    try {
      const res = await fetch("/api/auth/dev-login", { method: "POST", headers: { "content-type": "application/json" }, body: "{}" });
      // Read the body before navigating, so the request finishes instead of being cut off (QA KP-10).
      await res.text().catch(() => "");
      if (res.ok) window.location.replace("/");
      else setMessage("Dev sign-in is switched off on this server.");
    } catch {
      setMessage("Couldn't reach Keel. Check your connection and try again.");
    } finally {
      setBusy(false);
    }
  }

  return (
    <div className="app">
      <main className="signin">
        <div className="signin-top">
          <Lockup height={32} />
        </div>
        <h1>Reads and drafts. Cannot send.</h1>
        <p>Keel reads your inbox, drafts the replies and shows the loops you left open. It cannot send. You press send.</p>
        {/* Only what the code makes true today (brand/BRAND.md section 1). */}
        <ul className="claims">
          <li>
            It can&apos;t send, forward, label or delete.
            <span>Keel asks Google for read-only mail and calendar access, and refuses a grant that carries more.</span>
          </li>
          <li>
            It never picks who a reply goes to.
            <span>The address comes from the thread&apos;s own headers.</span>
          </li>
          <li>
            It shows everything it learned about you.
            <span>Each fact with its source, and you can delete any of it. Mail text is gone within 24 hours.</span>
          </li>
        </ul>
        <div className="actions">
          {/* A same-window, full-page navigation: never a popup, never a new tab, so the OAuth
              round trip (state cookie, callback, session cookie) stays in this app's own context,
              including the installed app (v1/PHONE.md trap 1). */}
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
        <p className="note note-link">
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
