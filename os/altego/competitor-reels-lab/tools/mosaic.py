# usage: python -I mosaic.py <scratch> <acct> <out.jpg> [ids...]
# Crops tile 0 (0.05s), tile 4 (2.0s) and tile 8 (6s / later) out of each contact sheet and stacks them,
# one row per reel (3 tiles), up to 6 reels per mosaic. Reads only our own jpg sheets.
import sys, os, glob, subprocess, shutil
SP, acct, out = sys.argv[1:4]
ids = sys.argv[4:]
FF = shutil.which('ffmpeg')
sheets = [os.path.join(SP, 'frames', acct, i + '.jpg') for i in ids] if ids else \
    sorted(f for f in glob.glob(os.path.join(SP, 'frames', acct, '*.jpg')) if not os.path.basename(f).startswith('_'))
sheets = sheets[:6]
pos = [(0, 0), (4 * 218, 0), (3 * 218, 386)]  # tile0, tile4, tile8
inputs = []; parts = []; k = 0
for s in sheets:
    inputs += ['-i', s]
for si in range(len(sheets)):
    for (x, y) in pos:
        parts.append(f'[{si}:v]crop=216:384:{x}:{y}[c{k}]'); k += 1
lay = '|'.join(f'{(j % 6) * 218}_{(j // 6) * 386}' for j in range(k))
fc = ';'.join(parts) + ';' + ''.join(f'[c{j}]' for j in range(k)) + f'xstack=inputs={k}:layout={lay}:fill=gray'
subprocess.run([FF, '-hide_banner', '-loglevel', 'error'] + inputs + ['-filter_complex', fc, '-frames:v', '1', '-q:v', '4', '-y', out], timeout=60)
print(out, [os.path.basename(s)[:-4] for s in sheets])
