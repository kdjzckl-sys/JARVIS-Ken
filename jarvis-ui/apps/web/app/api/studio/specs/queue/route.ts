import { promises as fs } from "fs";
import path from "path";
import { randomBytes } from "crypto";
import { NextResponse } from "next/server";
import { getVaultPath } from "@/lib/vault";
import { brandFromParam, listSpecs, updateSpec } from "@/lib/studio/store";
import { requireCockpitRequest } from "@/lib/cockpitGuard";

export const dynamic = "force-dynamic";

/**
 * POST /api/studio/specs/queue — push a `ready` spec into the Remotion reel
 * render queue at `areas/reels/queue/<id>/`.
 *
 * This is the seam between "the plan" and "the pixels". The studio produces the
 * edit spec; the reel factory renders it; Kenneth posts it. Nothing here renders
 * or publishes anything.
 *
 * The queue entry mirrors the shape enqueue.mjs writes — `{id, slug, title,
 * brand, template, platforms, status, caption, hashtags, createdAt, updatedAt}`
 * plus the full spec — because `bin/loops/gates/content-drop.ps1` counts entries
 * by `brand` + `status` + `createdAt` for the auctus-content / altego-content
 * goal gates. Status is **"queued"**, NOT "rendered": the gate deliberately only
 * counts rendered reels, and a spec that has not been through Remotion is not a
 * deliverable reel. Writing "rendered" here would green the content gate with
 * files that are plans, not videos — exactly the kind of false-green this repo
 * has been bitten by before.
 */

function slugify(s: string): string {
  return s.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "").slice(0, 48);
}

export async function POST(req: Request) {
  // CSRF — the highest-authority route in /studio: it writes into
  // areas/reels/queue/<id>/, which the Remotion renderer later picks up and
  // executes. A hostile page must not be able to make the server seed that queue.
  const blocked = requireCockpitRequest(req);
  if (blocked) return blocked;

  const brand = brandFromParam(new URL(req.url).searchParams.get("brand"));
  let body: Record<string, unknown>;
  try {
    body = (await req.json()) as Record<string, unknown>;
  } catch {
    return NextResponse.json({ ok: false, error: "bad json" }, { status: 400 });
  }
  const id = String(body.id ?? "");
  if (!id) return NextResponse.json({ ok: false, error: "need id" }, { status: 400 });

  const spec = (await listSpecs(brand)).find((s) => s.id === id);
  if (!spec) return NextResponse.json({ ok: false, error: "not found" }, { status: 404 });
  // Already-queued is checked FIRST. Queueing flips status to "queued", so a
  // second call would otherwise trip the status guard below and report
  // 'spec is "queued" - mark it ready before queueing' — technically a refusal,
  // but it tells you to do the wrong thing. Duplicate submission deserves its
  // own honest 409.
  if (spec.queued_reel_id) {
    return NextResponse.json(
      { ok: false, error: "already queued", queued_reel_id: spec.queued_reel_id },
      { status: 409 },
    );
  }
  if (spec.status !== "ready") {
    return NextResponse.json(
      { ok: false, error: `spec is "${spec.status}" - mark it ready before queueing` },
      { status: 400 },
    );
  }

  const slug = slugify(spec.episode_label) || "spec";
  const reelId = `${brand}-${slug}-${randomBytes(3).toString("hex")}`;
  const dir = path.join(getVaultPath(), "areas", "reels", "queue", reelId);
  await fs.mkdir(dir, { recursive: true });

  const ts = new Date().toISOString();
  const title = spec.title_options?.[0]?.text ?? spec.episode_label;
  const status = {
    id: reelId,
    slug,
    title,
    brand,
    template: "studio-spec",
    platforms: (spec.platform_variants ?? []).map((v) => v.platform),
    status: "queued",
    caption: spec.caption_srt ? "" : "",
    hashtags: [] as string[],
    source: "studio",
    studio_spec_id: spec.id,
    createdAt: ts,
    updatedAt: ts,
  };
  await fs.writeFile(path.join(dir, "status.json"), JSON.stringify(status, null, 2), "utf8");
  await fs.writeFile(path.join(dir, "spec.json"), JSON.stringify(spec, null, 2), "utf8");
  if (spec.caption_srt) {
    await fs.writeFile(path.join(dir, "captions.srt"), spec.caption_srt, "utf8");
  }

  await updateSpec(brand, spec.id, { status: "queued", queued_reel_id: reelId });
  return NextResponse.json({ ok: true, reelId, dir: `areas/reels/queue/${reelId}` });
}
