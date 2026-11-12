"""Render a role file's cover letter to a one-page PDF that matches the resume (Garamond, same contact line).

Class C, no model. Reads the letter section of areas/career/roles/<slug>.md, the one PLAYBOOK.md
governs, and writes Downloads/resume-2026-08/Lionel, Kenneth Cover Letter - <Firm>.pdf. Any existing
file of that name is first moved to resume-2026-08/archive/ with a dated suffix.

    python os/career/cover-letters/build_pdf.py <slug> [<slug> ...] [--firm "Name"] [--dry]

Type size is fitted per letter, the same way bin/resume/fit.py fits the resume: it starts at 11.5pt
and steps down by 0.25pt to 10.5pt until the letter holds one page. If it still overflows at 10.5,
the letter is too long, and the build fails rather than shipping a cramped page. Each PDF is
rasterized to a PNG next to the scratch output so a person can LOOK at it, because text checks
miss layout defects (see the resume-variant lessons). Previews land in resume-2026-08/previews/.
"""
import re, sys, shutil, datetime, pathlib
import pymupdf as fitz

REPO = pathlib.Path(__file__).resolve().parents[3]
OUTDIR = pathlib.Path.home() / "Downloads" / "resume-2026-08"
FONT = r"C:\Windows\Fonts\GARA.TTF"
FONT_B = r"C:\Windows\Fonts\GARABD.TTF"
HEAD = re.compile(r"^(#{2,4})\s.*(cover letter|statement of interest|note / cover letter)", re.I)
FIRM = {  # slug prefix -> name used in the file name
    "graham-capital": "Graham Capital", "dow-jones": "Dow Jones", "fox-ad-sales": "FOX",
    "loop-capital-taxable": "Loop Capital (Taxable S&T)", "loop-capital-municipal": "Loop Capital (Municipal S&T)",
    "trillium": "Trillium", "citi-markets": "Citi", "evercore-isi-equities": "Evercore ISI (S&T)",
    "evercore-isi-equity-research": "Evercore ISI (Equity Research)", "sig-discovery": "SIG",
    "tudor": "Tudor", "lazard": "Lazard", "baird": "Baird", "broadridge": "Broadridge",
    "rilla": "Rilla", "auctor": "Auctor",
}
W, H = 612, 792            # US Letter
MX, MY = 72, 64            # side and top/bottom margins
GAP = 0.55                 # paragraph gap, in lines


def contact_line():
    src = (REPO / "bin" / "resume" / "content.py").read_text(encoding="utf-8")
    m = re.search(r'^CONTACT\s*=\s*"([^"]+)"', src, re.M)
    if not m:
        sys.exit("CONTACT not found in bin/resume/content.py")
    return re.sub(r"\s{2,}\|\s{2,}", "  |  ", m.group(1))


def letter_paragraphs(slug):
    p = REPO / "areas" / "career" / "roles" / f"{slug}.md"
    lines = p.read_text(encoding="utf-8").splitlines()
    hits = [i for i, l in enumerate(lines) if HEAD.match(l)]
    if len(hits) != 1:
        sys.exit(f"{slug}: expected 1 cover-letter section, found {len(hits)}")
    h = hits[0]; lvl = len(HEAD.match(lines[h]).group(1)); end = len(lines)
    for j in range(h + 1, len(lines)):
        m = re.match(r"^(#{1,6})\s", lines[j])
        if m and len(m.group(1)) <= lvl:
            end = j; break
    body = [l for l in lines[h + 1:end] if not l.strip().startswith("*")]
    text = "\n".join(re.sub(r"^>\s?", "", l) for l in body)
    paras = [re.sub(r"\s*\n\s*", " ", x).strip() for x in re.split(r"\n\s*\n", text)]
    paras = [x for x in paras if x]
    # a closing "Sincerely, Kenneth Lionel" pair was joined by the reflow above; split it back
    out = []
    for x in paras:
        m = re.match(r"^(Sincerely,|Best,|Regards,)\s+(Kenneth Lionel)$", x)
        out += [m.group(1), m.group(2)] if m else [x]
    if not out or out[-1] != "Kenneth Lionel":
        sys.exit(f"{slug}: letter does not end with the signature line")
    return out


REG = fitz.Font(fontfile=FONT)
BOLD = fitz.Font(fontfile=FONT_B)


def wrap(text, fs, width, font=REG):
    """Greedy word wrap measured with the real font, so line breaks and spacing are exact."""
    lines, cur = [], ""
    for w in text.split():
        trial = f"{cur} {w}" if cur else w
        if font.text_length(trial, fontsize=fs) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def layout(page, paras, size, draw):
    """Lay the letter out at `size`. Returns the y where the text ends, or None on overflow."""
    lh = size * 1.25
    width = W - 2 * MX
    y = MY

    def put(line, fs, font, fname, ffile, center=False):
        nonlocal y
        if draw:
            x = (W - font.text_length(line, fontsize=fs)) / 2 if center else MX
            page.insert_text((x, y + fs * 0.92), line, fontsize=fs, fontname=fname, fontfile=ffile)
        y += fs * 1.25

    put("Kenneth Lionel", 17, BOLD, "garab", FONT_B, center=True)
    put(contact_line(), 10.5, REG, "gara", FONT, center=True)
    y += 2
    if draw:
        page.draw_line(fitz.Point(MX, y), fitz.Point(W - MX, y), width=0.6)
    y += 18
    today = datetime.date.today()
    put(f"{today:%B} {today.day}, {today.year}", size, REG, "gara", FONT)
    y += lh * GAP
    for i, para in enumerate(paras):
        if para == "Kenneth Lionel" and i > 0 and paras[i - 1] in ("Sincerely,", "Best,", "Regards,"):
            y -= lh * GAP  # signature sits directly under the valediction
        for line in wrap(para, size, width):
            put(line, size, REG, "gara", FONT)
        y += lh * GAP
        if y > H - MY:
            return None
    return y


def build(slug, firm=None, dry=False):
    paras = letter_paragraphs(slug)
    firm = firm or next((v for k, v in FIRM.items() if slug.startswith(k)), None)
    if not firm:
        sys.exit(f"{slug}: no firm name mapped; pass --firm")
    size = 11.5
    while size >= 10.5 and layout(None, paras, size, draw=False) is None:
        size -= 0.25
    if size < 10.5:
        sys.exit(f"{slug}: overflows one page even at 10.5pt; cut the letter (playbook: 250-320 words)")
    doc = fitz.open(); page = doc.new_page(width=W, height=H)
    end_y = layout(page, paras, size, draw=True)
    words = len(" ".join(paras).split())
    name = f"Lionel, Kenneth Cover Letter - {firm}.pdf"
    dest = OUTDIR / name
    print(f"{slug}: {words} words, {size}pt, text ends {end_y:.0f}/{H - MY}pt -> {name}")
    if dry:
        doc.close(); return
    if dest.exists():
        arch = OUTDIR / "archive"; arch.mkdir(exist_ok=True)
        stamp = datetime.datetime.fromtimestamp(dest.stat().st_mtime).strftime("%Y-%m-%d %H%M")
        shutil.move(str(dest), str(arch / f"{dest.stem} ({stamp}).pdf"))
        print(f"  old file archived to archive/{dest.stem} ({stamp}).pdf")
    doc.set_metadata({"title": f"Kenneth Lionel - Cover Letter - {firm}", "author": "Kenneth Lionel"})
    doc.save(str(dest), garbage=3, deflate=True)
    png = OUTDIR / "previews"  # outside the repo on purpose: PNGs would be auto-commit churn
    png.mkdir(exist_ok=True)
    doc[0].get_pixmap(dpi=80).save(str(png / f"{slug}.png"))
    doc.close()


if __name__ == "__main__":
    args = sys.argv[1:]
    dry = "--dry" in args; args = [a for a in args if a != "--dry"]
    firm = None
    if "--firm" in args:
        i = args.index("--firm"); firm = args[i + 1]; del args[i:i + 2]
    if not args:
        sys.exit(__doc__)
    for s in args:
        build(s, firm if len(args) == 1 else None, dry)
