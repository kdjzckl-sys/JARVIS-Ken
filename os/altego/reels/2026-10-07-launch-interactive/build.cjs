// Interactive launch film: the launch-brag look (same palette, constellation field, Fraunces headlines,
// floating phone, brief dips, same synthesized D-minor score, same end card) with the REAL recorded app
// (capture-retimed.mp4) playing inside the phone instead of stills. Every on-screen line is landing copy.
//   node build.cjs --preview   -> review.jpg (contact sheet, check before the full render)
//   node build.cjs             -> altego-launch-interactive_1080x1920.mp4 + cover.jpg
const fs = require('fs'), path = require('path'), { spawn, spawnSync } = require('child_process');
const { chromium } = require('C:/Users/lionelke/Downloads/Alt.-Ego-/server/node_modules/playwright');
const HERE = __dirname, RAW = 'C:/Users/lionelke/astra-lab/raw/launch';
const FF = 'C:/Users/lionelke/AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe/ffmpeg-8.1.1-full_build/bin/ffmpeg.exe';
const FPS = 30, PW = 560;                      // phone screen width on the 1080 canvas (source is 780 wide -> downscale, crisp)

// Scene: [out duration, source start, source end] in capture-retimed.mp4 seconds; null = no footage (end card).
const SCENES = [
  // v5 (showcase-lab PLAYBOOK): app still ~1.0-1.1x person speed (Kenneth's v2 call), but each window is cut to
  // 2.4-3.4s (rule #2, 2.0-3.5s median) and joined with HARD cuts; only Brotherhood -> end card is a soft move.
  // v4 was 2.5/5.0/3.5/6.0/3.5/4.5/4.5/4.5/5.5 = 39.5s, every transition a 0.35-1.0s fade.
  { d: 2.8, src: [0.0, 2.8] },     // 0 15+ word hook (native text) over Entry + Begin tap     1.00x
  { d: 2.8, src: [3.5, 6.4] },     // 1 hook text holds; Birth step typed                      1.04x
  { d: 3.0, src: [17.5, 20.7] },   // 2 Answer the questions. Prompt typed                     1.07x
  { d: 3.4, src: [26.5, 30.0] },   // 3 Your archetype. Your shadow. Reveal                    1.03x
  { d: 2.4, src: [48.5, 51.0] },   // 4 Three worlds. One you. Picker                          1.04x
  { d: 2.6, src: [55.0, 57.8] },   // 5 Astra, Origin Report                                    1.08x
  { d: 2.6, src: [68.0, 70.8] },   // 6 Higher-Self, Hexagon                                    1.08x
  { d: 2.6, src: [74.0, 76.8] },   // 7 Brotherhood (0.45s soft move out into the card)         1.08x
  { d: 4.6, src: null },           // 8 end card: line-by-line build in 1.6s, LINK IN BIO opaque 3.0s, no fade-out
];
const HOOK = ['Most personality tests run on', 'self-reported data. Alt. Ego reads', 'how you actually behave, then builds', 'your life around it.'];
const starts = [0]; SCENES.forEach(s => starts.push(+(starts[starts.length - 1] + s.d).toFixed(3)));
const T = starts[starts.length - 1], NF = Math.round(T * FPS);

// 1. Footage frames per scene, already retimed to the scene length (frames/sN/000001.jpg ...).
const FR = path.join(HERE, 'frames-film');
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
function frameFor(t) {                          // footage frame file for film time t
  let si = starts.findIndex((v, i) => t >= v && t < starts[i + 1]); if (si < 0) si = SCENES.length - 1;
  if (!SCENES[si].src) return null;
  const dir = path.join(FR, 's' + si), n = fs.readdirSync(dir).length;
  const idx = Math.min(n, Math.max(1, Math.floor((t - starts[si]) * FPS) + 1));
  return path.join(dir, String(idx).padStart(6, '0') + '.jpg');
}

// 2. Stage: brag's canvas language, phone draws a passed-in frame.
const b64 = f => fs.readFileSync(f).toString('base64');
const logo = 'data:image/svg+xml;base64,' + Buffer.from(fs.readFileSync(RAW + '/logo-stacked.svg', 'utf8').replaceAll('currentColor', '#f3f0e9')).toString('base64');
const fonts = [['Fraunces', 'Fraunces-400'], ['Inter', 'InterTight-400'], ['Michroma', 'Michroma-Regular']]
  .map(([n, f]) => `@font-face{font-family:${n};src:url(data:font/ttf;base64,${b64(RAW + '/fonts/' + f + '.ttf')})}`).join('');
const html = `<!doctype html><meta charset="utf-8"><style>${fonts}*{margin:0}body{background:#06070b}canvas{display:block}</style>
<canvas width="1080" height="1920"></canvas><script>
const C=document.querySelector('canvas'),c=C.getContext('2d');
const P='#f3f0e9',V='#9d8cff',B='#67d3ea',G='#dcb26f';
const clamp=x=>Math.max(0,Math.min(1,x)),ease=x=>{x=clamp(x);return x*x*(3-2*x)};
const starts=${JSON.stringify(starts)};
let LOGO=new Image();LOGO.src='${logo}';
window.ready=Promise.all([new Promise(r=>LOGO.onload=r),...['Fraunces','Inter','Michroma'].map(f=>document.fonts.load('40px '+f))]);
function text(s,y,size=80,color=P,font='Fraunces'){c.fillStyle=color;c.font=size+'px '+font;c.textAlign='center';c.fillText(s,540,y)}
function line(y,color=V,w=150){c.fillStyle=color;c.fillRect(540-w/2,y,w,2)}
function phone(im,t,x=260,y=545,w=${PW}){if(!im)return;let h=w*844/390;c.save();c.translate(x+w/2,y+h/2);c.rotate(Math.sin(t*.35)*.009);c.scale(1+Math.sin(t*.45)*.006,1+Math.sin(t*.45)*.006);c.translate(-w/2,-h/2);
 c.shadowColor='#000';c.shadowBlur=60;c.fillStyle='#12141d';c.beginPath();c.roundRect(-12,-12,w+24,h+24,53);c.fill();c.shadowBlur=0;c.strokeStyle='#454650';c.lineWidth=2;c.stroke();
 c.beginPath();c.roundRect(0,0,w,h,42);c.clip();c.fillStyle='#06070b';c.fillRect(0,0,w,h);c.filter='brightness(1.22) contrast(1.04)';c.drawImage(im,0,0,w,h);c.filter='none';c.restore()}
const load=src=>new Promise(r=>{if(!src)return r(null);const i=new Image;i.onload=()=>r(i);i.src=src});
// v5 grade: lifted off near-black (v4 measured Y 30.9, ~4th darkest of 76). Deep indigo field + brighter glow,
// footage brightened a touch so the dark app UI reads. Still the brand palette, not a wash.
const BG='#1d1b2e',BG2='#2a2744';
const HOOK=${JSON.stringify(HOOK)};
// Platform-native caption block (rule #6): sans, white on a translucent pill, centered.
function caption(lines,y0,size=44,lh=60){c.font='600 '+size+'px Inter';c.textAlign='center';
 const w=Math.max(...lines.map(s=>c.measureText(s).width))+64,h=lines.length*lh+34;
 c.fillStyle='rgba(8,8,14,.62)';c.beginPath();c.roundRect(540-w/2,y0-size-14,w,h,22);c.fill();
 c.fillStyle='#ffffff';lines.forEach((s,i)=>c.fillText(s,540,y0+i*lh))}
window.draw=async function(t,src){const im=await load(src);
 c.globalAlpha=1;c.fillStyle=BG;c.fillRect(0,0,1080,1920);
 let si=starts.findIndex((v,i)=>t>=v&&t<starts[i+1]);if(si<0)si=starts.length-2;
 let u=t-starts[si],dur=starts[si+1]-starts[si],col=si===6?B:si===7||si===8?G:V;
 const gy=si>=8?1030:si%2?800:1220;   // v5: glow alternates high/low per shot so each hard cut is a visible re-frame
 let grad=c.createRadialGradient(540+90*Math.sin(t*.3),gy,10,540,gy,1050);grad.addColorStop(0,col+'5a');grad.addColorStop(.55,BG2);grad.addColorStop(1,BG);c.fillStyle=grad;c.fillRect(0,0,1080,1920);
 c.strokeStyle=col+'26';c.lineWidth=1;for(let j=0;j<14;j++){let a=j*2.399+t*.014,x=540+Math.cos(a)*(320+j*22),y=980+Math.sin(a)*(570+j*24);c.beginPath();c.moveTo(x,y);c.lineTo(540+Math.cos(a+2.399)*(342+j*22),980+Math.sin(a+2.399)*(594+j*24));c.stroke();c.fillStyle=col+'80';c.beginPath();c.arc(x,y,2.3,0,7);c.fill()}
 // v5: hard cuts. No fade in on any scene; only Brotherhood eases out (0.45s) into the end card.
 let last=si===starts.length-2;c.globalAlpha=si===7?ease((dur-u)/.45):1;
 if(!last&&si>1){text('ALT. EGO',165,32,P,'Michroma');line(213,col,100)}
 const py=545-12*ease(u/dur),pz=si%2?1.10:1;   // alternate a slight punch-in so each hard cut reads as a cut
 const ph=(x,y)=>{c.save();c.translate(540,y+600);c.scale(pz,pz);c.translate(-540,-(y+600));phone(im,t,x,y);c.restore()};
 if(si<=1){text('ALT. EGO',150,30,P,'Michroma');caption(HOOK,268);ph(260,py+60)}
 if(si===2){text('Answer the questions.',333,80);text('Get your read in about 10 minutes.',418,35,P,'Inter');ph(260,py)}
 if(si===3){text('Your archetype.',333,88);text('Your shadow.',441,88,V);ph(260,py)}
 if(si===4){text('Three worlds.',333,96);text('One you.',441,96,V);ph(260,py)}
 if(si===5){text('Astra',333,106,V);text('Know yourself.',441,82);ph(260,py)}
 if(si===6){text('Higher-Self',333,99,B);text('Build yourself.',441,82);ph(260,py)}
 if(si===7){text('Brotherhood',333,96,G);text('Prove yourself.',441,82);ph(260,py)}
 if(last){const st=(a,b)=>{const k=ease((u-a)/(b-a));c.globalAlpha=k;return (1-k)*24};   // v5: line-by-line, done by 1.6s, never fades
 let dy=st(.05,.6);c.drawImage(LOGO,330,340+dy,420,408);
 dy=st(.35,.9);text('CHASING GREATNESS',830+dy,30,G,'Inter');line(931+dy,G,160);
 dy=st(.65,1.25);text('The first wave is open.',1090+dy,73);text('Find out who you are.',1180+dy,69);
 dy=st(1.0,1.6);text('LINK IN BIO',1420+dy,48,P,'Michroma');text('PRIVATE BETA  /  FREE',1500+dy,30,G,'Inter');}
 c.globalAlpha=1;};
</script>`;

// 3. Score: brag's generator, stretched to T with tuned notes on these cuts.
function audio(out) {
  const sr = 48000, N = Math.round(sr * T), buf = Buffer.alloc(44 + N * 4);
  buf.write('RIFF'); buf.writeUInt32LE(buf.length - 8, 4); buf.write('WAVEfmt ', 8); buf.writeUInt32LE(16, 16); buf.writeUInt16LE(1, 20); buf.writeUInt16LE(2, 22);
  buf.writeUInt32LE(sr, 24); buf.writeUInt32LE(sr * 4, 28); buf.writeUInt16LE(4, 32); buf.writeUInt16LE(16, 34); buf.write('data', 36); buf.writeUInt32LE(N * 4, 40);
  const cuts = starts.slice(1, -1), notes = [146.832, 174.614, 220, 293.665, 349.228, 440, 293.665, 220];
  for (let i = 0; i < N; i++) {
    const t = i / sr, env = Math.min(1, t / 1.1) * Math.min(1, (T - t) / 1.6); let v = 0;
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
  extract();
  const stage = path.join(HERE, 'stage.html'); fs.writeFileSync(stage, html);
  const br = await chromium.launch({ args: ['--disk-cache-size=1', '--disable-background-networking'] });
  const ctx = await br.newContext({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await ctx.route(/^https?:/, r => r.abort());
  const page = await ctx.newPage();
  await page.goto('file:///' + stage.replaceAll('\\', '/')); await page.evaluate(() => ready);
  const drawAt = async t => { const f = frameFor(t); await page.evaluate(([t, s]) => draw(t, s), [t, f ? 'data:image/jpeg;base64,' + b64(f) : null]); };
  if (preview) {
    const times = []; starts.slice(0, -1).forEach((s, i) => { const d = SCENES[i].d; times.push(s + .3, s + d * .5, s + d - .3); });
    const shots = [];
    for (const t of times) { await drawAt(t); shots.push((await page.screenshot({ type: 'jpeg', quality: 80 })).toString('base64')); }
    await page.evaluate(async ([shots, times]) => {
      const sheet = document.createElement('canvas'); sheet.width = 1080; sheet.height = Math.ceil(shots.length / 3) * 680; const q = sheet.getContext('2d');
      for (let i = 0; i < shots.length; i++) { const im = new Image(); im.src = 'data:image/jpeg;base64,' + shots[i]; await im.decode();
        q.drawImage(im, (i % 3) * 360, Math.floor(i / 3) * 680, 360, 640); q.fillStyle = '#ff0'; q.font = '22px sans-serif'; q.fillText(times[i].toFixed(2) + 's', (i % 3) * 360 + 12, Math.floor(i / 3) * 680 + 668); }
      window.sheet = sheet.toDataURL('image/jpeg', .85);
    }, [shots, times]);
    fs.writeFileSync(path.join(HERE, 'review.jpg'), Buffer.from((await page.evaluate(() => sheet)).split(',')[1], 'base64'));
    console.log('review.jpg', times.length, 'shots,', T, 's');
  } else {
    const wav = path.join(HERE, 'score.wav'); audio(wav);
    await drawAt(starts[3] + 2.0); await page.screenshot({ path: path.join(HERE, 'cover.jpg'), type: 'jpeg', quality: 94 });
    const out = path.join(HERE, 'altego-launch-interactive_1080x1920.mp4');
    const p = spawn(FF, ['-v', 'error', '-y', '-f', 'image2pipe', '-c:v', 'mjpeg', '-framerate', String(FPS), '-i', 'pipe:0', '-i', wav,
      '-c:v', 'libx264', '-preset', 'fast', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-t', String(T), out],
      { stdio: ['pipe', 'inherit', 'inherit'] });
    p.stdin.on('error', () => {});
    const done = new Promise((res, rej) => p.on('close', code => code ? rej(Error('ffmpeg ' + code)) : res()));
    for (let f = 0; f < NF; f++) {
      await drawAt(f / FPS);
      const jpg = await page.screenshot({ type: 'jpeg', quality: 94 });
      if (!p.stdin.write(jpg)) await new Promise(r => p.stdin.once('drain', r));   // backpressure: never queue frames in memory
      if (f % 90 === 0) console.log('frame', f, '/', NF);
    }
    p.stdin.end(); await done; fs.rmSync(wav, { force: true });
    // The brag score renders ~-22 LUFS raw; bring it to the launch video's -14 LUFS.
    const tmp = out.replace('.mp4', '.tmp.mp4');
    const ln = spawnSync(FF, ['-v', 'error', '-y', '-i', out, '-c:v', 'copy', '-af', 'loudnorm=I=-14:TP=-2:LRA=11,aresample=48000',
      '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', tmp], { stdio: 'inherit' });
    if (ln.status) throw Error('loudnorm failed'); fs.renameSync(tmp, out);
    fs.rmSync(FR, { recursive: true, force: true });
    console.log('done', out, T, 's');
  }
  await br.close();
})().catch(e => { console.error(e); process.exit(1); });
