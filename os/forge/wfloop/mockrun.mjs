// Dry-run a Workflow script with stubbed agents that return schema-shaped fake data. Zero tokens. Used by wfloop.py as the $0 preflight before every paid run (task-observer #1306).
import fs from 'fs'
const file = process.argv[2]
const args = JSON.parse(process.argv[3] || '{}')
let src = fs.readFileSync(file, 'utf8')
const metaEnd = src.indexOf('\n}\n')
if (src.slice(0, metaEnd).includes('${')) console.log('WARN: interpolation inside meta')
src = src.replace('export const meta =', 'const meta =')
let n = 0
let ctr = 0
const calls = []
function fake(s, key) {
  if (!s) return 'text'
  if (s.enum) return s.enum[0]
  if (s.type === 'object') { const o = {}; for (const [k, v] of Object.entries(s.properties || {})) o[k] = fake(v, k); return o }
  if (s.type === 'array') return [fake(s.items, key), fake(s.items, key)]
  if (s.type === 'number') return key === 'i' ? (ctr++ % 4) : 70
  if (s.type === 'boolean') return !(key === 'has_packet' || key === 'applied')
  if (/date|deadline|last_at/.test(key || '')) return '2026-12-01'
  if (key === 'conflict') return 'none'
  if (key === 'slug' || key === 'key') return 'item-' + (ctr++)
  return key + '-x'
}
const smell = /undefined|\[object Object\]|NaN/
const agent = async (prompt, o = {}) => {
  n++
  calls.push(`${o.phase || '-'} | ${o.label || '?'} | ${o.model || 'inherit'} | ${o.effort || '-'} | ${o.agentType || 'default'}`)
  if (typeof prompt !== 'string') console.log('NON-STRING PROMPT in', o.label)
  else if (smell.test(prompt)) { const m = prompt.match(/.{0,70}(undefined|\[object Object\]|NaN).{0,30}/); console.log('PROMPT SMELL in', o.label, '::', m && m[0]) }
  return o.schema ? fake(o.schema) : 'ok'
}
const parallel = async t => Promise.all(t.map(f => f().catch(() => null)))
const workflow = async () => ({ child: true })
const fn = new Function('args', 'agent', 'phase', 'log', 'parallel', 'workflow', 'budget', 'return (async () => {' + String.fromCharCode(10) + src + String.fromCharCode(10) + '})()')
try {
  const res = await fn(args, agent, () => {}, m => console.log('  log:', m), parallel, workflow, { total: null })
  console.log('agents:', n)
  for (const c of [...new Set(calls)]) console.log('  ', c)
  console.log('return keys:', Object.keys(res || {}).join(','))
} catch (e) { console.log('RUNTIME ERROR:', e && e.stack ? e.stack.split(String.fromCharCode(10)).slice(0, 4).join(' / ') : e) }
