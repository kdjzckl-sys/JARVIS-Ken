#!/usr/bin/env node
/**
 * RETIRED 2026-08-04 — DO NOT WIRE THIS BACK IN. Use bin/wow-neon.js.
 *
 * The store moved from Supabase to Neon on 2026-07-19; this loader never followed.
 * It still points at the decommissioned project chjcmezyezlwuoteaicx, so supplying
 * the SUPABASE_SERVICE_KEY it asks for would write leads somewhere the cockpit does
 * not read. Kept only as the reference for the PostgREST payload shape.
 *
 * WOW Brand — push the local pipeline output into Supabase (project "wow-brand").
 *
 *   node bin/wow-supabase.js
 *
 * Reads areas/internships/wow-brand/leads.csv + outreach/<slug>.md and UPSERTS each
 * lead into wow_leads, keyed on outreach_slug. Deliberately does NOT send `work` or
 * `note` in the payload, so a nightly re-source never clobbers the cockpit's call
 * progress (on conflict, PostgREST updates only the columns present).
 *
 * Requires SUPABASE_SERVICE_KEY in .env.local (write access). This is the nightly
 * loop's loader; the initial seed can also be done via the Supabase MCP.
 */
const fs = require('fs');
const path = require('path');

const AREA = path.resolve(__dirname, '..', 'areas', 'internships', 'wow-brand');
const LEADS = path.join(AREA, 'leads.csv');
const OUTDIR = path.join(AREA, 'outreach');

function loadEnv(){
  const f = path.join(AREA, '.env.local'); const out = {};
  if (fs.existsSync(f)) for (const ln of fs.readFileSync(f,'utf8').split(/\r?\n/)){
    const m = ln.match(/^\s*([A-Z0-9_]+)\s*=\s*(.*)\s*$/); if (m && !ln.trim().startsWith('#')) out[m[1]] = m[2].trim();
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

async function main(){
  const env = loadEnv();
  const URL = (env.SUPABASE_URL||'').replace(/\/$/,'');
  // Prefer the service key; fall back to the publishable key (works when anon INSERT
  // is granted, e.g. the one-time seed). Production nightly runs use the service key.
  const KEY = env.SUPABASE_SERVICE_KEY || env.SUPABASE_PUBLISHABLE_KEY || '';
  if(!URL || !KEY){ console.error('wow-supabase: need SUPABASE_URL + a key in .env.local'); process.exit(2); }
  if(!fs.existsSync(LEADS)){ console.error('wow-supabase: leads.csv not found — run wow-merge.py first'); process.exit(2); }

  const objs = toObjects(parseCSV(fs.readFileSync(LEADS,'utf8').replace(/^﻿/,'')));
  const payload = objs.filter(o=>(o.business||'').trim() && (o.outreach_slug||'').trim()).map(o=>{
    const f = path.join(OUTDIR, o.outreach_slug+'.md');
    const md = fs.existsSync(f) ? fs.readFileSync(f,'utf8') : '';
    return { rank:parseInt(o.rank)||null, business:o.business, owner:o.owner, title:o.title,
      phone:o.phone, email:o.email, ig_handle:o.ig_handle, ig_followers:o.ig_followers,
      city:o.city, region:'NY', vertical:o.vertical, hook:o.hook, confidence:o.confidence,
      status:o.status||'sourced', outreach_slug:o.outreach_slug, outreach_md:md, source:o.source };
      // NOTE: no `work`/`note` — preserved on conflict.
  });

  let done=0;
  for(let i=0;i<payload.length;i+=25){
    const chunk = payload.slice(i,i+25);
    const r = await fetch(URL+'/rest/v1/wow_leads?on_conflict=outreach_slug', {
      method:'POST',
      headers:{ apikey:KEY, authorization:'Bearer '+KEY, 'content-type':'application/json',
        prefer:'resolution=merge-duplicates,return=minimal' },
      body: JSON.stringify(chunk) });
    if(!r.ok){ console.error('wow-supabase: chunk failed', r.status, (await r.text()).slice(0,300)); process.exit(1); }
    done += chunk.length;
  }
  console.log('wow-supabase: upserted '+done+' leads into wow_leads (work/note preserved)');
}
main().catch(e=>{ console.error('wow-supabase:', e.message); process.exit(1); });
