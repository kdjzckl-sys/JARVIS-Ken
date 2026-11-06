export const meta = {
  name: 'nap-time-opus-creative-pass',
  description: 'Opus rewrites the 5 Nap Time long-forms + 2 clips before they render, an Opus editor tightens them, then re-gate (Opus judge) and release the held render jobs',
  phases: [
    { title: 'Write', detail: 'Opus creative director: dialog, comedy, shot prompts, hooks for L01-L05 + clips' },
    { title: 'Edit', detail: 'Opus skeptical editor: audience read, fix weak beats, re-gate, release jobs' },
  ],
}

const DIR = 'os/forge/ventures/ai-baby-reels'
const Q = '%LOCALAPPDATA%/jarvis/render-queue'
const ENV = 'Box: RAM is tight (free often under 2 GB). Rules: no installs, no renders (the detached queue renders), no git, never post, buy or sign in. Free stack only; spend stays $0. Kenneth, 2026-11-06: "use opus to generate the videos and everything" and "add a voice for all of them" (every character already has its own Gemini voice in pipeline/voices.json; the queue normalizes loudness to -14 LUFS).'
const CTX = 'Venture: Nap Time Network (' + DIR + '). Read STRATEGY.md (compliance is binding: wholesome only, no peril, no real child or celebrity likeness, adult humor, stylized 3D, AI disclosure), contracts/characters.md (Barry is now option A, the Teal Cardigan, per decisions/2026-11-06-barry-reanchor-teal-cardigan.md), contracts/reel-spec.schema.json, longform/FORMATS.md, longform/CLIPS.md and longform/clips.json. The 5 long-forms are scripts/abr-20261118-L01, abr-20261125-L02, abr-20261202-L03, abr-20261209-L04, abr-20261216-L05. Visuals come from FLUX.1-schnell stills: text-only, no seed, no reference image. The pipeline prefixes the global style line and each character\'s verbatim look to every shot prompt, so a shot prompt should carry composition, action, expression, camera and setting, and stay short and concrete so faces drift less.'

const OUT = { type: 'object', properties: { done: { type: 'array', items: { type: 'string' } }, open: { type: 'array', items: { type: 'string' } } }, required: ['done', 'open'] }

phase('Write')
const w = await agent(
  CTX + '\n\nYou are the creative director. Rewrite all 5 long-forms so they are genuinely funny and watchable for adults: sharper premises, real escalation, callbacks that land, distinct character voices in the dialog, and a strong first 5 seconds. Keep each spec\'s id, series, aspect 16:9, 4-act shape and plan date. Hold every gate rule: schema-valid, at most 1.8 spoken words per second per beat and overall, hook of 8 words or fewer, length window for diaper-and-co-longform, premise and similarity limits, every compliance rule. Rewrite every shot prompt for FLUX per the note above. Then re-pick the 2 clips: the two strongest 30-45 s stretches across the 5. Update longform/CLIPS.md and longform/clips.json (beat ranges, hook, caption). Run node build/creative/validate.mjs plus the gate deterministic() check on every changed spec, and fix until both pass.\n\n' + ENV,
  { label: 'opus:director', phase: 'Write', effort: 'high', schema: OUT })

phase('Edit')
const e = await agent(
  CTX + '\n\nThe creative director reported: ' + (w ? w.done.join(' | ') : 'nothing (treat the specs as unrevised)') + '. You are the skeptical editor.\n1. Read each long-form as a first-time adult viewer, beat by beat. Cut or rewrite any beat that is flat, confusing, repetitive or too long to read on screen, and any shot prompt FLUX will likely garble (crowds, text-heavy signs, hands holding small objects close-up). Keep all gate rules.\n2. For each of the 5 specs: set status back to "scripted", appending a status_history entry that says "rewritten by Opus pass 2026-11-06". Then run node build/gate/gate.mjs <id>. The judge is now Opus via the Claude CLI. Run it again with --apply only on a pass. Do not weaken any check; if one is rejected, fix the spec and retry, at most twice.\n3. Release the held render jobs: for each gated spec, move its job file from ' + Q + '/jobs-hold/ back to ' + Q + '/jobs/. Keep the clip jobs (abr-clip1-L01-v2, abr-clip2-L02), but first update their args to the new clip beat ranges from longform/clips.json (format "--clip=<N>:<A>-<B>", plain tokens only). Do not touch jobs from other ventures. Leave a job held, with the reason, for any spec that did not gate.\n\n' + ENV,
  { label: 'opus:editor', phase: 'Edit', effort: 'high', schema: OUT })

return { director: w, editor: e }
