# Alt. Ego on-device session: one sitting, two phones

**Hardware:** one iPhone (iOS WKWebView through Capacitor) and one mid-tier Android (Capacitor). Real devices only. Desktop Chromium and Playwright WebKit on Windows cannot settle any line below.
**Owner of the session:** Kenneth, holding the phones. PRISM writes the probes and reads the results.
**Why one sheet:** the altego-ui lane (`areas/learning/altego-ui/queue.md` line 74) already has items waiting on this same session. That lane is outside PRISM's write walls, so this sheet lists them in one place and adds the Zag items. Run everything in a single sitting.

## Already waiting (from the altego-ui lane, unchanged)

1. **WebKit view-transition support.** World-to-world travel uses same-document `startViewTransition()`. Check whether WKWebView actually enters the transition or falls back.
2. **View-transition paint cost on the mid-tier Android.** Frame drops during a world crossing.
3. **The P2 grain + depth stack** (`depth-stack.html`): per-layer paint cost on device.
4. **WebKit for the Brotherhood roll.** The roll render has not been verified on WebKit.
5. While there, run `accent-leak-probe.js` and the capability probe (`evidence/2026-08-29-view-transitions.json`).

## Added 2026-10-16: Zag dialog spike (carry-attestation modal)

Build: the scratch copy at `os/altego/ui-spike/zag-2026-10-16/scratch/alt-ego-app.html` plus `scratch/assets/vendor/zag/zag-1.46.0.js`. It needs a throwaway Capacitor build, never the shipped one.

6. **iOS: scroll lock with the keyboard up.** Open Brotherhood, go to The Roll, tap "Name who carried you", then tap the "What he actually did" textarea so the keyboard rises. Pass means the page behind does not scroll or jump, the textarea stays visible above the keyboard, and the Submit button can be reached by scrolling inside the dialog. Zag's iOS branch pins `<body>` with `position: fixed; top: -<scrollY>px`. That is the code path to watch.
7. **iOS: page position on close.** Scroll the Roll down first, then open and close the dialog. Pass means you land where you were, with no jump to the top. Zag restores the scroll with `behavior: "instant"`, which matters because the app sets `scroll-behavior: smooth`.
8. **Initial focus (VoiceOver on, then TalkBack on).** On open, the screen reader should announce "Who carried you?, dialog" and land inside the dialog, not on the page behind it.
9. **Outside content hidden from the screen reader.** With the dialog open, swiping past the last control must not reach Roll content behind it. Zag sets `aria-hidden` on the siblings.
10. **Focus return.** After Cancel, after Escape (on a hardware keyboard if available), and after Submit, focus goes back to the "Name who carried you" button.
11. **Android hardware back.** With the dialog open, one press closes the dialog and leaves you on The Roll. It must not leave Brotherhood or exit the app. The scratch copy adds a Zag check at step 0 of `altEgoHandleBack()`.
12. **Feedback tab above the backdrop.** The fixed Feedback tab draws over the dialog backdrop and is pointer-blocked while a modal is open. Check whether that is visible or confusing on a phone. It is pre-existing, not caused by Zag.

## How to read results

Write pass/fail per numbered line, plus a screen recording for 6 and 7. A fail on 6, 8 or 11 blocks the Zag adopt. A fail on 7, 9, 10 or 12 is a fix-and-ship.
