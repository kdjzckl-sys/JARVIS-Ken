import { createReadStream } from "fs";
import { promises as fs } from "fs";
import { Readable } from "stream";
import { resolveReelVideoPath, safeId } from "@/lib/reels";

export const dynamic = "force-dynamic";
// Node runtime — we stream a file off disk with createReadStream + Range.
export const runtime = "nodejs";

/**
 * Streams a reel's reel.mp4 with HTTP Range support so the inline player can
 * seek. Fail-closed on every untrusted input:
 *   - id must match ^[a-zA-Z0-9_-]+$ (safeId)
 *   - resolved path is confirmed to stay inside the reels queue dir
 *   - missing file → clean 404, never a stack trace or path
 * Pass ?download=1 for an attachment Content-Disposition (the publish handoff).
 */
export async function GET(req: Request, { params }: { params: Promise<{ id: string }> }) {
  const { id } = await params;
  const clean = safeId(id);
  if (!clean) return new Response("Not found", { status: 404 });

  const filePath = resolveReelVideoPath(clean);
  if (!filePath) return new Response("Not found", { status: 404 });

  let size: number;
  try {
    const st = await fs.stat(filePath);
    if (!st.isFile()) return new Response("Not found", { status: 404 });
    size = st.size;
  } catch {
    return new Response("Not found", { status: 404 });
  }

  const download = new URL(req.url).searchParams.get("download") === "1";
  const disposition = download
    ? `attachment; filename="${clean}.mp4"`
    : `inline; filename="${clean}.mp4"`;

  const baseHeaders: Record<string, string> = {
    "Content-Type": "video/mp4",
    "Accept-Ranges": "bytes",
    "Content-Disposition": disposition,
    "Cache-Control": "no-store",
  };

  const range = req.headers.get("range");
  if (range) {
    const match = /^bytes=(\d*)-(\d*)$/.exec(range.trim());
    if (!match || (match[1] === "" && match[2] === "")) {
      return new Response("Invalid range", {
        status: 416,
        headers: { "Content-Range": `bytes */${size}` },
      });
    }

    let start = match[1] === "" ? NaN : parseInt(match[1], 10);
    let end = match[2] === "" ? NaN : parseInt(match[2], 10);

    if (Number.isNaN(start)) {
      // suffix range: bytes=-N → last N bytes
      start = Math.max(0, size - end);
      end = size - 1;
    } else if (Number.isNaN(end)) {
      end = size - 1;
    }

    if (start > end || start < 0 || start >= size) {
      return new Response("Range not satisfiable", {
        status: 416,
        headers: { "Content-Range": `bytes */${size}` },
      });
    }
    end = Math.min(end, size - 1);

    const stream = createReadStream(filePath, { start, end });
    const webStream = Readable.toWeb(stream) as ReadableStream<Uint8Array>;
    return new Response(webStream, {
      status: 206,
      headers: {
        ...baseHeaders,
        "Content-Range": `bytes ${start}-${end}/${size}`,
        "Content-Length": String(end - start + 1),
      },
    });
  }

  const stream = createReadStream(filePath);
  const webStream = Readable.toWeb(stream) as ReadableStream<Uint8Array>;
  return new Response(webStream, {
    status: 200,
    headers: { ...baseHeaders, "Content-Length": String(size) },
  });
}
