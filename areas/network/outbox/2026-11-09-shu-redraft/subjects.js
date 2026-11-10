// SHU Outlook in-place SUBJECT fix (JARVIS, 2026-11-10). Never sends, never deletes. Runs in the #jv-loader iframe
// at /mail/drafts after editor.js and the loader are idle. For each item: find the row by OLD subject + the start of the
// NEW body (so only the restyled draft is touched), open it, replace the subject via insertText, wait for Outlook's
// own "Draft saved", read the subject back. Any failure stops in place.
// Queue: sessionStorage 'jsq' = [{id, old, neu, pv}]; done: 'jsdone'; log: 'jlog'.
(async () => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const N = s => (s || '').replace(/\s+/g, ' ').trim();
  const SUBJ = 'input[aria-label="Add a subject"],input[placeholder="Add a subject"],input[aria-label="Subject"]';
  const log = o => { const l = JSON.parse(sessionStorage.getItem('jlog') || '[]'); l.push(Object.assign({t: new Date().toTimeString().slice(0, 8)}, o)); sessionStorage.setItem('jlog', JSON.stringify(l.slice(-500))); };
  const f = document.getElementById('jv-loader');
  try { if (!/^\/mail\/drafts/.test(f.contentWindow.location.pathname)) { f.src = 'https://outlook.cloud.microsoft/mail/drafts'; } } catch (e) { f.src = 'https://outlook.cloud.microsoft/mail/drafts'; }
  for (let i = 0; i < 120; i++) { try { if (f.contentDocument.querySelector('div[data-convid][role="option"]')) break; } catch (e) {} await sleep(500); }
  await sleep(2000);
  const q = JSON.parse(sessionStorage.getItem('jsq') || '[]');
  for (const n of q) {
    const done = JSON.parse(sessionStorage.getItem('jsdone') || '[]'); if (done.includes(n.id)) continue;
    const doc = f.contentDocument;
    const rows = () => [...doc.querySelectorAll('div[data-convid][role="option"]')];
    const want = r => { const a = N(r.getAttribute('aria-label')); return a.includes(N(n.old)) && a.includes(N(n.pv).slice(0, 30)); };
    const already = r => { const a = N(r.getAttribute('aria-label')); return a.includes(N(n.neu)) && a.includes(N(n.pv).slice(0, 30)); };
    let sc = rows()[0]; while (sc && !(sc.scrollHeight > sc.clientHeight + 20 && /auto|scroll/.test(doc.defaultView.getComputedStyle(sc).overflowY))) sc = sc.parentElement;
    if (!sc || sc.clientHeight < 50) { log({id: n.id, ev: 'FAIL', why: 'subject pass: list not visible'}); return 'list not visible'; }
    sc.scrollTop = 0; await sleep(800);
    let row = null, isDone = false, last = -1;
    for (let i = 0; i < 250; i++) { row = rows().find(want) || null; if (row) break; if (rows().find(already)) { isDone = true; break; } if (sc.scrollTop === last) break; last = sc.scrollTop; sc.scrollTop += 350; await sleep(450); }
    if (isDone) { done.push(n.id); sessionStorage.setItem('jsdone', JSON.stringify(done)); log({id: n.id, ev: 'subject already new'}); continue; }
    if (!row) { log({id: n.id, ev: 'FAIL', why: 'subject pass: row not found'}); return 'row not found ' + n.id; }
    row.scrollIntoView({block: 'center'}); await sleep(400); row.click();
    let s = null; for (let i = 0; i < 50; i++) { await sleep(500); s = doc.querySelector(SUBJ); if (s && s.value === n.old) break; s = null; }
    if (!s) { log({id: n.id, ev: 'FAIL', why: 'subject pass: draft did not open'}); return 'did not open ' + n.id; }
    const savedRe = /Draft saved[^\n]*/; const before = (doc.body.innerText.match(savedRe) || [''])[0];
    s.focus(); s.select(); doc.execCommand('insertText', false, n.neu); await sleep(1500);
    if (s.value !== n.neu) { log({id: n.id, ev: 'FAIL', why: 'subject readback ' + s.value}); return 'readback ' + n.id; }
    let ok = false; for (let i = 0; i < 180; i++) { const now = (doc.body.innerText.match(savedRe) || [''])[0]; if (now && now !== before) { ok = true; break; } await sleep(500); }
    if (!ok) { log({id: n.id, ev: 'FAIL', why: 'subject pass: no Draft saved'}); return 'not saved ' + n.id; }
    done.push(n.id); sessionStorage.setItem('jsdone', JSON.stringify(done)); log({id: n.id, ev: 'subject edited'});
    await sleep(1500);
  }
  return 'subjects done';
})();
