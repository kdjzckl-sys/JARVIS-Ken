// Generates analytics/CALENDAR.md (2026-11-05 .. 2026-11-11): both daily slots mapped to script order 1..N, plus Kenneth's daily tasks.
// Slot order comes from analytics/queue-order.json when learn.mjs has written one, else scripts/ in id order (creative's INDEX.md order).
// Usage: node calendar.mjs [--root DIR] [--from 2026-11-05] [--to 2026-11-11] [--dry]
// Re-run after learn.mjs reorders. Deterministic, no LLM.
import path from 'node:path';
import { parseArgs, readJson, readSpecs, writeAtomic, toET, nowFrom } from './lib.mjs';

const DAYS = {
  '2026-11-05': { dow: 'Thu', build: 'Build day. Scripts and characters locked, vendor acceptance test, account pack. No posts.', tasks: [
    ['One-time setup A', 15, 'Create YouTube channel (@naptimenetwork) and TikTok account with 2FA. Save handles in channel/ pack.'],
    ['One-time setup B', 15, 'Create Instagram pro account and Facebook Page with 2FA. Buy credits only if the Gemini acceptance test failed (Gemini billing or $10-20 on fal).'],
  ] },
  '2026-11-06': { dow: 'Fri', build: 'Build day. Vendor pinned, ~6 reels rendered, uploader wired. No posts. Auctus call day.', tasks: [
    ['OAuth', 10, 'Google OAuth (YouTube) and Meta app consent (IG + FB Page). Credentials land in %LOCALAPPDATA%\\jarvis\\ai-baby-reels\\ only.'],
    ['Review reels 1-6', 15, 'Hard cap 15 min. Approve or reject by id; the first 20 reels all need your eyes (reviewed_by: kenneth).'],
  ] },
  '2026-11-07': { dow: 'Sat', build: 'LAUNCH. First posts. Ultron audit of the uploader must be done before 09:00.', tasks: [
    ['Review next reels', 6, 'Approve reels 3-4 before 20:00 (they post tomorrow).'],
    ['TikTok by hand', 4, 'Post reels 1 and 2 from your phone at 09:00 and 18:00: manifest caption, AIGC toggle ON, not made for kids (~2 min each).'],
    ['Comments', 5, 'Reply to the first comments on each platform within the first hour (PLAYBOOK section 1). Auctus call day: do it between calls.'],
  ] },
  '2026-11-08': { dow: 'Sun', build: 'Day 2.', tasks: [
    ['Review', 6, 'Approve reels 5-6.'],
    ['TikTok by hand', 4, 'Reels 3 and 4 at 09:00 and 18:00.'],
    ['Comments', 5, 'Reply window after each post.'],
  ] },
  '2026-11-09': { dow: 'Mon', build: 'Day 3.', tasks: [
    ['Review', 6, 'Approve reels 7-8.'],
    ['TikTok by hand', 4, 'Reels 5 and 6.'],
    ['Comments', 5, 'Reply window after each post.'],
  ] },
  '2026-11-10': { dow: 'Tue', build: 'Day 4. Learning rule has its first real data (24h snapshots from days 1-3).', tasks: [
    ['Review', 6, 'Approve reels 9-10.'],
    ['TikTok by hand', 4, 'Reels 7 and 8.'],
    ['Comments', 5, 'Reply window after each post.'],
  ] },
  '2026-11-11': { dow: 'Wed', build: 'Day 5 of posting, STRATEGY day-7 read date. Read analytics/KPI.md.', tasks: [
    ['TikTok analytics export', 2, 'Export TikTok video analytics CSV into analytics/import/tiktok-2026-11-11.csv (columns in PLAYBOOK section 9). Without it the TikTok views are missing and the read is NO-READ, not PARK.'],
    ['Day-7 read', 4, 'Open analytics/KPI.md. Verdict GO / PARK / NO-READ. Decide the monthly spend call ($55-110/mo from 11-12): yes or no.'],
    ['TikTok by hand', 4, 'Reels 9 and 10.'],
    ['Comments + review', 5, 'Reply window; approve reels 11-12.'],
  ] },
};

export function build(root, from, to, now) {
  const specs = new Map(readSpecs(root).map((s) => [s.id, s]));
  const qo = readJson(path.join(root, 'analytics', 'queue-order.json'));
  let slots; // [{slot, date, time, reel}]
  if (qo?.order?.length) slots = qo.order.map((o) => ({ slot: o.slot, date: o.slot_date, time: o.slot_time_et, reel: o.reel_id }));
  else slots = [...specs.keys()].sort().map((id) => {
    const m = /^abr-(\d{4})(\d{2})(\d{2})-(\d{2})$/.exec(id);
    return { slot: id, date: m ? `${m[1]}-${m[2]}-${m[3]}` : null, time: m ? (m[4] === '01' ? '09:00' : m[4] === '02' ? '18:00' : null) : null, reel: id };
  });
  slots = slots.filter((s) => s.date && s.time);
  const orderNo = new Map(slots.map((s, i) => [s.slot, i + 1]));

  const L = ['# Calendar: 2026-11-05 to 2026-11-11', ''];
  L.push(`Generated ${toET(now)} by build/growth/calendar.mjs from ${qo ? `analytics/queue-order.json (mode ${qo.mode})` : 'scripts/ in id order (creative INDEX.md order)'}. All times ET. Re-run after learn.mjs.`, '');
  L.push('Posting is 2 per day per platform at 09:00 and 18:00 (FB +5 min). Script order is the position in the queue, 1 = first to post. 09:00 slots are `nap-time-pod`; 18:00 slots rotate `diaper-and-co` / `street-smalls`.', '');
  L.push('Cross-platform order each slot: YouTube Shorts (T+0), Facebook Reel (T+5 min), Instagram Reel (T+0, ~2 min after YT is live), TikTok by hand (T+0 to T+10). See PLAYBOOK section 2.', '');
  let total = 0;
  for (const d of Object.keys(DAYS).filter((d) => d >= from && d <= to)) {
    const day = DAYS[d];
    L.push(`## ${d} ${day.dow}`, '', day.build, '');
    const ds = slots.filter((s) => s.date === d);
    if (ds.length) {
      L.push('| Time | # | Slot | Reel | Series | Title | Hook |', '|---|---|---|---|---|---|---|');
      for (const s of ds) {
        const sp = specs.get(s.reel);
        L.push(`| ${s.time} | ${orderNo.get(s.slot)} | ${s.slot} | ${s.reel} | ${sp?.series ?? '?'} | ${sp?.title ?? '(spec missing)'} | ${sp?.hook?.text ?? ''} |`);
      }
      L.push('');
    } else L.push('No posts.', '');
    const sum = day.tasks.reduce((a, t) => a + t[1], 0);
    total += sum;
    L.push(`Kenneth (${sum} min):`, '');
    for (const t of day.tasks) L.push(`- [ ] ${t[0]} (${t[1]} min): ${t[2]}`);
    L.push('');
  }
  L.push('## Notes', '', '- Days over 15 min total (11-05, 11-06) are one-time setup, split into separate blocks. From 11-07 the daily load is 15 min or less.', '- Reels 11-14 in the queue (slots 2026-11-12 and 2026-11-13) must be rendered and approved by 11-11; they are outside this window.', '- If a platform has a PAUSE file, skip its tasks for that day and log it; do not post by hand around a strike.', '');
  return { md: L.join('\n'), total };
}

if (process.argv[1]?.endsWith('calendar.mjs')) {
  const args = parseArgs(process.argv.slice(2));
  const { md } = build(args.root, typeof args.from === 'string' ? args.from : '2026-11-05', typeof args.to === 'string' ? args.to : '2026-11-11', nowFrom(args));
  if (!args.dry) writeAtomic(path.join(args.root, 'analytics', 'CALENDAR.md'), md);
  console.log(args.dry ? md : `wrote analytics/CALENDAR.md (${md.split('\n').length} lines)`);
}
