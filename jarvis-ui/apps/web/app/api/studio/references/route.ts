import { NextResponse } from "next/server";
import { addReference, brandFromParam, deleteReference, listReferences } from "@/lib/studio/store";
import { ingestReference } from "@/lib/studio/ingest";
import { requireCockpitRequest } from "@/lib/cockpitGuard";
import type { StudioSource } from "@/lib/studio/types";

export const dynamic = "force-dynamic";

/**
 * Studio references — the corpus the style profile and hook library are built
 * from. `source:"own"` rows are Kenneth's own posts (what his voice IS);
 * `source:"competitor"` rows are reference material (what to steal structurally).
 *
 * POST accepts a URL and best-effort enriches it (YouTube oEmbed + public
 * timedtext captions, or universal oEmbed). Enrichment DEGRADES: Instagram has
 * no free API, so IG captions/metrics must be pasted in the `content` field —
 * the route never fabricates a caption or a metric it could not fetch.
 */

const MAX_CONTENT = 200_000; // a full transcript paste, bounded

export async function GET(req: Request) {
  const brand = brandFromParam(new URL(req.url).searchParams.get("brand"));
  return NextResponse.json({ ok: true, brand, references: await listReferences(brand) });
}

export async function POST(req: Request) {
  // CSRF — state-changing, and it takes a caller-supplied URL that the SERVER
  // then fetches for enrichment. Unguarded that is both a write primitive and an
  // outbound-request primitive driven from a hostile page.
  const blocked = requireCockpitRequest(req);
  if (blocked) return blocked;

  const brand = brandFromParam(new URL(req.url).searchParams.get("brand"));
  let body: Record<string, unknown>;
  try {
    body = (await req.json()) as Record<string, unknown>;
  } catch {
    return NextResponse.json({ ok: false, error: "bad json" }, { status: 400 });
  }

  const source: StudioSource = body.source === "competitor" ? "competitor" : "own";
  const platform = String(body.platform ?? "web").slice(0, 40);
  const url = body.url ? String(body.url).slice(0, 2000) : null;
  const handle = body.handle ? String(body.handle).slice(0, 120) : null;
  let title = body.title ? String(body.title).slice(0, 500) : null;
  let content = body.content ? String(body.content).slice(0, MAX_CONTENT) : null;
  let metrics = (body.metrics as Record<string, unknown> | undefined) ?? null;
  const tags = Array.isArray(body.tags) ? body.tags.map(String).slice(0, 20) : null;

  if (!url && !content) {
    return NextResponse.json(
      { ok: false, error: "need a url or pasted content" },
      { status: 400 },
    );
  }

  // Best-effort enrichment. safeFetch inside ingestReference blocks private-IP /
  // non-http targets, so a hostile URL can't turn this into an SSRF pivot.
  let fetched = false;
  if (url) {
    try {
      const got = await ingestReference(url, platform);
      fetched = got.fetched;
      if (!title && got.title) title = got.title;
      if (!content && got.content) content = got.content;
      if (!metrics && got.metrics) metrics = got.metrics;
    } catch {
      // Enrichment is best-effort by design — a blocked or dead URL still
      // stores the reference with whatever Kenneth supplied.
    }
  }

  const row = await addReference(brand, {
    source, platform, url, handle, title, content, metrics, tags,
  });
  return NextResponse.json({ ok: true, reference: row, fetched });
}

export async function DELETE(req: Request) {
  // CSRF — destructive (removes a reference from the corpus).
  const blocked = requireCockpitRequest(req);
  if (blocked) return blocked;

  const u = new URL(req.url);
  const brand = brandFromParam(u.searchParams.get("brand"));
  const id = u.searchParams.get("id");
  if (!id) return NextResponse.json({ ok: false, error: "need id" }, { status: 400 });
  const gone = await deleteReference(brand, id);
  return NextResponse.json({ ok: gone }, { status: gone ? 200 : 404 });
}
