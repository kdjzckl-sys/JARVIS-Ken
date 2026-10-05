// Unit check for ENGINE's kwHit, extracted verbatim from alt-ego-app.html.
import fs from 'node:fs';
const html = fs.readFileSync('C:/Users/lionelke/Downloads/Alt.-Ego-/alt-ego-app.html', 'utf8');
const start = html.indexOf('const _kwRe = {};');
const end = html.indexOf('function captureAnswer', start);
const kwHit = new Function(html.slice(start, end) + '; return kwHit;')();
const cases = [
  ['my career', 'care', 0], ['i was scared', 'care', 0], ['i care a lot', 'care', 1], ['caring for mom', 'care', 1],
  ['she cared', 'care', 1], ['what a surprise', 'rise', 0], ['i rise', 'rise', 1], ['our household', 'hold', 0],
  ['holding on', 'hold', 1], ['building things', 'build', 1], ['knowledge', 'know', 0], ['i know', 'know', 1],
  ['i love deeply', 'love deeply', 1], ['i love it', 'i love', 1], ['freedom', 'free', 0], ['free time', 'free', 1],
  ['he leads', 'lead', 1], ['mislead', 'lead', 0], ['joking', 'joke', 1], ['pushing', 'push', 1]
];
let bad = 0;
for (const [s, k, e] of cases) { const g = kwHit(s, k) ? 1 : 0; if (g !== e) bad++; console.log(g === e ? 'ok ' : 'BAD', k.padEnd(12), s); }
console.log(bad ? bad + ' FAILED' : 'all ' + cases.length + ' pass');
process.exit(bad ? 1 : 0);
