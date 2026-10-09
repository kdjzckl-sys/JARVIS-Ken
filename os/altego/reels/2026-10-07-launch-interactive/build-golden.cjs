// GOLDEN variant of the interactive launch film. Recipe: os/altego/showcase-lab/GOLDEN-STRATEGY.md
// ("native-caption identity hook"): a 15+ word identity line in platform-native caption style on frame 1, the real
// product on screen from 0s, a lit (non-dark) grade, hard cuts on a 2.2-3.2s shot rhythm, <=20s, music only.
// Same capture-retimed.mp4 footage, same phone, same logo/fonts/score generator as build.cjs. Writes ONLY *_golden files;
// never touches altego-launch-interactive_1080x1920.mp4 or _v4.mp4.
//   node build-golden.cjs --preview   -> review_golden.jpg
//   node build-golden.cjs             -> altego-launch-interactive_golden.mp4 + cover_golden.jpg
const fs = require('fs'), path = require('path'), { spawn, spawnSync } = require('child_process');
const { chromium } = require('C:/Users/lionelke/Downloads/Alt.-Ego-/server/node_modules/playwright');
const HERE = __dirname, RAW = 'C:/Users/lionelke/astra-lab/raw/launch';
const FF = 'C:/Users/lionelke/AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe/ffmpeg-8.1.1-full_build/bin/ffmpeg.exe';
const FPS = 30, PW = 560;

// [out duration, source window in capture-retimed.mp4]. App stays ~1.0-1.07x (Kenneth's readable-UI call).
// Worlds get 3.0s each (v5 had 2.6s and read too fast); still inside the gated 2.0-3.5s shot cell.
const SCENES = [
  { d: 3.2, src: [0.0, 3.0] },     // 0 identity caption (19 words) over Entry + Begin tap      1.07x
  { d: 2.2, src: [17.5, 19.7] },   // 1 same caption keeps reading; question prompt typed        1.00x
  { d: 3.0, src: [26.5, 29.5] },   // 2 reveal: archetype + shadow                               1.00x
  { d: 3.0, src: [55.0, 58.0] },   // 3 Astra                                                    1.00x
  { d: 3.0, src: [68.0, 71.0] },   // 4 Higher-Self                                              1.00x
  { d: 3.0, src: [74.0, 77.0] },   // 5 Brotherhood                                              1.00x
  { d: 2.5, src: null },           // 6 end card, fully legible by 0.3s, no build, no fade-out
];
// Identity form ("how it feels to ...", startup-reels H01) + 15+ first-frame words (showcase rule #1). 19 words.
const HOOK = ['how it feels to answer 10 minutes', 'of questions and finally get told', 'who you actually are,', 'shadow included'];
const starts = [0]; SCENES.forEach(s => starts.push(+(starts[starts.length - 1] + s.d).toFixed(3)));
const T = starts[starts.length - 1], NF = Math.round(T * FPS);

const FR = path.join(HERE, 'frames-golden');
function extract() {
  fs.rmSync(FR, { recursive: true, force: true });
  SCENES.forEach((s, i) => {
    if (!s.src) return;
    const dir = path.join(FR, 's' + i); fs.mkdirSync(dir, { recursive: true });
    const [a, b] = s.src, k = s.d / (b - a);
    const r = spawnSync(FF, ['-v', 'error', '-y', '-ss', String(a), '-to', String(b), '-i', path.join(HERE, 'capture-retimed.mp4'),
      '-vf', `setpts=(PTS-STARTPTS)*${k.toFixed(5)},fps=${FPS},scale=${PW}:-2:flags=lanczos`, '-q:v', '2', path.join(dir, '%06d.jpg')]);
    if (r.status) throw Error('extract failed s' + i + ' ' + r.stderr);
  });
}
function frameFor(t) {
  let si = starts.findIndex((v, i) => t >= v && t < starts[i + 1]); if (si < 0) si = SCENES.length - 1;
  if (!SCENES[si].src) return null;
  const dir = path.join(FR, 's' + si), n = fs.readdirSync(dir).length;
  const idx = Math.min(n, Math.max(1, Math.floor((t - starts[si]) * FPS) + 1));
  return path.join(dir, String(idx).padStart(6, '0') + '.jpg');
}

const b64 = f => fs.readFileSync(f).toString('base64');
const INK = '#16141f';
const logo = 'data:image/svg+xml;base64,' + Buffer.from(fs.readFileSync(RAW + '/logo-stacked.svg', 'utf8').replaceAll('currentColor', INK)).toString('base64');
const fonts = [['Fraunces', 'Fraunces-400'], ['Inter', 'InterTight-400'], ['Michroma', 'Michroma-Regular']]
  .map(([n, f]) => `@font-face{font-family:${n};src:url(data:font/ttf;base64,${b64(RAW + '/fonts/' + f + '.ttf')})}`).join('');
const html = `<!doctype html><meta charset="utf-8"><style>${fonts}*{margin:0}body{background:#e9e3d6}canvas{display:block}</style>
<canvas width="1080" height="1920"></canvas><script>
const C=document.querySelector('canvas'),c=C.getContext('2d');
const INK='${INK}',V='#7b68f0',B='#2fa9c4',G='#b88a3e';
const clamp=x=>Math.max(0,Math.min(1,x)),ease=x=>{x=clamp(x);return x*x*(3-2*x)};
const starts=${JSON.stringify(starts)};
let LOGO=new Image();LOGO.src='${logo}';
window.ready=Promise.all([new Promise(r=>LOGO.onload=r),...['Fraunces','Inter','Michroma'].map(f=>document.fonts.load('40px '+f))]);
function text(s,y,size=80,color=INK,font='Fraunces'){c.fillStyle=color;c.font=size+'px '+font;c.textAlign='center';c.fillText(s,540,y)}
function line(y,color=V,w=150){c.fillStyle=color;c.fillRect(540-w/2,y,w,2)}
function phone(im,t,x=260,y=545,w=${PW}){if(!im)return;let h=w*844/390;c.save();c.translate(x+w/2,y+h/2);c.rotate(Math.sin(t*.35)*.009);c.translate(-w/2,-h/2);
 c.shadowColor='rgba(40,30,20,.45)';c.shadowBlur=70;c.shadowOffsetY=24;c.fillStyle='#12141d';c.beginPath();c.roundRect(-12,-12,w+24,h+24,53);c.fill();c.shadowBlur=0;c.shadowOffsetY=0;c.strokeStyle='#5a5b66';c.lineWidth=2;c.stroke();
 c.beginPath();c.roundRect(0,0,w,h,42);c.clip();c.fillStyle='#06070b';c.fillRect(0,0,w,h);c.filter='brightness(1.3) contrast(1.04)';c.drawImage(im,0,0,w,h);c.filter='none';c.restore()}
const load=src=>new Promise(r=>{if(!src)return r(null);const i=new Image;i.onload=()=>r(i);i.src=src});
// Platform-native caption: TikTok "background" text style, white sans on a dark rounded box, small-medium, centered.
function caption(lines,yc,size=46,lh=62){c.font='600 '+size+'px Inter';c.textAlign='center';
 const w=Math.max(...lines.map(s=>c.measureText(s).width))+60,h=lines.length*lh+28,y0=yc-h/2;
 c.fillStyle='rgba(14,12,20,.86)';c.beginPath();c.roundRect(540-w/2,y0,w,h,20);c.fill();
 c.fillStyle='#ffffff';c.textBaseline='middle';lines.forEach((s,i)=>c.fillText(s,540,y0+14+lh/2+i*lh));c.textBaseline='alphabetic'}
const HOOK=${JSON.stringify(HOOK)};
window.draw=async function(t,src){const im=await load(src);
 c.globalAlpha=1;
 let si=starts.findIndex((v,i)=>t>=v&&t<starts[i+1]);if(si<0)si=starts.length-2;
 let u=t-starts[si],dur=starts[si+1]-starts[si],col=si===4?B:si>=5?G:V;
 // Lit grade: warm paper field (brand cream), soft tinted glow. Replaces the near-black field (v4 Y 30.9, v5 Y 40.2).
 let grad=c.createRadialGradient(540+80*Math.sin(t*.3),1000,10,540,1000,1150);grad.addColorStop(0,'#f7f3ea');grad.addColorStop(.6,'#e6dfd1');grad.addColorStop(1,'#cfc6b6');c.fillStyle=grad;c.fillRect(0,0,1080,1920);
 let g2=c.createRadialGradient(540,1250,10,540,1250,700);g2.addColorStop(0,col+'30');g2.addColorStop(1,col+'00');c.fillStyle=g2;c.fillRect(0,0,1080,1920);
 c.strokeStyle=col+'30';c.lineWidth=1;for(let j=0;j<14;j++){let a=j*2.399+t*.014,x=540+Math.cos(a)*(320+j*22),y=980+Math.sin(a)*(570+j*24);c.beginPath();c.moveTo(x,y);c.lineTo(540+Math.cos(a+2.399)*(342+j*22),980+Math.sin(a+2.399)*(594+j*24));c.stroke();c.fillStyle=col+'70';c.beginPath();c.arc(x,y,2.3,0,7);c.fill()}
 const last=si===starts.length-2;
 const py=560-10*ease(u/dur),pz=si%2?1.06:1;   // slow drift + alternate slight punch-in: each hard cut reads as a re-frame
 const ph=y=>{c.save();c.translate(540,y+600);c.scale(pz,pz);c.translate(-540,-(y+600));phone(im,t,260,y);c.restore()};
 if(!last){text('ALT. EGO',150,30,INK,'Michroma');line(190,col,90)}
 if(si<=1){ph(py+120);caption(HOOK,395)}
 if(si===2){ph(py+60);caption(['your archetype.','and your shadow.'],330,54,70)}
 if(si===3){ph(py+60);caption(['Astra: know yourself'],320,54,70)}
 if(si===4){ph(py+60);caption(['Higher-Self: build yourself'],320,54,70)}
 if(si===5){ph(py+60);caption(['Brotherhood: prove yourself'],320,54,70)}
 if(last){c.globalAlpha=ease(u/.3);   // quick settle, then static and fully legible for 2.2s
  c.drawImage(LOGO,330,330,420,408);
  text('CHASING GREATNESS',830,30,G,'Inter');line(871,G,160);
  text('The first wave is open.',1010,73);text('Find out who you are.',1100,69);
  caption(['LINK IN BIO'],1330,56,72);text('PRIVATE BETA  /  FREE',1470,32,G,'Inter');}
 c.globalAlpha=1;};
</script>`;

function audio(out) {
  const sr = 48000, N = Math.round(sr * T), buf = Buffer.alloc(44 + N * 4);
  buf.write('RIFF'); buf.writeUInt32LE(buf.length - 8, 4); buf.write('WAVEfmt ', 8); buf.writeUInt32LE(16, 16); buf.writeUInt16LE(1, 20); buf.writeUInt16LE(2, 22);
  buf.writeUInt32LE(sr, 24); buf.writeUInt32LE(sr * 4, 28); buf.writeUInt16LE(4, 32); buf.writeUInt16LE(16, 34); buf.write('data', 36); buf.writeUInt32LE(N * 4, 40);
  const cuts = starts.slice(1, -1), notes = [146.832, 174.614, 220, 293.665, 349.228, 440, 293.665, 220];
  for (let i = 0; i < N; i++) {
    const t = i / sr, env = Math.min(1, t / 0.4) * Math.min(1, (T - t) / 1.2); let v = 0;   // audible by 0.4s
    for (const f of [73.416, 146.832, 220, 293.665]) v += .036 * Math.sin(2 * Math.PI * f * t + .7 * Math.sin(t * .3)) * env;
    const beat = Math.floor(t / .625), bt = t - beat * .625, f = notes[beat % 8];
    v += .115 * Math.exp(-bt * 5) * (1 - Math.exp(-bt * 90)) * Math.sin(2 * Math.PI * f * t);
    const kick = t % 1.25; v += .11 * Math.exp(-kick * 13) * Math.sin(2 * Math.PI * (48 * kick + 4 * (1 - Math.exp(-kick * 20))));
    for (const cut of cuts) { const d = t - cut; if (d >= 0 && d < 1.8) v += .055 * Math.exp(-d * 3) * Math.sin(2 * Math.PI * 587.33 * d) * (1 - Math.exp(-d * 30)); }
    v *= env;
    for (let ch = 0; ch < 2; ch++) { const a = Math.tanh(v + env * .012 * Math.sin(2 * Math.PI * (ch ? 220.3 : 219.7) * t)); buf.writeInt16LE(Math.round(a * 32767), 44 + i * 4 + ch * 2); }
  }
  fs.writeFileSync(out, buf);
}

(async () => {
  const preview = process.argv.includes('--preview');
  const out = path.join(HERE, 'altego-launch-interactive_golden.mp4');
  if (/_1080x1920\.mp4$|_v4\.mp4$/.test(out)) throw Error('refusing to overwrite a protected render');
  extract();
  const stage = path.join(HERE, 'stage-golden.html'); fs.writeFileSync(stage, html);
  const br = await chromium.launch({ args: ['--disk-cache-size=1', '--disable-background-networking'] });
  const ctx = await br.newContext({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await ctx.route(/^https?:/, r => r.abort());
  const page = await ctx.newPage();
  await page.goto('file:///' + stage.replaceAll('\\', '/')); await page.evaluate(() => ready);
  const drawAt = async t => { const f = frameFor(t); await page.evaluate(([t, s]) => draw(t, s), [t, f ? 'data:image/jpeg;base64,' + b64(f) : null]); };
  if (preview) {
    const times = []; starts.slice(0, -1).forEach((s, i) => { const d = SCENES[i].d; times.push(s + .05, s + d * .5, s + d - .1); });
    const shots = [];
    for (const t of times) { await drawAt(t); shots.push((await page.screenshot({ type: 'jpeg', quality: 80 })).toString('base64')); }
    await page.evaluate(async ([shots, times]) => {
      const sheet = document.createElement('canvas'); sheet.width = 1080; sheet.height = Math.ceil(shots.length / 3) * 680; const q = sheet.getContext('2d');
      for (let i = 0; i < shots.length; i++) { const im = new Image(); im.src = 'data:image/jpeg;base64,' + shots[i]; await im.decode();
        q.drawImage(im, (i % 3) * 360, Math.floor(i / 3) * 680, 360, 640); q.fillStyle = '#f0f'; q.font = '22px sans-serif'; q.fillText(times[i].toFixed(2) + 's', (i % 3) * 360 + 12, Math.floor(i / 3) * 680 + 668); }
      window.sheet = sheet.toDataURL('image/jpeg', .85);
    }, [shots, times]);
    fs.writeFileSync(path.join(HERE, 'review_golden.jpg'), Buffer.from((await page.evaluate(() => sheet)).split(',')[1], 'base64'));
    console.log('review_golden.jpg', times.length, 'shots,', T, 's');
  } else {
    const wav = path.join(HERE, 'score-golden.wav'); audio(wav);
    await drawAt(0.05); await page.screenshot({ path: path.join(HERE, 'cover_golden.jpg'), type: 'jpeg', quality: 94 });   // cover = the 19-word first frame
    const p = spawn(FF, ['-v', 'error', '-y', '-f', 'image2pipe', '-c:v', 'mjpeg', '-framerate', String(FPS), '-i', 'pipe:0', '-i', wav,
      '-c:v', 'libx264', '-preset', 'fast', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-t', String(T), out],
      { stdio: ['pipe', 'inherit', 'inherit'] });
    p.stdin.on('error', () => {});
    const done = new Promise((res, rej) => p.on('close', code => code ? rej(Error('ffmpeg ' + code)) : res()));
    for (let f = 0; f < NF; f++) {
      await drawAt(f / FPS);
      const jpg = await page.screenshot({ type: 'jpeg', quality: 94 });
      if (!p.stdin.write(jpg)) await new Promise(r => p.stdin.once('drain', r));
      if (f % 90 === 0) console.log('frame', f, '/', NF);
    }
    p.stdin.end(); await done; fs.rmSync(wav, { force: true });
    const tmp = out.replace('.mp4', '.tmp.mp4');
    const ln = spawnSync(FF, ['-v', 'error', '-y', '-i', out, '-c:v', 'copy', '-af', 'loudnorm=I=-14:TP=-2:LRA=11,aresample=48000',
      '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', tmp], { stdio: 'inherit' });
    if (ln.status) throw Error('loudnorm failed'); fs.renameSync(tmp, out);
    console.log('done', out, T, 's');
  }
  fs.rmSync(FR, { recursive: true, force: true }); fs.rmSync(stage, { force: true });
  await br.close();
})().catch(e => { console.error(e); process.exit(1); });
