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

    if(!SB_URL || !READ_KEY)
      return json(res,500,{error:'Supabase not configured — set SUPABASE_URL + a key in areas/internships/wow-brand/.env.local'});

    if(req.method==='GET' && u.pathname==='/api/config')
      return json(res,200,{canWrite:CAN_WRITE, region:'NY', ref:REF});

    if(req.method==='GET' && u.pathname==='/api/leads'){
      const rows = await sb('GET','/wow_leads?select=rank,business,owner,title,phone,email,ig_handle,ig_followers,city,vertical,hook,confidence,status,work,outreach_slug,note&order=rank.asc', READ_KEY);
      return json(res,200, rows.map(o=>({
        rank:o.rank||0, business:o.business, owner:o.owner, title:o.title, phone:o.phone,
        email:o.email, ig_handle:o.ig_handle, ig_followers:o.ig_followers, city:o.city,
        vertical:o.vertical, hook:o.hook, confidence:o.confidence, status:o.status,
        work:o.work||'new', slug:o.outreach_slug, note:o.note||'' })));
    }

    if(req.method==='GET' && u.pathname==='/api/outreach'){
      const slug=u.query.slug; if(!safeSlug(slug)) return send(res,400,'text/plain','bad slug');
      const rows = await sb('GET','/wow_leads?select=outreach_md&outreach_slug=eq.'+encodeURIComponent(slug), READ_KEY);
      if(!rows.length) return send(res,404,'text/plain','not found');
      let md = rows[0].outreach_md;
      // Supabase-first; fall back to the local draft file if outreach_md isn't stored.
      if(!md){ const f=path.join(AREA,'outreach',slug+'.md'); if(fs.existsSync(f)) md=fs.readFileSync(f,'utf8'); }
      return send(res,200,'text/markdown; charset=utf-8', md||'');
    }

    if(req.method==='POST' && u.pathname==='/api/work'){
      let b=''; req.on('data',d=>b+=d); req.on('end',async()=>{
        try{
          if(!CAN_WRITE) return json(res,403,{error:'read-only', needServiceKey:true});
          let p; try{p=JSON.parse(b||'{}');}catch(e){return json(res,400,{error:'bad json'});}
          const work=String(p.work||'').toLowerCase();
          if(!['new','contacted','booked','dead'].includes(work)) return json(res,400,{error:'bad work'});
          if(!safeSlug(p.slug)) return json(res,400,{error:'bad slug'});
          await sb('PATCH','/wow_leads?outreach_slug=eq.'+encodeURIComponent(p.slug), WRITE_KEY,
            {work, note:p.note||''});
          await sb('POST','/wow_worklog', WRITE_KEY,
            {phone:p.phone||'', slug:p.slug, work, note:p.note||''});
          return json(res,200,{ok:true});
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
