#!/usr/bin/env node
/**
 * WOW Brand — Guest-Queue cockpit (Supabase-backed, zero dependencies).
 *
 *   node bin/wow-cockpit.js [port]        (default 3037, binds 127.0.0.1 only)
 *
 * The live store is Supabase (project "wow-brand"). Config comes from
 *   areas/internships/wow-brand/.env.local  (gitignored):
 *     SUPABASE_URL, SUPABASE_PUBLISHABLE_KEY (read), SUPABASE_SERVICE_KEY (write).
 *
 * Reads use the service key if present, else the publishable key (RLS = SELECT only).
 * Writes require the service key. Without it the cockpit is READ-ONLY and says so.
 *
 * API:  GET /api/config  -> {canWrite, region, ref}
 *       GET /api/leads   -> wow_leads as JSON
 *       GET /api/outreach?slug= -> that lead's outreach_md
 *       POST /api/work {slug,phone,work,note} -> PATCH wow_leads + INSERT wow_worklog
 *
 * Draft-only: opens tel:/mailto:/instagram + copies text; never sends.
 */
const http = require('http');
const fs   = require('fs');
const path = require('path');
const url  = require('url');

const AREA = path.resolve(__dirname, '..', 'areas', 'internships', 'wow-brand');
const PAGE = path.join(__dirname, 'wow-cockpit.html');
const PORT = parseInt(process.argv[2] || process.env.WOW_PORT || '3037', 10);

// ---- config ----
function loadEnv(){
  const f = path.join(AREA, '.env.local'); const out = {};
  if (fs.existsSync(f)) for (const ln of fs.readFileSync(f,'utf8').split(/\r?\n/)){
    const m = ln.match(/^\s*([A-Z0-9_]+)\s*=\s*(.*)\s*$/); if (m && !ln.trim().startsWith('#')) out[m[1]] = m[2].trim();
  }
  return out;
}
const ENV = loadEnv();
const SB_URL = (ENV.SUPABASE_URL||'').replace(/\/$/,'');
// Reads + writes both use the service key if present, else the publishable key.
// The DB grants anon UPDATE only on (work, note) + INSERT on wow_worklog, so the
// publishable key is enough to work the queue; the service key is optional hardening.
const READ_KEY  = ENV.SUPABASE_SERVICE_KEY || ENV.SUPABASE_PUBLISHABLE_KEY || '';
const WRITE_KEY = ENV.SUPABASE_SERVICE_KEY || ENV.SUPABASE_PUBLISHABLE_KEY || '';
const REF = SB_URL.replace(/^https:\/\//,'').split('.')[0] || '';
const CAN_WRITE = !!WRITE_KEY;

function sbHeaders(key, extra){
  return Object.assign({ apikey:key, authorization:'Bearer '+key,
    'content-type':'application/json' }, extra||{});
}
async function sb(method, pathq, key, body, prefer){
  const h = sbHeaders(key, prefer?{prefer}:null);
  const r = await fetch(SB_URL+'/rest/v1'+pathq, {method, headers:h,
    body: body!=null?JSON.stringify(body):undefined});
  const txt = await r.text();
  if(!r.ok) throw new Error('supabase '+r.status+': '+txt.slice(0,300));
  return txt ? JSON.parse(txt) : null;
}

function safeSlug(s){ return /^[a-z0-9\-]+$/i.test(s||''); }
function send(res,code,type,body){ res.writeHead(code,{'content-type':type}); res.end(body); }
function json(res,code,obj){ send(res,code,'application/json',JSON.stringify(obj)); }

// ---- local (disk) store -------------------------------------------------
// Supabase is the accumulator, but it is NOT the only copy: wow-nightly.ps1
// writes every lead to leads.csv and every drafted invite to outreach/<slug>.md
// BEFORE the Supabase load step, and that load is explicitly optional ("cockpit
// serves outreach from disk. Add the service_role key to auto-load"). So when
// there's no key the honest behaviour is to serve the disk copy, not to 500.
//
// This matters concretely: the 2026-07-28 repo restore deleted the gitignored
// .env.local, and the cockpit went from working to returning
// {"error":"Supabase not configured"} on /api/leads — a blank screen for the
// marketing team while 36 verified leads and 203 packaged invites sat on disk
// two directories away. Reads now degrade to local; the key upgrades the store,
// it does not gate the tool.
//
// Minimal RFC-4180 parser — the `hook` column is long prose containing commas
// and quotes, so a naive split(',') corrupts every row after it.
function parseCsv(text){
  const rows=[]; let row=[], field='', q=false;
  for(let i=0;i<text.length;i++){
    const c=text[i];
    if(q){
      if(c==='"'){ if(text[i+1]==='"'){ field+='"'; i++; } else q=false; }
      else field+=c;
    } else if(c==='"') q=true;
    else if(c===','){ row.push(field); field=''; }
    else if(c==='\r'){ /* swallow; \n ends the row */ }
    else if(c==='\n'){ row.push(field); field=''; rows.push(row); row=[]; }
    else field+=c;
  }
  if(field.length||row.length){ row.push(field); rows.push(row); }
  return rows.filter(r=>r.length>1||(r[0]||'').trim().length);
}

const WORK_STATE = path.join(AREA,'work-state.json');   // slug -> latest work/note
const WORK_LOG   = path.join(AREA,'worklog-local.jsonl'); // append-only, reconcilable

function readWorkState(){
  try{ return JSON.parse(fs.readFileSync(WORK_STATE,'utf8')); }catch(e){ return {}; }
}
// Append-only log FIRST, then the state snapshot. If the process dies between
// the two the log still carries the truth, so a later Supabase reconciliation
// can replay it; the snapshot is only a read cache.
function writeLocalWork(entry){
  fs.appendFileSync(WORK_LOG, JSON.stringify(entry)+'\n');
  const st=readWorkState();
  st[entry.slug]={work:entry.work, note:entry.note, ts:entry.ts};
  fs.writeFileSync(WORK_STATE, JSON.stringify(st,null,2));
}

function localLeads(){
  const f=path.join(AREA,'leads.csv');
  if(!fs.existsSync(f)) return [];
  const rows=parseCsv(fs.readFileSync(f,'utf8'));
  if(rows.length<2) return [];
  const head=rows[0].map(h=>h.trim());
  const st=readWorkState();
  return rows.slice(1).map(r=>{
    const o={}; head.forEach((h,i)=>o[h]=(r[i]!=null?r[i]:'').trim());
    const slug=o.outreach_slug||'';
    const w=st[slug];
    return {
      rank:parseInt(o.rank||'0',10)||0, business:o.business, owner:o.owner, title:o.title,
      phone:o.phone, email:o.email, ig_handle:o.ig_handle, ig_followers:o.ig_followers,
      city:o.city, vertical:o.vertical, hook:o.hook, confidence:o.confidence,
      status:o.status, work:(w&&w.work)||o.work||'new', slug,
      note:(w&&w.note)||'' };
  }).filter(l=>l.business).sort((a,b)=>a.rank-b.rank);
}

const server = http.createServer(async (req,res)=>{
  const u = url.parse(req.url,true);
  try{
    if(req.method==='GET' && u.pathname==='/')
      return send(res,200,'text/html; charset=utf-8', fs.readFileSync(PAGE));

    // Canonical vertical taxonomy (single source of truth). Static local file,
    // so it works even when Supabase isn't configured — served before the guard.
    if(req.method==='GET' && u.pathname==='/api/verticals'){
      try{
        const f = path.join(AREA,'verticals.json');
        if(fs.existsSync(f)) return send(res,200,'application/json; charset=utf-8', fs.readFileSync(f,'utf8'));
      }catch(e){}
      return json(res,200,{groups:[]});
    }

    // LIVE = Supabase reachable. Otherwise every read/write falls back to the
    // disk copy rather than erroring out — see the local-store note above.
    const LIVE = !!(SB_URL && READ_KEY);

    if(req.method==='GET' && u.pathname==='/api/config')
      return json(res,200,{canWrite:CAN_WRITE||!LIVE, region:'NY', ref:REF,
        source: LIVE?'supabase':'local',
        // The UI shows this verbatim, so it must say what is degraded and how to fix it.
        notice: LIVE?'':'Supabase not configured - serving leads.csv + outreach/ from disk. '
          +'Work status is saved locally to worklog-local.jsonl and will need reconciling. '
          +'Add SUPABASE_URL + SUPABASE_SERVICE_KEY to areas/internships/wow-brand/.env.local to go live.'});

    if(req.method==='GET' && u.pathname==='/api/leads'){
      if(!LIVE) return json(res,200, localLeads());
      const rows = await sb('GET','/wow_leads?select=rank,business,owner,title,phone,email,ig_handle,ig_followers,city,vertical,hook,confidence,status,work,outreach_slug,note&order=rank.asc', READ_KEY);
      return json(res,200, rows.map(o=>({
        rank:o.rank||0, business:o.business, owner:o.owner, title:o.title, phone:o.phone,
        email:o.email, ig_handle:o.ig_handle, ig_followers:o.ig_followers, city:o.city,
        vertical:o.vertical, hook:o.hook, confidence:o.confidence, status:o.status,
        work:o.work||'new', slug:o.outreach_slug, note:o.note||'' })));
    }

    if(req.method==='GET' && u.pathname==='/api/outreach'){
      const slug=u.query.slug; if(!safeSlug(slug)) return send(res,400,'text/plain','bad slug');
      const diskFile=path.join(AREA,'outreach',slug+'.md');
      if(!LIVE){
        if(!fs.existsSync(diskFile)) return send(res,404,'text/plain','not found');
        return send(res,200,'text/markdown; charset=utf-8', fs.readFileSync(diskFile,'utf8'));
      }
      const rows = await sb('GET','/wow_leads?select=outreach_md&outreach_slug=eq.'+encodeURIComponent(slug), READ_KEY);
      if(!rows.length) return send(res,404,'text/plain','not found');
      let md = rows[0].outreach_md;
      // Supabase-first; fall back to the local draft file if outreach_md isn't stored.
      if(!md && fs.existsSync(diskFile)) md=fs.readFileSync(diskFile,'utf8');
      return send(res,200,'text/markdown; charset=utf-8', md||'');
    }

    if(req.method==='POST' && u.pathname==='/api/work'){
      let b=''; req.on('data',d=>b+=d); req.on('end',async()=>{
        try{
          if(LIVE && !CAN_WRITE) return json(res,403,{error:'read-only', needServiceKey:true});
          let p; try{p=JSON.parse(b||'{}');}catch(e){return json(res,400,{error:'bad json'});}
          const work=String(p.work||'').toLowerCase();
          if(!['new','contacted','booked','dead'].includes(work)) return json(res,400,{error:'bad work'});
          if(!safeSlug(p.slug)) return json(res,400,{error:'bad slug'});
          // No Supabase: persist locally instead of dropping the work on the floor.
          // Losing a rep's afternoon of calls is worse than a store that needs
          // reconciling later, and worklog-local.jsonl is append-only so the
          // replay into Supabase is deterministic once the key is restored.
          if(!LIVE){
            writeLocalWork({ts:new Date().toISOString(), slug:p.slug,
              phone:p.phone||'', work, note:p.note||''});
            return json(res,200,{ok:true, source:'local'});
          }
          await sb('PATCH','/wow_leads?outreach_slug=eq.'+encodeURIComponent(p.slug), WRITE_KEY,
            {work, note:p.note||''});
          await sb('POST','/wow_worklog', WRITE_KEY,
            {phone:p.phone||'', slug:p.slug, work, note:p.note||''});
          return json(res,200,{ok:true, source:'supabase'});
        }catch(e){ return json(res,500,{error:e.message}); }
      });
      return;
    }
    send(res,404,'text/plain','not found');
  }catch(e){ json(res,500,{error:e.message}); }
});

server.listen(PORT,'127.0.0.1',()=>{
  console.log('WOW Brand cockpit  ->  http://localhost:'+PORT);
  console.log('  supabase :', SB_URL || '(not configured)', REF?('['+REF+']'):'');
  const km = ENV.SUPABASE_SERVICE_KEY ? 'service key' : (ENV.SUPABASE_PUBLISHABLE_KEY ? 'publishable key (scoped: work/note only)' : 'no key');
  console.log('  mode     :', CAN_WRITE ? ('read-write via '+km) : 'READ-ONLY (no key in .env.local)');
  console.log('  ctrl-c to stop');
});
