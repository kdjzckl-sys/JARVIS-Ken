import os, numpy as np
from PIL import Image, ImageDraw, ImageFont
D=os.path.dirname(__file__); F=os.path.join(D,"fonts")
SAMPLE="Your dominant pattern under pressure"
VOID=(0x06,0x07,0x0b); PEARL=(0xf3,0xf0,0xe9)

def variable(path, wght=None, opsz=None):
    f=ImageFont.truetype(path, 100)
    try:
        axes=f.get_variation_axes()
        if axes:
            vals=[]
            for ax in axes:
                tag=ax.get('name'); tag=tag.decode() if isinstance(tag,bytes) else str(tag)
                default=ax['default']; lo,hi=ax['minimum'],ax['maximum']
                t=tag.lower()
                if 'weight' in t or t=='wght': v=wght if wght else default
                elif 'optical' in t or t=='opsz': v=opsz if opsz else default
                else: v=default
                vals.append(max(lo,min(hi,v)))
            return vals
    except Exception: pass
    return None

CAND=[
 ("Fraunces 300",        "Fraunces[SOFT,WONK,opsz,wght].ttf", 300, 16),
 ("Fraunces 400",        "Fraunces[SOFT,WONK,opsz,wght].ttf", 400, 16),
 ("Cormorant Gar. 300",  "CormorantGaramond[wght].ttf",       300, None),
 ("Cormorant Gar. 400",  "CormorantGaramond[wght].ttf",       400, None),
 ("Newsreader 300",      "Newsreader[opsz,wght].ttf",         300, 16),
 ("Newsreader 400",      "Newsreader[opsz,wght].ttf",         400, 16),
 ("Spectral 300",        "Spectral-Light.ttf",                None,None),
 ("Spectral 400",        "Spectral-Regular.ttf",              None,None),
 ("Inter Tight 400",     "InterTight[wght].ttf",              400, None),
 ("Space Grotesk 400",   "SpaceGrotesk[wght].ttf",            400, None),
]

print("Rendered white #f3f0e9 on void #06070b, 17px body size, 3x supersampled")
print(f"{'font':<20} {'ink%':>6} {'minStem':>8} {'meanStem':>9} {'xh px':>6} {'contrast':>9}")
print("-"*66)
res=[]
for label,fn,wg,op in CAND:
    p=os.path.join(F,fn)
    if not os.path.exists(p): print(f"{label:<20}  MISSING"); continue
    SS=3; size=17*SS
    f=ImageFont.truetype(p,size)
    v=variable(p,wg,op)
    if v:
        try: f.set_variation_by_axes(v)
        except Exception: pass
    img=Image.new("L",(int(size*len(SAMPLE)*0.62),size*3),0)
    d=ImageDraw.Draw(img); d.text((5,size//2),SAMPLE,fill=255,font=f)
    a=np.asarray(img).astype(np.float32)/255.0
    ink=float((a>0.25).mean()*100)
    # horizontal run-length of ink per scanline = stem widths
    stems=[]
    for row in (a>0.5):
        run=0
        for px in row:
            if px: run+=1
            elif run: stems.append(run); run=0
        if run: stems.append(run)
    stems=np.array(stems,dtype=np.float32)/SS  # back to CSS px
    if len(stems)==0: stems=np.array([0.0])
    thin=np.percentile(stems,10); mean=stems.mean()
    # x-height
    xf=ImageFont.truetype(p,size)
    if v:
        try: xf.set_variation_by_axes(v)
        except Exception: pass
    bb=d.textbbox((0,0),"x",font=xf); xh=(bb[3]-bb[1])/SS
    contrast=float(np.percentile(stems,90)/max(thin,0.01))
    res.append((label,ink,thin,mean,xh,contrast))
    print(f"{label:<20} {ink:6.2f} {thin:8.2f} {mean:9.2f} {xh:6.2f} {contrast:9.2f}")

print("\nminStem = 10th-percentile stroke width in CSS px at 17px body.")
print("Below ~1.0px a stroke cannot land on a full device pixel at 1x and")
print("gets anti-aliased into grey -> on a dark bg it optically vanishes ('thinning').")
for label,ink,thin,mean,xh,c in sorted(res,key=lambda r:r[2]):
    flag = "FAILS" if thin<1.0 else ("RISK" if thin<1.25 else "ok")
    print(f"  {label:<20} minStem {thin:.2f}px  contrast {c:4.1f}  {flag}")
