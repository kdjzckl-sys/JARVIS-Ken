"""Append/replace hand labels: python label.py < batch.txt
One line per video, pipe-separated, in this order (use - for null):
id|shows_product(y/n)|format|framing|framing_all(comma)|product_first_s|ui_pace|transition|text_style|text_size|text_place|first_frame_words|font_class|grade|brand_color(y/n)|hook|cta|audio_mode|human|notes
Vocab (see sources.md): format ugc_demo|founder_talking|screen_demo|mockup_motion|skit|meme|lifestyle_broll|mascot|launch_film|ugc_testimonial
framing screen_full|phone_mockup|phone_in_hand|floating_ui|zoom_crop|laptop|none ; ui_pace readable|fast ; transition hard_cut|soft|mixed|one_take
text_style tiktok_native|kinetic_captions|designed_headline|reply_bubble|none ; hook pov_text|question_text|problem_quote|claim_text|face_talking|product_cold_open|skit_setup|meme_text|reply_comment|stat|visual_spectacle
cta none|onscreen_text|link_in_bio|url|app_store ; audio_mode voice|music_or_unknown ; human face|hands|none
"""
import json, os, sys
S = os.path.dirname(os.path.abspath(__file__)); P = os.path.join(S, "labels.json")
lab = json.load(open(P, encoding="utf-8")) if os.path.exists(P) else {}
K = ["shows_product", "format", "framing", "framing_all", "product_first_s", "ui_pace", "transition", "text_style", "text_size",
     "text_place", "first_frame_words", "font_class", "grade", "brand_color", "hook", "cta", "audio_mode", "human", "notes"]
def conv(k, v):
    v = v.strip()
    if v in ("-", ""): return None
    if k in ("shows_product", "brand_color"): return v == "y"
    if k == "framing_all": return [x for x in v.split(",") if x]
    if k == "product_first_s": return float(v)
    if k == "first_frame_words": return int(v)
    return v
n = 0
for line in sys.stdin.read().splitlines():
    if not line.strip() or line.startswith("#"): continue
    p = line.split("|")
    assert len(p) == len(K) + 1, (len(p), line[:60])
    lab[p[0].strip()] = {k: conv(k, v) for k, v in zip(K, p[1:])}; n += 1
json.dump(lab, open(P, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(n, "labeled; total", len(lab))
