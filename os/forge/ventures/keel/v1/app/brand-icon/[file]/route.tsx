import { ImageResponse } from "next/og";
import { ICON_FILES, type IconFile, anyIconSvg, iconSvg } from "@/lib/brand/icons";

// The app's icons, rasterized from the brand SVGs with next/og (satori + resvg, built into Next:
// no image dependency). Prerendered at build (generateStaticParams), public, no session, no data.
//   /brand-icon/icon.svg         the vector icon for browsers that take one
//   /brand-icon/<name>.png       every size in lib/brand/icons.ts ICON_FILES

export const dynamic = "force-static";
export const dynamicParams = false;

export function generateStaticParams(): Array<{ file: string }> {
  return [...Object.keys(ICON_FILES), "icon.svg"].map((file) => ({ file }));
}

const CACHE = "public, max-age=86400, stale-while-revalidate=604800";

export async function GET(_req: Request, ctx: { params: Promise<{ file: string }> }): Promise<Response> {
  const { file } = await ctx.params;
  if (file === "icon.svg") {
    return new Response(anyIconSvg(), { headers: { "content-type": "image/svg+xml; charset=utf-8", "cache-control": CACHE } });
  }
  const spec = Object.prototype.hasOwnProperty.call(ICON_FILES, file) ? ICON_FILES[file as IconFile] : null;
  if (!spec) return new Response("Not found", { status: 404 });
  const src = `data:image/svg+xml;base64,${Buffer.from(iconSvg(spec.variant)).toString("base64")}`;
  const img = new ImageResponse(
    (
      <div style={{ width: "100%", height: "100%", display: "flex" }}>
        {/* eslint-disable-next-line @next/next/no-img-element */}
        <img src={src} width={spec.size} height={spec.size} alt="" />
      </div>
    ),
    { width: spec.size, height: spec.size, headers: { "cache-control": CACHE } },
  );
  return img;
}
