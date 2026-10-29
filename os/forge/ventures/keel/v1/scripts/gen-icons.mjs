// Generates the PWA icons locally from the Keel mark (the council prototype's SVG geometry):
// a supersampled polygon rasterizer and a minimal PNG encoder, Node built-ins only.
// Run: npm run icons   Output: public/icons/*.png + icon.svg
import fs from "node:fs";
import path from "node:path";
import zlib from "node:zlib";

const OUT = path.join(process.cwd(), "public", "icons");
const HARBOR = [0x0f, 0x1f, 0x22];
const BRASS = [0xe5, 0xbc, 0x5c];
const WHITE = [0xff, 0xff, 0xff];

// The mark in its 26x26 design units.
const HULL = [[2.5, 8.5], [23.5, 8.5], [18.5, 16], [7.5, 16]];
const KEEL = [[11.6, 16], [14.4, 16], [13.8, 24], [12.2, 24]];
const WATERLINE = { y: 12.25, half: 0.625, opacity: 0.6 };
const BBOX = { x0: 2.5, x1: 23.5, y0: 8.5, y1: 24 };

function inPoly(px, py, poly) {
  let inside = false;
  for (let i = 0, j = poly.length - 1; i < poly.length; j = i++) {
    const [xi, yi] = poly[i];
    const [xj, yj] = poly[j];
    if (yi > py !== yj > py && px < ((xj - xi) * (py - yi)) / (yj - yi) + xi) inside = !inside;
  }
  return inside;
}

/** size: px; fill: fraction of the icon the mark's width takes; bg: rgb or null (transparent). */
function render(size, fill, bg, ink) {
  const unit = (fill * size) / (BBOX.x1 - BBOX.x0);
  const cx = (BBOX.x0 + BBOX.x1) / 2;
  const cy = (BBOX.y0 + BBOX.y1) / 2;
  const toUnits = (px, py) => [cx + (px - size / 2) / unit, cy + (py - size / 2) / unit];
  const S = 4;
  const rgba = Buffer.alloc(size * size * 4);
  for (let y = 0; y < size; y++) {
    for (let x = 0; x < size; x++) {
      let mark = 0;
      let line = 0;
      for (let sy = 0; sy < S; sy++) {
        for (let sx = 0; sx < S; sx++) {
          const [ux, uy] = toUnits(x + (sx + 0.5) / S, y + (sy + 0.5) / S);
          const hit = inPoly(ux, uy, HULL) || inPoly(ux, uy, KEEL);
          if (hit) {
            mark++;
            if (Math.abs(uy - WATERLINE.y) <= WATERLINE.half && ux >= 0.5 && ux <= 25.5) line++;
          }
        }
      }
      const cov = mark / (S * S);
      const cut = (line / (S * S)) * WATERLINE.opacity;
      const i = (y * size + x) * 4;
      if (bg) {
        // Mark over background, then the waterline drawn in the background colour at 60%.
        const a = cov - cut;
        for (let c = 0; c < 3; c++) rgba[i + c] = Math.round(bg[c] * (1 - a) + ink[c] * a);
        rgba[i + 3] = 255;
      } else {
        for (let c = 0; c < 3; c++) rgba[i + c] = ink[c];
        rgba[i + 3] = Math.round(255 * Math.max(0, cov - cut));
      }
    }
  }
  return rgba;
}

const CRC_TABLE = (() => {
  const t = new Uint32Array(256);
  for (let n = 0; n < 256; n++) {
    let c = n;
    for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1;
    t[n] = c >>> 0;
  }
  return t;
})();

function crc32(buf) {
  let c = 0xffffffff;
  for (const b of buf) c = CRC_TABLE[(c ^ b) & 0xff] ^ (c >>> 8);
  return (c ^ 0xffffffff) >>> 0;
}

function chunk(type, data) {
  const len = Buffer.alloc(4);
  len.writeUInt32BE(data.length);
  const td = Buffer.concat([Buffer.from(type, "ascii"), data]);
  const crc = Buffer.alloc(4);
  crc.writeUInt32BE(crc32(td));
  return Buffer.concat([len, td, crc]);
}

function png(size, rgba) {
  const stride = size * 4 + 1;
  const raw = Buffer.alloc(stride * size);
  for (let y = 0; y < size; y++) {
    raw[y * stride] = 0;
    rgba.copy(raw, y * stride + 1, y * size * 4, (y + 1) * size * 4);
  }
  const ihdr = Buffer.alloc(13);
  ihdr.writeUInt32BE(size, 0);
  ihdr.writeUInt32BE(size, 4);
  ihdr[8] = 8; // bit depth
  ihdr[9] = 6; // RGBA
  return Buffer.concat([
    Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]),
    chunk("IHDR", ihdr),
    chunk("IDAT", zlib.deflateSync(raw, { level: 9 })),
    chunk("IEND", Buffer.alloc(0)),
  ]);
}

const ICONS = [
  { file: "icon-192.png", size: 192, fill: 0.62, bg: HARBOR, ink: BRASS },
  { file: "icon-512.png", size: 512, fill: 0.62, bg: HARBOR, ink: BRASS },
  // Maskable: the mark stays inside the central 80% safe circle (half-diagonal ~0.30 of the icon).
  { file: "icon-maskable-512.png", size: 512, fill: 0.48, bg: HARBOR, ink: BRASS },
  { file: "apple-touch-icon.png", size: 180, fill: 0.6, bg: HARBOR, ink: BRASS },
  { file: "favicon-32.png", size: 32, fill: 0.86, bg: HARBOR, ink: BRASS },
  // Android notification badge: white alpha mask on transparent.
  { file: "badge-72.png", size: 72, fill: 0.8, bg: null, ink: WHITE },
];

fs.mkdirSync(OUT, { recursive: true });
for (const ic of ICONS) {
  fs.writeFileSync(path.join(OUT, ic.file), png(ic.size, render(ic.size, ic.fill, ic.bg, ic.ink)));
  console.log(`wrote public/icons/${ic.file} (${ic.size}x${ic.size})`);
}

const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 26 26" width="512" height="512">
  <rect width="26" height="26" rx="5.5" fill="#0F1F22"/>
  <g transform="translate(13 13) scale(0.75) translate(-13 -16.25)">
    <path d="M2.5 8.5h21l-5 7.5h-11z" fill="#E5BC5C"/>
    <path d="M11.6 16h2.8l-.6 8h-1.6z" fill="#E5BC5C"/>
    <path d="M0.5 12.25h25" stroke="#0F1F22" stroke-opacity="0.6" stroke-width="1.25"/>
  </g>
</svg>
`;
fs.writeFileSync(path.join(OUT, "icon.svg"), svg);
console.log("wrote public/icons/icon.svg");
