import { NextResponse } from "next/server";
import { readAreaState } from "@/lib/vault";

export const dynamic = "force-dynamic";

export async function GET(
  _req: Request,
  { params }: { params: Promise<{ slug: string[] }> },
) {
  const { slug } = await params;
  const raw = await readAreaState(slug.join("/"));
  if (!raw) {
    return NextResponse.json({ raw: null }, { status: 404 });
  }
  return NextResponse.json({ raw });
}
