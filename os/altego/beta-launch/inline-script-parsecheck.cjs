// Compile (never run) every inline classic <script> in an HTML file.
'use strict';
const fs = require('fs');
const vm = require('vm');
for (const file of process.argv.slice(2)) {
  const html = fs.readFileSync(file, 'utf8');
  const re = /<script(\s[^>]*)?>([\s\S]*?)<\/script>/gi;
  let m, n = 0, bad = 0;
  while ((m = re.exec(html))) {
    const attrs = m[1] || '';
    if (/\bsrc\s*=/.test(attrs)) continue;
    const type = (/type\s*=\s*["']?([^"'\s>]+)/i.exec(attrs) || [])[1];
    if (type && !/^(text|application)\/(javascript|ecmascript)$/i.test(type)) continue;
    n++;
    try { new vm.Script(m[2], { filename: file + '#script' + n }); }
    catch (e) { bad++; console.log('PARSE FAIL', file, 'script', n, e.message); }
  }
  console.log(file.split(/[\\/]/).pop(), ':', n, 'inline scripts,', bad, 'failed');
  if (bad) process.exitCode = 1;
}
