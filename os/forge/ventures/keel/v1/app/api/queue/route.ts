import type { NextRequest } from "next/server";
import { sessionFromRequest } from "@/lib/auth/request";
import { devToolsEnabled, sendEnabled, userMonthlyBudgetUsd } from "@/lib/config";
import { getDb } from "@/lib/db";
import { json, unauthorized } from "@/lib/http/guard";
import { listQueue } from "@/lib/queue/repo";
import { wiredExecutorName } from "@/lib/runtime";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

export async function GET(req: NextRequest) {
  const session = await sessionFromRequest(req);
  if (!session) return unauthorized();
  const view = await listQueue(await getDb(), session.userId, {
    now: new Date(),
    sendEnabled: sendEnabled(),
    executor: wiredExecutorName(),
    devTools: devToolsEnabled(),
    defaultBudgetUsd: userMonthlyBudgetUsd(),
  });
  return json(view);
}
