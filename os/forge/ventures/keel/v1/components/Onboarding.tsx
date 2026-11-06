"use client";

import { useState } from "react";
import { DeleteEverything } from "./DeleteEverything";
import type { GrantView } from "@/lib/types";
import { PermissionsPanel } from "./Permissions";
import { TopBar } from "./TopBar";

// After Google sign-in, before Keel reads anything: exactly what it reads, that it never sends, and
// how to delete everything. Then the first pass, then "What Keel knows about you", then the queue.

export function Onboarding({ email, grant, sentByKeel }: { email: string | null; grant: GrantView | null; sentByKeel: number }) {
  const [busy, setBusy] = useState(false);
  const [msg, setMsg] = useState<string | null>(null);

  async function start() {
    setBusy(true);
    setMsg(null);
    try {
      const res = await fetch("/api/onboarding/start", { method: "POST", headers: { "content-type": "application/json" }, body: "{}" });
      const r = (await res.json()) as { ok: boolean; message?: string; code?: string };
      if (r.ok || r.code === "already_onboarded") return window.location.assign("/profile?welcome=1");
      setMsg(r.message ?? "Keel couldn't read your mail just now. Nothing was sent. Try again in a minute.");
    } catch {
      setMsg("Couldn't reach Keel. Check your connection and try again.");
    } finally {
      setBusy(false);
    }
  }

  return (
    <div className="app">
      <TopBar />
      <main className="wrap tide">
        <section className="doc" aria-labelledby="onb-title">
          <h1 id="onb-title">Before Keel reads anything</h1>
          <p className="lede">
            You connected {email ?? "your Google account"}. Keel can read your mail and calendar. It can&apos;t send, forward or delete
            anything. Start the first read, and in about a minute you&apos;ll see what&apos;s waiting on you.
          </p>

          <h2>What Keel reads</h2>
          <ul>
            <li>New mail in your inbox, every 15 minutes. It reads the headers of each message first and opens a message only if a person may be waiting on you. Newsletters, promotions and automated mail stay unopened.</li>
            <li>Mail you sent in the last 14 days, to find threads nobody has answered and to learn how you write.</li>
            <li>Your main calendar, for the next two days.</li>
            <li>Never attachments, and never anything from anyone else's account.</li>
          </ul>

          <h2>What Keel can and can&apos;t do</h2>
          {grant ? (
            <>
              <p>
                {grant.canSend || grant.excess
                  ? "The access Google gave Keel is more than read-only. Keel refuses access like this, so disconnect it before you start."
                  : "This is the access Google actually gave Keel. It can read; it can't send, forward, label or delete. When you approve a draft, it opens in Gmail and you press send there."}
              </p>
              <PermissionsPanel grant={grant} sentByKeel={sentByKeel} id="onb-perm" title="Permissions on your account" />
            </>
          ) : (
            <p>Keel couldn&apos;t read the permissions on your Google connection. Reconnect Google before you start.</p>
          )}

          <h2>What Keel keeps</h2>
          <p>
            Short facts about you, which you can see, change and delete on the next screen: the people who matter to you, what your mail is about,
            how you write, and your standing meetings. Message text is deleted once Keel has drafted from it, and within 24 hours either way.
            Drafting runs on Anthropic's Claude.
          </p>

          <div className="actions" style={{ marginTop: 24 }}>
            <button type="button" className="btn btn-approve" disabled={busy || !grant || grant.canSend || grant.excess} onClick={() => void start()}>
              {busy ? "Reading your mail and calendar" : "Start the first read"}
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
