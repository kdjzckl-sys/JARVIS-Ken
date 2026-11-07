"use client";

import { useEffect } from "react";

// Two phone obligations that need script (v1/PHONE.md trap 4), mounted once from the root layout:
//
// 1. The keyboard inset. iOS Safari never shrinks the layout viewport for the on-screen keyboard,
//    and Android Chrome shrinks only the visual one by default, so a `bottom: 0` bar ends up under
//    the keyboard. VisualViewport (MDN: "the on-screen keyboard can shrink the visual viewport
//    without affecting the layout viewport") gives the covered height: innerHeight minus the visual
//    viewport's height and offsetTop. It lands in --k-kb on <html>; the action bar lifts by it. While
//    pinch-zoomed (scale != 1) it stays 0, so zooming never moves the bar. No VisualViewport: 0.
// 2. Tap feedback. iOS WebKit only applies :active to a tap when some touchstart listener exists, so
//    a passive no-op listener turns on the pressed states in globals.css.
export function PhoneShell() {
  useEffect(() => {
    const root = document.documentElement;
    const noop = () => undefined;
    document.addEventListener("touchstart", noop, { passive: true });
    const vv = window.visualViewport;
    let frame = 0;
    const update = () => {
      frame = 0;
      if (!vv || Math.abs(vv.scale - 1) > 0.01) {
        root.style.setProperty("--k-kb", "0px");
        return;
      }
      const covered = Math.max(0, Math.round(window.innerHeight - (vv.height + vv.offsetTop)));
      root.style.setProperty("--k-kb", `${covered}px`);
    };
    const schedule = () => {
      if (!frame) frame = window.requestAnimationFrame(update);
    };
    update();
    vv?.addEventListener("resize", schedule);
    vv?.addEventListener("scroll", schedule);
    return () => {
      document.removeEventListener("touchstart", noop);
      vv?.removeEventListener("resize", schedule);
      vv?.removeEventListener("scroll", schedule);
      if (frame) window.cancelAnimationFrame(frame);
    };
  }, []);
  return null;
}
