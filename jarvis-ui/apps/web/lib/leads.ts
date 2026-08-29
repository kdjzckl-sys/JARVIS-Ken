import { promises as fs } from "fs";
import path from "path";
import { getVaultPath } from "./vault";
import { readDeals } from "./deals";
import { PIPELINES, type Priority } from "@/config/pipelines";
import { etToday } from "./day.mjs";

/**
 * Server-side reader for the BMW real-estate lead lists, surfaced into the
 * agent dashboard. Reads the deduped master CSV plus the latest expansion run,
 * unifies their (different) schemas by header name, and dedupes the expansion
 * rows against the master by normalized company name — the master is always the
 * base record; only company-net-new expansion rows are appended.
 *
 * Source of truth is the BMW agent's CSVs under
 * `JARVIS/wiki/raw/agents/bmw/`. Nothing here is written back — read-only.
 */

const BMW_DIR = ["JARVIS", "wiki", "raw", "agents", "bmw"];

/** The two files the dashboard surfaces. `master` is the base; `new50` is the
 * latest expansion run (net-new rows appended after dedup). */
const SOURCES = [
  { file: "2026-06-02-master-re-leads.csv", label: "master" },
  {
    file: "2026-06-06-nj-nymetro-re-expansion-dated-signals-50.csv",
    label: "new-50",
  },
] as const;

export interface Lead {
  company: string;
  industry: string;
  hqCity: string;
  hqState: string;
  revenueBand: string;
  headcount: string;
  dmName: string;
  title: string;
  phone: string;
  phoneConfidence: string;
  linkedinUrl: string;
  twitter: string;
  instagram: string;
  referralIntroPath: string;
  referralMutuals: string;
  email: string;
  emailConfidence: string;
  smsConsent: string;
  signal: string;
  signalDate: string;
  signalSource: string;
  fit: string;
  signalScore: string;
  reachability: string;
  notes: string;
  source: string; // which file label this row came from
}

export interface LeadsSummary {
  total: number;
  withDm: number;
  withPhone: number;
  outboundReady: number; // named DM AND phone
  withSignalDate: number;
  byState: Record<string, number>;
  fromMaster: number;
  fromNew50: number;
  new50Overlap: number; // expansion rows dropped as dups of master
}

export interface LeadsData {
  leads: Lead[];
  summary: LeadsSummary;
}

/**
 * Minimal RFC-4180 CSV parser: handles quoted fields, escaped `""` quotes, and
 * embedded commas/newlines inside quotes. Returns an array of rows (each an
 * array of cell strings). Good enough for the BMW exports — no streaming needed.
 */
function parseCsv(text: string): string[][] {
  const rows: string[][] = [];
  let row: string[] = [];
  let cell = "";
  let inQuotes = false;
  // Strip a leading BOM if present.
  const s = text.charCodeAt(0) === 0xfeff ? text.slice(1) : text;

  for (let i = 0; i < s.length; i++) {
    const c = s[i];
    if (inQuotes) {
      if (c === '"') {
        if (s[i + 1] === '"') {
          cell += '"';
          i++;
        } else {
          inQuotes = false;
        }
      } else {
        cell += c;
      }
      continue;
    }
    if (c === '"') {
      inQuotes = true;
    } else if (c === ",") {
      row.push(cell);
      cell = "";
    } else if (c === "\n" || c === "\r") {
      // Handle CRLF as one break; ignore the paired char.
      if (c === "\r" && s[i + 1] === "\n") i++;
      row.push(cell);
      cell = "";
      // Skip fully blank lines.
      if (row.length > 1 || row[0] !== "") rows.push(row);
      row = [];
    } else {
      cell += c;
    }
  }
  // Flush trailing cell/row (file may not end in a newline).
  if (cell !== "" || row.length > 0) {
    row.push(cell);
    if (row.length > 1 || row[0] !== "") rows.push(row);
  }
  return rows;
}

/** Normalized dedup key: lowercase, punctuation stripped, whitespace collapsed.
 * Mirrors `bin/merge_bmw_leads.py` so the dashboard dedups the same way. */
function companyKey(name: string): string {
  return name
    .toLowerCase()
    .replace(/[^a-z0-9\s]/g, "")
    .replace(/\s+/g, " ")
    .trim();
}

/** Build a header→index map so we can read by column name across schemas. */
function headerIndex(header: string[]): Record<string, number> {
  const idx: Record<string, number> = {};
  header.forEach((h, i) => {
    idx[h.trim().toLowerCase()] = i;
  });
  return idx;
}

function cell(row: string[], idx: Record<string, number>, ...names: string[]): string {
  for (const n of names) {
    const i = idx[n];
    if (i !== undefined && row[i] !== undefined) {
      const v = row[i].trim();
      if (v) return v;
    }
  }
  return "";
}

function rowToLead(row: string[], idx: Record<string, number>, source: string): Lead {
  return {
    company: cell(row, idx, "company"),
    industry: cell(row, idx, "industry"),
    hqCity: cell(row, idx, "hq_city"),
    hqState: cell(row, idx, "hq_state"),
    revenueBand: cell(row, idx, "revenue_band"),
    headcount: cell(row, idx, "headcount"),
    dmName: cell(row, idx, "decision_maker_name"),
    title: cell(row, idx, "title"),
    phone: cell(row, idx, "phone"),
    phoneConfidence: cell(row, idx, "phone_confidence"),
    linkedinUrl: cell(row, idx, "linkedin_url"),
    twitter: cell(row, idx, "twitter"),
    instagram: cell(row, idx, "instagram"),
    referralIntroPath: cell(row, idx, "referral_intro_path"),
    referralMutuals: cell(row, idx, "referral_mutuals"),
    email: cell(row, idx, "email", "email_pattern"),
    emailConfidence: cell(row, idx, "email_confidence"),
    smsConsent: cell(row, idx, "sms_consent"),
    signal: cell(row, idx, "signal"),
    signalDate: cell(row, idx, "signal_date"),
    signalSource: cell(row, idx, "signal_source"),
    fit: cell(row, idx, "fit"),
    signalScore: cell(row, idx, "signal_score"),
    reachability: cell(row, idx, "reachability"),
    notes: cell(row, idx, "notes"),
    source,
  };
}

async function readSource(file: string): Promise<string[][] | null> {
  const p = path.join(getVaultPath(), ...BMW_DIR, file);
  try {
    const text = await fs.readFile(p, "utf8");
    return parseCsv(text);
  } catch {
    return null;
  }
}

/**
 * Every BMW lead across ALL CSVs in `wiki/raw/agents/bmw/`, deduped by company
 * (master record wins, then newest run). Unlike `getLeads` (which surfaces the
 * two named files for the leads table), this is the full verified universe — the
 * source the Lambo pipeline ingests from, so a brand-new BMW run CSV dropped in
 * the folder is picked up automatically.
 */
// Cache the full lead universe keyed on the newest CSV mtime — getAllBmwLeads is
// hit on every board poll, every ingest, and every call-script request, and it
// parses ~17 files / ~700 rows each time. Re-reads only when BMW ships a change.
let _allBmwCache: { mtime: number; leads: Lead[] } | null = null;

export async function getAllBmwLeads(): Promise<Lead[]> {
  let mtime = -1;
  try {
    mtime = await bmwLeadsMtime();
  } catch {
    // fall through to a fresh read
  }
  if (_allBmwCache && _allBmwCache.mtime === mtime) return _allBmwCache.leads;

  const dir = path.join(getVaultPath(), ...BMW_DIR);
  let files: string[];
  try {
    files = (await fs.readdir(dir)).filter((f) => f.toLowerCase().endsWith(".csv"));
  } catch {
    return [];
  }
  // Master first so its richer record wins dedupe; then newest dated runs first.
  files.sort((a, b) => {
    const am = a.includes("master") ? 0 : 1;
    const bm = b.includes("master") ? 0 : 1;
    return am !== bm ? am - bm : b.localeCompare(a);
  });

  const leads: Lead[] = [];
  const seen = new Set<string>();
  for (const file of files) {
    const rows = await readSource(file);
    if (!rows || rows.length < 2) continue;
    const idx = headerIndex(rows[0]);
    const label = file.includes("master") ? "master" : file.replace(/\.csv$/i, "");
    for (let r = 1; r < rows.length; r++) {
      const lead = rowToLead(rows[r], idx, label);
      if (!lead.company) continue;
      const key = companyKey(lead.company);
      if (seen.has(key)) continue;
      seen.add(key);
      leads.push(lead);
    }
  }
  _allBmwCache = { mtime, leads };
  return leads;
}

/** Newest mtime (ms) across the BMW CSVs — a cheap change-signal so the ingest
 * only re-parses when BMW actually shipped something. 0 if the folder is gone. */
export async function bmwLeadsMtime(): Promise<number> {
  const dir = path.join(getVaultPath(), ...BMW_DIR);
  try {
    const files = (await fs.readdir(dir)).filter((f) => f.toLowerCase().endsWith(".csv"));
    let max = 0;
    for (const f of files) {
      const st = await fs.stat(path.join(dir, f));
      if (st.mtimeMs > max) max = st.mtimeMs;
    }
    return max;
  } catch {
    return 0;
  }
}

export async function getLeads(): Promise<LeadsData> {
  const leads: Lead[] = [];
  const seen = new Set<string>();
  let fromMaster = 0;
  let fromNew50 = 0;
  let new50Overlap = 0;

  for (const src of SOURCES) {
    const rows = await readSource(src.file);
    if (!rows || rows.length < 2) continue;
    const idx = headerIndex(rows[0]);
    for (let r = 1; r < rows.length; r++) {
      const lead = rowToLead(rows[r], idx, src.label);
      if (!lead.company) continue;
      const key = companyKey(lead.company);
      if (seen.has(key)) {
        if (src.label === "new-50") new50Overlap++;
        continue;
      }
      seen.add(key);
      leads.push(lead);
      if (src.label === "master") fromMaster++;
      else fromNew50++;
    }
  }

  const byState: Record<string, number> = {};
  let withDm = 0;
  let withPhone = 0;
  let outboundReady = 0;
  let withSignalDate = 0;
  for (const l of leads) {
    if (l.dmName) withDm++;
    if (l.phone) withPhone++;
    if (l.dmName && l.phone) outboundReady++;
    if (l.signalDate) withSignalDate++;
    const st = l.hqState || "—";
    byState[st] = (byState[st] ?? 0) + 1;
  }

  return {
    leads,
    summary: {
      total: leads.length,
      withDm,
      withPhone,
      outboundReady,
      withSignalDate,
      byState,
      fromMaster,
      fromNew50,
      new50Overlap,
    },
  };
}

/**
 * A D2D field-sales lead, flattened from one Lambo `internships` deal for the
 * leads table. Kenneth's own door-to-door tracker — distinct from BMW's B2B
 * leads, so it carries the funnel-stage shape (name/where/stage/value) instead
 * of the BMW columns (DM/phone/signal). Read-only here; the editable board is
 * still `/pipeline`.
 */
export interface D2dLead {
  id: string;
  name: string; // deal title (person)
  where: string; // deal subtitle (location / context)
  stage: string; // stage label
  stageKey: string;
  terminal: "won" | "lost" | null;
  nextAction: string;
  nextTouch: string; // YYYY-MM-DD or "" — past = overdue
  value: number | null; // deal acv
  area: string; // deal source
  band: string; // hot/warm/cold
  priority: Priority;
  notes: string;
  disqualified: boolean;
}

export interface D2dSummary {
  total: number;
  open: number; // not terminal, not disqualified
  hot: number;
  overdue: number; // open with next_touch in the past
  closed: number; // terminal "won"
}

export interface D2dLeadsData {
  leads: D2dLead[];
  summary: D2dSummary;
}

/**
 * Kenneth's D2D field-sales leads, read from Lambo's `internships` deal store
 * and flattened for the leads dashboard. Mirrors `getLeads` (read-only); the
 * source of truth and the editable board both stay in the `/pipeline` route.
 */
export async function getD2dLeads(): Promise<D2dLeadsData> {
  const file = await readDeals("internships");
  const stages = PIPELINES.internships.stages;
  // ET, not UTC - this drives the overdue compare below, and on UTC it flipped
  // to tomorrow at 20:00 ET. See lib/day.mjs.
  const todayStr = etToday();

  const leads: D2dLead[] = file.deals.map((d) => {
    const st = stages.find((s) => s.key === d.stage);
    return {
      id: d.id,
      name: d.title,
      where: d.subtitle,
      stage: st?.label ?? d.stage,
      stageKey: d.stage,
      terminal: st?.terminal ?? null,
      nextAction: d.next_action,
      nextTouch: d.next_touch,
      value: d.acv,
      area: d.source,
      band: d.qual.band,
      priority: d.priority,
      notes: d.notes,
      disqualified: d.qual.disqualified,
    };
  });

  let open = 0;
  let hot = 0;
  let overdue = 0;
  let closed = 0;
  for (const l of leads) {
    const isOpen = !l.terminal && !l.disqualified;
    if (isOpen) {
      open++;
      if (l.band === "hot") hot++;
      if (l.nextTouch && l.nextTouch < todayStr) overdue++;
    }
    if (l.terminal === "won") closed++;
  }

  return { leads, summary: { total: leads.length, open, hot, overdue, closed } };
}
