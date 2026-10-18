// The bridge between the S&T workbook and the /network tab's multi-CRM.
//
//   node os/career/st-workbook/crm_export.mjs            -> JSON on stdout
//
// It runs the SAME pure modules the /network page runs (jarvis-ui/apps/web/lib/
// network-parse.mjs + network-crm.mjs) over the same files (areas/network/
// contacts/*.md + areas/network/crm-overrides.json). So the CRM a person is filed
// under in the workbook is, by construction, the CRM the tab files them under:
// one classifier, one override sidecar, no second copy of the rules to drift.
//
// Read-only. Class C: no model, no network, no key. Imports the forge-owned UI
// libs; never edits them. An unreadable override file is reported in `errors`
// and the export falls back to classifier-only assignments, exactly as the tab does.

import fs from "node:fs";
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const HERE = path.dirname(fileURLToPath(import.meta.url));
const REPO = path.resolve(HERE, "..", "..", "..");
const LIB = path.join(REPO, "jarvis-ui", "apps", "web", "lib");

const parse = await import(pathToFileURL(path.join(LIB, "network-parse.mjs")).href);
const crmLib = await import(pathToFileURL(path.join(LIB, "network-crm.mjs")).href);

// ET calendar day, same convention as lib/day.mjs (a UTC "today" was a real bug here once).
const today = new Intl.DateTimeFormat("en-CA", {
  timeZone: "America/New_York", year: "numeric", month: "2-digit", day: "2-digit",
}).format(new Date());

const errors = [];
let overrides = {};
const ovPath = path.join(REPO, "areas", "network", "crm-overrides.json");
try {
  const text = fs.existsSync(ovPath) ? fs.readFileSync(ovPath, "utf8") : "";
  overrides = crmLib.parseOverrides(text).overrides;
} catch (e) {
  errors.push(`crm-overrides.json unreadable, classifier-only assignments: ${e.message}`);
}

const dir = path.join(REPO, "areas", "network", "contacts");
const contacts = {};
for (const name of fs.readdirSync(dir).sort()) {
  if (!name.toLowerCase().endsWith(".md")) continue;
  const slug = parse.slugFromFilename(name);
  if (!slug) continue;
  let text;
  try {
    text = fs.readFileSync(path.join(dir, name), "utf8");
  } catch {
    continue;
  }
  const c = parse.parseContact(slug, text);
  const { data } = parse.parseFrontmatter(text);
  const cls = crmLib.classifyContact({ lane: String(data.network ?? ""), role: c.role, firm: c.firm, data });
  const r = crmLib.resolveCrm(cls, overrides[slug]);
  let due = null;
  try {
    due = parse.dueState(c, today);
  } catch {
    due = null;
  }
  contacts[slug] = {
    crm: r.primary,
    secondary: r.secondary,
    source: r.source,
    reason: r.reason,
    campaign: String(data.campaign ?? "").split(" #")[0].trim(),
    due: due ? due.due : null,
    overdue_days: due ? due.overdueDays : null,
    blocked: c.blockedBy ? String(c.blockedBy) : "",
    small_firm_2027: /small-firm-2027/i.test(text),
  };
}

process.stdout.write(
  JSON.stringify({ today, crm_ids: crmLib.CRM_IDS, errors, count: Object.keys(contacts).length, contacts }),
);
