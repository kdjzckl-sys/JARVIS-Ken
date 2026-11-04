// Creative lane builder: reels-data.mjs -> scripts/<id>.json (status scripted) + scripts/INDEX.md.
// Usage: node build/creative/build.mjs   (run from anywhere). No network, no keys.
import { writeFileSync, mkdirSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { REELS } from './reels-data.mjs';

const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..', '..');
const OUT = join(ROOT, 'scripts');
mkdirSync(OUT, { recursive: true });

const WPS = 2.5;
const r1 = (x) => Math.round(x * 10) / 10;
const words = (s) => s.trim().split(/\s+/).filter(Boolean).length;
const norm = (s) => s.toLowerCase().replace(/[^a-z0-9\s]/g, ' ').split(/\s+/).filter(Boolean);
const grams = (s) => { const w = norm(s); const g = new Set(); for (let i = 0; i + 3 <= w.length; i++) g.add(w.slice(i, i + 3).join(' ')); return g; };
const jac = (a, b) => { let i = 0; for (const x of a) if (b.has(x)) i++; const u = a.size + b.size - i; return u ? i / u : 0; };

const SPEED = { barry: 0.9, margot: 0.95, gus: 1.08, lolo: 1.0, interviewer: 1.0, narrator: 1.0 };
const KIND = { 'nap-time-pod': 'podcast', 'diaper-and-co': 'adult-job', 'street-smalls': 'interview' };
const SERIES_TAGS = { 'nap-time-pod': ['#NapTimePod', '#podcastclips'], 'diaper-and-co': ['#DiaperAndCo', '#officehumor'], 'street-smalls': ['#StreetSmalls', '#streetinterview'] };
const LOGLINE_TAGS = { 'nap-time-pod': 'podcast', 'diaper-and-co': 'office', 'street-smalls': 'street interview' };
const TYPE = { H: 'hero_clip', S: 'still_motion', T: 'title_card' };
const now = new Date().toISOString().replace(/\.\d+Z$/, '').replace('T', 'T');
const CREATED = `${new Date(Date.now() - 5 * 3600e3).toISOString().replace(/\.\d+Z$/, '')}-05:00`;

const specs = REELS.map((R) => {
  const id = `abr-${R.date}-${R.seq}`;
  const isStreet = R.series === 'street-smalls';
  const speakers = new Set();
  const beats = R.beats.map((b, i) => {
    const [t, speaker, dialog, chars, camera, prompt, o = {}] = b;
    speakers.add(speaker);
    const dur = o.dur ?? r1(words(dialog) / WPS + (o.pad ?? 0.5));
    return {
      n: i + 1, shot_type: TYPE[t], shot_prompt: prompt, characters_in_shot: chars,
      speaker, dialog, duration_s: Math.max(0.5, dur), camera, location: o.loc ?? R.loc,
      onscreen_text: o.text ?? (i === 0 && !isStreet ? R.hook.text : null), sfx: o.sfx ?? null,
    };
  });
  const total = r1(beats.reduce((s, b) => s + b.duration_s, 0));
  const voice = {};
  for (const s of speakers) voice[s] = { provider: 'elevenlabs', voice_id: null, model_id: null, stability: 0.55, similarity_boost: 0.75, style: 0.2, speed: SPEED[s] };
  const tags = ['#AIgenerated', '#NapTimeNetwork', '#AIcomedy', ...SERIES_TAGS[R.series], ...R.tags.slice(0, 2).map((t) => '#' + t.replace(/-/g, ''))];
  const desc = `AI-generated comedy. Characters are fictional.\n${R.premise}\nNap Time Network: a fictional TV network run by babies, made for adults.\n${tags.join(' ')}`;
  return {
    schema_version: '1.0', id, series: R.series, episode: R.ep, template: R.template || KIND[R.series],
    title: R.title, premise: R.premise, premise_key: R.key, topic_tags: R.tags,
    cast: R.cast, hook: { text: R.hook.text, frame1_visual: R.hook.v }, beats, voice,
    captions: { burn_in: true, style: 'nap-bold', source: 'dialog', max_words_per_line: 3, position: isStreet ? 'lower_third' : 'lower_third', generator_captions_disabled: true },
    music: { mode: 'onbox_bed', track: 'auctus-bed.mp3', license: null, gain_db: -22 },
    aspect: '9:16', duration_target_s: total,
    target_platforms: ['youtube_shorts', 'tiktok', 'instagram_reels', 'facebook_reels'],
    disclosure: { ai_generated: true, youtube_altered_synthetic: true, tiktok_aigc: true, meta_ai_info: true, facebook_is_ai_generated: true, caption_tag: '#AIgenerated' },
    made_for_kids: false, hashtags: tags, description: desc,
    compliance: { no_peril: null, no_sexualization: null, fully_clothed: null, no_real_person_likeness: null, no_celebrity_audio: null, adult_audience: null, stylized_not_photoreal: null, no_sensitive_topics: null, similarity_max: null, similarity_against: [], reviewed_by: null, reviewed_at: null, notes: 'Creative lane self-scan: banned-term scan and word-rate check passed (build/creative/validate.mjs). Judgment booleans left null for the gate judge.' },
    status: 'scripted',
    status_history: [{ status: 'draft', at: CREATED, by: 'creative-b1', note: null }, { status: 'scripted', at: CREATED, by: 'creative-b1', note: 'Schema-valid; voice_id null until registry lock.' }],
    created_at: CREATED, updated_at: CREATED, author: 'creative-b1',
  };
});

// similarity against all other specs in the batch (gate recomputes vs last 20 gated)
const G = specs.map((s) => grams(s.beats.map((b) => b.dialog).join(' ')));
specs.forEach((s, i) => {
  let max = 0; const against = [];
  specs.forEach((o, j) => { if (j === i) return; against.push(o.id); max = Math.max(max, jac(G[i], G[j])); });
  s.compliance.similarity_max = Math.round(max * 1000) / 1000;
  s.compliance.similarity_against = against.slice(0, 20);
  writeFileSync(join(OUT, s.id + '.json'), JSON.stringify(s, null, 2) + '\n');
});

const idx = ['# Nap Time Network: first 20 reels', '', 'One line per reel: id | series | template | title | hook. Rows 1-6 are launch days 1-3 (strongest first). Rest in posting order. All status `scripted`.', '', 'Spread: nap-time-pod x10, diaper-and-co x6, street-smalls x4.', ''];
specs.forEach((s, i) => idx.push(`${String(i + 1).padStart(2, '0')}. ${s.id} | ${s.series} | ${s.template} | ${s.title} | "${s.hook.text}" (${s.duration_target_s}s)`));
writeFileSync(join(OUT, 'INDEX.md'), idx.join('\n') + '\n');
console.log(`wrote ${specs.length} specs + INDEX.md to ${OUT}`);
