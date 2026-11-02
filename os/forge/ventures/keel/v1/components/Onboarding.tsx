"use client";

import { useState } from "react";
import { DeleteEverything } from "./DeleteEverything";
import { Mark } from "./Icons";

// After Google sign-in, before Keel reads anything: exactly what it reads, that it never sends, and
// how to delete everything. Then the first pass, then "What Keel knows about you", then the queue.

export function Onboarding({ email }: { email: string | null }) {
  const [busy, setBusy] = useState(false);
  const [msg, setMsg] = useState<string | null>(null);

  async function start() {
    setBusy(true);
    setMsg(null);
    try {
      const res = await fetch("/api/onboarding/start", { method: "POST", headers: { "content-type": "application/json" }, body: "{}" });
      const r = (await res.json()) as { ok: boolean; message?: string; code?: string };
      if (r.ok || r.code === "already_onboarded") return window.location.assign("/profile?welcome=1");
      setMsg(r.message ?? "Keel couldn't read your mail just now. Try again in a minute.");
    } catch {
      setMsg("Couldn't reach Keel. Check your connection and try again.");
    } finally {
      setBusy(false);
    }
  }

  return (
    <div className="app">
      <header className="topbar">
        <div className="brand">
          <Mark size={26} />
          <span className="wordmark">Keel</span>
        </div>
      </header>
      <main className="wrap">
        <section className="doc" aria-labelledby="onb-title">
          <h1 id="onb-title">Before Keel reads anything</h1>
          <p className="lede">You connected {email ?? "your Google account"}. Here is exactly what happens next.</p>

          <h2>What Keel reads</h2>
          <ul>
            <li>New mail in your inbox, every 15 minutes. It reads the headers of each message first and opens a message only if a person may be waiting on you. Newsletters, promotions and automated mail stay unopened.</li>
            <li>Mail you sent in the last 14 days, to find threads nobody has answered and to learn how you write.</li>
            <li>Your main calendar, for the next two days.</li>
            <li>Never attachments, and never anything from anyone else's account.</li>
          </ul>

          <h2>What Keel never does</h2>
          <p>
            <strong>Keel never sends anything.</strong> Google gave it read-only access, so it can't send, delete, label or move a single message
            or event. When you approve a draft, it opens in Gmail and you press send there.
          </p>

          <h2>What Keel keeps</h2>
          <p>
            Short facts about you, which you can see, change and delete on the next screen: the people who matter to you, what your mail is about,
            how you write, and your standing meetings. Message text is deleted once Keel has drafted from it, and within 24 hours either way.
            Drafting runs on Anthropic's Claude.
          </p>

          <div className="actions" style={{ marginTop: 24 }}>
            <button type="button" className="btn btn-approve" disabled={busy} onClick={() => void start()}>
              {busy ? "Reading your mail and calendar" : "Start: read my mail and calendar"}
            </button>
          </div>
          {msg && (
            <p className="note" role="alert" style={{ marginTop: 10 }}>
              {msg}
            </p>
          )}
          <p style={{ marginTop: 16 }}>
            <a className="inline-link" href="/privacy">
              Read the full privacy statement
            </a>
          </p>
        </section>
        <DeleteEverything compact />
      </main>
    </div>
  );
}
