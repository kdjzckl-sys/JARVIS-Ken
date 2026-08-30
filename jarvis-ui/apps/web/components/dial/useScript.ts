"use client";

/**
 * The call-script cache — ONE implementation, used by both dial surfaces.
 *
 * The desk console has had a prefetching script panel since it shipped; the
 * phone had no script at all. That was the single largest information gap
 * between the two screens: at the desk Kenneth opens with a written line, and on
 * the handset — the surface he actually calls from — he was improvising against
 * the same lead.
 *
 * Extracted rather than copied. The generation call has real subtleties (the
 * in-flight guard that stops a double-tap from firing two 2-8s generations, the
 * mixed text/JSON response handling from /api/lambo/script) and a second
 * hand-written copy of that on the phone would drift from this one.
 *
 * PREFETCH is the whole speed trick: generation is 2-8s, so the next lead's
 * script is fetched while the current call is still live. The desk prefetches
 * the next cursor position; the phone prefetches the next row in the list.
 */
import { useCallback, useRef, useState } from "react";
import { cockpitFetch } from "@/lib/cockpitFetch";
import type { CallTarget } from "@/lib/dialer";

export type ScriptState =
  | { status: "idle" }
  | { status: "loading" }
  | { status: "ready"; text: string }
  | { status: "error"; message: string };

export function useScripts() {
  const [scripts, setScripts] = useState<Record<string, ScriptState>>({});
  const inFlight = useRef<Set<string>>(new Set());

  const fetchScript = useCallback(async (lead: CallTarget | undefined) => {
    if (!lead) return;
    if (inFlight.current.has(lead.id)) return;
    setScripts((s) =>
      s[lead.id]?.status === "ready" ? s : { ...s, [lead.id]: { status: "loading" } },
    );
    inFlight.current.add(lead.id);
    try {
      const res = await cockpitFetch("/api/lambo/script", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ pipeline: "auctus", id: lead.id, channel: "call" }),
      });
      const text = await res.text();
      let out = text;
      try {
        const j = JSON.parse(text);
        if (j && j.ok === false) throw new Error(j.error || "script unavailable");
        if (typeof j === "string") out = j;
      } catch (parseErr) {
        if (!res.ok)
          throw parseErr instanceof Error && /script|NVIDIA/i.test(parseErr.message)
            ? parseErr
            : new Error(`script route returned ${res.status}`);
      }
      setScripts((s) => ({ ...s, [lead.id]: { status: "ready", text: out } }));
    } catch (e) {
      setScripts((s) => ({ ...s, [lead.id]: { status: "error", message: (e as Error).message } }));
    } finally {
      inFlight.current.delete(lead.id);
    }
  }, []);

  return { scripts, fetchScript };
}
