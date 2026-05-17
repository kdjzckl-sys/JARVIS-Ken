"use client";

import { useCallback, useEffect, useState } from "react";
import { Save, Eye, Pencil } from "lucide-react";
import { cn } from "@/lib/utils";

interface Props {
  path: string | null;
}

export function FileViewer({ path }: Props) {
  const [content, setContent] = useState<string>("");
  const [original, setOriginal] = useState<string>("");
  const [mtime, setMtime] = useState<string | null>(null);
  const [mode, setMode] = useState<"view" | "edit">("view");
  const [saving, setSaving] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (!path) {
      setContent("");
      setOriginal("");
      setMtime(null);
      setError(null);
      return;
    }
    setError(null);
    fetch(`/api/vault/file?path=${encodeURIComponent(path)}`, { cache: "no-store" })
      .then((r) => r.json())
      .then((data) => {
        if (!data.ok) {
          setError(data.error || "Load failed.");
          return;
        }
        setContent(data.content);
        setOriginal(data.content);
        setMtime(data.mtime);
        setMode("view");
      })
      .catch((err) => setError(String(err)));
  }, [path]);

  const save = useCallback(async () => {
    if (!path) return;
    setSaving(true);
    setError(null);
    try {
      const res = await fetch(`/api/vault/file?path=${encodeURIComponent(path)}`, {
        method: "PUT",
        headers: { "content-type": "application/json" },
        body: JSON.stringify({ content }),
      });
      const data = await res.json();
      if (!data.ok) {
        setError(data.error || "Save failed.");
      } else {
        setOriginal(content);
        setMtime(data.mtime);
      }
    } catch (err) {
      setError(String(err));
    } finally {
      setSaving(false);
    }
  }, [content, path]);

  const dirty = content !== original;

  if (!path) {
    return (
      <div className="grid h-full place-items-center text-[12px] text-[color:var(--fg-faint)]">
        Select a file on the left.
      </div>
    );
  }

  return (
    <div className="flex h-full flex-col">
      <div className="flex items-center justify-between border-b border-[color:var(--line)] px-3 py-2">
        <div className="flex items-center gap-3 text-[12px]">
          <span className="font-mono text-[color:var(--fg-muted)]">{path}</span>
          {mtime && (
            <span className="text-[11px] text-[color:var(--fg-faint)]">
              {new Date(mtime).toLocaleString()}
            </span>
          )}
          {dirty && <span className="text-[11px] text-[color:var(--accent)]">• modified</span>}
        </div>
        <div className="flex items-center gap-2">
          <button
            onClick={() => setMode(mode === "view" ? "edit" : "view")}
            className="flex h-7 items-center gap-1 rounded border border-[color:var(--line)] px-2 text-[11px] hover:bg-[color:var(--bg-3)]"
            title={mode === "view" ? "Edit" : "Preview"}
          >
            {mode === "view" ? <Pencil size={12} /> : <Eye size={12} />}
            {mode === "view" ? "Edit" : "Preview"}
          </button>
          <button
            disabled={!dirty || saving}
            onClick={save}
            className={cn(
              "flex h-7 items-center gap-1 rounded border border-[color:var(--line)] px-2 text-[11px]",
              dirty
                ? "bg-[color:var(--accent-soft)] text-[color:var(--accent)] hover:brightness-110"
                : "text-[color:var(--fg-faint)] opacity-60",
            )}
          >
            <Save size={12} />
            {saving ? "Saving…" : "Save"}
          </button>
        </div>
      </div>

      {error && (
        <div className="border-b border-[color:var(--bad)]/40 bg-[color:var(--bad)]/10 px-3 py-1.5 text-[11px] text-[color:var(--bad)]">
          {error}
        </div>
      )}

      <div className="flex-1 overflow-auto">
        {mode === "edit" ? (
          <textarea
            value={content}
            onChange={(e) => setContent(e.target.value)}
            spellCheck={false}
            className="h-full w-full resize-none border-0 bg-transparent p-3 font-mono text-[12.5px] outline-none"
          />
        ) : (
          <pre className="whitespace-pre-wrap p-3 font-mono text-[12.5px] text-[color:var(--fg)]">
            {content || <span className="text-[color:var(--fg-faint)]">(empty)</span>}
          </pre>
        )}
      </div>
    </div>
  );
}
