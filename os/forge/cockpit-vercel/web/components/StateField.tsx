"use client";

// The aspect: one giant line on a full-bleed field. Recomputed every 30 s on
// the client from the heartbeat's own timestamp, so a cached page can never
// hide that the box went quiet.

import { useEffect, useState } from "react";
import { age, hm, signal, when } from "@/lib/derive";

type Props = {
  initialNow: number;
  hbIso: string | null;
  exportOk: boolean | null;
  snapIso: string | null;
  refusal: string | null; // finished sentence fragment from the server label map
};

export default function StateField({ initialNow, hbIso, exportOk, snapIso, refusal }: Props) {
  const [now, setNow] = useState(initialNow);
  useEffect(() => {
    setNow(Date.now());
    const id = setInterval(() => setNow(Date.now()), 30_000);
    return () => clearInterval(id);
  }, []);

  const s = signal(now, hbIso, exportOk, snapIso);
  const line =
    s.kind === "moving" ? "Moving"
    : s.kind === "quiet" ? `Quiet since ${hm(s.sinceIso!)}`
    : s.kind === "down" ? `Down since ${hm(s.sinceIso!)}`
    : s.kind === "holding" ? (s.sinceIso ? `Holding since ${hm(s.sinceIso)}` : "Holding")
    : s.kind === "clock" ? "Clock error"
    : "No signal";

  let note: string | null = null;
  if (s.kind === "down") note = snapIso ? `Box down. Last-known state from ${when(snapIso, now)}. Nothing below is live.` : "Box down. Nothing below is live.";
  else if (s.kind === "quiet") note = "No heartbeat for over 15 minutes. What follows may be behind.";
  else if (s.kind === "holding") note = `The box is up, but ${refusal ?? "the exporter refused"}. Below is the last good export.`;
  else if (s.kind === "clock") note = "The newest record is dated in the future, so it is not trusted.";
  else if (s.kind === "nosignal") note = "The box has never reported in.";

  return (
    <header className={`aspect-${s.level} px-4 pb-6 pt-[max(1.25rem,env(safe-area-inset-top))]`} role="status" aria-live="polite">
      <div className="mx-auto max-w-xl">
        <h1 className="display text-[4.25rem] font-extrabold leading-[0.9] tracking-[-0.01em] sm:text-[5.5rem]">{line}</h1>
        {note && <p className="mt-3 max-w-[34ch] text-[1.0625rem] leading-snug">{note}</p>}
        <dl className="mt-4 flex flex-wrap gap-x-6 gap-y-1 text-[0.9375rem] opacity-90">
          <div className="flex gap-1.5">
            <dt>Snapshot</dt>
            <dd className="font-bold">{snapIso ? `${age(snapIso, now)} old` : "none valid"}</dd>
          </div>
          <div className="flex gap-1.5">
            <dt>Heartbeat</dt>
            <dd className="font-bold">{hbIso ? (age(hbIso, now) === "just now" ? "just now" : `${age(hbIso, now)} ago`) : "never"}</dd>
          </div>
        </dl>
      </div>
    </header>
  );
}
