"use client";

import { useEffect, useRef, useState } from "react";
import { deviceFlag, installEvent, isIos, isStandalone, onInstallChange, promptInstall } from "@/lib/client/device";
import { Mark } from "./Icons";

// The one-time install prompt. Shown once per device, never inside the installed app, and gone for
// good after Install, Not now or Got it. The same offer stays on the Notifications screen.
//   Android / desktop Chrome and Edge: the browser's own install dialog (beforeinstallprompt).
//   iPhone / iPad Safari: no install API exists, so a three-step Share > Add to Home Screen guide.
// Bottom-anchored in a browser tab: bottom = max(16px, safe-area inset). Where env() reads 0px
// wrongly (Chromium WebView < 140) the 16px floor still clears the edge; the card is never shown in
// the installed app, where the home indicator would contest it.

const SEEN = "keel.install.prompted";

type Mode = null | "android" | "ios";

export function InstallPrompt() {
  const [mode, setMode] = useState<Mode>(null);
  const cardRef = useRef<HTMLElement | null>(null);

  useEffect(() => {
    if (isStandalone() || deviceFlag.get(SEEN) === "1") return;
    let timer = 0;
    let off: (() => void) | null = null;
    const show = (m: Exclude<Mode, null>) => {
      deviceFlag.set(SEEN, "1");
      setMode(m);
    };
    // Never on top of the first paint: a prompt there reads as an ad, and it covered the page (and
    // became its largest paint on a slow phone). It waits for the person's first tap, key or scroll on
    // the page, then a moment more.
    const arm = () => {
      window.removeEventListener("pointerdown", arm);
      window.removeEventListener("keydown", arm);
      window.removeEventListener("scroll", arm);
      timer = window.setTimeout(() => {
        if (isIos()) return show("ios");
        if (installEvent()) return show("android");
        off = onInstallChange(() => {
          if (installEvent()) show("android");
        });
      }, 1500);
    };
    window.addEventListener("pointerdown", arm, { passive: true });
    window.addEventListener("keydown", arm);
    window.addEventListener("scroll", arm, { passive: true });
    return () => {
      window.removeEventListener("pointerdown", arm);
      window.removeEventListener("keydown", arm);
      window.removeEventListener("scroll", arm);
      window.clearTimeout(timer);
      off?.();
    };
  }, []);

  // The card is fixed over the bottom of the page and not modal, so while it shows the page gets that
  // much room at its end: everything under the card can still be scrolled up into view and tapped.
  useEffect(() => {
    const root = document.documentElement;
    const el = cardRef.current;
    if (!mode || !el) {
      root.style.removeProperty("--k-install-pad");
      return;
    }
    const set = () => root.style.setProperty("--k-install-pad", `${Math.ceil(el.getBoundingClientRect().height) + 32}px`);
    set();
    const ro = typeof ResizeObserver === "function" ? new ResizeObserver(set) : null;
    ro?.observe(el);
    return () => {
      ro?.disconnect();
      root.style.removeProperty("--k-install-pad");
    };
  }, [mode]);

  if (!mode) return null;

  const close = () => setMode(null);

  return (
    <aside ref={cardRef} className="install-card" role="dialog" aria-modal="false" aria-labelledby="install-title">
      <div className="install-head">
        <span className="push-icon">
          <Mark size={24} />
        </span>
        <p id="install-title" className="install-title">
          Put Keel on your home screen
        </p>
      </div>
      {mode === "ios" ? (
        <>
          <ol className="install-steps">
            <li>
              Tap <strong>Share</strong> <ShareGlyph /> in Safari&apos;s toolbar.
            </li>
            <li>
              Tap <strong>Add to Home Screen</strong>.
            </li>
            <li>Open Keel from your home screen. Pushes only reach the installed app (iOS 16.4 or later).</li>
          </ol>
          <div className="install-actions">
            <button type="button" className="btn btn-quiet" onClick={close}>
              Got it
            </button>
          </div>
        </>
      ) : (
        <>
          <p className="install-body">
            Keel opens on its own, like an app, and can push a count when decisions are drafted. Your mail stays off this device.
          </p>
          <div className="install-actions">
            <button type="button" className="btn btn-quiet" onClick={close}>
              Not now
            </button>
            <button
              type="button"
              className="btn btn-approve"
              onClick={async () => {
                await promptInstall().catch(() => false);
                close();
              }}
            >
              Install
            </button>
          </div>
        </>
      )}
    </aside>
  );
}

/** The iOS share glyph (a square with an arrow out of the top), so the step matches the toolbar. */
export function ShareGlyph() {
  return (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="currentColor" strokeWidth="1.5" aria-label="(the square with an arrow)" role="img">
      <path d="M8 1.75v8M5.25 4.5L8 1.75l2.75 2.75" strokeLinecap="round" strokeLinejoin="round" />
      <path d="M5.5 6.75H4v7.5h8v-7.5h-1.5" strokeLinejoin="round" />
    </svg>
  );
}
