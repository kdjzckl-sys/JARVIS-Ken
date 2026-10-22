"use client";

// One-time passkey enrollment. Works only while COCKPIT_ENROLL_TOKEN is set and
// COCKPIT_PASSKEY is not. Outputs the PUBLIC credential as JSON for Kenneth to
// paste into the COCKPIT_PASSKEY env var. Nothing is stored server-side.
// No form element: the token is read from a bare input and sent as a request header.

import { startRegistration } from "@simplewebauthn/browser";
import { useState } from "react";
import { toHeader } from "@/components/b64";

const MESSAGES: Record<string, string> = {
  enrollment_closed: "Enrollment is closed: a passkey is already enrolled, or no enrollment token is set.",
  bad_token: "That enrollment token is wrong.",
  not_configured: "This deployment is not configured.",
  not_verified: "The new passkey did not verify. Try again.",
  cross_site: "Enrollment has to start from this page.",
  bad_request: "The enrollment request expired. Try again.",
};

export default function Enroll() {
  const [token, setToken] = useState("");
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [result, setResult] = useState<string | null>(null);

  async function enroll() {
    setBusy(true);
    setError(null);
    try {
      const headers = { "x-cockpit-enroll-token": token.trim() };
      const o = await fetch("/api/enroll/options", { cache: "no-store", credentials: "same-origin", headers });
      const opts = await o.json();
      if (!o.ok) throw new Error(opts.error ?? "not_configured");
      const attestation = await startRegistration({ optionsJSON: opts });
      const v = await fetch("/api/enroll/verify", {
        cache: "no-store",
        credentials: "same-origin",
        headers: { ...headers, "x-cockpit-attestation": toHeader(attestation) },
      });
      const body = await v.json();
      if (!v.ok) throw new Error(body.error ?? "not_verified");
      setResult(body.COCKPIT_PASSKEY as string);
      setToken("");
    } catch (e) {
      const code = e instanceof Error ? e.message : "not_verified";
      setError(MESSAGES[code] ?? "Enrollment was cancelled or failed. Try again.");
    } finally {
      setBusy(false);
    }
  }

  return (
    <main className="min-h-dvh px-4 py-10">
      <div className="mx-auto max-w-xl">
        <h1 className="display text-[3.5rem] font-extrabold leading-[0.9]">Enroll a passkey</h1>
        {result ? (
          <div className="mt-6 space-y-4">
            <p>Set this as the <code>COCKPIT_PASSKEY</code> environment variable (Production, Sensitive), delete <code>COCKPIT_ENROLL_TOKEN</code>, then redeploy. It is the public half only.</p>
            <pre className="overflow-x-auto whitespace-pre-wrap break-all rounded-md bg-[var(--ground-2)] p-4 text-[0.8125rem]">{result}</pre>
          </div>
        ) : (
          <div className="mt-6 space-y-4">
            <label htmlFor="tok" className="block text-[0.9375rem] text-[var(--mute)]">Enrollment token</label>
            <input
              id="tok"
              type="password"
              autoComplete="off"
              value={token}
              onChange={(e) => setToken(e.target.value)}
              className="h-12 w-full rounded-md border border-[var(--rule)] bg-[var(--ground-2)] px-3 text-[1rem]"
            />
            <button
              type="button"
              onClick={enroll}
              disabled={busy || token.trim().length < 32}
              className="h-14 w-full rounded-full bg-[var(--ink)] text-[1.0625rem] font-bold text-[var(--ground)] disabled:opacity-50"
            >
              {busy ? "Waiting for your passkey" : "Create passkey"}
            </button>
            {error && <p role="alert" className="text-[0.9375rem]">{error}</p>}
          </div>
        )}
      </div>
    </main>
  );
}
