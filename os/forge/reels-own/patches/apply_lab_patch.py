"""Wire the own-post section into a reels lab's analyze.py. Run by the lab's OWNER (TORQUE or PRISM), not by ANVIL.

  py -I -B os/forge/reels-own/patches/apply_lab_patch.py auctus  [--dry-run] [--lab <path to analyze.py>]
  py -I -B os/forge/reels-own/patches/apply_lab_patch.py altego  [--dry-run] [--lab <path to analyze.py>]

Exact-match-once edit: it refuses if the anchor is missing or appears twice, keeps the file's encoding and line
endings, and is idempotent (a second run reports 'already applied'). Then re-run the lab: py -I <lab>/analyze.py.

What it changes:
  auctus  appends the own-post section to FINDINGS.md, after the ledger summary. The competitor ledger is untouched.
  altego  replaces the existing `if own:` table (which only renders when a post has views) with the same section, so
          FINDINGS always shows an own-post block, zeros included. PRISM's ledger path (load_altego, ALTEGO_MIN=20)
          is untouched.
"""
import os, sys

MARK = "# own posts: ANVIL os/forge/reels-own (render_section)"
LOADER = (
    "    " + MARK + "\n"
    "    import importlib.util\n"
    "    _op = os.environ.get(\"REELS_OWN_MODULE\") or os.path.join(HERE, \"..\", \"..\", \"forge\", \"reels-own\", \"own_posts.py\")\n"
    "    if os.path.exists(_op):\n"
    "        sys.dont_write_bytecode = True\n"
    "        _os = importlib.util.spec_from_file_location(\"own_posts\", _op); _om = importlib.util.module_from_spec(_os); _os.loader.exec_module(_om)\n"
)
AUCTUS_ANCHOR = "    open(os.path.join(HERE, \"FINDINGS.md\"), \"w\", encoding=\"utf8\").write(\"\\n\".join(out) + \"\\n\")\n"
AUCTUS_NEW = (LOADER +
    "        out.append(_om.render_section(\"auctus\", base_rate=base, lab_save_rate=med([r.get(\"save_rate\") for r in rows]),\n"
    "                                      lab_share_rate=med([r.get(\"share_rate\") for r in rows])))\n"
    + AUCTUS_ANCHOR)
ALTEGO_ANCHOR = (
    "    if own:\n"
    "        out.append(\"\\n## Our own posts (account `altego`)\\n\\n| ratio | id | format | hook_type | views |\\n|---|---|---|---|---|\")\n"
    "        for r in sorted(own, key=lambda r: -r[\"ratio\"]): out.append(f\"| {r['ratio']:.2f}x | {r['id']} | {r.get('format')} | {r.get('hook_type')} | {r['views']} |\")\n")
ALTEGO_NEW = (LOADER +
    "        out.append(_om.render_section(\"altego\", base_rate=base, lab_share_rate=med([r.get(\"share_rate\") for r in ext]),\n"
    "                                      base_caveat=\"inflated: the external sample is stratified top-3/bottom-2, not every post\"))\n")

def main(argv):
    if not argv or argv[0] not in ("auctus", "altego"): raise SystemExit(__doc__)
    brand = argv[0]; dry = "--dry-run" in argv
    here = os.path.dirname(os.path.abspath(__file__))
    repo = os.path.abspath(os.path.join(here, "..", "..", "..", ".."))
    lab = os.path.join(repo, "os", "auctus", "reels-lab", "analyze.py") if brand == "auctus" else \
          os.path.join(repo, "os", "altego", "startup-reels-lab", "analyze.py")
    if "--lab" in argv: lab = argv[argv.index("--lab") + 1]
    raw = open(lab, "rb").read()
    bom = raw.startswith(bytes([0xEF, 0xBB, 0xBF]))
    s = raw[3 if bom else 0:].decode("utf-8")
    crlf = (chr(13) + chr(10)) in s
    s = s.replace(chr(13) + chr(10), chr(10))
    if MARK in s: print(f"{lab}: already applied"); return 0
    anchor, new = (AUCTUS_ANCHOR, AUCTUS_NEW) if brand == "auctus" else (ALTEGO_ANCHOR, ALTEGO_NEW)
    n = s.count(anchor)
    if n != 1: raise SystemExit(f"{lab}: anchor found {n} times (need exactly 1). The lab changed; nothing written. Ask ANVIL for a fresh patch.")
    s = s.replace(anchor, new)
    if dry: print(f"{lab}: would apply ({brand}); dry run, nothing written"); return 0
    if crlf: s = s.replace(chr(10), chr(13) + chr(10))
    tmp = lab + ".tmp"
    open(tmp, "wb").write((bytes([0xEF, 0xBB, 0xBF]) if bom else b"") + s.encode("utf-8"))
    os.replace(tmp, lab)
    print(f"{lab}: applied ({brand}). Now run: py -I {lab}")
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
