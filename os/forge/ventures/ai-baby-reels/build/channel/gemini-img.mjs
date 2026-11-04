// Gemini image generation for channel art. Key from jarvis-voice/.env, sent via header only.
// usage: node gemini-img.mjs list | node gemini-img.mjs gen <model> <outfile> <prompt...>
import { readFileSync, writeFileSync, appendFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
const root = join(dirname(fileURLToPath(import.meta.url)), '..', '..');
const env = readFileSync(join(root, '..', '..', '..', '..', 'jarvis-voice', '.env'), 'utf8');
const key = (env.match(/^GEMINI_API_KEY=(.*)$/m) || [])[1]?.trim().replace(/^["']|["']$/g, '');
if (!key) { console.log('no key'); process.exit(1); }
const H = { 'x-goog-api-key': key, 'content-type': 'application/json' };
const [cmd, model, outfile, ...rest] = process.argv.slice(2);
if (cmd === 'list') {
  const r = await fetch('https://generativelanguage.googleapis.com/v1beta/models?pageSize=200', { headers: H });
  const j = await r.json();
  console.log(r.status, (j.models || []).map(m => m.name).filter(n => /image|imagen/i.test(n)).join('\n'));
} else {
  const prompt = rest.join(' ');
  const r = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/${model}:generateContent`, {
    method: 'POST', headers: H,
    body: JSON.stringify({ contents: [{ parts: [{ text: prompt }] }], generationConfig: { responseModalities: ['IMAGE'] } }),
    signal: AbortSignal.timeout(150000),
  });
  const j = await r.json();
  const part = j.candidates?.[0]?.content?.parts?.find(p => p.inlineData);
  if (!part) { console.log('fail', r.status, JSON.stringify(j).slice(0, 400)); process.exit(2); }
  writeFileSync(outfile, Buffer.from(part.inlineData.data, 'base64'));
  console.log('ok', outfile, part.inlineData.mimeType);
  // est. cost row (flat ~$0.04/image estimate) to spend.log
  appendFileSync(join(root, 'spend.log'), JSON.stringify({ ts: new Date().toISOString(), vendor: 'google', model, reel_id: 'abr-channel-art', purpose: 'channel_art', units: '1img', usd: 0.04, request_id: null }) + '\n');
}
