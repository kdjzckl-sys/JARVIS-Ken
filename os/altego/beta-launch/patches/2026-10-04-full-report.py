# Full Origin Report: shown in full on the report screen, and readable any time
# from a new Astra "Report" tab. Also hides the developer LLM-settings tab.
p = r'C:\Users\lionelke\Downloads\Alt.-Ego-\alt-ego-app.html'
s = open(p, encoding='utf-8').read()

ONE = [
# 1. report screen: everything visible, no expander
("""  document.getElementById('p1r-full-sections').style.display = 'none';
  document.getElementById('p1r-expand-btn').textContent = 'View Full Origin Report';

  // Surface the archetype reveal""",
 """  // The whole report is shown. It used to stop at four sections behind a small
  // "View Full Origin Report" button, and was unreachable once you continued.
  document.getElementById('p1r-full-sections').style.display = 'block';
  document.getElementById('p1r-expand-btn').style.display = 'none';

  // Surface the archetype reveal"""),
("  .ctr-section.dimmed { opacity: 0.78; border-left-color: rgba(157, 127, 255, 0.55); }",
 "  .ctr-section.dimmed { border-left-color: rgba(157, 127, 255, 0.55); }  /* no opacity: these sections are meant to be read */"),

# 2. Astra tab + screen
("""      <button class="world-subnav-tab"        data-astra="archetypes"onclick="switchAstraScreen('archetypes')">Archetypes</button>""",
 """      <button class="world-subnav-tab"        data-astra="report"   onclick="switchAstraScreen('report')">Origin Report</button>
      <button class="world-subnav-tab"        data-astra="archetypes"onclick="switchAstraScreen('archetypes')">Archetypes</button>"""),
("""      <button class="world-subnav-tab"        data-astra="mentor"   onclick="switchAstraScreen('mentor')">Settings</button>""",
 """      <!-- Developer panel (LLM provider / model / key). Hidden from users; ?debug=1 shows it. -->
      <button class="world-subnav-tab dev-only" data-astra="mentor"   onclick="switchAstraScreen('mentor')">Settings</button>"""),
("""    <div class="world-sub active" data-astra-sub="home">
      <!-- Module 1: Astra Presence + Module 2: Today's Alignment Read -->""",
 """    <!-- Astra · Origin Report: the full chart report, any time after intake -->
    <div class="world-sub" data-astra-sub="report">
      <div class="dash-card">
        <div class="dash-card-label">Origin report</div>
        <h3 class="dash-card-title">What your chart actually says</h3>
        <p class="dash-card-body">Every section, in order of how much it shapes you. Mark how accurate each one is; your answers tune what Astra tells you next.</p>
        <div id="astra-report-sections" style="margin-top: 18px;"></div>
      </div>
    </div>

    <div class="world-sub active" data-astra-sub="home">
      <!-- Module 1: Astra Presence + Module 2: Today's Alignment Read -->"""),
("""  if (name === 'home')       renderAstraHome();
  if (name === 'history')    renderPatternHistory();""",
 """  if (name === 'home')       renderAstraHome();
  if (name === 'report')     renderAstraReport();
  if (name === 'history')    renderPatternHistory();"""),
("""function switchAstraScreen(name) {""",
 """function renderAstraReport() {
  const el = document.getElementById('astra-report-sections');
  if (!el) return;
  let report = null;
  try { report = ENGINE.api.phase1Report().report; } catch (e) { report = null; }
  const secs = (report && Array.isArray(report.sections)) ? report.sections.filter(Boolean) : [];
  if (!secs.length) {
    el.innerHTML = '<p class="dash-card-body">Your origin report appears here once your birth details are in. If you skipped them, restart the initiation from your profile.</p>';
    return;
  }
  const isExt = s => s.sectionKey === 'bigPicture' || s.sectionKey === 'strategicRecommendation';
  const main = secs.filter(s => !isExt(s)).sort((a, b) => (b.importanceScore || 0) - (a.importanceScore || 0));
  const big = secs.filter(s => s.sectionKey === 'bigPicture');
  const strat = secs.filter(s => s.sectionKey === 'strategicRecommendation');
  el.innerHTML = big.concat(main, strat).map(s => renderTruthReportSection(s, false)).join('');
  // Show the accuracy answers they already gave.
  const conf = state.sectionConfidence || {};
  Object.keys(conf).forEach(k => {
    el.querySelectorAll('.ctr-confidence-btn[data-confidence-section="' + k + '"]').forEach(b => {
      b.classList.toggle('selected', b.dataset.confidenceLevel === conf[k]);
    });
  });
}

function switchAstraScreen(name) {"""),
]
miss = []
for a, b in ONE:
    n = s.count(a)
    if n != 1:
        miss.append((n, a[:90])); continue
    s = s.replace(a, b)
if miss:
    print('MISSING/AMBIGUOUS:'); [print('  ', m) for m in miss]; raise SystemExit(1)
open(p, 'w', encoding='utf-8', newline='').write(s)
print('ok', len(ONE))
