/**
 * GET /api/os          -- all five OSes: manifest + 30-day health.
 * GET /api/os?id=forge -- one (id or codename).
 *
 * Thin layer over lib/os. Class C -- manifests + health.py, no model, no spend.
 */
import { NextResponse } from "next/server";
import { getAllOs, getOs, resolveOsSlug } from "@/lib/os";

export const dynamic = "force-dynamic";

export async function GET(req: Request) {
  const slug = new URL(req.url).searchParams.get("id");
  try {
    if (!slug) return NextResponse.json(await getAllOs());
    const id = await resolveOsSlug(slug);
    if (!id) return NextResponse.json({ error: `no OS named ${slug}` }, { status: 404 });
    return NextResponse.json(await getOs(id));
  } catch (err) {
    return NextResponse.json(
      { error: err instanceof Error ? err.message : "failed to read the OS layer" },
      { status: 500 },
    );
  }
}
