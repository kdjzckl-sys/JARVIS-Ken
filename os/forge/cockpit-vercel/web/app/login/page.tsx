"use client";

// Public. Holds no data and no labels: one button that runs the passkey ceremony
// over two GETs (the ceremony response travels in a header, not the URL).

import { startAuthentication } from "@simplewebauthn/browser";
import { useState } from "react";
import { toHeader } from "@/components/b64";

const MESSAGES: Record<string, string> = {
  not_enrolled: "No passkey is enrolled for this cockpit yet.",
  not_configured: "This deployment is not configured.",
  not_verified: "That passkey did not verify. Try again.",
  unknown_credential: "That is not the enrolled passkey.",
  cross_site: "Sign-in has to start from this page.",
  bad_request: "The sign-in request expired. Try again.",
};

export default function Login() {
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);

  async function unlock() {
    setBusy(true);
    setError(null);
    try {
      const o = await fetch("/api/auth/options", { cache: "no-store", credentials: "same-origin" });
      const opts = await o.json();
      if (!o.ok) throw new Error(opts.error ?? "not_configured");
      const assertion = await startAuthentication({ optionsJSON: opts });
      const v = await fetch("/api/auth/verify", {
        cache: "no-store",
        credentials: "same-origin",
        headers: { "x-cockpit-assertion": toHeader(assertion) },
      });
      const body = await v.json();
      if (!v.ok) throw new Error(body.error ?? "not_verified");
      window.location.replace("/");
    } catch (e) {
      const code = e instanceof Error ? e.message : "not_verified";
      setError(MESSAGES[code] ?? "Sign-in was cancelled or failed. Try again.");
      setBusy(false);
    }
  }

  return (
    <main className="aspect-red flex min-h-dvh flex-col justify-end px-4 pb-[max(2.5rem,env(safe-area-inset-bottom))]">
      <div className="mx-auto w-full max-w-xl">
        <h1 className="display text-[4.25rem] font-extrabold leading-[0.9]">Locked</h1>
        <p className="mt-3 max-w-[30ch] text-[1.0625rem]">Read-only board. One passkey opens it.</p>
        <button
          type="button"
          onClick={unlock}
          disabled={busy}
          className="mt-8 h-14 w-full rounded-full bg-[var(--danger-ink)] text-[1.0625rem] font-bold text-[var(--danger)] disabled:opacity-60"
        >
          {busy ? "Waiting for your passkey" : "Unlock with passkey"}
        </button>
        {error && <p className="mt-4 text-[0.9375rem]" role="alert">{error}</p>}
      </div>
    </main>
  );
}
