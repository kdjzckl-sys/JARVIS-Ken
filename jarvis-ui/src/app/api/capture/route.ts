import { FILES } from "@/lib/vault/paths";
import { appendToVaultFile } from "@/lib/vault/write";
import { NextResponse } from "next/server";

export const dynamic = "force-dynamic";

interface Body {
  text?: string;
  tag?: "DECISION" | null;
}

export async function POST(req: Request) {
  let body: Body;
  try {
    body = (await req.json()) as Body;
  } catch {
    return NextResponse.json({ ok: false, error: "Invalid JSON." }, { status: 400 });
  }
  const text = (body.text ?? "").trim();
  if (!text) {
    return NextResponse.json({ ok: false, error: "Empty text." }, { status: 400 });
  }

  const ts = new Date().toISOString().replace("T", " ").slice(0, 16);
  const tagPart = body.tag === "DECISION" ? " [DECISION]" : "";
  const entry = `- [${ts}]${tagPart} ${text}`;

  try {
    const result = await appendToVaultFile(FILES.inbox(), entry);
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
