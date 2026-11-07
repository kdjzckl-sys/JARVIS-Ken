"use client";

import { useCallback, useEffect, useState } from "react";
import {
  type PushSupport,
  b64urlToBytes,
  installEvent,
  isIos,
  isStandalone,
  onInstallChange,
  promptInstall,
  pushSupport,
  subscriptionKeyMatches,
} from "@/lib/client/device";
import type { DeviceView } from "@/lib/push/devices";
import type { NotificationPrefs, SwitchableKind } from "@/lib/push/notify";
import { ShareGlyph } from "./InstallPrompt";
import { Icon } from "./Icons";

// Notifications: this device's push subscription (on, off, test), which kinds Keel may push, and
// quiet hours. The subscription is per device; the switches and quiet hours are per account.

type DeviceState = "checking" | "dev" | "unconfigured" | "denied" | "off" | "on" | PushSupport;

const KINDS: Array<{ kind: SwitchableKind; label: string; when: string }> = [
  { kind: "decisions", label: "Decisions drafted", when: "After a read that drafted something: how many, never what." },
  { kind: "morning_brief", label: "Morning brief", when: "Once, between 7 and noon, if anything is waiting on you." },
  { kind: "awaiting_reply", label: "Follow-ups waiting", when: "Once, between 4 and 8 pm, if a thread you sent still has no reply." },
  { kind: "weekly_receipt", label: "Weekly receipt", when: "Sunday evening: drafts, opened in Gmail, held, killed, and sent by Keel: 0." },
];

const PROD = process.env.NODE_ENV === "production";

function toTime(min: number | null, fallback: string): string {
  if (min === null) return fallback;
  return `${String(Math.floor(min / 60)).padStart(2, "0")}:${String(min % 60).padStart(2, "0")}`;
}

function toMin(t: string): number | null {
  const m = /^(\d{2}):(\d{2})$/.exec(t);
  if (!m) return null;
  const v = Number(m[1]) * 60 + Number(m[2]);
  return v >= 0 && v < 1440 ? v : null;
}

async function send(url: string, method: string, body: unknown): Promise<Response> {
  return fetch(url, { method, headers: { "content-type": "application/json" }, body: JSON.stringify(body) });
}

/** The same tag lib/push/devices.ts endpointTag() stores: sha256(endpoint), base64url, 16 characters. */
async function endpointTag(endpoint: string): Promise<string | null> {
  try {
    const d = new Uint8Array(await crypto.subtle.digest("SHA-256", new TextEncoder().encode(endpoint)));
    let bin = "";
    for (const b of d) bin += String.fromCharCode(b);
    return btoa(bin).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "").slice(0, 16);
  } catch {
    return null;
  }
}

function fmtDate(iso: string, timeZone: string): string {
  return new Intl.DateTimeFormat("en-US", { month: "short", day: "numeric", year: "numeric", timeZone }).format(new Date(iso));
}

export function NotificationSettings({
  vapidPublicKey,
  initialPrefs,
  timeZone,
  initialDevices = [],
}: {
  vapidPublicKey: string | null;
  initialPrefs: NotificationPrefs;
  timeZone: string;
  initialDevices?: DeviceView[];
}) {
  const [devices, setDevices] = useState<DeviceView[]>(initialDevices);
  const [thisTag, setThisTag] = useState<string | null>(null);
  const [devNote, setDevNote] = useState("");
  const [removing, setRemoving] = useState<string | null>(null);
  const [confirmAll, setConfirmAll] = useState(false);
  const [leaving, setLeaving] = useState(false);
  const [device, setDevice] = useState<DeviceState>("checking");
  const [note, setNote] = useState("");
  const [busy, setBusy] = useState(false);
  const [prefs, setPrefs] = useState<NotificationPrefs>(initialPrefs);
  const [quietOn, setQuietOn] = useState(initialPrefs.quiet_start_min !== null);
  const [quietFrom, setQuietFrom] = useState(toTime(initialPrefs.quiet_start_min, "22:00"));
  const [quietTo, setQuietTo] = useState(toTime(initialPrefs.quiet_end_min, "07:00"));
  const [saveNote, setSaveNote] = useState("");
  const [canInstall, setCanInstall] = useState(false);
  const [installed, setInstalled] = useState(false);
  const [ios, setIos] = useState(false);

  const reloadDevices = useCallback(async () => {
    try {
      const res = await fetch("/api/push/devices", { cache: "no-store", headers: { accept: "application/json" } });
      const body = (await res.json()) as { ok?: boolean; devices?: DeviceView[] };
      if (body.ok && Array.isArray(body.devices)) setDevices(body.devices);
    } catch {
      /* the list on screen stays as it was */
    }
  }, []);

  const refresh = useCallback(async () => {
    setInstalled(isStandalone());
    setIos(isIos());
    setCanInstall(!!installEvent());
    if (!PROD) return setDevice("dev");
    const support = pushSupport();
    if (support !== "supported") return setDevice(support);
    if (!vapidPublicKey) return setDevice("unconfigured");
    if (Notification.permission === "denied") return setDevice("denied");
    const reg = await navigator.serviceWorker.ready;
    const sub = await reg.pushManager.getSubscription();
    setThisTag(sub ? await endpointTag(sub.endpoint) : null);
    if (sub && subscriptionKeyMatches(sub.options.applicationServerKey, vapidPublicKey) === "mismatch") {
      // Made under an older VAPID key (ultron D-3): every push to it is refused. Re-posting it would
      // reset its failure count forever, so drop it here and on the server, and say so.
      await send("/api/push/subscribe", "DELETE", { endpoint: sub.endpoint }).catch(() => null);
      await sub.unsubscribe().catch(() => false);
      setDevice("off");
      setNote("Keel's push key changed, so pushes stopped reaching this device. Turn them on again.");
    } else if (sub) {
      // Re-register what the browser holds: an idempotent upsert that also heals a subscription the
      // server dropped (an expiry, a 410) or one the browser rotated.
      const res = await send("/api/push/subscribe", "POST", sub.toJSON()).catch(() => null);
      setDevice(res?.ok ? "on" : "off");
    } else setDevice("off");
  }, [vapidPublicKey]);

  useEffect(() => {
    void refresh();
    return onInstallChange(() => setCanInstall(!!installEvent()));
  }, [refresh]);

  async function turnOn() {
    if (!vapidPublicKey) return;
    setBusy(true);
    setNote("");
    try {
      // iOS only shows the permission prompt from a tap: this handler is that tap.
      const permission = await Notification.requestPermission();
      if (permission !== "granted") {
        setDevice(permission === "denied" ? "denied" : "off");
        return;
      }
      const reg = await navigator.serviceWorker.ready;
      const sub = await reg.pushManager.subscribe({ userVisibleOnly: true, applicationServerKey: b64urlToBytes(vapidPublicKey) });
      const res = await send("/api/push/subscribe", "POST", sub.toJSON());
      if (!res.ok) {
        await sub.unsubscribe();
        // 409: the account is at its device cap (ultron D-2); the server says which way out.
        const body = (await res.json().catch(() => ({}))) as { code?: string; message?: string };
        setNote(
          body.code === "too_many_devices" && body.message
            ? body.message
            : "Keel didn't accept this device's push subscription. Pushes stay off here.",
        );
        return;
      }
      setDevice("on");
      setNote("Pushes are on for this device.");
      setThisTag(await endpointTag(sub.endpoint));
      void reloadDevices();
    } catch {
      setNote("This browser refused to turn pushes on. Pushes stay off here.");
    } finally {
      setBusy(false);
    }
  }

  async function turnOff() {
    setBusy(true);
    try {
      const reg = await navigator.serviceWorker.ready;
      const sub = await reg.pushManager.getSubscription();
      if (sub) {
        await send("/api/push/subscribe", "DELETE", { endpoint: sub.endpoint });
        await sub.unsubscribe();
      }
      setDevice("off");
      setNote("Pushes are off for this device.");
      setThisTag(null);
      void reloadDevices();
    } catch {
      setNote("Couldn't reach Keel. Pushes may still be on here; try again.");
    } finally {
      setBusy(false);
    }
  }

  /** Stop pushing to one device. For this device, also drop the browser's own subscription. */
  async function removeDev(d: DeviceView) {
    setRemoving(d.id);
    setDevNote("");
    try {
      const res = await fetch(`/api/push/devices/${encodeURIComponent(d.id)}`, { method: "DELETE", headers: { "content-type": "application/json" } });
      const body = (await res.json().catch(() => ({}))) as { ok?: boolean; message?: string };
      const here = d.tag === thisTag;
      if (here) {
        const reg = await navigator.serviceWorker?.ready;
        const sub = await reg?.pushManager?.getSubscription();
        await sub?.unsubscribe().catch(() => false);
        setThisTag(null);
        setDevice("off");
        setNote("Pushes are off for this device.");
      }
      // This device dropped its own subscription, so it can't re-register; another one can (ultron P3-2).
      setDevNote(
        res.ok && here ? "Removed. Pushes are off for this device." : (body.message ?? (res.ok ? "Removed." : "That device wasn't removed. Try again.")),
      );
      await reloadDevices();
    } catch {
      setDevNote("Couldn't reach Keel. That device still gets pushes; try again.");
    } finally {
      setRemoving(null);
    }
  }

  /**
   * Sign out everywhere (ultron P3-2): this device's pushes go first, while its session still works,
   * exactly as Sign out does; then every session on the account ends and this page leaves.
   */
  async function signOutEverywhere() {
    setLeaving(true);
    setDevNote("");
    let pushOff = false;
    try {
      try {
        const reg = await navigator.serviceWorker?.getRegistration();
        const sub = await reg?.pushManager?.getSubscription();
        if (sub) {
          const r = await send("/api/push/subscribe", "DELETE", { endpoint: sub.endpoint });
          await r.text().catch(() => "");
          await sub.unsubscribe();
          pushOff = true;
        }
      } catch {
        /* push is optional */
      }
      const res = await send("/api/auth/signout-all", "POST", { confirm: "everywhere" });
      const body = (await res.json().catch(() => ({}))) as { ok?: boolean; message?: string };
      if (!res.ok || !body.ok) {
        setDevNote(`${body.message ?? "Nothing was signed out."}${pushOff ? " Pushes are off for this device." : ""} Try again.`);
        return;
      }
      try {
        const keys = await caches.keys();
        await Promise.all(keys.filter((k) => k.startsWith("keel-")).map((k) => caches.delete(k)));
      } catch {
        /* no Cache Storage here */
      }
      window.location.replace("/");
    } catch {
      setDevNote(`Couldn't reach Keel. Nothing was signed out.${pushOff ? " Pushes are off for this device." : ""} Try again.`);
    } finally {
      setLeaving(false);
    }
  }

  async function testPush() {
    setBusy(true);
    try {
      const res = await send("/api/push/test", "POST", {});
      const body = (await res.json()) as { message?: string };
      setNote(body.message ?? (res.ok ? "Test push sent." : "The test push didn't go out."));
    } catch {
      setNote("Couldn't reach Keel. No test push went out.");
    } finally {
      setBusy(false);
    }
  }

  async function save(next: NotificationPrefs) {
    setSaveNote("Saving.");
    try {
      const res = await send("/api/notifications/prefs", "PUT", next);
      const body = (await res.json()) as { ok: boolean; prefs?: NotificationPrefs; message?: string };
      if (!body.ok || !body.prefs) {
        setSaveNote(body.message ?? "Not saved. Try again.");
        return;
      }
      setPrefs(body.prefs);
      setSaveNote("Saved.");
    } catch {
      setSaveNote("Couldn't reach Keel. Not saved.");
    }
  }

  function toggle(kind: SwitchableKind, on: boolean) {
    const next = { ...prefs, [kind]: on };
    setPrefs(next);
    void save(next);
  }

  function saveQuiet(on: boolean, from: string, to: string) {
    const s = on ? toMin(from) : null;
    const e = on ? toMin(to) : null;
    if (on && (s === null || e === null)) return setSaveNote("Pick both times.");
    if (on && s === e) return setSaveNote("Quiet hours can't start and end at the same time.");
    void save({ ...prefs, quiet_start_min: s, quiet_end_min: e });
  }

  let line: string;
  switch (device) {
    case "checking":
      line = "Checking this device.";
      break;
    case "dev":
      line = "Pushes and the offline shell need the production build (npm run build, then npm start). This is the dev server.";
      break;
    case "ios-needs-install":
      line = "On iPhone and iPad, pushes only reach Keel once it's on your home screen (iOS 16.4 or later). Add it below, open it from the home screen, then turn pushes on there.";
      break;
    case "ios-too-old":
      line = "This iPhone or iPad runs iOS older than 16.4, which can't receive web pushes. Update iOS to get them. Keel still works here without pushes.";
      break;
    case "unsupported":
      line = "This browser can't receive Keel's pushes. Use Safari on iOS 16.4+ (from the home screen), or Chrome, Edge or Firefox.";
      break;
    case "unconfigured":
      line = "Pushes aren't set up on this server yet (no VAPID key), so none can be sent.";
      break;
    case "denied":
      line = "Notifications for Keel are blocked in this device's settings. Allow them there, then come back.";
      break;
    case "on":
      line = "Pushes are on for this device. A push carries a count, never a name, subject or text from your mail.";
      break;
    default:
      line = "Pushes are off for this device. A push carries a count, never a name, subject or text from your mail.";
  }

  return (
    <>
      <section className="set-block" aria-labelledby="dev-title">
        <h2 id="dev-title" className="set-title">
          This device
        </h2>
        <p className="set-line">{line}</p>
        <div className="set-actions">
          {device === "off" && (
            <button type="button" className="btn btn-approve" onClick={() => void turnOn()} disabled={busy}>
              <Icon name="bell" size={18} />
              Turn on pushes
            </button>
          )}
          {device === "on" && (
            <>
              <button type="button" className="btn btn-quiet" onClick={() => void testPush()} disabled={busy}>
                <Icon name="bell" size={18} />
                Send a test push
              </button>
              <button type="button" className="btn btn-quiet" onClick={() => void turnOff()} disabled={busy}>
                Turn off pushes
              </button>
            </>
          )}
        </div>
        <p className="set-note" aria-live="polite">
          {note}
        </p>

        {!installed && (canInstall || ios) && (
          <div className="set-install">
            <h3 className="set-subtitle">Put Keel on your home screen</h3>
            {canInstall ? (
              <button
                type="button"
                className="btn btn-quiet"
                onClick={async () => {
                  const ok = await promptInstall().catch(() => false);
                  if (ok) setInstalled(true);
                }}
              >
                <Icon name="download" size={18} />
                Install Keel
              </button>
            ) : (
              <ol className="install-steps">
                <li>
                  In Safari, tap <strong>Share</strong> <ShareGlyph />.
                </li>
                <li>
                  Tap <strong>Add to Home Screen</strong>.
                </li>
                <li>Open Keel from the home screen and turn pushes on there.</li>
              </ol>
            )}
          </div>
        )}
        {installed && <p className="set-note">Keel is installed on this device.</p>}
      </section>

      <section className="set-block" aria-labelledby="devices-title">
        <h2 id="devices-title" className="set-title">
          Devices
        </h2>
        <p className="set-line">
          {devices.length === 0
            ? "No device gets Keel's pushes yet. Turn pushes on from each phone or computer you want them on."
            : `Keel pushes to ${devices.length === 1 ? "one device" : `${devices.length} devices`} on this account. Removing one stops its pushes until that device opens Settings again, signed in.`}
        </p>
        {devices.length > 0 && (
          <ul className="dev-list">
            {devices.map((d) => (
              <li key={d.id} className="dev-row">
                <span className="dev-main">
                  <span className="dev-label">
                    {d.label}
                    {d.tag === thisTag && <span className="dev-this">This device</span>}
                  </span>
                  <span className="dev-when" style={{ display: "block" }}>
                    Added {fmtDate(d.addedAt, timeZone)}. {d.lastUsedAt ? `Last push ${fmtDate(d.lastUsedAt, timeZone)}.` : "No push has reached it yet."}
                  </span>
                </span>
                <button
                  type="button"
                  className="btn btn-quiet"
                  onClick={() => void removeDev(d)}
                  disabled={removing !== null}
                  aria-label={`Remove ${d.label}, added ${fmtDate(d.addedAt, timeZone)}`}
                >
                  Remove
                </button>
              </li>
            ))}
          </ul>
        )}
        <p className="set-note" aria-live="polite">
          {devNote}
        </p>
        <div className="set-signout">
          <h3 className="set-subtitle">Sign out everywhere</h3>
          <p className="set-line">
            Lost a phone? Remove it above, then sign out everywhere. Signing out alone doesn&apos;t stop a device&apos;s pushes (counts, never
            content); removing it does.
          </p>
          {!confirmAll ? (
            <div className="set-actions">
              <button type="button" className="btn btn-danger" onClick={() => setConfirmAll(true)} disabled={leaving}>
                Sign out everywhere
              </button>
            </div>
          ) : (
            <div className="conn-confirm" role="alertdialog" aria-labelledby="out-all-title" aria-describedby="out-all-body">
              <p id="out-all-title" className="set-subtitle">
                Sign out on every device?
              </p>
              <p id="out-all-body" className="set-line">
                Every sign-in on this account ends now, this one included, and each device has to sign in again. A device you removed above
                can&apos;t turn its pushes back on until someone signs in on it. Your queue, drafts and profile stay.
              </p>
              <div className="set-actions">
                <button type="button" className="btn btn-quiet" onClick={() => setConfirmAll(false)} autoFocus disabled={leaving}>
                  Stay signed in
                </button>
                <button type="button" className="btn btn-destructive" onClick={() => void signOutEverywhere()} disabled={leaving}>
                  Sign out everywhere
                </button>
              </div>
            </div>
          )}
        </div>
      </section>

      <section className="set-block" aria-labelledby="kinds-title">
        <h2 id="kinds-title" className="set-title">
          What Keel pushes
        </h2>
        <p className="set-line">For every device you turned pushes on. Times are {timeZone.replace(/_/g, " ")}.</p>
        <ul className="set-list">
          {KINDS.map((k) => (
            <li key={k.kind}>
              <label className="switch-row">
                <span className="switch-text">
                  <span className="switch-label">{k.label}</span>
                  <span className="switch-when">{k.when}</span>
                </span>
                <input type="checkbox" role="switch" className="switch" checked={prefs[k.kind]} onChange={(e) => toggle(k.kind, e.target.checked)} />
              </label>
            </li>
          ))}
          <li>
            <div className="switch-row is-fixed">
              <span className="switch-text">
                <span className="switch-label">Google access ending</span>
                <span className="switch-when">
                  On days 5 and 6 of Google&apos;s 7-day test access, so Keel doesn&apos;t stop reading without warning. Always on.
                </span>
              </span>
            </div>
          </li>
        </ul>
      </section>

      <section className="set-block" aria-labelledby="quiet-title">
        <h2 id="quiet-title" className="set-title">
          Quiet hours
        </h2>
        <p className="set-line">No pushes in this window. Nothing piles up: the morning brief carries the count.</p>
        <label className="switch-row">
          <span className="switch-text">
            <span className="switch-label">Quiet hours</span>
          </span>
          <input
            type="checkbox"
            role="switch"
            className="switch"
            checked={quietOn}
            onChange={(e) => {
              setQuietOn(e.target.checked);
              saveQuiet(e.target.checked, quietFrom, quietTo);
            }}
          />
        </label>
        {quietOn && (
          <div className="quiet-times">
            <label className="time-field">
              <span>From</span>
              <input type="time" value={quietFrom} step={900} onChange={(e) => setQuietFrom(e.target.value)} />
            </label>
            <label className="time-field">
              <span>To</span>
              <input type="time" value={quietTo} step={900} onChange={(e) => setQuietTo(e.target.value)} />
            </label>
            {/* A button, not blur: iOS's wheel picker doesn't reliably blur the field. */}
            <button type="button" className="btn btn-quiet" onClick={() => saveQuiet(true, quietFrom, quietTo)}>
              Save quiet hours
            </button>
          </div>
        )}
        <p className="set-note" aria-live="polite">
          {saveNote}
        </p>
      </section>
    </>
  );
}
