"""Proof sheet: every rendered image at small size on one page, for set-level review (layout rule 8).
  py -I os/forge/distribution/founder-launch/assets/proof.py  -> out/_proof.png (not a posting asset)"""
import glob, os
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
files = sorted(f for f in glob.glob(os.path.join(OUT, "*.png")) if not os.path.basename(f).startswith("_"))
cards = [f for f in files if Image.open(f).size == (1080, 1350)]
W, H, cols = 216, 270, 8
rows = (len(cards) + cols - 1) // cols
sheet = Image.new("RGB", (cols * (W + 8) + 8, rows * (H + 8) + 8), (40, 40, 40))
for i, f in enumerate(cards):
    im = Image.open(f).convert("RGB").resize((W, H))
    sheet.paste(im, (8 + (i % cols) * (W + 8), 8 + (i // cols) * (H + 8)))
sheet.save(os.path.join(OUT, "_proof.png"))
print(len(cards), "cards on", os.path.join(OUT, "_proof.png"))
