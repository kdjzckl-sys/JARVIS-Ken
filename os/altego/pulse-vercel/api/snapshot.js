// Live Alt. Ego funnel snapshot for the public Pulse page. Server-side only: the admin token never
// reaches the browser, and only whitelisted aggregate counts leave this function (no ids, no PII).
const BASE = (process.env.ALTEGO_BASE || 'https://www.alt-ego.org').replace(/\/+$/, '');

async function funnel(days, token) {
  const r = await fetch(`${BASE}/api/events/funnel?days=${days}`, { headers: { 'x-admin-token': token } });
  if (!r.ok) throw new Error(`funnel ${days}d -> ${r.status}`);
  const j = await r.json(); const by = {};
  for (const row of j.funnel || []) { const k = row.step ? `${row.name}:${row.step}` : row.name; by[k] = (by[k] || 0) + row.people; }
  const g = k => by[k] || 0;
  return {
    landing_view: g('landing_view'), landing_cta_click: g('landing_cta_click'), app_view: g('app_view'),
    gate_view: g('gate_view'), intake_start: g('intake_start'), birth_view: g('intake_step_view:birth'),
    birth_abandon: g('intake_abandon:birth'), p1_view: g('intake_step_view:p1'), p8_submit: g('intake_step_submit:p8'),
    reveal_view: g('reveal_view:reveal'), intake_complete: g('intake_complete'),
    world_higher: g('world_view:higher'), world_brotherhood: g('world_view:brotherhood'), world_astra: g('world_view:astra'),
    fit_check_view: g('fit_check_view:home'), fit_check_submit: g('fit_check_submit'), waitlist_submit: g('waitlist_submit'),
    feedback_notes: (j.feedback || []).length,
  };
}

module.exports = async (req, res) => {
  const token = (process.env.ALTEGO_ADMIN_TOKEN || '').trim();
  if (!token) return res.status(500).json({ error: 'not configured' });
  try {
    const [d1, d7, d30] = await Promise.all([funnel(1, token), funnel(7, token), funnel(30, token)]);
    const date = new Date().toLocaleDateString('en-CA', { timeZone: 'America/New_York' });
    res.setHeader('Cache-Control', 's-maxage=300, stale-while-revalidate=600');
    res.status(200).json({ date, taken_at: new Date().toISOString(), d1, d7, d30,
      reels_posted: null, ig_reach: null, note: 'distinct anon visitors per event; includes founder/test sessions' });
  } catch (e) {
    res.status(502).json({ error: 'upstream unavailable' });
  }
};
