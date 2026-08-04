#!/usr/bin/env node
/**
 * WOW Brand — push the local pipeline output into NEON (project "WOW Brand Cockpit").
 *
 *   node bin/wow-neon.js [--dry-run]
 *
 * Replaces bin/wow-supabase.js, which posted to Supabase PostgREST. The store moved
 * to Neon on 2026-07-19; the loader never followed, so wow-nightly.ps1 kept skipping
 * its load step waiting on a SUPABASE_SERVICE_KEY that — even once supplied — would
 * have written into the decommissioned Supabase project rather than the database the
 * cockpit actually reads. Every night's leads stayed on this box.
 *
 * Reads areas/internships/wow-brand/leads.csv + outreach/<slug>.md and UPSERTS each
 * lead into the MASTER pool (user_id IS NULL) keyed on outreach_slug, via the partial
 * unique index wow_leads_master_slug_uidx.
 *
 * Deliberately does NOT write `work` or `note`: those are the cockpit's call progress,
 * owned by whoever is dialling, and a nightly re-source must never clobber them.
 * `updated_at` is left to the wow_leads_set_updated_at trigger.
 *
 * Zero dependency by design — talks to Neon's SQL-over-HTTP endpoint with the built-in
 * fetch, the same shape @neondatabase/serverless uses. A node_modules install would be
 * wiped by the next repo restore (node_modules is gitignored); this survives one.
 *
 * Requires DATABASE_URL in areas/internships/wow-brand/.env.local (gitignored).
 */
const fs = require('fs');
const path = require('path');

const AREA = path.resolve(__dirname, '..', 'areas', 'internships', 'wow-brand');
const LEADS = path.join(AREA, 'leads.csv');
const OUTDIR = path.join(AREA, 'outreach');
const CHUNK = 25;

function loadEnv(){
  const f = path.join(AREA, '.env.local'); const out = {};
  if (fs.existsSync(f)) for (const ln of fs.readFileSync(f,'utf8').split(/\r?\n/)){
    if (ln.trim().startsWith('#')) continue;
    const m = ln.match(/^\s*([A-Z0-9_]+)\s*=\s*(.*?)\s*$/); if (m) out[m[1]] = m[2].trim();
  }
  return out;
}
function parseCSV(text){
  const rows=[]; let f='',row=[],q=false;
  for(let i=0;i<text.length;i++){ const c=text[i];
    if(q){ if(c==='"'){ if(text[i+1]==='"'){f+='"';i++;} else q=false; } else f+=c; }
    else { if(c==='"')q=true; else if(c===','){row.push(f);f='';}
      else if(c==='\r'){} else if(c==='\n'){row.push(f);rows.push(row);row=[];f='';} else f+=c; } }
  if(f.length||row.length){row.push(f);rows.push(row);}
  return rows;
}
function toObjects(rows){ const h=rows[0]||[]; return rows.slice(1).filter(r=>r.length>1)
  .map(r=>{const o={};h.forEach((k,i)=>o[k]=r[i]!=null?r[i]:'');return o;}); }

const nz = s => { const v=(s==null?'':String(s)).trim(); return v===''?null:v; };

async function sql(host, cs, query, params){
  const r = await fetch(`https://${host}/sql`, {
    method:'POST',
    headers:{ 'content-type':'application/json', 'neon-connection-string':cs },
    body: JSON.stringify({ query, params }) });
  const body = await r.text();
  if(!r.ok){ throw new Error(`neon ${r.status}: ${body.slice(0,400)}`); }
  return JSON.parse(body);
}

// Column order is shared by the INSERT list, the placeholder builder and the row
// serializer below — one array so they can never drift apart.
// phone_digits is NOT here: it is a GENERATED column in Neon (Postgres rejects any
// value written to one), so the database derives it from `phone` itself.
const COLS = ['rank','business','owner','title','phone','email',
              'ig_handle','ig_followers','city','region','vertical','hook',
              'confidence','status','outreach_slug','outreach_md','source'];

async function main(){
  const dry = process.argv.includes('--dry-run');
  const env = loadEnv();
  const CS = env.DATABASE_URL || '';
  if(!CS){ console.error('wow-neon: need DATABASE_URL in areas/internships/wow-brand/.env.local'); process.exit(2); }
  if(!fs.existsSync(LEADS)){ console.error('wow-neon: leads.csv not found — run wow-merge.py first'); process.exit(2); }
  const host = new URL(CS).hostname;

  const objs = toObjects(parseCSV(fs.readFileSync(LEADS,'utf8').replace(/^﻿/,'')));
  const payload = [];
  let noSlug = 0, noPacket = 0;
  for(const o of objs){
    if(!(o.business||'').trim() || !(o.outreach_slug||'').trim()){ noSlug++; continue; }
    const f = path.join(OUTDIR, o.outreach_slug+'.md');
    const md = fs.existsSync(f) ? fs.readFileSync(f,'utf8') : '';
    if(!md) noPacket++;
    payload.push([
      parseInt(o.rank)||null, o.business.trim(), nz(o.owner), nz(o.title),
      nz(o.phone), nz(o.email), nz(o.ig_handle),
      nz(o.ig_followers), nz(o.city), 'NY', nz(o.vertical), nz(o.hook),
      nz(o.confidence), nz(o.status)||'sourced', o.outreach_slug.trim(),
      nz(md), nz(o.source),
    ]);
  }

  const before = (await sql(host, CS,
    'select count(*)::int as n from wow_leads where user_id is null', [])).rows[0].n;
  console.log(`wow-neon: ${payload.length} leads in leads.csv (${noPacket} without a drafted packet` +
              `${noSlug?`, ${noSlug} skipped: no business/slug`:''}) | master pool before: ${before}`);
  if(dry){ console.log('[dry-run] nothing written'); return; }

  const setList = COLS.filter(c => c !== 'outreach_slug')
                      .map(c => `"${c}"=excluded."${c}"`).join(', ');
  let done = 0;
  for(let i=0;i<payload.length;i+=CHUNK){
    const chunk = payload.slice(i,i+CHUNK);
    const values = chunk.map((_,j)=>
      '(null,' + COLS.map((_,k)=>`$${j*COLS.length+k+1}`).join(',') + ')').join(',');
    const q = `insert into wow_leads (user_id,${COLS.map(c=>`"${c}"`).join(',')}) ` +
              `values ${values} ` +
              `on conflict ("outreach_slug") where user_id is null do update set ${setList}`;
    // work/note are absent from COLS on purpose: the cockpit owns them.
    await sql(host, CS, q, chunk.flat());
    done += chunk.length;
  }

  const after = (await sql(host, CS,
    'select count(*)::int as n from wow_leads where user_id is null', [])).rows[0].n;
  console.log(`wow-neon: upserted ${done} leads (work/note preserved) | master pool ${before} -> ${after}`);
}
main().catch(e=>{ console.error('wow-neon:', e.message); process.exit(1); });
