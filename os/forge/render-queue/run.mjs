// Render queue runner (forge). Renders ONE job at a time across ventures, gated on the
// forge preflight before every job, so a render never starts into a RAM / commit / disk hole.
// Runs detached: survives the Claude session that started it.
//
// Start:  node os/forge/render-queue/run.mjs            (exits if another runner holds the lock)
// Pause:  create %LOCALAPPDATA%/jarvis/render-queue/PAUSE   (running job finishes; nothing new starts)
// Status: %LOCALAPPDATA%/jarvis/render-queue/status.json and run.log
//
// A job is one JSON file in %LOCALAPPDATA%/jarvis/render-queue/jobs/<id>.json:
//   { "id": "abr-L01-draft", "venture": "ai-baby-reels", "order": 20, "label": "Long-form 1 (draft)",
//     "script": "pipeline/make.mjs", "args": ["scripts/abr-20261118-L01.json", "--free", "--draft"],
//     "output": "renders/abr-20261118-L01/master.mp4" }
// The cwd is fixed per venture. script must be a .mjs inside that venture; args are plain tokens.
// Nothing runs through a shell. Lower "order" renders first.
import fs from 'node:fs';
import path from 'node:path';
import { spawn, spawnSync } from 'node:child_process';

const REPO = 'C:/Users/lionelke/Downloads/JARVIS';
const VENTURES = {
  'ai-baby-reels': REPO + '/os/forge/ventures/ai-baby-reels',
  'ai-job-security-channel': REPO + '/os/forge/ventures/ai-job-security-channel',
};
const ROOT = path.join(process.env.LOCALAPPDATA || 'C:/Users/lionelke/AppData/Local', 'jarvis', 'render-queue');
const JOBS = path.join(ROOT, 'jobs');
const STATE = path.join(ROOT, 'state');
const LOGF = path.join(ROOT, 'run.log');
const LOCK = path.join(ROOT, 'runner.lock');
const MIN_FREE_MB = 1800;        // stricter than the 1500 fleet floor: Chrome headless + node need it
const MIN_DISK_MB = 5000;        // Kenneth's render floor
const JOB_TIMEOUT_MS = 6 * 3600e3;
const IDLE_EXIT_MS = 90 * 60e3;  // exit after 90 min with nothing queued
const HOLD_WAIT_MS = 60e3;
const MAX_ATTEMPTS = 3;
const MAX_RAM_HOLDS = 60;        // make.mjs exit 5 (its own RAM gate) retried this many times

fs.mkdirSync(JOBS, { recursive: true });
fs.mkdirSync(STATE, { recursive: true });
const EOL = String.fromCharCode(10);
const log = (m) => fs.appendFileSync(LOGF, new Date().toISOString() + ' ' + m + EOL);
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const readJSON = (f, d) => { try { return JSON.parse(fs.readFileSync(f, 'utf8')); } catch { return d; } };
const writeJSON = (f, v) => { fs.writeFileSync(f + '.tmp', JSON.stringify(v, null, 2)); fs.renameSync(f + '.tmp', f); };

function alive(pid) { try { process.kill(pid, 0); return true; } catch { return false; } }
function takeLock() {
  try { fs.mkdirSync(LOCK); }
  catch {
    const pid = Number(readJSON(path.join(LOCK, 'pid.json'), {}).pid);
    if (pid && alive(pid)) { console.log('runner already active, pid ' + pid); process.exit(0); }
  }
  writeJSON(path.join(LOCK, 'pid.json'), { pid: process.pid, started: new Date().toISOString() });
}
function releaseLock() { try { fs.rmSync(LOCK, { recursive: true, force: true }); } catch {} }

const TOKEN = /^[A-Za-z0-9_\-.\/:=,]+$/;
function validate(job) {
  const dir = VENTURES[job.venture];
  if (!dir) return 'unknown venture';
  if (typeof job.id !== 'string' || !/^[A-Za-z0-9_\-.]+$/.test(job.id)) return 'bad id';
  if (typeof job.script !== 'string' || !/^[A-Za-z0-9_\-\/]+\.mjs$/.test(job.script) || job.script.includes('..')) return 'bad script';
  const abs = path.resolve(dir, job.script);
  if (!abs.startsWith(path.resolve(dir) + path.sep)) return 'script outside venture';
  if (!fs.existsSync(abs)) return 'script missing';
  if (!Array.isArray(job.args) || job.args.some((a) => typeof a !== 'string' || !TOKEN.test(a) || a.includes('..'))) return 'bad args';
  return null;
}

function preflight() {
  const r = spawnSync('py', ['-3', '-I', REPO + '/os/forge/bench/preflight.py', '--json'], { encoding: 'utf8', timeout: 90e3, windowsHide: true });
  let j = {};
  try { j = JSON.parse(r.stdout); } catch { return { ok: false, why: 'preflight unreadable' }; }
  const verdictOk = (j.verdict === 'GO' || j.verdict === 'DEGRADED') && Number(j.concurrency) >= 1;
  if (!verdictOk) return { ok: false, why: (j.reasons || []).join('; ') || j.verdict, j };
  if (Number(j.free_mb) < MIN_FREE_MB) return { ok: false, why: 'free RAM ' + j.free_mb + ' MB < ' + MIN_FREE_MB, j };
  if (Number(j.disk_free_mb) < MIN_DISK_MB) return { ok: false, why: 'disk ' + j.disk_free_mb + ' MB < ' + MIN_DISK_MB, j };
  // A long render on battery drains it, and a dead battery mid-queue takes the whole box down. Wait for AC.
  const ac = spawnSync('powershell', ['-NoProfile', '-Command', '$b = Get-CimInstance -Namespace root/wmi -ClassName BatteryStatus -ErrorAction SilentlyContinue | Select-Object -First 1; if ($null -eq $b) { "AC" } elseif ($b.PowerOnline) { "AC" } else { "BATTERY" }'], { encoding: 'utf8', timeout: 60e3, windowsHide: true });
  if (String(ac.stdout).trim() === 'BATTERY') return { ok: false, why: 'on battery: plug in to render', j };
  return { ok: true, j };
}

function loadQueue() {
  const jobs = [];
  for (const f of fs.readdirSync(JOBS).filter((n) => n.endsWith('.json'))) {
    const job = readJSON(path.join(JOBS, f), null);
    if (!job || !job.id) continue;
    const st = readJSON(path.join(STATE, job.id + '.json'), { status: 'queued', attempts: 0, ramHolds: 0 });
    jobs.push({ job, st });
  }
  jobs.sort((a, b) => (a.job.order ?? 100) - (b.job.order ?? 100) || a.job.id.localeCompare(b.job.id));
  return jobs;
}

function writeStatus(jobs, note) {
  const counts = {};
  for (const { st } of jobs) counts[st.status] = (counts[st.status] || 0) + 1;
  writeJSON(path.join(ROOT, 'status.json'), {
    at: new Date().toISOString(), pid: process.pid, note, counts,
    jobs: jobs.map(({ job, st }) => ({ id: job.id, venture: job.venture, label: job.label, status: st.status, secs: st.secs, output: st.output, output_mb: st.output_mb, last: st.last })),
  });
}

function runJob(job, st) {
  return new Promise((resolve) => {
    const cwd = VENTURES[job.venture];
    const out = fs.openSync(path.join(STATE, job.id + '.log'), 'a');
    const t0 = Date.now();
    const child = spawn('node', [job.script, ...job.args], { cwd, shell: false, windowsHide: true, stdio: ['ignore', out, out] });
    const timer = setTimeout(() => { log('timeout ' + job.id + ', killing pid ' + child.pid); try { child.kill(); } catch {} }, JOB_TIMEOUT_MS);
    child.on('exit', (code) => { clearTimeout(timer); fs.closeSync(out); resolve({ code: code ?? -1, secs: Math.round((Date.now() - t0) / 1000) }); });
    child.on('error', (e) => { clearTimeout(timer); try { fs.closeSync(out); } catch {} resolve({ code: -2, secs: 0, err: String(e) }); });
  });
}

// Every finished video is loudness-normalized to the platform target (-14 LUFS, true peak -1.5 dBTP)
// so voice is clearly audible on phones. Video is stream-copied; only audio is re-encoded.
// Kenneth 2026-11-06: "add a voice for all of them" (voice existed but sat at about -19 LUFS).
function normalizeAudio(file) {
  const probe = spawnSync('ffprobe', ['-v', 'error', '-select_streams', 'a', '-show_entries', 'stream=index', '-of', 'csv=p=0', file], { encoding: 'utf8', windowsHide: true });
  if (probe.status !== 0 || !String(probe.stdout).trim()) return 'no audio stream, skipped';
  const tmp = file.replace(/\.mp4$/i, '.norm.tmp.mp4');
  const r = spawnSync('ffmpeg', ['-hide_banner', '-v', 'error', '-y', '-i', file, '-map', '0', '-c:v', 'copy', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', tmp], { encoding: 'utf8', windowsHide: true, timeout: 30 * 60e3 });
  if (r.status !== 0 || !fs.existsSync(tmp) || fs.statSync(tmp).size === 0) { try { fs.rmSync(tmp, { force: true }); } catch {} return 'loudnorm failed: ' + String(r.stderr).slice(-200); }
  fs.renameSync(tmp, file);
  return 'loudnorm -14 LUFS ok';
}

async function main() {
  takeLock();
  process.on('exit', releaseLock);
  for (const sig of ['SIGINT', 'SIGTERM']) process.on(sig, () => process.exit(0));
  log('runner start pid ' + process.pid);
  // A job left 'running' by a runner that died mid-render is retried, not stranded.
  for (const { job, st } of loadQueue()) {
    if (st.status === 'running') { st.status = 'held'; st.last = 'runner restarted mid-job'; writeJSON(path.join(STATE, job.id + '.json'), st); }
  }
  let idleSince = Date.now();
  for (;;) {
    const jobs = loadQueue();
    const next = jobs.find(({ st }) => st.status === 'queued' || st.status === 'held');
    if (!next) {
      writeStatus(jobs, 'idle');
      if (Date.now() - idleSince > IDLE_EXIT_MS) { log('idle ' + Math.round(IDLE_EXIT_MS / 60e3) + ' min, exiting'); break; }
      await sleep(HOLD_WAIT_MS); continue;
    }
    idleSince = Date.now();
    const { job, st } = next;
    const sf = path.join(STATE, job.id + '.json');
    const bad = validate(job);
    if (bad) { st.status = 'failed'; st.last = 'rejected: ' + bad; writeJSON(sf, st); log('reject ' + job.id + ': ' + bad); continue; }
    if (fs.existsSync(path.join(ROOT, 'PAUSE'))) { writeStatus(jobs, 'paused'); await sleep(HOLD_WAIT_MS); continue; }
    const pf = preflight();
    if (!pf.ok) { writeStatus(jobs, 'hold: ' + pf.why); await sleep(HOLD_WAIT_MS); continue; }
    st.status = 'running'; st.started = new Date().toISOString(); writeJSON(sf, st);
    writeStatus(loadQueue(), 'running ' + job.id);
    log('start ' + job.id + ' (free ' + pf.j.free_mb + ' MB, commit ' + pf.j.commit_pct + '%, disk ' + pf.j.disk_free_mb + ' MB)');
    const r = await runJob(job, st);
    st.exit = r.code; st.secs = r.secs; st.ended = new Date().toISOString();
    const outAbs = job.output ? path.resolve(VENTURES[job.venture], job.output) : null;
    const outOk = outAbs && fs.existsSync(outAbs) && fs.statSync(outAbs).size > 0;
    if (r.code === 0 && (outOk || !job.output)) {
      const audio = outOk ? normalizeAudio(outAbs) : 'no output';
      st.status = 'done'; st.output = outAbs; st.output_mb = outOk ? Math.round(fs.statSync(outAbs).size / 1048576 * 10) / 10 : null; st.last = 'ok; ' + audio;
    } else if (r.code === 5 && (st.ramHolds || 0) < MAX_RAM_HOLDS) {
      st.status = 'held'; st.ramHolds = (st.ramHolds || 0) + 1; st.last = 'make.mjs RAM gate (exit 5)';
    } else {
      st.attempts = (st.attempts || 0) + 1;
      st.status = st.attempts >= MAX_ATTEMPTS ? 'failed' : 'held';
      st.last = 'exit ' + r.code + (r.err ? ' ' + r.err : '') + (r.code === 0 ? ' but output missing' : '');
    }
    writeJSON(sf, st);
    log('end ' + job.id + ' -> ' + st.status + ' (exit ' + r.code + ', ' + r.secs + ' s)');
    writeStatus(loadQueue(), 'between jobs');
    if (st.status === 'held') await sleep(HOLD_WAIT_MS);
  }
  writeStatus(loadQueue(), 'exited');
}

main().catch((e) => { log('fatal ' + (e && e.stack || e)); process.exit(1); });
