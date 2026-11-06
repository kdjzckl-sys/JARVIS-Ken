// Nap Time Network poster: orchestration. Reads queue/<id>.post.json + the master, posts per platform,
// writes results back atomically, moves the manifest to posted/ when nothing is pending. Never reads the spec
// to decide anything; it only advances the spec's status (queued -> posted) after the manifest moves (live only).
import fs from "node:fs";
import fsp from "node:fs/promises";
import path from "node:path";
import {
  ROOT, PLATFORMS, DAILY_CAP, BACKOFF_MIN, MAX_ATTEMPTS, MAX_BYTES, atomicWriteJson, safeResolve, sha256File,
  looksLikeMp4, log, redact, etDate, etParts, etIso, pausedGlobal, pausedPlatform, bannedHits, makeCtx, platformLive, flag,
  readLedger, ledgerAdd, route, specHash,
} from "./lib.mjs";
import { youtube, instagram, facebook, uploadPost, tiktokOutbox, tiktokBuffer } from "./adapters.mjs";

const QUEUE = path.join(ROOT, "queue");
const POSTED = path.join(ROOT, "posted");
const LOCK = path.join(QUEUE, ".poster.lock");
const TAG = "#AIgenerated";
const ID_RE = /^abr-[0-9]{8}-L?[0-9]{2}$/;
const STALE_POSTING_MS = 30 * 60 * 1000;

// ledger (idempotency, daily cap, backoff, ambiguity holds) lives in %LOCALAPPDATA%: see lib.mjs readLedger/ledgerAdd
const last = (arr) => arr[arr.length - 1];

// ---------- single-instance lock (live only) ----------
async function takeLock(now) {
  await fsp.mkdir(QUEUE, { recursive: true });
  try { const fh = fs.openSync(LOCK, "wx"); fs.writeSync(fh, JSON.stringify({ pid: process.pid, at: now.toISOString() })); fs.closeSync(fh); return true; }
  catch {
    try { if (Date.now() - fs.statSync(LOCK).mtimeMs > 45 * 60 * 1000) { fs.unlinkSync(LOCK); return takeLock(now); } } catch { /* raced */ }
    return false;
  }
}
const dropLock = () => { try { fs.unlinkSync(LOCK); } catch { /* gone */ } };

// ---------- manifest-level validation (any failure refuses the whole reel) ----------
async function validateManifest(m, file) {
  const errs = [];
  if (m.manifest_version !== "1.0") errs.push("manifest_version != 1.0");
  if (!ID_RE.test(m.reel_id || "")) errs.push("reel_id malformed");
  if (path.basename(file).replace(/\.post\.json$/, "") !== m.reel_id) errs.push("filename stem != reel_id");
  if (m.made_for_kids !== false) errs.push("made_for_kids must be false (top level)");
  if (!["kenneth", "auto-gate"].includes(m.approved_by) || !m.approved_at) errs.push("not approved (approved_by/approved_at)");
  if (m.disclosure?.ai_generated !== true || m.disclosure?.caption_tag !== TAG) errs.push("disclosure.ai_generated/caption_tag missing");
  // Approval is bound to the spec (Ultron P1): the manifest carries the hash Kenneth approved; the spec on disk must still match it.
  try {
    const want = m.approval?.spec_sha256;
    if (!/^[0-9a-f]{64}$/.test(want || "")) throw new Error("approval.spec_sha256 missing: manifest not bound to an approved spec");
    const sp = await safeResolve(m.spec_path, ["scripts"], { exts: [".json"] });
    const spec = JSON.parse(await fsp.readFile(sp.abs, "utf8"));
    if (spec.id !== m.reel_id) throw new Error("spec.id != reel_id");
    if (spec.compliance?.approved_spec_sha256 !== want) throw new Error("spec approval hash != manifest approval hash");
    if (specHash(spec) !== want) throw new Error("spec changed since approval: approval void, re-approve (approve.mjs)");
  } catch (e) { errs.push(String(e.message)); }
  let media = null;
  try {
    if (!String(m.media?.local_path || "").replace(/\\/g, "/").startsWith(`renders/${m.reel_id}/`)) throw new Error("media.local_path must be renders/<reel_id>/...");
    const r = await safeResolve(m.media.local_path, ["renders"], { exts: [".mp4"] });
    if (r.size > MAX_BYTES) throw new Error(`master ${r.size} bytes > 100 MB`);
    if (!(await looksLikeMp4(r.abs))) throw new Error("master is not an MP4 (no ftyp box)");
    const sha = await sha256File(r.abs);
    if (!m.media.sha256 || sha !== m.media.sha256) throw new Error("sha256 mismatch: master changed since approval");
    if (m.media.height > m.media.width && m.media.duration_s > 60) throw new Error("9:16 master longer than 60 s");
    let thumb = null;
    if (m.media.thumb_path) { try { thumb = (await safeResolve(m.media.thumb_path, ["renders"], { exts: [".jpg", ".jpeg"] })).abs; } catch { thumb = null; } }
    media = { abs: r.abs, size: r.size, thumb };
  } catch (e) { errs.push(String(e.message)); }
  return { errs, media };
}

// ---------- per-platform validation (failure = held, never retried) ----------
function platformTexts(name, p, m) {
  const t = { youtube: [p.title, p.description, ...(p.tags || [])], instagram: [p.caption], facebook: [p.description], tiktok: [p.caption] }[name] || [];
  return [...t, ...(m.disclosure?.first_line ? [m.disclosure.first_line] : [])];
}
function validatePlatform(name, p, m) {
  const errs = [];
  if (!p.schedule_at || !/([+-]\d{2}:\d{2}|Z)$/.test(p.schedule_at) || Number.isNaN(Date.parse(p.schedule_at))) errs.push("schedule_at missing or no ET offset");
  const body = { youtube: p.description, instagram: p.caption, facebook: p.description, tiktok: p.caption }[name];
  if (!body || !body.includes(TAG)) errs.push(`${TAG} missing from ${name} caption/description`);
  if (name === "youtube") {
    if (p.self_declared_made_for_kids !== false) errs.push("self_declared_made_for_kids must be false");
    if (p.contains_synthetic_media !== true) errs.push("contains_synthetic_media must be true");
    if (!p.title || p.title.length > 100) errs.push("title missing or > 100 chars");
    if (!/#shorts/i.test(`${p.title} ${p.description}`) && m.media.height > m.media.width) errs.push("#shorts missing for 9:16");
    if (!body?.split("\n")[0]?.includes(m.disclosure?.first_line || "AI-generated")) errs.push("description first line must be disclosure.first_line");
  }
  if (name === "facebook" && p.is_ai_generated !== true) errs.push("is_ai_generated must be true");
  if (name === "tiktok") {
    if (p.made_for_kids !== false) errs.push("tiktok made_for_kids must be false");
    if (p.aigc_toggle !== true) errs.push("tiktok aigc_toggle must be true");
  }
  const hits = bannedHits(platformTexts(name, p, m));
  if (hits.length) errs.push(`banned terms: ${hits.join(", ")}`);
  return errs;
}

// ---------- core ----------
/**
 * @param {string} file manifest path (must live in queue/)
 * @param {{now?:Date, forceDry?:boolean, windowMin?:number, only?:string[]}} opts
 */
export async function processManifest(file, opts = {}) {
  const now = opts.now || new Date();
  const out = { reel_id: path.basename(file).replace(/\.post\.json$/, ""), file: path.relative(ROOT, file).replace(/\\/g, "/"), refused: [], platforms: {}, moved: false };
  let m;
  try { m = JSON.parse(await fsp.readFile(file, "utf8")); } catch (e) { out.refused.push(`unreadable manifest: ${e.message}`); return out; }
  if (!fs.realpathSync(path.dirname(file)).toLowerCase().startsWith(fs.realpathSync(QUEUE).toLowerCase())) { out.refused.push("manifest outside queue/"); return out; }
  out.reel_id = m.reel_id || out.reel_id;
  const { errs, media } = await validateManifest(m, file);
  if (errs.length) { out.refused.push(...errs); await log({ lvl: "refuse", reel: out.reel_id, why: errs }); return out; }

  let saveQ = Promise.resolve();
  const save = () => (saveQ = saveQ.then(() => atomicWriteJson(file, m)));
  const ledger = readLedger();
  const windowMs = (opts.windowMin || 0) * 60000;
  const today = etDate(now);
  let dirty = false;

  for (const name of PLATFORMS) {
    const p = m.platforms?.[name];
    if (!p || !p.enabled) continue;
    if (opts.only && !opts.only.includes(name)) continue;
    const res = (out.platforms[name] = { status_before: p.status });
    const evs = ledger.filter((e) => e.reel_id === m.reel_id && e.platform === name);
    const done = evs.find((e) => e.event === "posted");
    const viaUP = route() === "upload-post";
    if (!["pending", "posting"].includes(p.status) && !(name === "tiktok" && p.status === "manual_due")) { res.action = `skip (status ${p.status})`; continue; }
    const writable = !opts.forceDry && platformLive(name);
    if (done) { // crash between post and manifest write: reconcile, never repost
      if (!writable) { res.action = "already posted per ledger (dry-run: manifest untouched)"; continue; }
      Object.assign(p, { status: "posted", post_id: done.post_id ?? p.post_id, url: done.url ?? p.url, posted_at: done.ts_et || etIso(new Date(done.ts)), error: null });
      res.action = "reconciled from ledger (already posted)"; dirty = true; continue;
    }
    if (Date.parse(p.schedule_at) > now.getTime() + windowMs) { res.action = `not due (${p.schedule_at})`; continue; }
    if (pausedPlatform(name)) { res.action = `PAUSE.${name} present`; await log({ lvl: "pause", reel: m.reel_id, platform: name }); continue; }
    const perr = validatePlatform(name, p, m);
    if (perr.length) {
      res.action = "REFUSED"; res.errors = perr;
      if (writable) { p.status = "held"; p.error = perr.join("; "); dirty = true; }
      await log({ lvl: "refuse", reel: m.reel_id, platform: name, why: perr }); continue;
    }
    const todays = ledger.filter((e) => e.platform === name && e.event === "posted" && etDate(new Date(e.ts)) === today).length;
    if (todays >= DAILY_CAP) { res.action = `daily cap ${todays}/${DAILY_CAP} reached`; continue; }
    // Ambiguous final step (Ultron P2): the platform may already have the post. Hold until a human clears it.
    const amb = last(evs.filter((e) => e.event === "ambiguous")), clr = last(evs.filter((e) => e.event === "cleared"));
    if (amb && !(clr && clr.ts > amb.ts)) {
      res.action = "HELD (ambiguous final upload step; verify on the platform, then clear-hold.mjs or mark-posted.mjs)";
      if (writable && p.status !== "held") { p.status = "held"; p.error = `ambiguous final upload step: ${amb.error || "outcome unknown"}`; dirty = true; }
      continue;
    }
    if (p.status === "posting") { // previous run died mid-post
      const st = last(evs.filter((e) => e.event === "start"));
      const finalBegun = st && evs.some((e) => e.event === "final_begin" && e.ts >= st.ts);
      if (finalBegun) { // died inside the final upload step: unknown whether it landed
        if (writable) { p.status = "held"; p.error = "ambiguous final upload step (run died mid-upload): verify on the platform, then clear-hold.mjs or mark-posted.mjs"; dirty = true; await ledgerAdd({ reel_id: m.reel_id, platform: name, event: "ambiguous", error: "run died inside final step" }, now); }
        res.action = "HELD (died inside final upload step, refusing to re-post)"; continue;
      }
      const ig = name === "instagram" && p.container_id;
      if (!ig && st && now.getTime() - Date.parse(st.ts) < STALE_POSTING_MS) { res.action = "posting in progress (<30 min), leaving alone"; continue; }
      if (!ig) { if (writable) { p.status = "held"; p.error = "ambiguous prior attempt: verify on the platform, then set status pending (or posted) by hand"; dirty = true; } res.action = "HELD (ambiguous prior attempt, refusing to double-post)"; continue; }
    }
    const lf = last(evs.filter((e) => e.event === "failed"));
    if (lf && p.attempts > 0 && now.getTime() < Date.parse(lf.ts) + (BACKOFF_MIN[Math.min(p.attempts, 3) - 1] || 60) * 60000) { res.action = "backing off after failure"; continue; }

    const live = !opts.forceDry && platformLive(name) && !(name === "tiktok" && p.route === "buffer" && !flag("NAPTIME_ENABLE_TIKTOK_BUFFER"));
    const ctx = makeCtx({ dry: !live, now, reelId: m.reel_id, platform: name });
    res.mode = live ? "LIVE" : "DRY-RUN";
    const io = {
      setPublicUrl: (u) => { if (!live) return; m.media.public_url = u; m.media.public_url_expires_at = etIso(new Date(now.getTime() + 3600e3)); save(); },
      clearPublicUrl: (ok) => { if (!live || !ok) return; m.media.public_url = null; m.media.public_url_expires_at = null; save(); },
      setContainer: (id) => { if (!live) return; p.container_id = id; save(); },
      warn: (msg) => log({ lvl: "warn", reel: m.reel_id, platform: name, msg }),
      beforeFinal: async () => { if (live) await ledgerAdd({ reel_id: m.reel_id, platform: name, event: "final_begin" }, new Date()); },
    };

    if (name === "tiktok" && !viaUP) { // dormant fallbacks: manual outbox (default) or Buffer behind a flag
      const troute = p.route || "manual";
      if (troute === "api") { res.action = "route api unsupported until TikTok audit passes"; continue; }
      if (troute === "buffer" && live) {
        p.status = "posting"; p.attempts += 1; await save(); await ledgerAdd({ reel_id: m.reel_id, platform: name, event: "start" }, now);
        const r = await tiktokBuffer(ctx, m, p, media, io);
        await finishPlatform(m, p, name, r, now, res, save); dirty = true; continue;
      }
      const o = await tiktokOutbox(m, p, media, { write: live });
      res.action = live ? "outbox written (manual_due: Kenneth posts by hand)" : "WOULD write outbox";
      res.outbox = o.plan;
      if (live) { p.status = "manual_due"; p.error = null; dirty = true; await log({ lvl: "outbox", reel: m.reel_id, dir: o.plan.dir }); }
      continue;
    }

    if (live) { p.status = "posting"; p.attempts += 1; p.error = null; await save(); await ledgerAdd({ reel_id: m.reel_id, platform: name, event: "start" }, now); }
    const fn = viaUP ? uploadPost : { youtube, instagram, facebook }[name]; // direct adapters stay dormant unless secrets.env NAPTIME_ROUTE=direct
    const r = await fn(ctx, m, p, media, io);
    if (!live) {
      res.action = r.ok ? "WOULD POST" : `WOULD FAIL: ${r.error}`;
      res.planned_requests = ctx.planned; res.notes = r.notes; res.creds = r.creds;
      res.would_record = r.ok ? { post_id: r.post_id, url: r.url } : undefined;
      continue;
    }
    await finishPlatform(m, p, name, r, now, res, save); dirty = true;
  }

  if (dirty) await save();
  await saveQ;
  const open = Object.values(m.platforms).some((p) => p.enabled && ["pending", "posting"].includes(p.status));
  const acted = Object.values(out.platforms).some((r) => r.mode === "LIVE" || /reconciled/.test(r.action || ""));
  if (acted && !open) await moveToPosted(file, m, out, now);
  return out;
}

async function finishPlatform(m, p, name, r, now, res, save) {
  if (r.ok) {
    Object.assign(p, { status: "posted", post_id: r.post_id ?? null, url: r.url ?? null, posted_at: etIso(now), error: r.notes?.length ? `NOTE: ${r.notes.join(" | ")}` : null });
    if (r.container_id) p.container_id = r.container_id;
    await ledgerAdd({ reel_id: m.reel_id, platform: name, event: "posted", post_id: p.post_id, url: p.url, ts_et: p.posted_at }, now);
    res.action = "POSTED"; res.post_id = p.post_id; res.url = p.url;
  } else if (r.ambiguous) { // Ultron P2: final step outcome unknown -> hold, never retry
    p.error = redact(`ambiguous final upload step: ${r.error || "outcome unknown"}`);
    p.status = "held";
    await ledgerAdd({ reel_id: m.reel_id, platform: name, event: "ambiguous", error: p.error }, now);
    res.action = "HELD (ambiguous final upload step, will not re-post)"; res.error = p.error;
  } else if (/^missing creds/.test(r.error || "")) { // not an attempt: put it back
    p.status = "pending"; p.attempts = Math.max(0, p.attempts - 1); p.error = r.error; res.action = "no creds, left pending";
  } else {
    p.error = redact(r.error || "unknown");
    p.status = p.attempts >= MAX_ATTEMPTS ? "failed" : "pending";
    await ledgerAdd({ reel_id: m.reel_id, platform: name, event: "failed", error: p.error }, now);
    res.action = p.status === "failed" ? "FAILED (attempts exhausted)" : `failed, retry ${p.attempts}/${MAX_ATTEMPTS}`; res.error = p.error;
  }
  await log({ lvl: r.ok ? "posted" : "fail", reel: m.reel_id, platform: name, action: res.action, post_id: p.post_id, url: p.url, error: p.error });
  await save();
}

async function moveToPosted(file, m, out, now) {
  await fsp.mkdir(POSTED, { recursive: true });
  const dst = path.join(POSTED, path.basename(file));
  await fsp.rename(file, dst);
  out.moved = true;
  try { // spec lifecycle: queued -> posted
    const sp = (await safeResolve(m.spec_path, ["scripts"], { exts: [".json"] })).abs;
    const spec = JSON.parse(await fsp.readFile(sp, "utf8"));
    if (spec.status === "queued") {
      spec.status = "posted"; spec.updated_at = etIso(now);
      (spec.status_history ||= []).push({ status: "posted", at: etIso(now), by: "distribution", note: "manifest moved to posted/" });
      await atomicWriteJson(sp, spec);
    }
  } catch (e) { await log({ lvl: "warn", reel: m.reel_id, msg: `spec status not advanced: ${e.message}` }); }
  await log({ lvl: "moved", reel: m.reel_id, to: "posted/" });
}

// ---------- tick: every manifest in queue/ (or a slot) ----------
export async function runTick({ now = new Date(), forceDry = false, slot = null, windowMin = 0, only = null, manifest = null } = {}) {
  const report = { now: etIso(now), mode: "DRY-RUN", paused: false, slot, reels: [] };
  if (pausedGlobal()) { report.paused = true; report.note = "queue/PAUSE present: nothing posted"; await log({ lvl: "pause", msg: "global PAUSE" }); return report; }
  let files = [];
  if (manifest) files = [path.resolve(manifest)];
  else { try { files = (await fsp.readdir(QUEUE)).filter((f) => /\.post\.json$/.test(f)).sort().map((f) => path.join(QUEUE, f)); } catch { /* no queue yet */ } }
  const anyLive = !forceDry && PLATFORMS.some((p) => platformLive(p));
  report.mode = anyLive ? "LIVE (per-platform flags apply)" : "DRY-RUN";
  if (anyLive && !(await takeLock(now))) { report.note = "another poster run holds queue/.poster.lock"; return report; }
  try {
    for (const f of files) {
      if (slot) { // slot mode: first reel with a pending platform scheduled for this slot hour on or before today
        let m; try { m = JSON.parse(await fsp.readFile(f, "utf8")); } catch { continue; }
        const hit = Object.values(m.platforms || {}).some((p) => p.enabled && ["pending", "posting"].includes(p.status) && p.schedule_at &&
          etDate(new Date(p.schedule_at)) <= etDate(now) && etParts(new Date(p.schedule_at)).time.slice(0, 2) === slot.slice(0, 2));
        if (!hit) continue;
      }
      const r = await processManifest(f, { now, forceDry, windowMin, only });
      report.reels.push(r);
      if (slot) break; // one reel per slot
    }
  } finally { if (anyLive) dropLock(); }
  return report;
}
