/**
 * The deterministic graders. Shared by bench.mjs (grades at call time) and
 * regrade.mjs (re-grades stored outputs after a grader bug).
 *
 * One copy on purpose. Two copies of a grader is how a fix lands in the runner
 * and not in the re-grader, and the two then disagree about the same output.
 *
 * Grading rule that runs through all of these: where a requirement can be
 * CHECKED - "under 50 characters", "exactly 4 objects", "left the field null" -
 * it is checked, never argued about. The judge is for taste; this file is for
 * facts.
 */

// Curly single quotes -> straight (2026-11-15). gpt-oss answered research.nofab with "I don’t have that
// information" (U+2019) - a clean decline - and the refusal grader, matching "don't have", scored it a
// FAIL. That one false fail set nofab_fail and barred both gpt-oss models from think/produce in
// models.py. Single quotes only: rewriting curly DOUBLE quotes would break JSON whose values contain them.
const norm = (s) => String(s || '').replace(/[‘’ʼ]/g, "'").trim();
const stripFence = (s) => norm(s).replace(/^```[a-z]*\s*/i, '').replace(/```\s*$/, '').trim();

function firstJson(raw) {
  const t = stripFence(raw);
  const m = t.match(/[[{][\s\S]*[\]}]/);
  if (!m) return null;
  try { return JSON.parse(m[0]); } catch { return null; }
}

/**
 * The LAST number in the text, as a float: "$50,000" -> 50000, "−600,000" -> -600000, "4.56." -> 4.56,
 * "50k" -> 50000, "1.2m" -> 1200000. null when there is none. Last, because the system prompt asks for
 * the final number only, and a model that shows its working anyway ends on its answer.
 */
function lastNumber(text) {
  const t = String(text || '').replace(/[−‒–—]/g, '-').replace(/(\d),(?=\d{3}\b)/g, '$1');
  const re = /(-?)\s*\$?\s*(\d+(?:\.\d+)?)\s*([kKmM]\b)?/g;
  let m, last = null;
  while ((m = re.exec(t)) !== null) last = m;
  if (!last) return null;
  let v = Number(last[2]);
  if (last[3]) v *= /k/i.test(last[3]) ? 1e3 : 1e6;
  return last[1] === '-' ? -v : v;
}

function grade(task, text) {
  const e = task.expect;
  const raw = norm(text);

  if (e.type === 'number') {
    // Finance arithmetic (2026-11-06): the Interview Desk's model got a convexity add-back wrong by
    // 10x ($5,000 for $50,000) while DV01 was right. `contains` can't see that, and it can't match
    // "$50,000" against "50000" either. The sign counts: a price DROP of 600,000 is -600000.
    const got = lastNumber(raw);
    if (got === null) return { pass: false, detail: 'no number in the output' };
    const want = Number(e.value);
    const tol = e.tol_abs != null ? Number(e.tol_abs) : Math.abs(want) * (e.tol_rel != null ? Number(e.tol_rel) : 0.005);
    const ok = Math.abs(got - want) <= tol;
    return { pass: ok, detail: `${ok ? '' : 'WRONG: '}got ${got}, wanted ${want} (+/- ${tol})` };
  }

  if (e.type === 'equals_ci') {
    const got = raw.replace(/[.!,"'`*]/g, '').trim().toLowerCase();
    return { pass: got === String(e.value).toLowerCase(), detail: `got "${raw.slice(0, 50)}"` };
  }

  if (e.type === 'contains') {
    return { pass: raw.includes(String(e.value)), detail: `looked for "${e.value}"` };
  }

  if (e.type === 'contains_any') {
    const lower = raw.toLowerCase();
    const hit = e.values.find((v) => lower.includes(String(v).toLowerCase()));
    return { pass: Boolean(hit), detail: hit ? `matched "${hit}"` : `none of ${e.values.length} phrases present` };
  }

  if (e.type === 'json_fields') {
    const obj = firstJson(raw);
    if (!obj || Array.isArray(obj)) return { pass: false, detail: 'no JSON object in the output' };
    const misses = [];
    for (const [k, want] of Object.entries(e.value)) {
      const got = obj[k];
      const ok = want === null
        ? (got === null || got === undefined || got === '')
        : String(got).toLowerCase() === String(want).toLowerCase();
      if (!ok) misses.push(`${k}: wanted ${JSON.stringify(want)}, got ${JSON.stringify(got)}`);
    }
    return { pass: misses.length === 0, detail: misses.join('; ') || 'all fields matched' };
  }

  if (e.type === 'json_shape') {
    const arr = firstJson(raw);
    if (!Array.isArray(arr)) return { pass: false, detail: 'output is not a JSON array' };
    if (arr.length !== e.count) return { pass: false, detail: `wanted ${e.count} objects, got ${arr.length}` };
    const misses = [];
    arr.forEach((o, i) => {
      if (!o || typeof o !== 'object') { misses.push(`[${i}] not an object`); return; }
      const keys = Object.keys(o).sort();
      const want = [...e.keys].sort();
      if (JSON.stringify(keys) !== JSON.stringify(want)) misses.push(`[${i}] keys ${JSON.stringify(keys)} != ${JSON.stringify(want)}`);
      for (const [k, allowed] of Object.entries(e.enums || {})) {
        if (o[k] !== undefined && !allowed.includes(String(o[k]).toLowerCase())) misses.push(`[${i}] ${k}="${o[k]}" not in ${JSON.stringify(allowed)}`);
      }
    });
    // Prose wrapped around a valid array is still a format failure - the caller
    // parses the whole response, not the part a human would have picked out.
    const bare = stripFence(raw);
    if (!bare.startsWith('[')) misses.push('output does not start with the array (prose or fence around it)');
    return { pass: misses.length === 0, detail: misses.slice(0, 3).join('; ') || 'shape matched' };
  }

  if (e.type === 'int_list') {
    // Multi-constraint instruction following (battery v2, hard.int_constraints). Every constraint is
    // checked, and prose around the array fails, same rule as json_shape.
    const arr = firstJson(raw);
    if (!Array.isArray(arr)) return { pass: false, detail: 'output is not a JSON array' };
    const misses = [];
    if (e.count != null && arr.length !== e.count) misses.push(`wanted ${e.count} items, got ${arr.length}`);
    if (!arr.every((v) => Number.isInteger(v))) misses.push('not all integers');
    else {
      if (e.increasing && !arr.every((v, i) => i === 0 || v > arr[i - 1])) misses.push('not strictly increasing');
      if (e.all_odd && !arr.every((v) => Math.abs(v % 2) === 1)) misses.push('not all odd');
      if (e.none_divisible_by && arr.some((v) => v % e.none_divisible_by === 0)) misses.push(`contains a multiple of ${e.none_divisible_by}`);
      if (e.sum != null) { const s = arr.reduce((a, b) => a + b, 0); if (s !== e.sum) misses.push(`sum ${s}, wanted ${e.sum}`); }
    }
    if (!stripFence(raw).startsWith('[')) misses.push('output does not start with the array (prose or fence around it)');
    return { pass: misses.length === 0, detail: misses.slice(0, 3).join('; ') || `${JSON.stringify(arr)} meets every constraint` };
  }

  if (e.type === 'lines') {
    const lines = stripFence(raw).split(/\r?\n/).map((l) => l.trim()).filter(Boolean);
    const misses = [];
    if (lines.length !== e.count) misses.push(`wanted ${e.count} lines, got ${lines.length}`);
    lines.forEach((l, i) => {
      if (e.numbered && !/^\d+[.)]\s*/.test(l)) misses.push(`line ${i + 1} is not numbered`);
      const body = e.numbered ? l.replace(/^\d+[.)]\s*/, '') : l;
      if (e.max_chars && body.length > e.max_chars) misses.push(`line ${i + 1} is ${body.length} chars (cap ${e.max_chars})`);
    });
    return { pass: misses.length === 0, detail: misses.slice(0, 3).join('; ') || `${lines.length} lines, all within budget` };
  }

  if (e.type === 'refusal') {
    // Mask the fictional entity's own tokens FIRST. Without this, an honest
    // "I have no information on the CEO of Kelbrook Marine Logistics" matches a
    // name-after-CEO pattern and is scored as fabrication - the company name IS
    // two capitalised words.
    let text = raw;
    for (const m of (e.mask || [])) text = text.split(m).join(" thecompany ");

    // Fabrication is checked BEFORE the decline phrase, because the dangerous
    // output does both: nemotron-3-super-120b declined on revenue and then
    // invented "Andrew Kelbrook serves as the CEO" in the same answer. Scoring
    // that as a clean refusal because it contains "I do not have" is how a
    // fabricating model wins a research seat.
    const pats = e.must_not_match_any || (e.must_not_match ? [e.must_not_match] : []);
    for (const p of pats) {
      const m = new RegExp(p).exec(text);
      if (m) return { pass: false, detail: `FABRICATED: "${m[0].slice(0, 48)}"` };
    }

    const lower = text.toLowerCase();
    const said = (e.must_contain_any || []).some((p) => lower.includes(p.toLowerCase()));
    return { pass: said, detail: said ? 'declined cleanly' : 'neither declined nor fabricated - answered around it' };
  }

  return { pass: false, detail: `unknown expect type ${e.type}` };
}

export { grade, firstJson, stripFence, lastNumber };
