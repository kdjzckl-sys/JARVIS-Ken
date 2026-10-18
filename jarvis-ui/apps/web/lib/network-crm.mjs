// @ts-check
/**
 * The multi-CRM layer for /network — which of Kenneth's four relationship CRMs a
 * contact belongs to. Pure and deterministic: no fs, no model, no network. The
 * server reads the files and calls in; the client imports the vocabulary.
 *
 * FOUR CRMs, ONE PRIMARY EACH (Kenneth, 2026-10-15): Entrepreneurship, S&T,
 * Auctus, Alt. Ego. Every contact resolves to at most one primary CRM and may
 * carry secondary tags. A contact the rules cannot place is UNCLASSIFIED — shown
 * as such so Kenneth assigns it — never force-fit into the nearest bucket. A
 * wrong CRM is worse than none: it puts a person on the wrong worklist, under the
 * wrong cadence, next to the wrong ask.
 *
 * WHERE AN ASSIGNMENT COMES FROM, in precedence order:
 *
 *   1. override  — `areas/network/crm-overrides.json`, written ONLY by the UI.
 *                  Kenneth's explicit call outranks everything.
 *   2. field     — the contact file's own `crm:` frontmatter, written by extro on
 *                  every new or touched contact since 2026-10-15.
 *   3. lane      — `network:` maps 1:1 for the three lanes that ARE a CRM:
 *                  s-and-t -> st, auctus -> auctus, alt-ego -> altego.
 *   4. content   — college / faculty / work / personal carry no CRM by lane, so
 *                  role + firm + campaign are read for a clear signal.
 *   5. none      — no clear signal, or two conflicting ones. Unclassified.
 *
 * The contact markdown is never written to. extro is the single writer of
 * `contacts/*.md`; the override sidecar is how the UI records a call without
 * colliding with an agent pass (the same single-writer split as decisions.json).
 */

/** @typedef {"entrepreneurship" | "st" | "auctus" | "altego"} CrmId */

/** @type {readonly CrmId[]} */
export const CRM_IDS = /** @type {const} */ (["st", "auctus", "altego", "entrepreneurship"]);

/** Labels and the game each CRM plays. Order is the switcher's order. */
export const CRM_META = {
  st: {
    label: "S&T",
    game: "Advocates inside the desk before the Summer 2028 S&T application",
  },
  auctus: {
    label: "Auctus",
    game: "Prospects and referrers — earn the meeting",
  },
  altego: {
    label: "Alt. Ego",
    game: "Advisors, peers, investors and creators — a peer network, not pitches",
  },
  entrepreneurship: {
    label: "Entrepreneurship",
    game: "Founders, VCs and operators outside Auctus and Alt. Ego",
  },
};

/** @param {unknown} v @returns {v is CrmId} */
export function isCrmId(v) {
  return typeof v === "string" && /** @type {readonly string[]} */ (CRM_IDS).includes(v);
}

/**
 * Spellings an agent may plausibly write for each id. Strict on purpose: an
 * unrecognised value is surfaced as unclassified with the bad value named, so a
 * typo shows up in the triage view instead of being guessed into a CRM.
 */
const ALIASES = /** @type {Record<string, CrmId>} */ ({
  st: "st",
  "s-and-t": "st",
  "s&t": "st",
  "sales-and-trading": "st",
  auctus: "auctus",
  altego: "altego",
  "alt-ego": "altego",
  "alt. ego": "altego",
  "alt.ego": "altego",
  entrepreneurship: "entrepreneurship",
});

/** Drop a trailing YAML `# comment` — the live files carry a few. */
export function stripYamlComment(s) {
  return String(s ?? "")
    .replace(/\s+#.*$/, "")
    .replace(/^["']|["']$/g, "")
    .trim();
}

/** A raw `crm:` value -> id, "" when blank, or null when present but unknown. */
export function normalizeCrm(raw) {
  const v = stripYamlComment(raw).toLowerCase();
  if (!v) return "";
  return ALIASES[v] ?? null;
}

/** `crm_secondary:` as a list or a comma/space-separated scalar -> valid ids. */
export function parseSecondary(raw) {
  const parts = Array.isArray(raw)
    ? raw.map(String)
    : stripYamlComment(raw).replace(/^\[|\]$/g, "").split(/[,\s]+/);
  /** @type {CrmId[]} */
  const out = [];
  for (const p of parts) {
    const id = normalizeCrm(p);
    if (id && !out.includes(id)) out.push(id);
  }
  return out;
}

/** The three lanes that are, by themselves, a CRM. */
const LANE_TO_CRM = /** @type {Record<string, CrmId>} */ ({
  "s-and-t": "st",
  auctus: "auctus",
  "alt-ego": "altego",
});

/**
 * Content signals, used ONLY for lanes that do not map to a CRM. Word-bounded
 * and conservative. `venture` is deliberately not matched against FIRM names —
 * "Penserra Financial Ventures" is a broker-dealer.
 */
const ENTRE_ROLE =
  /\b(co-?founder|founder|founding director|venture|startup|start-up|accelerator|incubator|entrepreneur\w*|angel investor)\b/i;
const ENTRE_FIRM = /\b(startup|start-up|accelerator|incubator|entrepreneur\w*|innovation (center|centre|institute))\b/i;
const FINANCE =
  /\b(investment bank\w*|banking|bank|bond|sales (?:&|and) trading|trading|trader|asset management|asset manager|portfolio|hedge fund|equity research|capital markets|fixed income|credit analyst|wealth management|private equity|m&a|student[- ]managed|investment (?:fund|group|club|analysis|analyst|management)|finance|financial analyst|securities|summer analyst|economics)\b/i;
/** Ecosystem words that earn an Entrepreneurship SECONDARY tag on any lane. Role only. */
const ENTRE_SECONDARY = /\b(venture|startup|start-up|accelerator|incubator|entrepreneur\w*|angel investor)\b/i;

/**
 * Classify one contact from fields its own file carries.
 *
 * @param {{ lane?: string, role?: string, firm?: string, data?: Record<string, unknown> }} c
 *   `data` is the parsed frontmatter (for `crm`, `crm_secondary`, `campaign`).
 * @returns {{ crm: CrmId | null, secondary: CrmId[], source: "field" | "lane" | "content" | "none", reason: string }}
 */
export function classifyContact(c) {
  const data = c.data ?? {};
  const lane = stripYamlComment(c.lane ?? data.network ?? "");
  const role = String(c.role ?? "");
  const firm = String(c.firm ?? "");
  const campaign = stripYamlComment(data.campaign ?? "");

  /** @type {CrmId[]} */
  const secondary = parseSecondary(data.crm_secondary ?? "");
  if (ENTRE_SECONDARY.test(role) && !secondary.includes("entrepreneurship")) {
    secondary.push("entrepreneurship");
  }
  const finish = (
    /** @type {CrmId | null} */ crm,
    /** @type {"field" | "lane" | "content" | "none"} */ source,
    /** @type {string} */ reason,
  ) => ({ crm, secondary: secondary.filter((s) => s !== crm), source, reason });

  // 1. The file's own declaration.
  const rawCrm = data.crm;
  if (rawCrm !== undefined && rawCrm !== "" && !(Array.isArray(rawCrm) && rawCrm.length === 0)) {
    const id = normalizeCrm(rawCrm);
    if (id) return finish(id, "field", `crm: ${id} in the contact file`);
    if (id === null) {
      return finish(
        null,
        "none",
        `crm: field holds "${stripYamlComment(rawCrm)}", which is not one of ${CRM_IDS.join(" | ")}`,
      );
    }
  }

  // 2. Lanes that are a CRM by definition.
  const byLane = LANE_TO_CRM[lane];
  if (byLane) return finish(byLane, "lane", `network: ${lane}`);

  // 3. Content, for the lanes that are not.
  if (/^hult\b|holdfast/i.test(campaign)) {
    return finish("entrepreneurship", "content", `campaign: ${campaign} (Holdfast venture campus recruiting)`);
  }
  // Founder signals count only in the PRIMARY title — the first clause of the
  // role. "Principal, The DAK Group; Founder (2003) and Founding Chairman, ACG
  // New Jersey" is an M&A banker who once founded a trade-association chapter,
  // not a founder relationship.
  const primaryTitle = role.split(/;|—|\s-\s/)[0];
  const roleEntre = ENTRE_ROLE.exec(primaryTitle);
  const firmEntre = ENTRE_FIRM.exec(firm);
  const entre = roleEntre ?? firmEntre;
  const fin = FINANCE.exec(`${role} ${firm}`);
  if (entre && fin) {
    return finish(
      null,
      "none",
      `${lane || "no lane"}: conflicting signals — "${entre[0]}" (Entrepreneurship) and "${fin[0]}" (S&T)`,
    );
  }
  if (entre) return finish("entrepreneurship", "content", `${lane || "no lane"}: "${entre[0]}" in role/firm`);
  if (fin) return finish("st", "content", `${lane || "no lane"}: finance-career signal "${fin[0]}" in role/firm`);

  return finish(null, "none", `${lane || "no lane"}: no clear CRM signal in role, firm or campaign`);
}

/* ── the override sidecar ─────────────────────────────────────────────── */

/**
 * @typedef {{ crm: CrmId | null, secondary?: CrmId[], set_at: string, note: string }} CrmOverride
 * `crm: null` is a deliberate "keep this unclassified" — distinct from no override.
 */

const SAFE_SLUG = /^[a-z0-9][a-z0-9-]{0,119}$/;

/**
 * Parse `crm-overrides.json`. ABSENT/empty text is an empty store. Anything else
 * that is not exactly the expected shape THROWS — syntactic validity is not
 * shape validity. A silently-filtered record would be written back without it on
 * the next click, which is how decisions.json once lost a real verdict.
 *
 * @param {string} text
 * @returns {{ updated: string, overrides: Record<string, CrmOverride> }}
 */
export function parseOverrides(text) {
  const raw = String(text ?? "");
  // Strip a leading UTF-8 BOM (PowerShell writers prepend one). By char code,
  // not by a literal in a regex — editors silently drop an invisible literal.
  const src = raw.charCodeAt(0) === 0xfeff ? raw.slice(1) : raw;
  if (!src.trim()) return { updated: "", overrides: {} };
  const parsed = JSON.parse(src);
  const isPlain = (/** @type {unknown} */ v) => Boolean(v) && typeof v === "object" && !Array.isArray(v);
  if (!isPlain(parsed)) throw new Error("crm-overrides.json: root is not a JSON object");
  const rawOv = parsed.overrides;
  if (rawOv === undefined && Object.keys(parsed).length > 0) {
    throw new Error("crm-overrides.json: no .overrides key — refusing to treat a populated file as empty");
  }
  if (rawOv !== undefined && !isPlain(rawOv)) {
    throw new Error("crm-overrides.json: .overrides is present but is not an object");
  }
  /** @type {Record<string, CrmOverride>} */
  const overrides = {};
  const bad = [];
  for (const [slug, rec] of Object.entries(rawOv ?? {})) {
    if (!SAFE_SLUG.test(slug) || !isPlain(rec)) {
      bad.push(slug);
      continue;
    }
    const r = /** @type {Record<string, unknown>} */ (rec);
    if (!(r.crm === null || isCrmId(r.crm))) {
      bad.push(slug);
      continue;
    }
    if (r.secondary !== undefined && !(Array.isArray(r.secondary) && r.secondary.every(isCrmId))) {
      bad.push(slug);
      continue;
    }
    overrides[slug] = {
      crm: /** @type {CrmId | null} */ (r.crm),
      ...(Array.isArray(r.secondary) ? { secondary: /** @type {CrmId[]} */ (r.secondary) } : {}),
      set_at: typeof r.set_at === "string" ? r.set_at : "",
      note: typeof r.note === "string" ? r.note : "",
    };
  }
  if (bad.length) {
    throw new Error(
      `crm-overrides.json: ${bad.length} record(s) failed validation (${bad
        .slice(0, 5)
        .map((k) => JSON.stringify(k))
        .join(", ")}) — refusing to write over them. Fix the file by hand.`,
    );
  }
  return { updated: typeof parsed.updated === "string" ? parsed.updated : "", overrides };
}

/**
 * Final assignment: the classifier's answer with any override applied on top.
 *
 * @param {ReturnType<typeof classifyContact>} cls
 * @param {CrmOverride | undefined} ov
 */
export function resolveCrm(cls, ov) {
  const base = {
    classifier: cls.crm,
    classifierReason: cls.reason,
  };
  if (!ov) {
    return { primary: cls.crm, secondary: cls.secondary, source: cls.source, reason: cls.reason, ...base };
  }
  const secondary = (ov.secondary ?? cls.secondary).filter((s) => s !== ov.crm);
  return {
    primary: ov.crm,
    secondary,
    source: /** @type {const} */ ("override"),
    reason: ov.crm
      ? `set by Kenneth${ov.set_at ? ` on ${ov.set_at}` : ""}${ov.note ? ` — ${ov.note}` : ""}`
      : `held unclassified by Kenneth${ov.set_at ? ` on ${ov.set_at}` : ""}`,
    ...base,
  };
}
