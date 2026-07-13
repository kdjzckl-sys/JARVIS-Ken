import { NextResponse } from "next/server";
import {
  assignGoal,
  setGoalStatus,
  removeGoal,
  isValidSlug,
  GoalWriteError,
} from "@/lib/goalsWrite";
import { requireCockpitRequest } from "@/lib/cockpitGuard";

export const dynamic = "force-dynamic";

/**
 * Per-goal mutations on the repo-root goals/ layer:
 *   PATCH  { owner?, verify?, status? }  → reassign owner/verify or flip lifecycle
 *   DELETE                                → archive to goals/done/ (reversible)
 *
 * Both guarded — filesystem writes with the cockpit's ambient authority.
 */

interface PatchBody {
  owner?: string;
  verify?: string | null;
  status?: string;
}

export async function PATCH(req: Request, { params }: { params: Promise<{ slug: string }> }) {
  const blocked = requireCockpitRequest(req);
  if (blocked) return blocked;

  const { slug } = await params;
  if (!isValidSlug(slug)) {
    return NextResponse.json({ ok: false, error: "invalid slug" }, { status: 400 });
  }

  let body: PatchBody;
  try {
    body = (await req.json()) as PatchBody;
  } catch {
    return NextResponse.json({ ok: false, error: "invalid JSON body" }, { status: 400 });
  }

  try {
    if (body.status !== undefined) {
      const res = await setGoalStatus(slug, body.status);
      return NextResponse.json(res);
    }
    if (body.owner !== undefined || body.verify !== undefined) {
      const res = await assignGoal(slug, { owner: body.owner, verify: body.verify });
      return NextResponse.json(res);
    }
    return NextResponse.json(
      { ok: false, error: "nothing to update (owner | verify | status)" },
      { status: 400 },
    );
  } catch (e) {
    const msg = e instanceof GoalWriteError ? e.message : "update failed";
    const status = e instanceof GoalWriteError ? 400 : 500;
    return NextResponse.json({ ok: false, error: msg }, { status });
  }
}

export async function DELETE(req: Request, { params }: { params: Promise<{ slug: string }> }) {
  const blocked = requireCockpitRequest(req);
  if (blocked) return blocked;

  const { slug } = await params;
  if (!isValidSlug(slug)) {
    return NextResponse.json({ ok: false, error: "invalid slug" }, { status: 400 });
  }

  try {
    const res = await removeGoal(slug);
    return NextResponse.json(res);
  } catch (e) {
    const msg = e instanceof GoalWriteError ? e.message : "remove failed";
    const status = e instanceof GoalWriteError ? 404 : 500;
    return NextResponse.json({ ok: false, error: msg }, { status });
  }
}
