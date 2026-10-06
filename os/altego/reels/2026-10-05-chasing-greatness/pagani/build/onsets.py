"""Print onset times (s) + peak level for an audio file. Stdlib + ffmpeg. Used to slice multi-hit SFX files."""
import subprocess, sys, array, math
def env(fn, sr=22050, hop=110):
    raw = subprocess.run(["ffmpeg","-v","error","-i",fn,"-ac","1","-ar",str(sr),"-f","s16le","-"],capture_output=True).stdout
    a = array.array('h'); a.frombytes(raw[:len(raw)//2*2])
    e = [math.sqrt(sum(v*v for v in a[i:i+hop])/hop) for i in range(0, len(a)-hop, hop)]
    return e, sr/hop
def onsets(fn, n=12, gap=0.15):
    e, fr = env(fn); peak = max(e) or 1
    flux = [(max(0, e[i]-e[i-2]), i) for i in range(2, len(e))]
    out = []
    for f, i in sorted(flux, reverse=True):
        t = i/fr
        if all(abs(t-o[0]) > gap for o in out):
            lvl = max(e[i:i+int(fr*0.1)] or [0])
            out.append((t, round(20*math.log10(lvl/peak+1e-9),1)))
        if len(out) >= n: break
    return sorted(out)
if __name__ == "__main__":
    for fn in sys.argv[1:]:
        print(fn.split('/')[-1], [(round(t,3), d) for t, d in onsets(fn)])
