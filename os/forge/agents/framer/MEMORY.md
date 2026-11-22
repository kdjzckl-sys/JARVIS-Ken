# framer: connector gotchas

Write one dated fact per bullet. When a bullet goes stale, update it in place.

- 2026-11-21: `exec` exposes `api.publishing.publish()` and `api.publishing.deployToProduction(versionId)`, and `getCapabilities()` reports `canPublish: true`. Nothing in the tool refuses a publish. The agent's own rule is the only gate.
- 2026-11-21: Edits landed on **main**. Framer's instructions say a branch is created automatically on the first edit, but `getActiveBranch()` returned `main` after 182 node changes, and no `branchChange` came back. Work additively.
- 2026-11-21: Text style presets reject inline `fontSize`, `letterSpacing` and the other typography values while the preset is attached ("Cannot apply preset-controlled text properties"). The SaaS-kit presets already carry responsive sizes, so per-breakpoint font overrides weren't needed. Override `textColor` inline, the way the kit's own dark page does.
- 2026-11-21: Several SaaS-kit presets (Heading 3, Heading 5, Body Small) center their text by default. Set `textAlignment` explicitly on text inside left-aligned cards.
- 2026-11-21: A grid with `gridRowHeightType: "auto"` whose cards are `height: "1fr"` collapses the cards if you also give a card's inner body `height: "1fr"`, because the sizing becomes circular. Keep inner bodies `auto`. `"fit"` rows don't stretch `1fr` cards either, so cards in the same row end up different heights.
- 2026-11-21: `tree.getRect` returned placeholder rects (-100, -100, 200x200) in this session, so the linter's "siblings too close, spacing -600" warnings were false positives. Trust screenshots.
- 2026-11-21: `open_project` returns about 20k tokens of instructions. Open once per project and reuse the session handle. If a session expires, reopen with the same projectId.
- 2026-11-21: On a page breakpoint, `tree.createVariant(desktopId, id, { gesture: null, name, left, width })` created Tablet (810) and Phone (390) with the right media ranges. Patch a replica through `${replicaId}${nodeId}`.
