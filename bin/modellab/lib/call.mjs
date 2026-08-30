/**
 * One transport for every fleet lane, with a hard timeout.
 *
 * Why this exists rather than reusing bin/revolver/lib/revolver.mjs: the
 * revolver's fire() enforces chambers.json ratification and the Class-B class
 * gate. That is correct for the revolver and wrong here - modellab measures the
 * models the FLEET already runs on (the 16 Hermes profiles, live on
 * NVIDIA/Mistral/Gemini per decisions/2026-08-23-class-a-third-party-egress.md).
 * Probing those same endpoints with public synthetic prompts adds no egress
 * surface that dispatch does not already open every day.
 *
 * The timeout is the point. On 2026-08-28 four agents (aston/midas/nissan/
 * pagani) burned 720s per dispatch because a Mistral id accepted the connection
 * and never answered. Here a hang is a MEASUREMENT: every call carries an
 * AbortController and records `kind: hang` instead of blocking the operator.
 *
 * Nothing here logs, prints, or returns a key.
 */

import { getKey } from './keys.mjs';

/** Providers reachable from this box. `shape` picks the request/response codec. */
export const PROVIDERS = {
  cerebras: { shape: 'openai', base: 'https://api.cerebras.ai/v1', key: 'CEREBRAS_API_KEY' },
  mistral: { shape: 'openai', base: 'https://api.mistral.ai/v1', key: 'MISTRAL_API_KEY' },
  nvidia: { shape: 'openai', base: 'https://integrate.api.nvidia.com/v1', key: 'NVIDIA_API_KEY' },
  groq: { shape: 'openai', base: 'https://api.groq.com/openai/v1', key: 'GROQ_API_KEY' },
  gemini: { shape: 'gemini', base: 'https://generativelanguage.googleapis.com/v1beta', key: 'GOOGLE_API_KEY' },
};

export function keyFor(providerId, override = null) {
  const p = PROVIDERS[providerId];
  if (!p) return null;
  return getKey(override || p.key);
}

async function withTimeout(ms, fn) {
  const ac = new AbortController();
  const t = setTimeout(() => ac.abort(), ms);
  const started = Date.now();
  try {
    const r = await fn(ac.signal);
    return { ...r, ms: Date.now() - started };
  } catch (e) {
    const hung = e && e.name === 'AbortError';
    return {
      ok: false,
      kind: hung ? 'hang' : 'transport',
      status: 0,
      error: hung ? 'no answer in ' + ms + 'ms' : String((e && e.message) || e),
      ms: Date.now() - started,
    };
  } finally {
    clearTimeout(t);
  }
}

/** GET the provider's live model list. The only honest source for "does this id still exist". */
export async function listModels(providerId, { keyEnv = null, timeoutMs = 20000 } = {}) {
  const p = PROVIDERS[providerId];
  if (!p) return { ok: false, kind: 'misconfigured', error: 'unknown provider ' + providerId };
  const key = keyFor(providerId, keyEnv);
  if (!key) return { ok: false, kind: 'no_key', error: (keyEnv || p.key) + ' not present in the key store' };

  return withTimeout(timeoutMs, async (signal) => {
    const url = p.shape === 'gemini'
      ? p.base + '/models?key=' + encodeURIComponent(key) + '&pageSize=200'
      : p.base + '/models';
    const headers = p.shape === 'gemini' ? {} : { Authorization: 'Bearer ' + key };
    const res = await fetch(url, { headers, signal });
    const body = await res.text();
    if (!res.ok) {
      const kind = (res.status === 401 || res.status === 403) ? 'auth' : 'http';
      return { ok: false, kind, status: res.status, error: body.slice(0, 300) };
    }
    let j;
    try { j = JSON.parse(body); } catch { return { ok: false, kind: 'decode', status: res.status, error: 'model list did not parse as JSON' }; }
    const ids = p.shape === 'gemini'
      ? (j.models || []).map((m) => String(m.name || '').replace(/^models\//, ''))
      : (j.data || []).map((m) => m.id);
    return { ok: true, status: res.status, ids };
  });
}

/** One chat completion. Returns text, never throws. */
export async function chat(providerId, model, opts = {}) {
  const {
    system = null, prompt, maxTokens = 1024, temperature = 0.2,
    keyEnv = null, timeoutMs = 60000,
  } = opts;
  const p = PROVIDERS[providerId];
  if (!p) return { ok: false, kind: 'misconfigured', error: 'unknown provider ' + providerId };
  const key = keyFor(providerId, keyEnv);
  if (!key) return { ok: false, kind: 'no_key', error: (keyEnv || p.key) + ' not present in the key store' };

  return withTimeout(timeoutMs, async (signal) => {
    let url, init;
    if (p.shape === 'gemini') {
      url = p.base + '/models/' + encodeURIComponent(model) + ':generateContent?key=' + encodeURIComponent(key);
      init = {
        method: 'POST', signal, headers: { 'content-type': 'application/json' },
        body: JSON.stringify({
          contents: [{ role: 'user', parts: [{ text: prompt }] }],
          ...(system ? { systemInstruction: { parts: [{ text: system }] } } : {}),
          generationConfig: { maxOutputTokens: maxTokens, temperature },
        }),
      };
    } else {
      const messages = [];
      if (system) messages.push({ role: 'system', content: system });
      messages.push({ role: 'user', content: prompt });
      url = p.base + '/chat/completions';
      init = {
        method: 'POST', signal,
        headers: { 'content-type': 'application/json', Authorization: 'Bearer ' + key },
        body: JSON.stringify({ model, messages, max_tokens: maxTokens, temperature, stream: false }),
      };
    }

    const res = await fetch(url, init);
    const body = await res.text();
    if (!res.ok) {
      // 404/410 on a model id is the EOL signal - kept separate from a rate
      // limit, because one means REPIN and the other means WAIT.
      const kind = res.status === 429 ? 'rate_limited'
        : (res.status === 404 || res.status === 410) ? 'gone'
        : (res.status === 401 || res.status === 403) ? 'auth'
        : 'http';
      return { ok: false, kind, status: res.status, error: body.slice(0, 300) };
    }
    let j;
    try { j = JSON.parse(body); } catch { return { ok: false, kind: 'decode', status: res.status, error: 'response did not parse' }; }

    let text = '', inTok = null, outTok = null;
    if (p.shape === 'gemini') {
      const cand = (j.candidates || [])[0];
      text = ((cand && cand.content && cand.content.parts) || []).map((x) => x.text).filter(Boolean).join('');
      inTok = (j.usageMetadata && j.usageMetadata.promptTokenCount) ?? null;
      outTok = (j.usageMetadata && j.usageMetadata.candidatesTokenCount) ?? null;
      // A candidate that finished with empty parts is a THINKING model that
      // spent its whole budget on hidden reasoning. That is a real fleet failure
      // mode (it is what breaks Hermes tool loops) - record it, do not score it
      // as a wrong answer.
      if (!text && cand && cand.finishReason) {
        return { ok: false, kind: 'empty', status: res.status, error: 'finishReason=' + cand.finishReason + ', no text', inTok, outTok };
      }
    } else {
      const ch = (j.choices || [])[0];
      text = (ch && ch.message && ch.message.content) || '';
      if (!text && ch && ch.message && ch.message.reasoning_content) {
        return { ok: false, kind: 'reasoning_only', status: res.status, error: 'returned reasoning_content but no content' };
      }
      inTok = (j.usage && j.usage.prompt_tokens) ?? null;
      outTok = (j.usage && j.usage.completion_tokens) ?? null;
    }
    if (!text) return { ok: false, kind: 'empty', status: res.status, error: 'no text in response' };
    return { ok: true, status: res.status, text, inTok, outTok };
  });
}
