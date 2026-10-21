"""Build the Unity: Leadership in Action syllabus: syllabus.tpl.html -> syllabus.html -> PDF + PNG previews.

    py build.py

Restyles the supplied Unity_Leadership_Syllabus-2.pdf (University Review Draft, two-session version) in
the Unity Trendsetters system. Letter portrait, flowing layout (Chrome paged media with @page margin boxes
for the running head and folio), unlike the charter deck's fixed 16:9 boxes, so nothing can clip: content
breaks to the next page instead. Chrome plumbing (throwaway profile, stdout to a file, tree kill, RAM wait)
is borrowed from ../charter-deck/build.py. Refuses to call it done unless:
  1. the PDF has no Type 3 fonts (Chrome embeds variable fonts as Type 3; only static faces are used),
  2. no week card is split across a page (checked on the PDF),
  3. every word of the source PDF's body copy appears in the output (multiset diff, runheads excluded),
     so a restyle can't silently drop a sentence.
Writes _preview-NN.png per page and _contact.png by rasterising the PDF itself. Never hand-edit syllabus.html.
"""
import collections, html as htmllib, importlib.util, os, re, shutil, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
UNITY = os.path.dirname(HERE)
SOURCE_PDF = os.path.join(os.path.expanduser("~"), "Downloads", "Unity_Leadership_Syllabus-2.pdf")
PDF_NAME = "Unity-Leadership-in-Action-Syllabus.pdf"

_spec = importlib.util.spec_from_file_location("charter_build", os.path.join(UNITY, "charter-deck", "build.py"))
charter = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(charter)

BRING = "Bring"
PREP = "Prepare before the visit"

# (n, title, kind, chip, prep label, prep, session 1, session 2, leave with, outcomes, academic focus)
# kind: anchor = masterclass / workshop / luncheon; part = counts toward a component; open = everything else.
WEEKS = [
    (1, "The First Decision", "open", "No graded upload", BRING,
     "Your resume and a question you want the course to help you answer.",
     "Make a quick leadership decision and examine the reasons behind different choices. Complete a short baseline case.",
     "Complete an observed team exercise, set one personal goal, and explore the Business Challenge options.",
     "A baseline and one personal goal, saved in your notebook. No graded upload.",
     "LO1, LO2, LO3, LO7", "leadership practice and evidence"),
    (2, "Your Leadership Operating Manual", "part", "Part of the 5%", BRING,
     "One example of helping a group and one habit you want to improve. Use a fictional example if you prefer.",
     "Explore behavioral and situational leadership using a short case and a leadership-habits exercise.",
     "Build your one-page operating guide, practice feedback, and revise your resume and goal with coaching.",
     "A development goal and revised resume, reviewed through the learning folder or instructor consultation. These form the 5% resume and goal component; no extra paper.",
     "LO1, LO2, LO3", "behavioral and situational leadership"),
    (3, "The Uncomfortable Choice", "open", "No graded upload", BRING,
     "Read the short case and identify two competing stakeholder interests.",
     "Examine an ethical dilemma, compare stakeholder priorities, and switch perspectives.",
     "Apply stakeholder theory to a decision note; name the evidence that would change your recommendation.",
     "An ethical decision note you can reuse later. No graded upload.",
     "LO1, LO2, LO5", "ethical leadership and stakeholder theory"),
    (4, "Build the Team Before the Plan", "graded", "Graded · 5%", BRING,
     "Review the available Business Challenges and bring a preferred role.",
     "Explore team development and psychological safety; choose a manageable Business Challenge.",
     "Agree on roles, draft the one-page brief and charter, assign luncheon workstreams, and check workload. Begin preparation for next week’s on-campus executive visit using the posted speaker profile and reading.",
     "Graded submission: one-page team brief and charter, 5%. Include the problem, roles, success measure, and three milestones.",
     "LO3, LO6", "team development and psychological safety"),
    (5, "Executive Masterclass One", "anchor", "Graded · 7.5%", PREP,
     "Spend 20–30 minutes reviewing the posted speaker profile, organization, and assigned material. Bring two thoughtful questions and one connection to a leadership concept. Confirm any assigned auditorium role. Keep notes in your notebook; no extra graded brief.",
     "Join the visiting executive, leaders, and students from across campus in the main auditorium. Explore purpose and influence; ask prepared questions and capture an insight for application.",
     "Test the insight against a leadership concept and apply it to your project. Begin the short response.",
     "Graded submission: 200–250-word response, 7.5%. Explain an insight, a concept, an application, and a limitation.",
     "LO1, LO2, LO4", "power, influence, and leadership"),
    (6, "Open Doors Responsibly", "open", "No graded upload", BRING,
     "A short introduction and three perspectives your project should consider.",
     "Practice introductions, active listening, and a friendly negotiation simulation.",
     "Build a stakeholder map, draft one approved high school activity, and sketch the shared luncheon agenda.",
     "A stakeholder map, workshop draft, and shared agenda notes in existing files. No graded upload.",
     "LO3, LO4, LO6", "social capital and active listening"),
    (7, "Whose Perspective Is Missing", "graded", "Graded · 5%", BRING,
     "Bring your project evidence and identify an assumption you have not checked.",
     "Examine cultural context, access, and source credibility through a short case.",
     "Swap projects for an evidence review; revise stakeholder analysis and identify assumptions and limitations.",
     "Graded submission: update the project file with up to two pages or four slides of evidence and stakeholder analysis, 5%. Include sources and limitations.",
     "LO1, LO5, LO6", "cultural intelligence and contextual judgment"),
    (8, "The Unity Reset", "graded", "Graded · 5%", BRING,
     "One leadership concept you understand differently now, a specific example from class or your project, and one question you still have.",
     "Complete the Unity Reset in class: a 200–250-word reflection or three-minute instructor conversation about learning, application, self-awareness, and your next adjustment.",
     "Complete brief team feedback, review workload, and use coaching to improve your existing project plan. Begin preparation for next week’s on-campus executive visit using the posted speaker profile and reading.",
     "Midpoint learning check-in, 5%, within personal development: What am I learning? Where have I applied it? What have I learned about myself? What will I try next? No take-home midterm paper or exam.",
     "LO2, LO3", "feedback and team effectiveness"),
    (9, "Executive Masterclass Two", "anchor", "Graded · 7.5%", PREP,
     "Spend 20–30 minutes reviewing the posted speaker profile, organization, and assigned material. Bring two thoughtful questions and one connection to a leadership concept and your team’s strategic dilemma. Keep notes in your notebook; no extra graded brief.",
     "Join the visiting executive, leaders, and students from across campus in the main auditorium. Explore strategic choices; ask prepared questions about priorities and tradeoffs.",
     "Apply adaptive leadership to your team’s strategic dilemma and develop the second short response.",
     "Graded submission: 200–250-word response, 7.5%, using the same four-part structure as Week 5.",
     "LO1, LO4, LO6", "adaptive leadership and strategic tradeoffs"),
    (10, "Test Before You Tell", "open", "No graded upload", BRING,
     "One assumption to test using approved data or a classroom simulation.",
     "Test one project assumption in a simulation with classmates acting as an executive committee.",
     "Revise the recommendation and consolidate the class event plan for faculty approval.",
     "A revised project and one consolidated class event plan for faculty approval. No graded upload.",
     "LO1, LO3, LO6", "hypothesis testing and critical inquiry"),
    (11, "Pass the Opportunity Forward", "anchor", "No graded upload", BRING,
     "Rehearse your approved school activity and confirm visit arrangements.",
     "Rehearse the approved high school activity and practice coaching through student scenarios.",
     "Deliver the supervised Career Readiness Workshop and debrief what participants learned.",
     "A student resource and three reflection bullets saved in your learning folder. No separate reflection paper or graded upload.",
     "LO3, LO4, LO7", "coaching and mentoring"),
    (12, "Make It Work on Monday", "open", "No graded upload", BRING,
     "Bring the recommendation, evidence, and realistic resource assumptions.",
     "Compare two feasible options and examine resource assumptions, risks, and change leadership.",
     "Build the implementation plan with owners and success measures; receive feedback on the working recommendation.",
     "A working recommendation of up to six slides and a draft implementation plan, reviewed during class. No graded upload. These become the luncheon presentation and final paper.",
     "LO1, LO3, LO6", "change leadership and accountability"),
    (13, "Show the Difference", "open", "No graded upload", BRING,
     "Your existing project slides and a proposed success measure.",
     "Explore executive communication and distinguish attendance counts from meaningful outcomes.",
     "Rehearse the six-minute pitch, exchange feedback, and refine existing slides, summary, and luncheon plan.",
     "A polished presentation and one-page project summary drawn from existing slides. No additional graded submission.",
     "LO1, LO6, LO7", "executive communication and outcome measurement"),
    (14, "Unity Luncheon and Leadership Showcase", "anchor", "Graded · 10%", BRING,
     "Upload existing final slides and summary 24 hours before the event; confirm your one primary event role.",
     "Rehearse the showcase, confirm individual roles, and complete a final readiness review.",
     "Deliver the Unity Luncheon showcase, present recommendations, answer individual questions, and capture feedback.",
     "Graded presentation and individual questions, 10%. Save feedback and note your role in the shared checklist. No new written assignment.",
     "LO3, LO4, LO6", "collective leadership and persuasion"),
    (15, "Your Next Thirty Days", "graded", "Graded · 20%", BRING,
     "Your team’s developing Business Challenge paper, selected personal notes, and three practical next actions.",
     "Revisit the baseline case, complete a comparable team exercise, and discuss evidence of growth.",
     "Use the final paper coaching clinic, complete team feedback and three career actions, and recognize classmates’ contributions.",
     "Final Business Challenge paper, one per team, 20%, due in the published final window. Build from prior work and luncheon feedback. Complete the career plan and development review in class; no additional final paper or portfolio upload.",
     "LO1, LO2, LO3, LO5, LO6, LO7", "reflection and transfer of learning"),
]


PAGES = 9  # Kenneth 2026-10-21: "condense to 7 pages", then "make it 9 pages". The build fails on any other count.


def week_card(w):
    n, title, kind, chip, prep_label, prep, s1, s2, leave, los, focus = w
    chip_cls = "graded" if chip.startswith("Graded") else ("part" if kind == "part" else "open")
    return (f'<article class="wk{" anchor" if kind == "anchor" else ""}">'
            f'<div class="hd"><span class="num">Week {n}</span><h3>{title}</h3>'
            f'<span class="meta"><b>Outcomes:</b> {los}. <b>Academic focus:</b> {focus}.</span>'
            f'<span class="chip {chip_cls}">{chip}</span></div>'
            f'<div class="cells">'
            f'<div class="cell"><p><span class="k">{prep_label}</span> {prep}</p>'
            f'<p><span class="k">Leave with</span> {leave}</p></div>'
            f'<div class="cell ses2"><p class="s1"><span class="k">Session 1 — <b>Explore &amp; Challenge</b></span> {s1}</p>'
            f'<p class="s2"><span class="k">Session 2 — <b>Apply &amp; Build</b></span> {s2}</p></div>'
            f'</div>'
            f'</article>')


def glance_cell(w):
    n, title, kind, chip, *_ = w
    cls = "anchor" if kind == "anchor" else ("graded" if chip.startswith("Graded") else "")
    g = chip.split("· ")[1] if chip.startswith("Graded") else ""
    return (f'<div class="gw {cls}"><div class="row"><div class="n">{n}</div><div class="g">{g}</div></div>'
            f'<div class="t">{title}</div></div>')


def font_faces():
    """Unity national's house pair, as in ../sponsor-decks: Poppins (static woff2) for display, Inter for body.
    Inter comes from the la-summit static TTFs, because the sponsor decks' inter-var.woff2 is variable and
    Chrome embeds variable fonts as Type 3."""
    pop = os.path.join(UNITY, "sponsor-decks", "fonts")
    inter = os.path.join(UNITY, "sponsor-decks", "la-summit", "fonts")
    faces = [f"@font-face{{font-family:'Poppins';font-style:normal;font-weight:{w};"
             f"src:url(data:font/woff2;base64,{charter.b64(os.path.join(pop, f'poppins-{w}.woff2'))}) format('woff2')}}"
             for w in (400, 500, 600, 700, 800)]
    faces += [f"@font-face{{font-family:'Inter';font-style:normal;font-weight:{w};"
              f"src:url(data:font/ttf;base64,{charter.b64(os.path.join(inter, f'inter-{w}.ttf'))}) format('truetype')}}"
              for w in (400, 500, 600)]
    return "\n".join(faces)


def words(text):
    text = text.replace("­", "").replace("’", "'").replace("—", " ")  # em dash separates words
    text = re.sub(r"(\w)-\s*\n\s*(\w)", r"\1-\2", text)  # rejoin words hyphenated across a line
    return [w for w in re.findall(r"[a-z0-9%.'–—-]+", text.lower().replace("&", " and ")) if re.search(r"[a-z0-9]", w)]


def norm(ws):
    return collections.Counter(w.strip(".,;:–—-") for w in ws if w.strip(".,;:–—-"))


def schedule_rows():
    """Classic edition: the weekly schedule as Week / Topic and sessions / Notes table rows, grouped in threes
    like the source, with the anchor weeks (masterclasses, workshop, luncheon) shaded."""
    rows = []
    for i, w in enumerate(WEEKS):
        n, title, kind, chip, prep_label, prep, s1, s2, leave, los, focus = w
        if i % 3 == 0:
            rows.append(f'<tr class="grp"><td colspan="3">Weekly Schedule  ·  Weeks {n} Through {n + 2}</td></tr>')
        rows.append(
            f'<tr{" class=\"anchor\"" if kind == "anchor" else ""}><td class="wk">Week {n}</td>'
            f'<td class="topic"><b class="t">{title}</b>'
            f'<p><span class="lab">{prep_label}</span> {prep}</p>'
            f'<p><span class="lab">Session 1 — Explore &amp; Challenge</span> {s1}</p>'
            f'<p><span class="lab">Session 2 — Apply &amp; Build</span> {s2}</p></td>'
            f'<td><p><span class="lab">Leave with</span> {leave}</p>'
            f'<p class="meta">Outcomes: {los}. Academic focus: {focus}.</p></td></tr>')
    return "".join(rows)


def logo(name):
    return "data:image/png;base64," + charter.b64(os.path.join(UNITY, "sponsor-decks", "assets", name))


def fill_designed(html):
    # Unity national's own `unity.` mark (reversed: white letters, gold dots), not the Trendsetters
    # lockup: Kenneth 2026-10-21, "no unity trendsetters branding on it, just unity themed"
    html = html.replace("{{LOGO_REV}}", logo("unity-reversed.png")).replace("{{GLANCE}}", "".join(glance_cell(w) for w in WEEKS))
    for g in range(5):  # the source groups the schedule in threes
        html = html.replace(f"{{{{WEEKS_{g + 1}}}}}", "".join(week_card(w) for w in WEEKS[3 * g:3 * g + 3]))
    return html


def fill_classic(html):
    return html.replace("{{LOGO_INK}}", logo("unity-ink.png")).replace("{{SCHEDULE}}", schedule_rows())


# Two editions from one copy source (WEEKS + each template). pages=None means no page-count target.
EDITIONS = {
    "designed": dict(tpl="syllabus.tpl.html", css="syllabus.css", html="syllabus.html", pdf=PDF_NAME,
                     pages=PAGES, fill=fill_designed, preview="_preview-", contact="_contact.png"),
    # Kenneth 2026-10-21: "keep the format like this" (the Kansal BMGT 4545 syllabus layout) "and Unity brand included"
    "classic": dict(tpl="classic.tpl.html", css="classic.css", html="classic.html",
                    pdf="Unity-Leadership-in-Action-Syllabus-Classic.pdf",
                    pages=None, fill=fill_classic, preview="_classic-preview-", contact="_classic-contact.png"),
}


def main():
    if not charter.resources_ok():
        print("  not enough free RAM / disk after 10 minutes; not rendering", flush=True)
        return False
    ok = True
    for name in (sys.argv[1:] or EDITIONS):
        print(f"[{name}]", flush=True)
        ok &= build(EDITIONS[name])
    return ok


def build(ed):
    import pymupdf
    html = open(os.path.join(HERE, ed["tpl"]), encoding="utf-8").read()
    html = (html.replace("{{FONTS}}", font_faces())
                .replace("{{CSS}}", open(os.path.join(HERE, ed["css"]), encoding="utf-8").read()))
    html = ed["fill"](html)
    left = re.findall(r"\{\{[A-Z_0-9]+\}\}", html)
    assert not left, f"unfilled placeholders {left}"
    out_html = os.path.join(HERE, ed["html"])
    open(out_html, "w", encoding="utf-8", newline="\n").write(html)

    tmp = tempfile.mkdtemp(prefix="syllabus-build-")
    try:
        pdf = os.path.join(HERE, ed["pdf"])
        tmp_pdf = os.path.join(tmp, ed["pdf"])
        for attempt in (1, 2):
            charter.chrome("--no-pdf-header-footer", "--virtual-time-budget=8000", "--run-all-compositor-stages-before-draw",
                           f"--print-to-pdf={tmp_pdf}", charter.file_url(out_html), timeout=120)
            if os.path.exists(tmp_pdf) and os.path.getsize(tmp_pdf) > 10_000:
                break
            print(f"  print attempt {attempt}: no PDF written", flush=True)
        else:
            print("  FAILED: Chrome never wrote the PDF", flush=True)
            return False
        shutil.move(tmp_pdf, pdf)
        ok = True

        doc = pymupdf.open(pdf)
        raw = open(pdf, "rb").read().decode("latin1")
        type3 = len(re.findall(r"/Subtype\s*/Type3", raw))
        embedded = sorted(set(re.findall(r"/FontName\s*/[A-Z]{6}\+([A-Za-z0-9-]+)", raw)))
        print(f"  pdf: {doc.page_count} pages, {len(raw)//1024} KB, Type3 fonts {type3}, embedded {embedded}", flush=True)
        ok &= type3 == 0
        if ed["pages"] and doc.page_count != ed["pages"]:
            print(f"  PAGES: {doc.page_count}, target {ed['pages']}", flush=True)
            ok = False

        # Split check: a week's title and its academic-focus line (the card's last line) share a page.
        pages_text = [p.get_text().replace("\n", " ") for p in doc]
        for w in WEEKS:
            title, last = w[1], w[-1]
            pt = [i for i, t in enumerate(pages_text) if title in t]
            pl = [i for i, t in enumerate(pages_text) if last in t]
            if not pt or not pl or pt[-1] != pl[-1]:  # last hit: the glance grid repeats every title earlier
                print(f"  SPLIT: week {w[0]} title on {pt} focus on {pl}", flush=True)
                ok = False

        # Copy check: every source word survives (runheads/folios excluded on both sides).
        if os.path.exists(SOURCE_PDF):
            src = pymupdf.open(SOURCE_PDF)
            st = "\n".join(re.sub(r"UNITY\s+INSTITUTE\s*\|\s*UNIVERSITY\s+REVIEW\s+DRAFT\s*\|\s*\d+", " ", p.get_text()) for p in src)
            # Compare against the rendered HTML's text, not the PDF's: tracked uppercase labels extract
            # from the PDF letter by letter ("W H O"), which would read as dropped words.
            body = re.sub(r"<(style|script)[^>]*>.*?</\1>", " ", html, flags=re.S)
            body = re.sub(r"</?small>", "", body)  # inline: <small>LO</small>1 reads as LO1
            ot = htmllib.unescape(re.sub(r"<[^>]+>", " ", body))
            missing = norm(words(st)) - norm(words(ot))
            if missing:
                print(f"  COPY: {sum(missing.values())} source words not found: {dict(missing.most_common(40))}", flush=True)
                ok = False
            else:
                print("  copy: every source word present", flush=True)
            # Info only: words the output has that the source doesn't. Navigation labels land here; so would
            # stale copy from an earlier source version, which is what to read this line for.
            extra = norm(words(ot)) - norm(words(st))
            print(f"  extra words (labels, or stale copy?): {' '.join(sorted(extra))}", flush=True)
        else:
            print(f"  copy check skipped: {SOURCE_PDF} not found", flush=True)

        for old in [f for f in os.listdir(HERE) if f.startswith(ed["preview"])]:
            os.remove(os.path.join(HERE, old))
        for i, page in enumerate(doc):
            page.get_pixmap(dpi=80).save(os.path.join(HERE, f"{ed['preview']}{i+1:02d}.png"))
        # _contact.png: every page at thumbnail size, for judging page fill at a glance
        from PIL import Image
        thumbs = []
        for page in doc:
            pix = page.get_pixmap(dpi=40)
            thumbs.append(Image.frombytes("RGB", (pix.width, pix.height), pix.samples))
        tw, th = thumbs[0].size
        cols = 6
        sheet = Image.new("RGB", (cols * (tw + 8) - 8, ((len(thumbs) + cols - 1) // cols) * (th + 8) - 8), "#888")
        for i, im in enumerate(thumbs):
            sheet.paste(im, ((i % cols) * (tw + 8), (i // cols) * (th + 8)))
        sheet.save(os.path.join(HERE, ed["contact"]))
        doc.close()
        print("  " + ("OK" if ok else "FAILED checks"), flush=True)
        return ok
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(0 if main() else 1)
