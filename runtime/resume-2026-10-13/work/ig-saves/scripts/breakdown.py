"""Break one public reel down from the actual video: duration, cut timestamps, hook frames, audio presence.
usage: py -I breakdown.py <url> <outdir_name> [scene_threshold]
- Downloads the smallest muxed/video+audio rendition with the lab's yt-dlp (logged out, no cookies).
- ffprobe: duration, fps, size.  ffmpeg scene detection: cut timestamps (threshold default 0.30).
- Contact sheets: hook frames at 0.0/0.5/1.0/1.5s, plus one frame 0.2s after every cut (max 24).
- Audio: mean/max volume + silence spans, so 'spoken / music / silent' is evidenced, not guessed.
Writes <data>/media/<outdir>/report.json. The video file is deleted at the end unless KEEP=1."""
import json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.abspath(os.path.join(HERE, '..'))
ROOT = os.path.abspath(os.path.join(WORK, '..', '..', '..', '..'))
YT = os.path.join(ROOT, 'os', 'altego', 'startup-reels-lab', 'bin', 'yt-dlp.exe')
FFBIN = r'C:\Users\lionelke\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-8.1.1-full_build\bin'
FF, FP = os.path.join(FFBIN, 'ffmpeg.exe'), os.path.join(FFBIN, 'ffprobe.exe')
TMP = os.path.join(WORK, 'tmp')


def sh(args, t=180):
    return subprocess.run(args, capture_output=True, text=True, timeout=t, encoding='utf-8', errors='replace',
                          env=dict(os.environ, TEMP=TMP, TMP=TMP))


def main(url, name, thr=0.30):
    out = os.path.join(WORK, 'data', 'media', name)
    os.makedirs(out, exist_ok=True)
    vid = os.path.join(out, 'v.mp4')
    if not os.path.exists(vid):
        r = sh([YT, '--socket-timeout', '20', '-f', 'worst[vcodec!=none][acodec!=none]/worstvideo+worstaudio/worst',
                '--merge-output-format', 'mp4', '--ffmpeg-location', FFBIN, '-o', vid, url], 240)
        if not os.path.exists(vid):
            print('DOWNLOAD FAIL', (r.stderr or '')[-400:]); return
    pr = json.loads(sh([FP, '-v', 'quiet', '-print_format', 'json', '-show_format', '-show_streams', vid]).stdout)
    dur = float(pr['format']['duration'])
    vs = [s for s in pr['streams'] if s['codec_type'] == 'video'][0]
    has_audio = any(s['codec_type'] == 'audio' for s in pr['streams'])
    num, den = vs.get('r_frame_rate', '30/1').split('/')
    rep = {'url': url, 'duration_s': round(dur, 2), 'fps': round(float(num) / float(den), 2),
           'size': f"{vs['width']}x{vs['height']}", 'has_audio_stream': has_audio, 'scene_threshold': thr}
    # cuts
    r = sh([FF, '-hide_banner', '-i', vid, '-filter:v', f"select='gt(scene,{thr})',showinfo", '-an', '-f', 'null', '-'], 300)
    cuts = [round(float(m), 2) for m in re.findall(r'pts_time:([0-9.]+)', r.stderr)]
    rep['cuts_s'] = cuts
    rep['n_shots'] = len(cuts) + 1
    rep['cuts_per_10s'] = round(len(cuts) / dur * 10, 2) if dur else None
    shots = [0.0] + cuts + [dur]
    rep['shot_lengths_s'] = [round(b - a, 2) for a, b in zip(shots[:-1], shots[1:])]
    # hook frames
    for i, t in enumerate([0.0, 0.5, 1.0, 1.5]):
        sh([FF, '-y', '-v', 'quiet', '-ss', str(t), '-i', vid, '-frames:v', '1', '-vf', 'scale=540:-2', os.path.join(out, f'hook_{i}.jpg')])
    sh([FF, '-y', '-v', 'quiet', '-i', os.path.join(out, 'hook_%d.jpg'), '-vf', 'tile=4x1', os.path.join(out, 'sheet_hook.jpg')])
    # one frame per shot (0.2s into each shot), tiled 4 wide
    starts = [0.2] + [c + 0.2 for c in cuts]
    starts = [s for s in starts if s < dur][:24]
    for i, t in enumerate(starts):
        sh([FF, '-y', '-v', 'quiet', '-ss', f'{t:.2f}', '-i', vid, '-frames:v', '1', '-vf', 'scale=360:-2', os.path.join(out, f'shot_{i:02d}.jpg')])
    rows = (len(starts) + 3) // 4
    sh([FF, '-y', '-v', 'quiet', '-i', os.path.join(out, 'shot_%02d.jpg'), '-vf', f'tile=4x{rows}', os.path.join(out, 'sheet_shots.jpg')])
    rep['shot_frame_times_s'] = [round(s, 2) for s in starts]
    # timeline: one frame per second (every 2s past 30s), 6 wide, so text changes inside a single shot are visible
    step = 1 if dur <= 30 else 2
    sh([FF, '-y', '-v', 'quiet', '-i', vid, '-vf', f'fps=1/{step},scale=240:-2,tile=6x{int((dur / step) // 6 + 1)}',
        '-frames:v', '1', os.path.join(out, 'sheet_timeline.jpg')])
    rep['timeline_step_s'] = step
    # audio
    if has_audio:
        r = sh([FF, '-hide_banner', '-i', vid, '-af', 'volumedetect', '-vn', '-f', 'null', '-'])
        mv = re.search(r'mean_volume: (-?[0-9.]+) dB', r.stderr); xv = re.search(r'max_volume: (-?[0-9.]+) dB', r.stderr)
        rep['mean_volume_db'] = float(mv.group(1)) if mv else None
        rep['max_volume_db'] = float(xv.group(1)) if xv else None
        r = sh([FF, '-hide_banner', '-i', vid, '-af', 'silencedetect=n=-35dB:d=0.4', '-vn', '-f', 'null', '-'])
        rep['silence_starts_s'] = [round(float(x), 2) for x in re.findall(r'silence_start: (-?[0-9.]+)', r.stderr)]
        rep['silence_ends_s'] = [round(float(x), 2) for x in re.findall(r'silence_end: ([0-9.]+)', r.stderr)]
        sh([FF, '-y', '-v', 'quiet', '-i', vid, '-vn', '-ac', '1', '-ar', '16000', os.path.join(out, 'a.wav')])
    json.dump(rep, open(os.path.join(out, 'report.json'), 'w', encoding='utf-8'), indent=1)
    if not os.environ.get('KEEP'):
        os.remove(vid)
    print(json.dumps(rep))


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    main(sys.argv[1], sys.argv[2], float(sys.argv[3]) if len(sys.argv) > 3 else 0.30)
