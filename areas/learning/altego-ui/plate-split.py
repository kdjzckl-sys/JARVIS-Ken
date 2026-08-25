import os, numpy as np
from PIL import Image, ImageFilter
D=os.path.dirname(__file__); OUT=os.path.join(D,"plates"); os.makedirs(OUT,exist_ok=True)
SRC=r"C:\Users\lionelke\Downloads\JARVIS\areas\alt-ego\archetype-art\portraits\sovereign.jpg"
im=Image.open(SRC).convert("RGB"); W,H=im.size
a=np.asarray(im).astype(np.float32)
L=0.2126*a[...,0]+0.7152*a[...,1]+0.0722*a[...,2]

def vgrad(top,bot,feather):
    """vertical soft mask: 1 inside [top,bot], feathered edges"""
    y=np.arange(H)[:,None].astype(np.float32)
    m=np.clip((y-(top-feather))/feather,0,1)*np.clip(((bot+feather)-y)/feather,0,1)
    return np.repeat(m,W,axis=1)

# --- layer geometry (fractions of H), derived from the luminance profile ---
rowL=L.mean(1)
# floor starts where row luminance stops tracking the wall and picks up reflections
prof=np.convolve(rowL,np.ones(15)/15,mode='same')
d=np.diff(prof)
floor_y=int(H*0.86)
print(f"image {W}x{H}  wall rowL~{prof[:int(H*0.2)].mean():.1f}  floor rowL~{prof[floor_y:].mean():.1f}")

masks={
 "bg":  vgrad(0,          int(H*0.30), H*0.14),   # wall / far plane
 "mid": vgrad(int(H*0.10),int(H*0.88), H*0.10),   # throne + figure
 "fg":  vgrad(floor_y,    H,           H*0.06),   # floor + reflections
}
for k,m in masks.items():
    rgba=np.dstack([a, (m*255)]).astype(np.uint8)
    img=Image.fromarray(rgba,"RGBA")
    img.save(os.path.join(OUT,f"sovereign-{k}.png"))
    print(f"  {k:>3} plate  alpha coverage {m.mean()*100:5.1f}%  -> sovereign-{k}.png")

# --- simulate parallax: offset each plate, composite, and see if it holds ---
def compose(dx_bg,dx_mid,dx_fg,scale_bg=1.06):
    canvas=Image.new("RGB",(W,H),(6,7,11))
    # bg scaled up slightly so its edges don't reveal void when it moves
    bg=Image.open(os.path.join(OUT,"sovereign-bg.png"))
    bgs=bg.resize((int(W*scale_bg),int(H*scale_bg)),Image.LANCZOS)
    ox=int((bgs.width-W)/2); oy=int((bgs.height-H)/2)
    canvas.paste(bgs,(-ox+dx_bg,-oy),bgs)
    for k,dx in (("mid",dx_mid),("fg",dx_fg)):
        p=Image.open(os.path.join(OUT,f"sovereign-{k}.png"))
        canvas.paste(p,(dx,0),p)
    return canvas

frames=[(-14,0,10),(0,0,0),(14,0,-10)]
strip=Image.new("RGB",(W*3+40,H),(0,0,0))
for i,(b,m,f) in enumerate(frames):
    fr=compose(b,m,f); strip.paste(fr,(i*(W+20),0))
strip.save(os.path.join(OUT,"parallax-strip.jpg"),quality=88)
print(f"\nwrote parallax-strip.jpg  ({strip.size[0]}x{strip.size[1]}) — left/center/right parallax extremes")

# quantify the artifact risk: how much of the mid-plate's edge sits over non-void bg
mid=masks['mid']; edge=(np.abs(np.gradient(mid,axis=0))>0.01)
print(f"mid-plate feather band = {edge.mean()*100:.1f}% of frame (the region that can show a seam)")
