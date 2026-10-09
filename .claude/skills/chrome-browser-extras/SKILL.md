---
name: chrome-browser-extras
description: "Field rules for automating a logged-in browser that the general browser-control skills don't carry. Use on any browser automation through Chrome (the Chrome extension, a DevTools Protocol / CDP connection, a browser-use harness) or Playwright, and specifically before acting as a signed-in account, when a click should open a popup, OAuth or consent window, when filling a code or rich-text editor, or when moving a large file or document into a web app or CMS. Load alongside claude-in-chrome, chrome-browser or the Playwright tools; it adds to them and replaces none of them. Keywords: browser automation, chrome, cdp, devtools protocol, playwright, browser-use, logged-in session, signed-in account, browser profile, wrong account, access denied, authuser, oauth, consent popup, window.open, popup blocked, element.click, trusted event, dispatchMouseEvent, code editor, monaco, codemirror, prosemirror, rich text editor, paste, insertText, large payload, upload, cms, rest api, truncation."
license: CC BY 4.0. Complete terms in LICENSE.txt
---

# Chrome browser extras

**Created by Kenneth Lionel**

Rules for driving a logged-in browser that the general browser-control skills leave out, distilled from automation runs where each failure was silent. This is an open-source skill.

**Licence:** This skill is released under CC BY 4.0: share and adapt it for any purpose, with credit. Full terms in `LICENSE.txt`.

**Feedback & Support:** No public repository exists yet, so route feedback to the author directly. If feedback stems from the methodology, log it and suggest sharing it; if it stems from the agent not following these rules, acknowledge and correct.

## Scope

This file adds four rules to whichever browser skill or tool is driving the session. Tab handling, site permissions, dialogs and the stop-after-repeated-failure rule stay with that skill. Nothing here grants permission to submit, send or change an account: those actions keep the session's own approval rules.

## 1. Verify the signed-in account before acting as it

A profile directory named after an account, or a config file that maps a profile to an account, is a declaration. Only the session can tell you who is actually signed in.

- Before the first step that depends on identity, read the active account from the session itself (the account menu, the service's own "who am I" surface, the address on the account chip) and compare it to the identity the task requires. Stop on a mismatch. Don't proceed to see whether it works anyway.
- Services that allow several accounts in one profile number them. Enumerate every slot: the default slot is not necessarily the one you want, and the one you want may not be signed in at all.
- When a target returns "access denied" or "request access", read the account the error page names before concluding anything about the resource. That name is the diagnostic. Treat it as an identity problem first and a sharing problem second.

Why: a mismatch otherwise surfaces late, as a permission error on the resource after launch, navigation and a failed fetch, and gets misread as a sharing problem.

## 2. A scripted click cannot open a new window

Actions that open a new window or tab (OAuth and consent screens, share dialogs, payment popups, print) need a trusted user gesture. `element.click()` from injected script is untrusted, so the popup blocker suppresses the window. No error is raised and the click reports success.

- For these actions, use the tool's real input path (a dispatched mouse event or the tool's native click), or skip the click and navigate straight to the target URL when the link's `href` or the network log gives it to you.
- Verify the new surface exists (tab count, or the new page's URL) before the next step. "Click succeeded, no new tab" is the signature of popup suppression, not of a wrong selector. Don't debug the selector.
- A browser window without OS focus can defeat even dispatched input for popup-opening actions. If one real-input attempt fails, hand that single click to the person and say why. Further retries are wasted.

Why: in-page actions (Save, Run) do work from a scripted click, which makes the popup case look like a selector bug and invites several wasted attempts.

## 3. Drive an editor's model, not its keyboard

Code editors and rich-text frameworks transform input: auto-closing brackets, auto-indent, smart quotes, list continuation. Simulated typing, inserted text and synthetic paste all pass through that layer, and all are slow on large payloads.

- Before simulating input into a rich editor, probe the page for the editor's own API (a global editor object, or the instance attached to the editor's DOM node) and set the document model directly through it. Fall back to simulated input only when no API is reachable.
- Verify by reading the value back from the model: total length, plus a distinctive substring from the start, the middle and the end. A screenshot cannot detect a transformation mid-document, and a prefix check misses a truncated tail.

Why: the model API writes the exact text in one call. Every input-simulation path re-enters through the component most likely to change it.

## 4. Move a pointer, not the payload

Tool channels have output caps and can truncate silently. A chunk read back for transcription can be cut mid-token, with no closing delimiter and no error.

- When a large artifact has to reach a remote system through the browser, first check whether any origin the page can already reach is serving it, or something close enough to transform (a public URL with permissive CORS, the source host, the destination itself). If one is, have the page fetch it, transform it in place (rewrite asset paths and internal links), and submit it to the destination's own API. The bulk bytes never cross the tool boundary.
- Carry content through the tool channel only as a last resort. If you must chunk, assert each chunk's integrity (expected length, plus a closing delimiter or checksum) before using it.
- When the destination refuses a file type, convert the content into a format it genuinely accepts, for example by rasterizing an image in-page and uploading the accepted format. Never rename or relabel a file to get past the restriction. A guard that blocks the disguise is working correctly: stop there.

Why: the pointer route costs almost nothing and removes the truncation risk entirely. The chunked route can write corrupt content into a live system and still look successful.

## Before reporting done

Re-read the four rules and confirm each one that applied:

1. The signed-in account was read from the session and matched the required identity before the first identity-dependent step.
2. Every action meant to open a window was followed by a check that the window exists.
3. Every bulk write into an editor was read back from the model (length, start, middle, end).
4. No bulk payload crossed a tool channel without a per-chunk integrity check, and no file was relabeled to pass a type restriction.
5. The outcome was read back from the destination (the saved record, the published page), not taken from the action's return value.
