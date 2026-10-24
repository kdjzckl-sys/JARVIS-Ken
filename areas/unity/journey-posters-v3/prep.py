"""v3 assets that v2 doesn't already have (run once).

    py prep.py

jeff-screen.png: a coarse 45-degree navy halftone of the cut-out for the screenprint (12).
Reuses v2's halftone() so every screen in the set is made the same way.
"""
import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("prep_v2", os.path.join(os.path.dirname(HERE), "journey-posters-v2", "prep.py"))
p2 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p2)


def main():
    out = os.path.join(HERE, "assets")
    os.makedirs(out, exist_ok=True)
    photo, cut = p2.load()
    L, a = p2.subject(cut, 1400)
    L = p2.tone(L, .62, .04, .84)
    p2.halftone(L, a, 21, 45, p2.NAVY, 1.08).save(os.path.join(out, "jeff-screen.png"), optimize=True)
    print("  assets/jeff-screen.png")


if __name__ == "__main__":
    main()
