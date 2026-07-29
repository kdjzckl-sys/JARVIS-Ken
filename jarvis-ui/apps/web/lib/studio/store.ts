import { promises as fs } from "fs";
import path from "path";
import { randomUUID } from "crypto";
import { getVaultPath } from "../vault";
import type {
  Brand,
  StudioHook,
  StudioReference,
  StudioSpec,
  StudioStyleProfile,
} from "./types";
import { isBrand } from "./types";

/**
 * Flat-file store for the studio, one directory per brand:
 *
 *   areas/studio/<brand>/references.json
 *   areas/studio/<brand>/hooks.json
 *   areas/studio/<brand>/specs.json
 *   areas/studio/<brand>/profile.json
 *
 * Why flat files and not Supabase (which the WOW original used): everything else
 * jarvis-ui reads is vault state, the corpus is small (tens of references, not
 * millions), and it keeps the studio working with zero credentials. The
 * 2026-07-28 restore that wiped every gitignored file — and with it the WOW
 * cockpit's Supabase key — is the argument: a tool that needs a secret to show
 * you your own notes is a tool that breaks.
 *
 * Writes are atomic (temp file + rename) with a retry, because a concurrent
 * reader on Windows can hold a share lock and make a bare rename throw EPERM —
 * the exact failure that silently dropped pipeline notes (see the deals.json
 * rename-drop bug).
 */

const STUDIO_ROOT = () => path.join(getVaultPath(), "areas", "studio");

function brandDir(brand: Brand): string {
  // `brand` is a validated union, never raw user input — but resolve and confine
  // anyway so a future caller can't turn this into a traversal.
  const dir = path.resolve(STUDIO_ROOT(), brand);
  const root = STUDIO_ROOT();
  const rootSep = root.endsWith(path.sep) ? root : root + path.sep;
  if (!dir.startsWith(rootSep)) throw new Error("bad brand path");
  return dir;
}

async function readJson<T>(brand: Brand, file: string, fallback: T): Promise<T> {
  try {
    const raw = await fs.readFile(path.join(brandDir(brand), file), "utf8");
    // Strip a UTF-8 BOM — PowerShell writes one by default and JSON.parse
    // rejects it, which is how a whole verified store got read as empty once.
    return JSON.parse(raw.replace(/^﻿/, "")) as T;
  } catch {
    return fallback;
  }
}

async function writeJson(brand: Brand, file: string, data: unknown): Promise<void> {
  const dir = brandDir(brand);
  await fs.mkdir(dir, { recursive: true });
  const target = path.join(dir, file);
  const tmp = `${target}.${process.pid}.tmp`;
  await fs.writeFile(tmp, JSON.stringify(data, null, 2), "utf8");
  for (let attempt = 0; ; attempt++) {
    try {
      await fs.rename(tmp, target);
      return;
    } catch (err) {
      if (attempt >= 4) {
        await fs.rm(tmp, { force: true });
        throw err;
      }
      await new Promise((r) => setTimeout(r, 40 * (attempt + 1)));
    }
  }
}

export function nowIso(): string {
  return new Date().toISOString();
}

export function newId(): string {
  return randomUUID();
}

/** Parse a `?brand=` param, defaulting to Alt. Ego (the bigger bet). */
export function brandFromParam(raw: string | null): Brand {
  return isBrand(raw) ? raw : "altego";
}

// ── references ────────────────────────────────────────────────────────────
export async function listReferences(brand: Brand): Promise<StudioReference[]> {
  return readJson<StudioReference[]>(brand, "references.json", []);
}

export async function addReference(
  brand: Brand,
  ref: Omit<StudioReference, "id" | "brand" | "created_at" | "updated_at">,
): Promise<StudioReference> {
  const all = await listReferences(brand);
  const ts = nowIso();
  const row: StudioReference = { ...ref, id: newId(), brand, created_at: ts, updated_at: ts };
  all.unshift(row);
  await writeJson(brand, "references.json", all);
  return row;
}

export async function deleteReference(brand: Brand, id: string): Promise<boolean> {
  const all = await listReferences(brand);
  const next = all.filter((r) => r.id !== id);
  if (next.length === all.length) return false;
  await writeJson(brand, "references.json", next);
  return true;
}

// ── hooks ─────────────────────────────────────────────────────────────────
export async function listHooks(brand: Brand): Promise<StudioHook[]> {
  return readJson<StudioHook[]>(brand, "hooks.json", []);
}

/** Replace the mined set for a brand. Mining is idempotent over the corpus, so
 *  a full replace is correct and avoids unbounded duplicate accumulation. */
export async function putHooks(brand: Brand, hooks: StudioHook[]): Promise<void> {
  await writeJson(brand, "hooks.json", hooks);
}

// ── style profile ─────────────────────────────────────────────────────────
export async function getProfile(brand: Brand): Promise<StudioStyleProfile | null> {
  return readJson<StudioStyleProfile | null>(brand, "profile.json", null);
}

export async function putProfile(brand: Brand, profile: StudioStyleProfile): Promise<void> {
  await writeJson(brand, "profile.json", profile);
}

// ── specs ─────────────────────────────────────────────────────────────────
export async function listSpecs(brand: Brand): Promise<StudioSpec[]> {
  return readJson<StudioSpec[]>(brand, "specs.json", []);
}

export async function addSpec(brand: Brand, spec: StudioSpec): Promise<StudioSpec> {
  const all = await listSpecs(brand);
  all.unshift(spec);
  await writeJson(brand, "specs.json", all);
  return spec;
}

export async function updateSpec(
  brand: Brand,
  id: string,
  patch: Partial<StudioSpec>,
): Promise<StudioSpec | null> {
  const all = await listSpecs(brand);
  const i = all.findIndex((s) => s.id === id);
  if (i === -1) return null;
  all[i] = { ...all[i], ...patch, id: all[i].id, brand, updated_at: nowIso() };
  await writeJson(brand, "specs.json", all);
  return all[i];
}
