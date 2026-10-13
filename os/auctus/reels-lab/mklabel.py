"""Write labels/<platform>_<handle>.json from positional label rows (same order sheets.py printed).
Row = [face, hook_type, hook_text, format, on_screen_text, shows_product_ui, cta_seen,
       screen_recording, client_proof, niche_callout, notes, (optional) founder_on_camera override]
number_in_hook and the caption CTA are derived deterministically in build_corpus.py, not hand-labelled.
usage: py -I mklabel.py labels_in/<platform>_<handle>.json   (input = {"account_type","category","audience","rows":[[...], ...]})"""
import json, os, sys
S = os.path.dirname(os.path.abspath(__file__))
def write(platform, handle, account_type, category, audience, rows):
    a = json.load(open(os.path.join(S, "raw", f"{platform}_{handle}.json"), encoding="utf-8"))
    vs = [v for v in a["videos"] if os.path.exists(os.path.join(S, "thumbs", f"{handle}_{v['id']}.img")) and os.path.getsize(os.path.join(S, "thumbs", f"{handle}_{v['id']}.img")) > 0]
    assert len(vs) == len(rows), (handle, len(vs), len(rows))
    for r in rows: assert len(r) in (11, 12), (handle, r)
    json.dump({"account_type": account_type, "category": category, "audience": audience,
               "rows": {v["id"]: r for v, r in zip(vs, rows)}},
              open(os.path.join(S, "labels", f"{platform}_{handle}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    print(handle, len(rows), "rows labelled")
if __name__ == "__main__":
    for p in sys.argv[1:]:
        d = json.load(open(p, encoding="utf-8"))
        plat, h = os.path.basename(p)[:-5].split("_", 1)
        write(plat, h, d["account_type"], d["category"], d["audience"], d["rows"])
