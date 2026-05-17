import { FILES } from "@/lib/vault/paths";
import { appendToVaultFile } from "@/lib/vault/write";
import { todayIso } from "@/lib/utils";
import { NextResponse } from "next/server";

export const dynamic = "force-dynamic";

interface Body {
  block?: string;
  hit?: "y" | "n" | "partial";
  note?: string;
}

/**
 * Append a /block-end style row to today's daily note. Append-only on purpose
 * — this UI never overwrites a journal file; it adds to it. Claude Code's
 * /block-end can do the structured edit later; this is the quick mark.
 */
export async function POST(req: Request) {
  let body: Body;
  try {
    body = (await req.json()) as Body;
  } catch {
    return NextResponse.json({ ok: false, error: "Invalid JSON." }, { status: 400 });
  }
  const block = (body.block ?? "").trim();
  const hit = body.hit;
  if (!block || !hit) {
    return NextResponse.json(
      { ok: false, error: "block and hit are required." },
      { status: 400 },
    );
  }

  const ts = new Date().toISOString().replace("T", " ").slice(0, 16);
  const lines = [
    "",
    `### ${ts.slice(11)} — ${block}`,
    `- Hit: ${hit}`,
  ];
  if (body.note) lines.push(`- What happened: ${body.note.trim()}`);
  const entry = lines.join("\n");

  try {
    const result = await appendToVaultFile(FILES.journalDaily(todayIso()), entry);
    return NextResponse.json({ ok: true, filepath: result.filepath });
  } catch (err) {
    return NextResponse.json(
      {
        ok: false,
        error: err instanceof Error ? err.message : "Write failed.",
      },
      { status: 500 },
    );
  }
}
