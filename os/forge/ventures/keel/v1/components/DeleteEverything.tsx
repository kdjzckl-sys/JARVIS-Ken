"use client";

import { useState } from "react";

// The user's off switch: revoke Google, wipe what Keel holds, sign out everywhere. A typed confirm,
// because it can't be undone.

export function DeleteEverything({ compact = false }: { compact?: boolean }) {
  const [typed, setTyped] = useState("");
  const [busy, setBusy] = useState(false);
  const [msg, setMsg] = useState<string | null>(null);
  const ready = typed.trim().toLowerCase() === "delete everything";

  async function run() {
    setBusy(true);
    try {
      const res = await fetch("/api/account/delete", {
        method: "POST",
        headers: { "content-type": "application/json" },
        body: JSON.stringify({ confirm: "delete everything" }),
      });
      const r = (await res.json()) as { ok: boolean; revoked?: boolean | null; message?: string };
      if (!r.ok) return setMsg(r.message ?? "Nothing was deleted. Try again.");
      try {
        const keys = await caches.keys();
        await Promise.all(keys.filter((k) => k.startsWith("keel-")).map((k) => caches.delete(k)));
      } catch {
        /* no Cache Storage here */
      }
      const note =
        r.revoked === false
          ? "Everything is deleted. Google didn't confirm the revoke, so also remove Keel at myaccount.google.com/permissions."
          : "Everything is deleted and Google access is revoked.";
      window.alert(note);
      window.location.replace("/");
    } catch {
      setMsg("Couldn't reach Keel. Nothing was deleted.");
    } finally {
      setBusy(false);
    }
  }

  return (
    <section className="danger" aria-labelledby="delete-title">
      <h2 id="delete-title">Delete everything</h2>
      {!compact && (
        <p>
          Keel revokes its Google access, deletes this profile, your queue, every message it read and your push subscriptions, and signs you
          out on every device. It keeps your email address and a daily count of model cost, with no content. This can't be undone.
        </p>
      )}
      <label htmlFor="delete-confirm" className="sr-only">
        Type delete everything to confirm
      </label>
      <input
        id="delete-confirm"
        placeholder='Type "delete everything"'
        autoComplete="off"
        value={typed}
        onChange={(e) => setTyped(e.target.value)}
      />
      <div className="actions" style={{ marginTop: 12 }}>
        <button type="button" className="btn btn-destructive" disabled={!ready || busy} onClick={() => void run()}>
          Delete everything
        </button>
      </div>
      {msg && (
        <p role="alert" style={{ marginTop: 8 }}>
          {msg}
        </p>
      )}
    </section>
  );
}
