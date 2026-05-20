import { VAULT_PATH } from "@/lib/vault/paths";
import { promises as fs } from "node:fs";
import path from "node:path";
import { NextResponse } from "next/server";

export const dynamic = "force-dynamic";
export const revalidate = 0;

const EMPTY = {
  online: false,
  started_at: null,
  main: "offline",
  last_wake: null,
  last_utterance: null,
  last_response: null,
  mic_amp: 0,
  tts_amp: 0,
  agents: {
    mercedes: { state: "idle", last_run: null, last_brief: null, last_error: null },
    aston:    { state: "idle", last_run: null, last_brief: null, last_error: null },
    bugatti:  { state: "idle", last_run: null, last_brief: null, last_error: null },
    ferrari:  { state: "idle", last_run: null, last_brief: null, last_error: null },
    bmw:      { state: "idle", last_run: null, last_brief: null, last_error: null },
  },
};

export async function GET() {
  if (!VAULT_PATH) {
    return NextResponse.json(EMPTY, { headers: { "cache-control": "no-store" } });
  }
  const statusFile = path.join(VAULT_PATH, "jarvis-voice", "runtime", "status.json");
  try {
    const raw = await fs.readFile(statusFile, "utf-8");
    const data = JSON.parse(raw);
    return NextResponse.json(data, { headers: { "cache-control": "no-store" } });
  } catch {
    return NextResponse.json(EMPTY, { headers: { "cache-control": "no-store" } });
  }
}
