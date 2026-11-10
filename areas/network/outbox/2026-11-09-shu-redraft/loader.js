// SHU Outlook draft loader (JARVIS, 2026-11-09). Paste into a signed-in https://outlook.cloud.microsoft/mail/ tab.
// It NEVER sends and never clicks: each draft opens in a same-origin iframe via Outlook's compose deeplink,
// the subject + recipient + body are verified, the body is re-set through the editor (insertText) so Outlook
// registers an edit, and the loop waits for Outlook's own "Draft saved". Any failure STOPS the loop in place
// (no navigation away from an unsaved compose). The iframe never gets a user gesture, so no beforeunload prompt.
//
// Queue: sessionStorage 'jq' = [{id,to,subject,body}], filled by pasting chunk.py output (verify bodychars).
// Saved ids: sessionStorage 'jdone'  -> copy to disk with `py -3 chunk.py --mark id1,id2,...`
// Log:       sessionStorage 'jlog', state: sessionStorage 'jrun'.  Stop: window.__jvStop = true
if (window.__jvRunning) { 'already running'; } else {
window.__jvRunning = true; window.__jvStop = false;
const SUBJ = 'input[aria-label="Add a subject"],input[placeholder="Add a subject"],input[aria-label="Subject"]';
const BODY = '[aria-label="Message body"][contenteditable="true"],[aria-label="Message body, press Alt+F10 to exit"][contenteditable="true"],div[role="textbox"][contenteditable="true"]';
const sleep = ms => new Promise(r => setTimeout(r, ms));
const log = o => { const l = JSON.parse(sessionStorage.getItem('jlog') || '[]'); l.push(Object.assign({t: new Date().toTimeString().slice(0, 8)}, o)); sessionStorage.setItem('jlog', JSON.stringify(l.slice(-500))); };
let f = document.getElementById('jv-loader');
if (!f) { f = document.createElement('iframe'); f.id = 'jv-loader'; f.style.cssText = 'position:fixed;left:0;top:0;width:100vw;height:100vh;z-index:2147483647;background:#fff;border:0'; document.body.appendChild(f); }
sessionStorage.setItem('jrun', 'running');
(async () => {
  while (!window.__jvStop) {
    const q = JSON.parse(sessionStorage.getItem('jq') || '[]'); const d = JSON.parse(sessionStorage.getItem('jdone') || '[]');
    const n = q.find(x => !d.includes(x.id));
    if (!n) { sessionStorage.setItem('jrun', 'idle'); await sleep(5000); continue; }
    sessionStorage.setItem('jrun', 'running'); sessionStorage.setItem('jcur', n.id);
    f.src = 'https://outlook.cloud.microsoft/mail/deeplink/compose?to=' + encodeURIComponent(n.to) + '&subject=' + encodeURIComponent(n.subject) + '&body=' + encodeURIComponent(n.body) + '&_=' + Date.now();
    let doc = null, s = null;
    for (let i = 0; i < 90; i++) { await sleep(500); try { doc = f.contentDocument; const c = doc && doc.querySelector(SUBJ); if (c && c.value === n.subject) { s = c; break; } } catch (e) {} }
    if (!s) { log({id: n.id, ev: 'FAIL', why: 'compose not ready'}); sessionStorage.setItem('jrun', 'stopped: compose not ready ' + n.id); break; }
    if (n.to) { let ok = false; for (let i = 0; i < 40; i++) { if (doc.documentElement.innerHTML.toLowerCase().includes(n.to.toLowerCase())) { ok = true; break; } await sleep(500); } if (!ok) { log({id: n.id, ev: 'FAIL', why: 'to missing after 20s'}); sessionStorage.setItem('jrun', 'stopped: to missing ' + n.id); break; } }
    let b = null; for (let i = 0; i < 40; i++) { b = doc.querySelector(BODY); if (b) break; await sleep(500); }
    if (!b) { log({id: n.id, ev: 'FAIL', why: 'no body'}); sessionStorage.setItem('jrun', 'stopped: no body ' + n.id); break; }
    await sleep(1500); b.focus(); doc.execCommand('selectAll', false, null); doc.execCommand('insertText', false, n.body); await sleep(1000);
    const len = (b.innerText || '').length;
    if (len < n.body.length * 0.98) { log({id: n.id, ev: 'FAIL', why: 'short body ' + len + '/' + n.body.length}); sessionStorage.setItem('jrun', 'stopped: short body ' + n.id); break; }
    let ok = false; for (let i = 0; i < 180; i++) { if (/Draft saved/i.test(doc.body.innerText)) { ok = true; break; } await sleep(500); }
    if (!ok) { log({id: n.id, ev: 'FAIL', why: 'no Draft saved in 90s'}); sessionStorage.setItem('jrun', 'stopped: not saved ' + n.id); break; }
    const d2 = JSON.parse(sessionStorage.getItem('jdone') || '[]'); if (!d2.includes(n.id)) d2.push(n.id); sessionStorage.setItem('jdone', JSON.stringify(d2));
    log({id: n.id, ev: 'saved', len: len});
    await sleep(1500);
  }
  window.__jvRunning = false;
})();
'started';
}
