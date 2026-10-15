// Review composite: one PNG per direction, all four logos on dark (top) and light (bottom) + small-size ladder.
// Usage: node preview.mjs <direction> <out.png>
import fs from "node:fs";
import path from "node:path";
import { createRequire } from "node:module";
import { fileURLToPath } from "node:url";
const here = path.dirname(fileURLToPath(import.meta.url));
const require = createRequire(path.join(process.env.LOCALAPPDATA, "auctus-brand-tools", "package.json"));
const { Resvg } = require("@resvg/resvg-js");
const [d, out] = process.argv.slice(2);
const root = path.join(here, "..");
const man = JSON.parse(fs.readFileSync(path.join(root, "logos", "manifest.json"), "utf8"))[d];
const inner = (f) => fs.readFileSync(path.join(root, f), "utf8");
function place(file, x, y, h) {
  const s = inner(file);
  const vb = s.match(/viewBox="([^"]+)"/)[1].split(/\s+/).map(Number);
  const w = (vb[2] / vb[3]) * h;
  const t = s.replace(/\swidth="[^"]*"/, "").replace(/\sheight="[^"]*"/, "");
  return { svg: t.replace("<svg ", `<svg x="${x}" y="${y}" width="${w}" height="${h}" `), w };
}
let body = "";
const bands = [["dark", "#0D0D0B"], ["light", "#ECE7DA"]];
bands.forEach(([sch, bg], i) => {
  const y0 = i * 420;
  body += `<rect x="0" y="${y0}" width="2000" height="420" fill="${bg}"/>`;
  let x = 40;
  for (const k of ["primary", "secondary", "simplified", "submark"]) {
    const h = k === "secondary" ? 300 : 150;
    const p = place(man.files[`${k}-${sch}`].svg, x, y0 + 50, h);
    body += p.svg; x += p.w + 70;
  }
  let sx = 40;
  for (const px of [16, 32, 64]) {
    const p = place(man.files[`submark-${sch}`].svg, sx, y0 + 370 - px, px);
    body += p.svg; sx += p.w + 24;
  }
});
const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="2000" height="840" viewBox="0 0 2000 840">${body}</svg>`;
fs.writeFileSync(out, new Resvg(svg, { fitTo: { mode: "width", value: 2000 } }).render().asPng());
console.log("wrote", out);
