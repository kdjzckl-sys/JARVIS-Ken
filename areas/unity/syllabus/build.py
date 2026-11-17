"""Build the Unity in Action syllabus (renamed 2026-11-15 from Unity: Leadership in Action): template -> html -> PDF + PNG previews.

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
PDF_NAME = "Unity-in-Action-Syllabus-Designed.pdf"  # 11-15 rename; the classic edition owns Unity-in-Action-Syllabus.pdf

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
MAX_CLASSIC = 9  # classic page ceiling: 9 (Kenneth 2026-10-21), 12 for the 11-15 merge ("12 is fine"), back to 9 the same
# day (Kenneth 2026-11-16: "push the 12 page syllabus to 9 page"), by layout only: the 9-page block at the end of classic.css

# CLASSIC edition schedule, Unity in Action (Kenneth 2026-11-15: merge the old classic with John's new review draft,
# keep the old format; course name "Unity in Action"). Weeks, sessions and deliverables are the new draft's
# (source-2026-11-15-professional-development.txt). The old Bring/Prepare lines are kept only where the new week
# covers the same ground (1 baseline, 3 ethics case, 5 and 9 masterclass prep). The old per-week LO/focus tags are
# gone: the outcomes were rewritten and the new draft maps no outcomes to weeks.
# (n, title, kind, prep label, prep, session 1, session 2, notes)   kind "anchor" = shaded row
CLASSIC_WEEKS = [
    (1, "Entering the Professional World", "open", "Bring", "Your resume and a question for the course.",
     "Professional expectations; baseline communication exercise.", "Team norms; career goals and baseline self-assessment.",
     "Baseline skills inventory."),
    (2, "Professional Presence &amp; Career Materials", "open", "", "",
     "Resume strategy, personal narrative, introductions.", "Resume clinic and concise executive introduction.",
     "<b>Due:</b> resume + development goal (5%)."),
    (3, "Professional Judgment &amp; Ethics", "open", "Bring", "The case and two competing stakeholder interests.",
     "Workplace ethics, confidentiality and stakeholder awareness.", "Ethical decision simulation and decision memo.",
     "Case discussion."),
    (4, "Collaboration &amp; Team Effectiveness", "open", "", "",
     "Team roles, psychological safety and feedback.", "Team simulation and peer coaching.",
     "Professional teamwork practice."),
    (5, "Executive Masterclass I", "anchor", "Prepare", "20–30 minutes on the speaker; two questions.",
     "Executive conversation: career pathways and professional influence.", "Apply insights to a workplace scenario.",
     "<b>Due:</b> masterclass response (5%)."),
    (6, "Networking &amp; Relationship Development", "open", "", "",
     "Professional outreach, listening, follow-up and etiquette.", "Introductions, networking simulation, mentoring practice.",
     "Relationship map."),
    (7, "Business Acumen", "open", "", "",
     "How companies create value; customers, operations and stakeholders.", "Rapid case analysis and alternative comparison.",
     "Business case practice."),
    (8, "Professional Growth Checkpoint", "open", "", "",
     "Self-assessment and feedback.", "Career portfolio review and teamwork feedback.",
     "Midsemester progress review."),
    (9, "Executive Masterclass II", "anchor", "Prepare", "20–30 minutes on the speaker; two questions.",
     "Executive conversation: strategic choices and tradeoffs.", "Apply executive insights to an unfamiliar case.",
     "<b>Due:</b> masterclass response (5%)."),
    (10, "Planning the Unity Luncheon &amp; High School Workshop", "open", "", "",
     "Design the combined luncheon and career-readiness workshop around high-school student needs.",
     "Develop the run of show, student roles, exercises, mentor questions and evaluation plan; submit for faculty approval.",
     "Combined event plan and supervised outreach approval."),
    (11, "Community Engagement Preparation", "open", "", "",
     "Rehearse high-school career readiness activities, facilitation and introductions.",
     "Practice inclusive mentoring, event hosting, small-group discussion and contingency planning; refine materials for the combined Week 13 luncheon.",
     "Rehearsal and faculty readiness check; no separate high-school workshop event."),
    (12, "Strategic Problem-Solving Under Pressure", "open", "", "",
     "Issue framing, assumptions and decision criteria.", "Timed team case simulation; brief and presentation practice.",
     "Challenge readiness exercise."),
    (13, "Unity Luncheon &amp; High School Career Readiness Workshop", "anchor", "", "",
     "Final briefing and supervised setup.",
     "Deliver the single combined Unity Luncheon and High School Career Readiness Workshop with high school students, university students and invited professionals; conduct guided career activities and mentoring over lunch.",
     "<b>Graded:</b> combined event contribution (10% total: 5% applied contribution and 5% community engagement)."),
    (14, "Corporate Challenge Readiness", "open", "", "",
     "Professional conduct, evaluation rubric and logistics; no advance case disclosure.", "Mock executive Q&amp;A and timed team exercise.",
     "Final readiness and logistics."),
    (15, "Unity Corporate Business Challenge &amp; Transition", "anchor", "", "",
     "Designated full-day off-campus challenge replaces ordinary sessions as approved.",
     "Same-day challenge: briefing, teamwork, presentation, brief, evaluation.",
     "<b>Graded:</b> Business Challenge (60%). <b>Due:</b> career action plan (5%)."),
]

# The 10-22 classic (Unity: Leadership in Action), kept for reference only; nothing renders it. Its PDF stays on disk as
# Unity-Leadership-in-Action-Syllabus-Classic.pdf. (n, title, kind, prep label, prep, session 1, session 2, notes, outcomes, focus)
CLASSIC_WEEKS_2026_10_22 = [
    (1, "The First Decision", "open", "Bring", "Your resume and a question for the course.",
     "A quick leadership decision; baseline case.", "Team exercise; set one personal goal.",
     "", "LO1–LO3, LO7", "Leadership practice and evidence"),
    (2, "Your Leadership Operating Manual", "part", "Bring", "One team example and one habit to improve.",
     "Behavioral and situational leadership.", "One-page operating guide; revise resume and goal.",
     "Resume and goal (5%).", "LO1–LO3", "Behavioral and situational leadership"),
    (3, "The Uncomfortable Choice", "open", "Bring", "The case and two competing stakeholder interests.",
     "An ethical dilemma, argued from both sides.", "A stakeholder decision note.",
     "", "LO1, LO2, LO5", "Ethical leadership and stakeholder theory"),
    (4, "Build the Team Before the Plan", "graded", "Bring", "A preferred role.",
     "Team development; choose the Business Challenge.", "Roles, charter, luncheon workstreams.",
     "<b>Due:</b> brief and charter (5%).", "LO3, LO6", "Team development and psychological safety"),
    (5, "Executive Masterclass One", "anchor", "Prepare", "20–30 minutes on the speaker; two questions.",
     "Auditorium conversation: purpose and influence.", "Apply the insight to your project.",
     "<b>Due:</b> response (7.5%).", "LO1, LO2, LO4", "Power, influence, and leadership"),
    (6, "Open Doors Responsibly", "open", "Bring", "An introduction and three perspectives.",
     "Introductions and a negotiation simulation.", "Stakeholder map; workshop draft; luncheon agenda.",
     "", "LO3, LO4, LO6", "Social capital and active listening"),
    (7, "Whose Perspective Is Missing", "graded", "Bring", "Your project evidence.",
     "Cultural context and source credibility.", "Peer evidence review.",
     "<b>Due:</b> evidence checkpoint (5%).", "LO1, LO5, LO6", "Cultural intelligence and contextual judgment"),
    (8, "The Unity Reset", "graded", "Bring", "One concept you now see differently.",
     "200–250-word reflection or instructor conversation.", "Team feedback and workload check.",
     "<b>Due:</b> midpoint check-in (5%).", "LO2, LO3", "Feedback and team effectiveness"),
    (9, "Executive Masterclass Two", "anchor", "Prepare", "The speaker profile and your team’s dilemma.",
     "Auditorium conversation: priorities and tradeoffs.", "Adaptive leadership, applied to your dilemma.",
     "<b>Due:</b> response (7.5%).", "LO1, LO4, LO6", "Adaptive leadership and strategic tradeoffs"),
    (10, "Test Before You Tell", "open", "Bring", "One assumption to test.",
     "Executive-committee simulation.", "Revise; finalize the event plan.",
     "Event plan to faculty.", "LO1, LO3, LO6", "Hypothesis testing and critical inquiry"),
    (11, "Pass the Opportunity Forward", "anchor", "Bring", "Your approved school activity.",
     "Rehearse the workshop.", "Deliver the Career Readiness Workshop.",
     "", "LO3, LO4, LO7", "Coaching and mentoring"),
    (12, "Make It Work on Monday", "open", "Bring", "Your recommendation and evidence.",
     "Compare two feasible options.", "Build the implementation plan.",
     "Working recommendation.", "LO1, LO3, LO6", "Change leadership and accountability"),
    (13, "Show the Difference", "open", "Bring", "Your slides and a success measure.",
     "Executive communication.", "Rehearse the six-minute pitch.",
     "Polished presentation.", "LO1, LO6, LO7", "Executive communication and outcome measurement"),
    (14, "Unity Luncheon and Leadership Showcase", "anchor", "Bring", "Final slides, uploaded 24 hours ahead.",
     "Rehearsal and readiness review.", "Deliver the showcase.",
     "<b>Graded:</b> presentation (10%).", "LO3, LO4, LO6", "Collective leadership and persuasion"),
    (15, "Your Next Thirty Days", "graded", "Bring", "Your draft paper and three next actions.",
     "Revisit the baseline case.", "Paper clinic; three career actions.",
     "<b>Due:</b> final paper (20%).", "LO1–LO3, LO5–LO7", "Reflection and transfer of learning"),
]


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
    for w in CLASSIC_WEEKS:
        n, title, kind, prep_label, prep, s1, s2, notes = w
        rows.append(
            f'<tr{" class=\"anchor\"" if kind == "anchor" else ""}><td class="wk">{n}</td>'
            f'<td class="topic"><b class="t">{title}</b>'
            + (f'<p><span class="lab">{prep_label}:</span> {prep}</p>' if prep else "")
            + f'<p><span class="lab">Session 1:</span> {s1}</p>'
            f'<p><span class="lab">Session 2:</span> {s2}</p></td>'
            f'<td><p>{notes}</p></td></tr>')
    return "<tbody>" + "".join(rows)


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
    # then "keep it to 9 pages, remove the unnecessary fluff": condensed copy, so the check is "facts", not "verbatim"
    # Kenneth 2026-11-15: merged with John's new review draft, renamed "Unity in Action". Facts check runs against the
    # new draft (saved as text); John's 10-22 policy copy is still checked word for word, with the course renamed.
    "classic": dict(tpl="classic.tpl.html", css="classic.css", html="classic.html",
                    pdf="Unity-in-Action-Syllabus.pdf",
                    pages=None, max_pages=MAX_CLASSIC, fill=fill_classic, preview="_classic-preview-", contact="_classic-contact.png",
                    check="facts", weeks=CLASSIC_WEEKS, john="john-feedback-2026-10-22.md",
                    source=os.path.join(HERE, "source-2026-11-15-professional-development.txt"),
                    john_renames={"Unity: Leadership in Action": "Unity in Action"},
                    dropped=set()),
}

NUM = re.compile(r"\d[\d,.:–-]*\d%?|\d%?")


def numbers(text):
    """Every numeric token (40%, 1,500–2,000, 5:00, 4545, 20–30 ...), trailing punctuation dropped."""
    return {m.group(0).rstrip(".,:–-") for m in NUM.finditer(text.replace("‑", "-"))}


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    # --low-disk: render with as little as 0.1 GB free on C: (a render writes ~50 MB). Only on Kenneth's say-so;
    # used once on 2026-10-21 when page-file growth left C: at 0.22 GB and he said "render it now".
    disk = 0.1 if "--low-disk" in sys.argv else 2
    if not charter.resources_ok(min_disk_gb=disk):
        print("  not enough free RAM / disk after 10 minutes; not rendering", flush=True)
        return False
    ok = True
    for name in (args or EDITIONS):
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
        if ed.get("max_pages") and doc.page_count > ed["max_pages"]:
            print(f"  PAGES: {doc.page_count}, ceiling {ed['max_pages']}", flush=True)
            ok = False

        # Split check: a week's title and its academic-focus line (the card's last line) share a page.
        pages_text = [p.get_text().replace("\n", " ") for p in doc]
        for w in ed.get("weeks", WEEKS):
            title = htmllib.unescape(w[1])
            last = " ".join(htmllib.unescape(re.sub(r"<[^>]+>", "", w[-1])).split()[-3:])  # the row's last few words
            pt = [i for i, t in enumerate(pages_text) if title in t]
            pl = [i for i, t in enumerate(pages_text) if last in t]
            if not pt or not pl or pt[-1] != pl[-1]:  # last hit: the glance grid repeats every title earlier
                print(f"  SPLIT: week {w[0]} title on {pt} focus on {pl}", flush=True)
                ok = False

        # Copy check: every source word survives (runheads/folios excluded on both sides).
        source = ed.get("source", SOURCE_PDF)
        if os.path.exists(source):
            if source.endswith(".pdf"):
                src = pymupdf.open(source)
                st = "\n".join(re.sub(r"UNITY\s+INSTITUTE\s*\|\s*UNIVERSITY\s+REVIEW\s+DRAFT\s*\|\s*\d+", " ", p.get_text()) for p in src)
            else:  # a pasted draft saved as text (2026-11-15)
                st = open(source, encoding="utf-8").read()
            # Compare against the rendered HTML's text, not the PDF's: tracked uppercase labels extract
            # from the PDF letter by letter ("W H O"), which would read as dropped words.
            body = re.sub(r"<(style|script)[^>]*>.*?</\1>", " ", html, flags=re.S)
            body = re.sub(r"</?small>", "", body)  # inline: <small>LO</small>1 reads as LO1
            ot = htmllib.unescape(re.sub(r"<[^>]+>", " ", body))
            if ed.get("john"):
                # John Gaiters' policy copy (2026-10-22) is NOT condensed: every word between the ADOPTED markers
                # of the feedback record must be in the output.
                jt = open(os.path.join(HERE, ed["john"]), encoding="utf-8").read()
                jt = jt.split("<!-- ADOPTED -->")[1].split("<!-- /ADOPTED -->")[0]
                for old, new in ed.get("john_renames", {}).items():  # 11-15: the course was renamed Unity in Action
                    jt = jt.replace(old, new)
                jmiss = norm(words(jt)) - norm(words(ot))
                if jmiss:
                    print(f"  JOHN: {sum(jmiss.values())} words of John's copy not found: {dict(jmiss.most_common(40))}", flush=True)
                    ok = False
                else:
                    print("  john: every word of John's 10-22 copy present", flush=True)
            if ed.get("check") == "facts":
                # Condensed copy: wording may change, numbers may not. Every numeric token in the source
                # (weights, weeks, word counts, times, targets, the course number) must still be there.
                lost = sorted(numbers(st) - numbers(ot) - ed.get("dropped", set()))
                if lost:
                    print(f"  FACTS: source numbers missing from output: {lost}", flush=True)
                    ok = False
                else:
                    print(f"  facts: all {len(numbers(st))} source numbers present (copy is condensed, not verbatim)", flush=True)
            else:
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
            print(f"  copy check skipped: {source} not found", flush=True)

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
