// characters/registry.json (pipeline-owned). Shape per contracts/characters.md.
import fs from "node:fs";
import path from "node:path";
import { ROOT, readJson, writeJsonAtomic, etNow } from "./common.mjs";

export const REGISTRY = path.join(ROOT, "characters", "registry.json");
export const IDS = ["barry", "margot", "gus", "lolo", "interviewer", "narrator"];

export function loadRegistry() {
  let reg = {};
  try { reg = readJson(REGISTRY); } catch {}
  for (const id of IDS) {
    reg[id] ||= { anchor: null, anchor_sha256: null, voice_provider: null, voice_id: null, voice_model_id: null, locked_at: null };
  }
  return reg;
}

export function patchRegistry(id, patch) {
  const reg = loadRegistry();
  reg[id] = { ...reg[id], ...patch, locked_at: etNow() };
  writeJsonAtomic(REGISTRY, reg);
  return reg[id];
}
