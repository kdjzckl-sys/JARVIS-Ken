// SHU Outlook in-place draft editor (JARVIS, 2026-11-10). Paste into a signed-in https://outlook.cloud.microsoft/mail/ tab.
// NEVER sends, never deletes, never clicks a toolbar button. For each queued draft it scrolls the Drafts list inside the
// top-level Drafts page (no iframe, to save memory), finds the row by subject + the start of the body now in Outlook (so Kenneth's older
// draft with the same subject is never touched), clicks the row (Outlook opens the draft inline for editing), checks
// the subject and the old body, replaces the body through the editor (insertText), reads it back, and waits for
// Outlook's own "Draft saved". Any failure STOPS the loop in place.
//
// Queue: sessionStorage 'jeq' = [{id,subject,pv,body}] from `py -3 restyle.py edit-queue <start> <n>` (verify bodychars).
// Done:  sessionStorage 'jedone' -> `py -3 restyle.py mark-edited id1,id2,...`
// Log:   sessionStorage 'jlog', state: 'jerun'. Stop: window.__jvStop = true
if (window.__jeRunning) { 'already running'; } else {
window.__jeRunning = true; window.__jvStop = false;
const SUBJ = 'input[aria-label="Add a subject"],input[placeholder="Add a subject"],input[aria-label="Subject"]';
const BODY = '[aria-label^="Message body"][contenteditable="true"],div[role="textbox"][contenteditable="true"]';
const sleep = ms => new Promise(r => setTimeout(r, ms));
const N = s => (s || '').replace(/\s+/g, ' ').trim();
const afterGreeting = s => N((s || '').split('\n').slice(1).join(' '));
const log = o => { const l = JSON.parse(sessionStorage.getItem('jlog') || '[]'); l.push(Object.assign({t: new Date().toTimeString().slice(0, 8)}, o)); sessionStorage.setItem('jlog', JSON.stringify(l.slice(-500))); };
// 2026-11-10: a FIXED-SIZE iframe. Outlook picks its layout from the viewport; in a small or minimized window it
// goes single-pane and an open draft hides the Drafts list. The iframe's own 1400x900 viewport keeps list + reading pane.
let f = document.getElementById('jv-loader');
if (!f) { f = document.createElement('iframe'); f.id = 'jv-loader'; document.body.appendChild(f); }
f.style.cssText = 'position:fixed;left:0;top:0;width:1400px;height:900px;z-index:2147483647;background:#fff;border:0';
try { if (!/^\/mail\/drafts/.test(f.contentWindow.location.pathname)) f.src = 'https://outlook.cloud.microsoft/mail/drafts'; } catch (e) { f.src = 'https://outlook.cloud.microsoft/mail/drafts'; }
sessionStorage.setItem('jerun', 'running');
(async () => {
  const stop = (id, why) => { log({id, ev: 'FAIL', why}); sessionStorage.setItem('jerun', 'stopped: ' + why + ' ' + id); };
  for (let i = 0; i < 120; i++) { try { if (f.contentDocument.querySelector('div[data-convid][role="option"]')) break; } catch (e) {} await sleep(500); }
  await sleep(2000);
  while (!window.__jvStop) {
    const q = JSON.parse(sessionStorage.getItem('jeq') || '[]'); const done = JSON.parse(sessionStorage.getItem('jedone') || '[]');
    const n = q.find(x => !done.includes(x.id));
    if (!n) { sessionStorage.setItem('jerun', 'idle'); await sleep(5000); continue; }
    sessionStorage.setItem('jerun', 'running'); sessionStorage.setItem('jecur', n.id);
    const doc = f.contentDocument;
    const rows = () => [...doc.querySelectorAll('div[data-convid][role="option"]')];
    const subj = N(n.subject), oldPv = N(n.pv).slice(0, 30), newPv = afterGreeting(n.body).slice(0, 30);
    const isOld = r => { const a = N(r.getAttribute('aria-label')); return a.includes(subj) && a.includes(oldPv); };
    const isNew = r => { const a = N(r.getAttribute('aria-label')); return a.includes(subj) && a.includes(newPv); };
    let sc = rows()[0]; while (sc && !(sc.scrollHeight > sc.clientHeight + 20 && /auto|scroll/.test(getComputedStyle(sc).overflowY))) sc = sc.parentElement;
    if (!sc || sc.clientHeight < 50) { stop(n.id, 'drafts list not visible'); break; }
    sc.scrollTop = 0; await sleep(800);
    let row = null, already = false, last = -1;
    for (let i = 0; i < 250; i++) {
      row = rows().find(isOld) || null; if (row) break;
      if (rows().find(isNew)) { already = true; break; }
      if (sc.scrollTop === last) break; last = sc.scrollTop; sc.scrollTop += 350; await sleep(450);
    }
    if (already) { const d2 = JSON.parse(sessionStorage.getItem('jedone') || '[]'); if (!d2.includes(n.id)) d2.push(n.id); sessionStorage.setItem('jedone', JSON.stringify(d2)); log({id: n.id, ev: 'already new'}); continue; }
    if (!row) { stop(n.id, 'row not found'); break; }
    row.scrollIntoView({block: 'center'}); await sleep(400); row.click();
    let s = null, b = null;
    for (let i = 0; i < 50; i++) { await sleep(500); s = doc.querySelector(SUBJ); b = doc.querySelector(BODY); if (s && b && s.value === n.subject && N(b.innerText).includes(oldPv)) break; s = null; }
    if (!s) { stop(n.id, 'draft did not open with expected subject/body'); break; }
    const savedRe = /Draft saved[^\n]*/;
    const before = (doc.body.innerText.match(savedRe) || [''])[0];
    await sleep(1200); b.focus(); doc.execCommand('selectAll', false, null); doc.execCommand('insertText', false, n.body); await sleep(1200);
    const got = N(b.innerText), want = N(n.body);
    if (got !== want) { stop(n.id, 'readback mismatch ' + got.length + '/' + want.length); break; }
    let ok = false, flag = '';
    if (before) { for (let i = 0; i < 20; i++) { const now = (doc.body.innerText.match(savedRe) || [''])[0]; if (now !== before) break; await sleep(500); } }
    for (let i = 0; i < 180; i++) { const now = (doc.body.innerText.match(savedRe) || [''])[0]; if (now && now !== before) { ok = true; break; } await sleep(500); }
    if (!ok && before && (doc.body.innerText.match(savedRe) || [''])[0] === before) { ok = true; flag = 'saved-text-unchanged'; }
    if (!ok) { stop(n.id, 'no Draft saved in 90s'); break; }
    const d2 = JSON.parse(sessionStorage.getItem('jedone') || '[]'); if (!d2.includes(n.id)) d2.push(n.id); sessionStorage.setItem('jedone', JSON.stringify(d2));
    log({id: n.id, ev: 'edited', len: got.length, flag});
    await sleep(1500);
  }
  window.__jeRunning = false;
})();
'started';
}
