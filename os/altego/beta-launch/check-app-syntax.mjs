// Parses every inline <script> in alt-ego-app.html; exits 1 on any syntax error.
import fs from 'node:fs';
const file = process.argv[2] || 'C:/Users/lionelke/Downloads/Alt.-Ego-/alt-ego-app.html';
const h = fs.readFileSync(file, 'utf8');
const re = /<script(?![^>]*src)[^>]*>([\s\S]*?)<\/script>/g;
let m, i = 0, bad = 0;
while ((m = re.exec(h))) { i++; try { new Function(m[1]); } catch (e) { bad++; console.log('script', i, e.message); } }
console.log('inline scripts', i, 'syntax errors', bad);
process.exit(bad ? 1 : 0);
