"use client";

import { useCallback, useEffect, useState } from "react";
import type { AccountView, ProfileFactView, ProfileKind } from "@/lib/types";
import { DeleteEverything } from "./DeleteEverything";
import { Mark } from "./Icons";

// What Keel knows about you: every derived fact, where it came from, and a way to fix or remove
// it. Plain text only (React escapes it); nothing here is ever rendered as HTML.

const GROUPS: Array<{ kind: ProfileKind; title: string; why: string }> = [
  { kind: "person", title: "People who matter to you", why: "From who you write to and who writes to you most. How they relate is Keel's guess from subject lines." },
  { kind: "role", title: "What your mail is about", why: "Areas Keel saw in your subject lines. They shape which drafts it raises." },
  { kind: "style", title: "How you write", why: "From your own sent mail only. Drafts use your greeting, sign-off and length." },
  { kind: "commitment", title: "Standing commitments", why: "Recurring events you organize or accepted." },
];

const STYLE_LABEL: Record<string, string> = { greeting: "Greeting", signoff: "Sign-off", length: "Typical length", formality: "Tone" };

function str(v: unknown): string {
  return typeof v === "string" ? v : "";
}

function describe(f: ProfileFactView): { title: string; sub: string | null } {
  const v = f.value;
  if (f.kind === "person") {
    const n = typeof v.interactions === "number" ? v.interactions : 0;
    return {
      title: str(v.name) ? `${str(v.address)} (${str(v.name)})` : str(v.address),
      sub: [str(v.relation) || null, `${n} message${n === 1 ? "" : "s"} between you`].filter(Boolean).join(", "),
    };
  }
  if (f.kind === "role") return { title: str(v.label), sub: null };
  if (f.kind === "style") return { title: `${STYLE_LABEL[f.key] ?? f.key}: ${str(v.text)}`, sub: null };
  return { title: str(v.title), sub: str(v.when) || null };
}

function sourceLine(f: ProfileFactView): string {
  const from = f.sourceKind === "gcal" ? "your calendar" : f.sourceKind === "fixture" ? "the test inbox" : "your mail";
  const n = f.sourceIds.length;
  const when = new Intl.DateTimeFormat(undefined, { month: "short", day: "numeric" }).format(new Date(f.observedAt));
  return `${f.userEdited ? "Edited by you. " : ""}Learned from ${n} ${n === 1 ? "item" : "items"} in ${from}, ${when}.`;
}

/** The editable fields per kind, matching the server's strict schemas. */
function fieldsOf(f: ProfileFactView): Array<{ key: string; label: string; multiline?: boolean; nullable?: boolean }> {
  if (f.kind === "person")
    return [
      { key: "name", label: "Name", nullable: true },
      { key: "relation", label: "How they relate to you", nullable: true },
    ];
  if (f.kind === "role") return [{ key: "label", label: "Area" }];
  if (f.kind === "style") return [{ key: "text", label: STYLE_LABEL[f.key] ?? "Text", multiline: f.key === "signoff" }];
  return [
    { key: "title", label: "Title" },
    { key: "when", label: "When" },
  ];
}

function FactRow({ f, onChanged }: { f: ProfileFactView; onChanged: () => Promise<void> }) {
  const [editing, setEditing] = useState(false);
  const [busy, setBusy] = useState(false);
  const [msg, setMsg] = useState<string | null>(null);
  const [draft, setDraft] = useState<Record<string, string>>({});
  const d = describe(f);

  async function save() {
    setBusy(true);
    const body: Record<string, string | null> = {};
    for (const fl of fieldsOf(f)) {
      const v = (draft[fl.key] ?? str(f.value[fl.key])).trim();
      body[fl.key] = v === "" && fl.nullable ? null : v;
    }
    try {
      const res = await fetch(`/api/profile/${encodeURIComponent(f.id)}`, {
        method: "PATCH",
        headers: { "content-type": "application/json" },
        body: JSON.stringify(body),
      });
      const r = (await res.json()) as { ok: boolean; message?: string };
      if (!r.ok) return setMsg(r.message ?? "Couldn't save that.");
      setEditing(false);
      await onChanged();
    } catch {
      setMsg("Couldn't reach Keel.");
    } finally {
      setBusy(false);
    }
  }

  async function remove() {
    setBusy(true);
    try {
      const res = await fetch(`/api/profile/${encodeURIComponent(f.id)}`, { method: "DELETE", headers: { "content-type": "application/json" }, body: "{}" });
      if (!res.ok) setMsg("Couldn't delete that.");
      await onChanged();
    } catch {
      setMsg("Couldn't reach Keel.");
    } finally {
      setBusy(false);
    }
  }

  return (
    <li className="fact">
      <div className="fact-main">
        <p className="fact-title">{d.title}</p>
        {d.sub && <p className="fact-sub">{d.sub}</p>}
        <p className="fact-src">{sourceLine(f)}</p>
        {msg && (
          <p className="fact-src" role="alert">
            {msg}
          </p>
        )}
      </div>
      <div className="fact-actions">
        <button type="button" className="btn btn-quiet" disabled={busy} onClick={() => setEditing((e) => !e)} aria-expanded={editing}>
          {editing ? "Cancel" : "Edit"}
        </button>
        <button type="button" className="btn btn-danger" disabled={busy} onClick={() => void remove()} aria-label={`Delete: ${d.title}`}>
          Delete
        </button>
      </div>
      {editing && (
        <form
          className="fact-edit"
          onSubmit={(e) => {
            e.preventDefault();
            void save();
          }}
        >
          {fieldsOf(f).map((fl) => {
            const id = `${f.id}-${fl.key}`;
            const value = draft[fl.key] ?? str(f.value[fl.key]);
            const set = (v: string) => setDraft((p) => ({ ...p, [fl.key]: v }));
            return (
              <div key={fl.key}>
                <label htmlFor={id}>{fl.label}</label>
                {fl.multiline ? (
                  <textarea id={id} rows={3} maxLength={200} value={value} onChange={(e) => set(e.target.value)} />
                ) : (
                  <input id={id} maxLength={fl.key === "label" ? 40 : 120} value={value} onChange={(e) => set(e.target.value)} />
                )}
              </div>
            );
          })}
          <div className="actions">
            <button type="submit" className="btn btn-approve" disabled={busy}>
              Save
            </button>
          </div>
        </form>
      )}
    </li>
  );
}

export function Profile({ account, welcome }: { account: AccountView; welcome: boolean }) {
  const [facts, setFacts] = useState<ProfileFactView[] | null>(null);
  const [error, setError] = useState<string | null>(null);

  const load = useCallback(async () => {
    try {
      const res = await fetch("/api/profile", { cache: "no-store" });
      if (res.status === 401) return window.location.replace("/");
      const r = (await res.json()) as { facts: ProfileFactView[] };
      setFacts(r.facts);
      setError(null);
    } catch {
      setError("Couldn't load your profile. Check your connection and reload.");
    }
  }, []);

  useEffect(() => {
    void load();
  }, [load]);

  return (
    <div className="app">
      <header className="topbar">
        <a className="brand" href="/" aria-label="Back to your queue">
          <Mark size={26} />
          <span className="wordmark">Keel</span>
        </a>
      </header>
      <main className="wrap">
        <section className="doc" aria-labelledby="profile-title">
          <h1 id="profile-title">What Keel knows about you</h1>
          <p className="lede">
            Everything here comes from {account.googleEmail ?? "the account you connected"} and nothing else: no other sources, nobody else's data.
            Keel keeps these short facts, never your messages. Change anything that's wrong, or delete it and Keel won't learn it again.
          </p>
          {welcome && (
            <div className="actions" style={{ marginTop: 18 }}>
              <a className="btn btn-approve" href="/">
                Go to my queue
              </a>
            </div>
          )}
        </section>

        {error && (
          <p className="banner banner-warn" role="alert">
            <span>{error}</span>
          </p>
        )}
        {facts === null && !error && <p className="lede">Loading what Keel has learned.</p>}
        {facts &&
          GROUPS.map((g) => {
            const list = facts.filter((f) => f.kind === g.kind);
            return (
              <section key={g.kind} className="facts-group" aria-labelledby={`g-${g.kind}`}>
                <h2 id={`g-${g.kind}`}>{g.title}</h2>
                <p className="why-note">{g.why}</p>
                {list.length ? (
                  <ul className="fact-list">
                    {list.map((f) => (
                      <FactRow key={f.id} f={f} onChanged={load} />
                    ))}
                  </ul>
                ) : (
                  <p className="why-note">Nothing yet. Keel refreshes this once a day from your new mail and calendar.</p>
                )}
              </section>
            );
          })}

        <DeleteEverything />
      </main>
    </div>
  );
}
