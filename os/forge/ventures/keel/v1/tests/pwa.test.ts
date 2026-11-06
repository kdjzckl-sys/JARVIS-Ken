import fs from "node:fs";
import path from "node:path";
import { describe, expect, it } from "vitest";
import manifest from "@/app/manifest";
import { metadata, viewport } from "@/app/layout";
import { BRAND, BULB_D, FAVICON_BULB_D, FAVICON_FIN_D, FIN_D, ICON_FILES, iconSvg } from "@/lib/brand/icons";
import { iosSupportsPush, iosVersion } from "@/lib/client/device";

// The installable app: icons from the brand SVGs, the manifest and the iOS meta. The service
// worker has its own file (tests/service-worker.test.ts).

const BRAND_LOGO = path.join(process.cwd(), "..", "brand", "logo");
const brand = (f: string) => fs.readFileSync(path.join(BRAND_LOGO, f), "utf8");

describe("icons come from the brand kit", () => {
  it("every path and color the app draws is in the brand SVGs (no drift)", () => {
    const icon = brand("keel-app-icon.svg");
    const maskable = brand("keel-app-icon-maskable.svg");
    for (const svg of [icon, maskable]) {
      expect(svg).toContain(FIN_D);
      expect(svg).toContain(BULB_D);
      for (const c of [BRAND.bg, BRAND.surface, BRAND.ink, BRAND.ballast]) expect(svg).toContain(c);
    }
    expect(icon).toContain('rx="112"');
    expect(brand("keel-symbol-on-dark.svg")).toContain(FIN_D);
    const fav = brand("keel-favicon-16.svg");
    expect(fav).toContain(FAVICON_FIN_D);
    expect(fav).toContain(FAVICON_BULB_D);
    // The maskable composition the app renders is the brand file's, element for element.
    const shapes = (s: string) => (s.match(/<(rect|path)\b[^>]*>/g) ?? []).map((t) => t.replace(/\s+/g, " ").replace(/\s*\/>$/, "/>"));
    expect(shapes(iconSvg("maskable"))).toEqual(shapes(maskable));
  });

  function pngSize(buf: Buffer): { w: number; h: number } {
    expect(buf.subarray(0, 8).equals(Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]))).toBe(true);
    return { w: buf.readUInt32BE(16), h: buf.readUInt32BE(20) };
  }

  it("the icon route rasterizes every PNG at its declared size, serves the SVG, and 404s anything else", async () => {
    const { GET, generateStaticParams } = await import("@/app/brand-icon/[file]/route");
    expect(generateStaticParams().map((p) => p.file).sort()).toEqual([...Object.keys(ICON_FILES), "icon.svg"].sort());
    const get = (file: string) => GET(new Request(`http://localhost/brand-icon/${file}`), { params: Promise.resolve({ file }) });
    for (const [file, spec] of [["apple-180.png", ICON_FILES["apple-180.png"]], ["maskable-192.png", ICON_FILES["maskable-192.png"]]] as const) {
      const res = await get(file);
      expect(res.status).toBe(200);
      expect(res.headers.get("content-type")).toBe("image/png");
      expect(pngSize(Buffer.from(await res.arrayBuffer()))).toEqual({ w: spec.size, h: spec.size });
    }
    const svg = await get("icon.svg");
    expect(svg.headers.get("content-type")).toContain("image/svg+xml");
    expect(await svg.text()).toContain(BULB_D);
    expect((await get("../../etc/passwd")).status).toBe(404);
    expect((await get("constructor")).status).toBe(404);
  }, 60_000);
});

describe("the manifest and the iOS meta make it installable", () => {
  const m = manifest();

  it("has every field an install needs, brand colors, and any + maskable icons from the route", () => {
    expect(m).toMatchObject({ id: "/", name: "Keel", short_name: "Keel", start_url: "/", scope: "/", display: "standalone" });
    expect(m.background_color).toBe(BRAND.bg);
    expect(m.theme_color).toBe(BRAND.bg);
    const icons = m.icons ?? [];
    for (const purpose of ["any", "maskable"]) {
      for (const size of ["192x192", "512x512"]) {
        expect(icons.some((i) => i.purpose === purpose && i.sizes === size && i.type === "image/png"), `${purpose} ${size}`).toBe(true);
      }
    }
    for (const i of icons) {
      const file = i.src.replace(/^\/brand-icon\//, "");
      expect(file === "icon.svg" || file in ICON_FILES, i.src).toBe(true);
      if (i.type === "image/png") expect(i.sizes).toBe(`${ICON_FILES[file as keyof typeof ICON_FILES].size}x${ICON_FILES[file as keyof typeof ICON_FILES].size}`);
    }
  });

  it("layout: apple-touch-icon at 180, standalone on iOS, viewport-fit=cover", () => {
    const apple = (metadata.icons as unknown as { apple: Array<{ url: string; sizes: string }> }).apple;
    expect(apple).toEqual([expect.objectContaining({ url: "/brand-icon/apple-180.png", sizes: "180x180" })]);
    expect(metadata.appleWebApp).toMatchObject({ capable: true, title: "Keel", statusBarStyle: "black-translucent" });
    expect(metadata.other).toMatchObject({ "apple-mobile-web-app-capable": "yes" });
    expect(viewport).toMatchObject({ viewportFit: "cover", themeColor: BRAND.bg });
  });

  it("iOS push needs 16.4+ (read from the user agent)", () => {
    const ua = (v: string) => `Mozilla/5.0 (iPhone; CPU iPhone OS ${v} like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.0 Mobile/15E148 Safari/604.1`;
    expect(iosVersion(ua("16_3"))).toEqual([16, 3]);
    expect(iosSupportsPush(iosVersion(ua("16_3")))).toBe(false);
    expect(iosSupportsPush(iosVersion(ua("16_4")))).toBe(true);
    expect(iosSupportsPush(iosVersion(ua("18_1")))).toBe(true);
    expect(iosSupportsPush(iosVersion(ua("15_8")))).toBe(false);
  });
});
