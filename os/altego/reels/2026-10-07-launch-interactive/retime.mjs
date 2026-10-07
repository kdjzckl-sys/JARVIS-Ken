// Retime capture.mp4 to person speed: each marker segment is sped up to the length the script intended
// (the box ran wheel steps at ~0.2 s each, so scrolls recorded 5-8x slow). Reveal stays 1x.
//   node retime.mjs  ->  capture-retimed.mp4 + retimed-markers.json
import { spawnSync } from 'node:child_process';
import fs from 'node:fs';
const FF = 'C:/Users/lionelke/AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe/ffmpeg-8.1.1-full_build/bin/ffmpeg.exe';
const TARGET = { entry: 3.0, birth: 6.5, chart: 7.5, prompt: 4.5, dilemma: 3.0, reveal: 9.0, 'reveal-scroll': 15.0,
  worlds: 6.0, astra: 10.5, higher: 9.0, brotherhood: 5.5 };
const m = JSON.parse(fs.readFileSync('markers.json', 'utf8')).markers;
const parts = [], out = []; let at = 0;
for (let i = 0; i < m.length - 1; i++) {
  const { name, t: a } = m[i], b = m[i + 1].t, real = b - a, want = Math.min(real, TARGET[name] ?? real), k = real / want;
  parts.push(`[0:v]trim=start=${a}:end=${b},setpts=(PTS-STARTPTS)/${k.toFixed(4)},fps=30[s${i}]`);
  out.push({ name, start: +at.toFixed(2), seconds: +want.toFixed(2), speed: +k.toFixed(2) }); at += want;
}
const fc = parts.join(';') + ';' + parts.map((_, i) => `[s${i}]`).join('') + `concat=n=${parts.length}:v=1:a=0[v]`;
const r = spawnSync(FF, ['-v', 'error', '-y', '-i', 'capture.mp4', '-filter_complex', fc, '-map', '[v]',
  '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', 'capture-retimed.mp4'], { stdio: 'inherit' });
fs.writeFileSync('retimed-markers.json', JSON.stringify(out, null, 1));
console.table(out); console.log(r.status === 0 ? `capture-retimed.mp4 ${at.toFixed(1)} s` : 'FAILED');
