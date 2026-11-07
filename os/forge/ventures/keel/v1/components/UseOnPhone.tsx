"use client";

import { useEffect, useState } from "react";
import { deviceFlag, deviceHandoffPath, isStandalone } from "@/lib/client/device";
import { ShareGlyph } from "./InstallPrompt";
import { Icon } from "./Icons";

// The computer's way to the phone ("connect to computer", G3 part d): the app's address and the two
// install routes. The same account works on both at once; a decision made on one shows on the other.
// No QR code: no QR library is installed and Keel does not hand-write an encoder. Computers only
// (a phone already is the phone); hidden for good after "Hide" (a per-device convenience).

const HIDDEN = "keel.use-on-phone.hidden";

export function UseOnPhone() {
  const [url, setUrl] = useState<string | null>(null);
  const [copied, setCopied] = useState<"no" | "yes" | "failed">("no");

  useEffect(() => {
    if (deviceHandoffPath() !== "gmail-web" || isStandalone() || deviceFlag.get(HIDDEN) === "1") return;
    setUrl(window.location.origin);
  }, []);

  if (!url) return null;

  return (
    <section className="device use-phone" aria-labelledby="use-phone-title">
      <h2 id="use-phone-title">
        <Icon name="phone" size={18} /> Use Keel on your phone
      </h2>
      <p>
        Sign in with the same Google account on your phone. Both stay signed in, and a decision you make on one shows on the other
        within half a minute.
      </p>
      <p className="use-phone-url">
        <span className="sr-only">Keel&apos;s address: </span>
        <code>{url}</code>
      </p>
      <div className="use-phone-steps">
        <div>
          <h3 className="mini">iPhone (iOS 16.4 or later)</h3>
          <ol className="install-steps">
            <li>Open the address in Safari and sign in.</li>
            <li>
              Tap <strong>Share</strong> <ShareGlyph />, then <strong>Add to Home Screen</strong>.
            </li>
            <li>Open Keel from the home screen and sign in there too: the home-screen app keeps its own sign-in.</li>
          </ol>
        </div>
        <div>
          <h3 className="mini">Android</h3>
          <ol className="install-steps">
            <li>Open the address in Chrome and sign in.</li>
            <li>
              Tap <strong>Install</strong> when Chrome offers it, or menu, then <strong>Add to Home screen</strong>.
            </li>
          </ol>
        </div>
      </div>
      <div className="device-actions">
        <button
          type="button"
          className="btn btn-quiet"
          onClick={async () => {
            try {
              await navigator.clipboard.writeText(url);
              setCopied("yes");
            } catch {
              setCopied("failed");
            }
          }}
        >
          {copied === "yes" ? "Address copied" : copied === "failed" ? "Couldn't copy: select the address" : "Copy the address"}
        </button>
        <button
          type="button"
          className="btn btn-quiet"
          onClick={() => {
            deviceFlag.set(HIDDEN, "1");
            setUrl(null);
          }}
        >
          Hide
        </button>
      </div>
    </section>
  );
}
