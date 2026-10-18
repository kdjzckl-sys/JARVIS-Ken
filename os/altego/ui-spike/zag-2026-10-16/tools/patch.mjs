// Builds the scratch copy: alt-ego-app.html @ ef44b13 with the carry-attestation
// modal replaced by a Zag 1.46.0 dialog. Never touches the Alt.-Ego- repo.
//   node os/altego/ui-spike/zag-2026-10-16/tools/patch.mjs
// Every replacement must match exactly once or the script aborts.
import { readFileSync, writeFileSync, mkdirSync, copyFileSync } from "node:fs";
import { createHash } from "node:crypto";
import path from "node:path";
import { fileURLToPath } from "node:url";

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const scratch = path.join(root, "scratch");
let html = readFileSync(path.join(scratch, "orig-ef44b13.html"), "utf8");
const log = [];

function once(label, find, replace) {
  const first = html.indexOf(find);
  if (first < 0) throw new Error(`${label}: anchor not found`);
  if (html.indexOf(find, first + 1) >= 0) throw new Error(`${label}: anchor not unique`);
  html = html.slice(0, first) + replace + html.slice(first + find.length);
  log.push(label);
}
function span(label, startAnchor, endAnchor, replace) {
  const a = html.indexOf(startAnchor);
  if (a < 0 || html.indexOf(startAnchor, a + 1) >= 0) throw new Error(`${label}: start anchor missing/not unique`);
  const b = html.indexOf(endAnchor, a);
  if (b < 0) throw new Error(`${label}: end anchor missing`);
  html = html.slice(0, a) + replace + html.slice(b + endAnchor.length);
  log.push(label);
}

// --- P1: CSS. The #carry-attest-modal block becomes data-scope/data-part rules.
const DLG = '[data-scope="dialog"]';
span("P1 css", "  #carry-attest-modal .modal {\n",
  "  #carry-attest-modal .btn-primary:disabled:hover {\n    background: var(--w-accent); color: var(--void); box-shadow: none;\n  }\n",
`  /* Zag dialog (spike 2026-10-16). Styled by data-scope / data-part ONLY:
     Zag rewrites each part's id to dialog:<id>:<part> on the first render, so
     an #id selector silently stops matching. The hue still comes from
     data-world on the .zag-dialog wrapper; there is no literal hue here. The
     mount helper refuses a wrapper without data-world, because a new surface
     otherwise inherits the :root (Astra) accent by default. */
  ${DLG}[data-part="backdrop"] {
    position: fixed; inset: 0; z-index: 200;
    background: rgba(5, 5, 16, 0.85);
    -webkit-backdrop-filter: blur(8px); backdrop-filter: blur(8px);
  }
  ${DLG}[data-part="backdrop"][hidden],
  ${DLG}[data-part="content"][hidden] { display: none; }
  ${DLG}[data-part="positioner"] {
    position: fixed; inset: 0; z-index: 201;
    display: flex; align-items: center; justify-content: center;
    padding: 40px 20px;
    overflow-y: auto; overscroll-behavior: contain;
  }
  ${DLG}[data-part="content"] {
    border-color: rgba(var(--w-accent-rgb), 0.40);
    box-shadow: 0 20px 80px rgba(var(--w-accent-rgb), 0.22);
  }
  ${DLG}[data-part="content"]:focus:not(:focus-visible) { outline: none; }
  ${DLG}[data-part="content"] .modal-eyebrow,
  ${DLG}[data-part="content"] .modal-section-label { color: var(--w-accent); }
  ${DLG}[data-part="content"] .modal-textarea:focus { border-color: var(--w-accent); }
  ${DLG}[data-part="content"] .btn-primary {
    background: var(--w-accent); color: var(--void);
    border-color: var(--w-accent);
  }
  ${DLG}[data-part="content"] .btn-primary:hover {
    background: transparent; color: var(--w-accent);
    box-shadow: 0 0 60px rgba(var(--w-accent-rgb), 0.45);
  }
  ${DLG}[data-part="content"] .btn-primary:disabled:hover {
    background: var(--w-accent); color: var(--void); box-shadow: none;
  }
`);

// --- P2: the hover-lift kill list referenced the old id selectors.
once("P2 css hover list",
  "    #carry-attest-modal .btn-primary:hover,\n    #carry-attest-modal .btn-primary:disabled:hover {",
  `    ${DLG}[data-part="content"] .btn-primary:hover,\n    ${DLG}[data-part="content"] .btn-primary:disabled:hover {`);

// --- P3: markup. Backdrop and positioner become siblings (Zag anatomy);
// data-zag-part marks each node once so refs survive the id rewrite.
once("P3 markup open",
  '<div class="modal-backdrop" id="carry-attest-modal" data-world="brotherhood">\n  <div class="modal">\n',
  '<div class="zag-dialog" data-zag-dialog="carry-attest" data-world="brotherhood">\n<div data-zag-part="backdrop"></div>\n<div data-zag-part="positioner">\n  <div class="modal" data-zag-part="content">\n');
once("P3 title", '<h2 class="modal-title">Who carried you?</h2>',
  '<h2 class="modal-title" data-zag-part="title">Who carried you?</h2>');
once("P3 description", '<p class="modal-sub">Not who you like.',
  '<p class="modal-sub" data-zag-part="description">Not who you like.');
once("P3 close", '<button class="modal-close" onclick="closeCarryAttest()">Cancel</button>\n    </div>\n  </div>\n</div>\n',
  '<button class="modal-close" data-zag-part="closeTrigger">Cancel</button>\n    </div>\n  </div>\n</div>\n</div>\n');

// --- P4: trigger. Zag's getTriggerProps owns click + aria-expanded/controls.
once("P4 trigger", '<button class="bh-attest-btn" onclick="openCarryAttest()">Name who carried you</button>',
  '<button class="bh-attest-btn" data-zag-part="trigger">Name who carried you</button>');

// --- P5: open/close become thin shims over the machine; population moves to
// onOpenChange so every open path (trigger, programmatic) fills the select.
once("P5 open fn", "function openCarryAttest() {\n  var sel = document.getElementById('carry-attest-who');",
  "function _fillCarryAttest() {\n  var sel = document.getElementById('carry-attest-who');");
once("P5 open tail + close",
  "  document.getElementById('carry-attest-modal').classList.add('shown');\n}\nfunction closeCarryAttest() {\n  document.getElementById('carry-attest-modal').classList.remove('shown');\n}\n",
  "}\n// Shims: the Zag machine owns open state now (see the zag module at the end of\n// <body>). Kept so existing callers -- submitCarryAttest, tests -- still work.\nfunction openCarryAttest() { if (window.__carryDialog) window.__carryDialog.setOpen(true); }\nfunction closeCarryAttest() { if (window.__carryDialog) window.__carryDialog.setOpen(false); }\n");

// --- P6: Android back. The global handlers only know .modal-backdrop.shown, so
// a Zag dialog would be skipped and back would unwind the screen UNDER it.
once("P6 back", "function altEgoHandleBack() {\n",
  "function altEgoHandleBack() {\n  // 0. Zag dialogs own their state; the .shown sweep below cannot see them.\n  var zd = (window.__zagDialogs || []).filter(function (d) { return d.isOpen(); });\n  if (zd.length) { zd[zd.length - 1].setOpen(false); return true; }\n\n");

// --- P7: the module. One vendored bundle, relative import, no import map, no CDN.
const MODULE = `<script type="module">
// Zag 1.46.0 vanilla (vendored, pinned; see assets/vendor/zag/VERSIONS).
import { VanillaMachine, normalizeProps, spreadProps, dialog } from "./assets/vendor/zag/zag-1.46.0.js";

window.__zagDialogs = window.__zagDialogs || [];

// mountDialog(root, id, props): root holds [data-zag-part] nodes. Node refs are
// captured ONCE, because spreadProps rewrites ids to dialog:<id>:<part>.
function mountDialog(root, id, props) {
  if (!root.closest("[data-world]")) {
    throw new Error("zag dialog '" + id + "' has no [data-world] ancestor: it would take the :root accent");
  }
  const parts = {
    trigger: "getTriggerProps", backdrop: "getBackdropProps", positioner: "getPositionerProps",
    content: "getContentProps", title: "getTitleProps", description: "getDescriptionProps",
    closeTrigger: "getCloseTriggerProps",
  };
  const nodes = {};
  for (const k of Object.keys(parts)) {
    nodes[k] = k === "trigger"
      ? document.querySelector('[data-zag-part="trigger"]:not([data-zag-bound])')
      : root.querySelector('[data-zag-part="' + k + '"]');
  }
  if (nodes.trigger) nodes.trigger.setAttribute("data-zag-bound", id);
  const machine = new VanillaMachine(dialog.machine, { id, modal: true, ...props });
  const cleanups = [];
  let api;
  function render() {
    api = dialog.connect(machine.service, normalizeProps);
    for (const [k, getter] of Object.entries(parts)) {
      if (nodes[k]) spreadProps(nodes[k], api[getter]());
    }
  }
  cleanups.push(machine.subscribe(render));
  machine.start();
  render();
  const handle = {
    id,
    isOpen: () => !!(api && api.open),
    setOpen: (v) => api && api.setOpen(!!v),
    destroy: () => { cleanups.forEach((f) => f && f()); machine.stop(); },
  };
  window.__zagDialogs.push(handle);
  return handle;
}

window.__carryDialog = mountDialog(
  document.querySelector('[data-zag-dialog="carry-attest"]'),
  "carry-attest",
  { onOpenChange(d) { if (d.open && typeof _fillCarryAttest === "function") _fillCarryAttest(); } }
);
</script>
`;
const lastBody = html.lastIndexOf("</body>");
if (lastBody < 0) throw new Error("P7: no </body>");
html = html.slice(0, lastBody) + MODULE + html.slice(lastBody);
log.push("P7 module");

// Leftover-reference check: nothing may still point at the old id.
const left = (html.match(/carry-attest-modal/g) || []).length;
if (left) throw new Error(`leftover #carry-attest-modal references: ${left}`);

writeFileSync(path.join(scratch, "alt-ego-app.html"), html);
const vend = path.join(scratch, "assets", "vendor", "zag");
mkdirSync(vend, { recursive: true });
copyFileSync(path.join(scratch, "build", "zag-all.mjs"), path.join(vend, "zag-1.46.0.js"));
const sha = createHash("sha256").update(readFileSync(path.join(vend, "zag-1.46.0.js"))).digest("hex");
writeFileSync(path.join(vend, "VERSIONS"),
  `@zag-js/{vanilla,core,dialog,tabs,dismissable,focus-trap,aria-hidden,remove-scroll,interact-outside,dom-query,utils,types,anatomy,store} 1.46.0\nproxy-compare 3.0.1\nbundle zag-1.46.0.js esbuild 0.28.1 --bundle --format=esm --target=es2020 (unminified, legal comments inline)\nsha256 ${sha}\n`);
console.log(log.join("\n"));
console.log("scratch app bytes", Buffer.byteLength(html), "vendor sha256", sha);
