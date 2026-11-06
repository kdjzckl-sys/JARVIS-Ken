"use client";

import { useState } from "react";
import { Icon } from "./Icons";

// The console's way into the app's settings: Notifications (this device's pushes, the kinds, quiet
// hours) and Connections (Google, and what the grant can do). Install and push live on those
// screens; the service worker registers from the root layout (components/ServiceWorker.tsx).

export function DevicePanel({ devTools, onRunPass }: { devTools: boolean; onRunPass: () => Promise<void> }) {
  const [busy, setBusy] = useState(false);

  async function runPass() {
    setBusy(true);
    try {
      await onRunPass();
    } finally {
      setBusy(false);
    }
  }

  return (
    <section className="device" aria-labelledby="device-title">
      <h2 id="device-title">Pushes and connections</h2>
      <p>Choose which pushes reach this device and when, and see exactly what Keel&apos;s Google access can and can&apos;t do.</p>
      <div className="device-actions">
        <a className="btn btn-quiet" href="/settings">
          <Icon name="bell" size={18} />
          Notifications
        </a>
        <a className="btn btn-quiet" href="/connections">
          Connections
        </a>
        {devTools && (
          <button type="button" className="btn btn-quiet" onClick={() => void runPass()} disabled={busy}>
            <Icon name="play" size={18} />
            Run a worker pass now
          </button>
        )}
      </div>
    </section>
  );
}
