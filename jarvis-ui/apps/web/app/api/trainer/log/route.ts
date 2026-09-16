/**
 * POST /api/trainer/log — score one rep and append it to the store.
 *
 * STATE-CHANGING: writes areas/sales-trainer/reps/YYYY-MM.jsonl, which is the
 * only input the learning layer's posteriors and trends are built from. Guarded
 * first thing (Ultron's rule: guard before any work) — a hostile page that could
 * reach this route could poison the training signal with fabricated reps, and
 * because every downstream number is an average, the poisoning would be
 * invisible in the output.
 *
 * SCORING IS DELEGATED to bin/trainer/log_rep.py, which calls score.py. There is
 * exactly ONE scorer in this system and it is the Python one. A TypeScript
 * reimplementation would drift from it — different tokenizer, different regex
 * dialect, different rounding — and then a rep scored in the cockpit and the
 * same rep scored at the CLI would disagree, with no way to tell which is right.
 *
 * Body: { persona: {...}, turns: [{speaker, text}], note?, mode? }
 */
import path from "node:path";
import { requireCockpitRequest } from "@/lib/cockpitGuard";
import { getVaultPath } from "@/lib/vault";

export const dynamic = "force-dynamic";

const MAX_TURNS = 24;
const MAX_TEXT = 2500;

export async function POST(req: Request) {
  const blocked = requireCockpitRequest(req);
  if (blocked) return blocked;

  let body: { persona?: unknown; turns?: unknown; note?: unknown; mode?: unknown };
  try {
    body = (await req.json()) as typeof body;
  } catch {
    return Response.json({ ok: false, error: "invalid JSON body" }, { status: 400 });
  }

  const turnsRaw = Array.isArray(body.turns) ? body.turns : [];
  const turns = turnsRaw
    .slice(0, MAX_TURNS * 3)
    .filter((t): t is { speaker: string; text: string } => {
      if (!t || typeof t !== "object") return false;
      const o = t as Record<string, unknown>;
      return (o.speaker === "rep" || o.speaker === "prospect") && typeof o.text === "string" && !!o.text.trim();
    })
    .slice(0, MAX_TURNS)
    .map((t) => ({ speaker: t.speaker, text: t.text.trim().slice(0, MAX_TEXT) }));

  if (turns.length === 0) {
    return Response.json({ ok: false, error: "a rep with no turns is not a rep" }, { status: 400 });
  }
  if (!body.persona || typeof body.persona !== "object") {
    return Response.json({ ok: false, error: "persona is required" }, { status: 400 });
  }

  const mode = body.mode === "gauntlet" || body.mode === "drill" ? body.mode : "rep";
  const note = typeof body.note === "string" ? body.note.slice(0, 400) : "";

  const repo = getVaultPath();
  const { execFile } = await import("child_process");

  const payload = JSON.stringify({ persona: body.persona, turns });

  // log_rep.py re-runs the scrub gate on the persona and REFUSES (non-zero exit)
  // if identifying data survived. That refusal is surfaced to the client as-is
  // rather than swallowed — a silent scrub failure is how identity ends up in a
  // store that later feeds a prompt.
  const result = await new Promise<{ code: number; out: string; err: string }>((resolve) => {
    const child = execFile(
      "python",
      [path.join(repo, "bin/trainer/log_rep.py"), "--stdin", "--mode", mode, "--note", note],
      { cwd: repo, timeout: 20_000, maxBuffer: 4 * 1024 * 1024 },
      (error, stdout, stderr) => {
        resolve({
          code: error ? ((error as NodeJS.ErrnoException & { code?: number }).code ?? 1) : 0,
          out: String(stdout ?? ""),
          err: String(stderr ?? ""),
        });
      },
    );
    child.stdin?.end(payload);
  });

  if (result.code !== 0) {
    return Response.json(
      { ok: false, error: result.err.trim() || "log_rep.py refused the rep", stdout: result.out },
      { status: 422 },
    );
  }

  return Response.json({ ok: true, report: result.out.trim() }, { headers: { "cache-control": "no-store" } });
}
