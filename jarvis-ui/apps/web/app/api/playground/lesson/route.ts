import { NextResponse } from "next/server";
import { getLesson } from "@/lib/playground";

export const dynamic = "force-dynamic";

/**
 * Serve one taught lesson's markdown to /learn. Query: ?track=&skill=. This is
 * the teach-first surface — you read the lesson before drilling the skill. The
 * client renders it with renderMarkdownSafe (escape-first), so the raw markdown
 * is safe to ship as-is.
 */
export async function GET(req: Request) {
  try {
    const url = new URL(req.url);
    const track = url.searchParams.get("track") ?? "";
    const skill = url.searchParams.get("skill") ?? "";
    if (!track || !skill) {
      return NextResponse.json({ ok: false, error: "track and skill required" }, { status: 400 });
    }
    const markdown = await getLesson(track, skill);
    if (markdown === null) {
      return NextResponse.json({ ok: false, error: "no lesson yet" }, { status: 404 });
    }
    return NextResponse.json({ ok: true, markdown });
  } catch {
    return NextResponse.json({ ok: false, error: "lesson failed" }, { status: 500 });
  }
}
