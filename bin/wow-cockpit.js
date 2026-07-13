#!/usr/bin/env node
/**
 * WOW Brand — Guest-Queue cockpit (zero dependencies).
 *
 *   node bin/wow-cockpit.js [port]        (default 3037, binds 127.0.0.1 only)
 *
 * Serves bin/wow-cockpit.html and a tiny JSON API over the live engine files:
 *   GET  /api/leads            -> leads.csv as JSON (+ latest note from worklog)
 *   GET  /api/outreach?slug=   -> outreach/<slug>.md
 *   POST /api/work {slug,phone,work,note}
 *        -> appends areas/internships/wow-brand/worklog.csv (DURABLE — survives a
 *           full leads.csv rebuild; wow-merge.py replays it) AND updates the work
 *           column in leads.csv so the change shows immediately.
 *
 * Draft-only tool: it never sends email/DMs — it opens tel:/mailto:/instagram and
 * copies text for a human to send.
 */
const http = require('http');
const fs   = require('fs');
const path = require('path');
const url  = require('url');

const ROOT  = path.resolve(__dirname, '..');
const AREA  = path.join(ROOT, 'areas', 'internships', 'wow-brand');
const LEADS = path.join(AREA, 'leads.csv');
const WORKLOG = path.join(AREA, 'worklog.csv');
const OUTDIR = path.join(AREA, 'outreach');
const PAGE  = path.join(__dirname, 'wow-cockpit.html');
const PORT  = parseInt(process.argv[2] || process.env.WOW_PORT || '3037', 10);

// ---- minimal RFC4180 CSV ----
function parseCSV(text){
  const rows=[]; let f='',row=[],q=false;
  for(let i=0;i<text.length;i++){
    const c=text[i];
    if(q){ if(c==='"'){ if(text[i+1]==='"'){f+='"';i++;} else q=false; } else f+=c; }
    else { if(c==='"')q=true; else if(c===','){row.push(f);f='';}
      else if(c==='\r'){} else if(c==='\n'){row.push(f);rows.push(row);row=[];f='';}
      else f+=c; }
  }
  if(f.length||row.length){row.push(f);rows.push(row);}
  return rows;
}
function csvField(v){
  v=(v==null?'':String(v));
  return /[",\n\r]/.test(v) ? '"'+v.replace(/"/g,'""')+'"' : v;
}
function toObjects(rows){
  const h=rows[0]||[]; return rows.slice(1).filter(r=>r.length>1)
    .map(r=>{const o={};h.forEach((k,i)=>o[k]=r[i]!=null?r[i]:'');return o;});
}
function readCSV(file){
  if(!fs.existsSync(file)) return {header:[],objs:[]};
  const rows=parseCSV(fs.readFileSync(file,'utf8').replace(/^﻿/,''));
  return {header:rows[0]||[], objs:toObjects(rows)};
}
function writeCSVAtomic(file,header,objs){
  const lines=[header.map(csvField).join(',')]
    .concat(objs.map(o=>header.map(k=>csvField(o[k])).join(',')));
  const tmp=file+'.tmp';
  fs.writeFileSync(tmp, lines.join('\r\n')+'\r\n', 'utf8');   // no BOM
  // Windows can throw EPERM/EBUSY on rename under a concurrent read — retry briefly.
  for(let a=0;a<6;a++){
    try{ fs.renameSync(tmp,file); return; }
    catch(e){ if(a===5){ try{fs.unlinkSync(tmp);}catch(_){} throw e; }
      const t=Date.now()+40; while(Date.now()<t){} }
  }
}
const digits = s => (s||'').replace(/[^0-9]/g,'');

// latest note (and work) per phone from the append-only worklog
function worklogLatest(){
  const {objs}=readCSV(WORKLOG); const m={};
  for(const r of objs){ const d=digits(r.phone); if(d) m[d]={work:r.work||'',note:r.note||''}; }
  return m;
}
function appendWorklog(entry){
  const head='timestamp,phone,slug,work,note';
  const line=[entry.timestamp,entry.phone,entry.slug,entry.work,entry.note].map(csvField).join(',');
  if(!fs.existsSync(WORKLOG)) fs.writeFileSync(WORKLOG, head+'\r\n', 'utf8');
  fs.appendFileSync(WORKLOG, line+'\r\n', 'utf8');
}

function safeSlug(s){ return /^[a-z0-9\-]+$/i.test(s||''); }
function send(res,code,type,body){ res.writeHead(code,{'content-type':type}); res.end(body); }

const server=http.createServer((req,res)=>{
  const u=url.parse(req.url,true);
  try{
    if(req.method==='GET' && u.pathname==='/'){
      return send(res,200,'text/html; charset=utf-8', fs.readFileSync(PAGE));
    }
    if(req.method==='GET' && u.pathname==='/api/leads'){
      const {objs}=readCSV(LEADS); const wl=worklogLatest();
      const out=objs.map(o=>({
        rank:+o.rank||0, business:o.business, owner:o.owner, title:o.title,
        phone:o.phone, email:o.email, ig_handle:o.ig_handle, ig_followers:o.ig_followers,
        city:o.city, vertical:o.vertical, hook:o.hook, confidence:o.confidence,
        status:o.status, work:o.work||'new', slug:o.outreach_slug, source:o.source,
        note:(wl[digits(o.phone)]||{}).note||'',
      }));
      return send(res,200,'application/json', JSON.stringify(out));
    }
    if(req.method==='GET' && u.pathname==='/api/outreach'){
      const slug=u.query.slug;
      if(!safeSlug(slug)) return send(res,400,'text/plain','bad slug');
      const f=path.join(OUTDIR, slug+'.md');
      if(!fs.existsSync(f)) return send(res,404,'text/plain','not found');
      return send(res,200,'text/markdown; charset=utf-8', fs.readFileSync(f));
    }
    if(req.method==='POST' && u.pathname==='/api/work'){
      let b=''; req.on('data',d=>b+=d); req.on('end',()=>{
        let p; try{p=JSON.parse(b||'{}');}catch(e){return send(res,400,'text/plain','bad json');}
        const work=String(p.work||'').toLowerCase();
        if(!['new','contacted','booked','dead'].includes(work))
          return send(res,400,'text/plain','bad work');
        if(!safeSlug(p.slug)) return send(res,400,'text/plain','bad slug');
        // 1) durable append
        appendWorklog({timestamp:new Date().toISOString(), phone:p.phone||'',
          slug:p.slug, work, note:p.note||''});
        // 2) reflect into leads.csv immediately (best effort)
        try{
          const {header,objs}=readCSV(LEADS);
          if(header.includes('work')){
            const row=objs.find(o=>o.outreach_slug===p.slug);
            if(row){ row.work=work; writeCSVAtomic(LEADS,header,objs); }
          }
        }catch(e){ /* worklog already has it; merge will reconcile */ }
        return send(res,200,'application/json','{"ok":true}');
      });
      return;
    }
    send(res,404,'text/plain','not found');
  }catch(e){ send(res,500,'text/plain','error: '+e.message); }
});

server.listen(PORT,'127.0.0.1',()=>{
  console.log('WOW Brand cockpit  ->  http://localhost:'+PORT);
  console.log('  leads:', LEADS);
  console.log('  ctrl-c to stop');
});
