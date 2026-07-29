import { safeFetch } from './safeFetch';

export interface IngestResult {
  title: string | null;
  content: string | null;
  metrics: Record<string, unknown> | null;
  fetched: boolean;
}

function extractYouTubeId(url: string): string | null {
  try {
    const u = new URL(url);
    if (u.hostname === 'youtu.be') return u.pathname.slice(1).split('?')[0] || null;
    if (u.hostname.endsWith('youtube.com')) {
      const v = u.searchParams.get('v');
      if (v) return v;
      const m = u.pathname.match(/\/(?:shorts|embed|v)\/([a-zA-Z0-9_-]{11})/);
      return m?.[1] ?? null;
    }
  } catch { /* ignore */ }
  return null;
}

async function tryYouTubeOembed(url: string): Promise<Partial<IngestResult>> {
  try {
    const oembedUrl = `https://www.youtube.com/oembed?url=${encodeURIComponent(url)}&format=json`;
    const res = await safeFetch(oembedUrl, { timeoutMs: 8_000, maxBytes: 64 * 1024 });
    if (!res.ok) return {};
    const data = await res.json() as Record<string, unknown>;
    return {
      title: typeof data.title === 'string' ? data.title : null,
      metrics: {
        author_name: data.author_name ?? null,
        thumbnail_url: data.thumbnail_url ?? null,
        provider_name: data.provider_name ?? null,
      },
      fetched: true,
    };
  } catch {
    return {};
  }
}

async function tryYouTubeTimedText(videoId: string): Promise<string | null> {
  try {
    const captionUrl = `https://www.youtube.com/api/timedtext?v=${encodeURIComponent(videoId)}&lang=en&fmt=vtt`;
    const res = await safeFetch(captionUrl, { timeoutMs: 10_000, maxBytes: 512 * 1024 });
    if (!res.ok) return null;
    const text = await res.text();
    // Empty body or non-VTT response means no captions available
    return text.startsWith('WEBVTT') ? text : null;
  } catch {
    return null;
  }
}

async function tryNoembedOembed(url: string): Promise<Partial<IngestResult>> {
  try {
    const oembedUrl = `https://noembed.com/embed?url=${encodeURIComponent(url)}`;
    const res = await safeFetch(oembedUrl, { timeoutMs: 8_000, maxBytes: 64 * 1024 });
    if (!res.ok) return {};
    const data = await res.json() as Record<string, unknown>;
    if (typeof data.error === 'string') return {};
    return {
      title: typeof data.title === 'string' ? data.title : null,
      metrics: {
        author_name: data.author_name ?? null,
        thumbnail_url: data.thumbnail_url ?? null,
        provider_name: data.provider_name ?? null,
      },
      fetched: Boolean(data.title || data.author_name),
    };
  } catch {
    return {};
  }
}

/**
 * Attempt to auto-fetch public metadata for a reference URL.
 * Degrades gracefully — never throws; returns empty result on any failure.
 * Instagram has no free API (FB Page declined) and always returns empty.
 * Untrusted content from external URLs is stored as data, never executed.
 */
export async function ingestReference(
  url: string,
  platform: string
): Promise<IngestResult> {
  const empty: IngestResult = { title: null, content: null, metrics: null, fetched: false };
  if (!url) return empty;

  // No free API for Instagram — caller supplies caption + metrics manually
  if (platform === 'instagram') return empty;

  if (platform === 'youtube') {
    const videoId = extractYouTubeId(url);
    const [oembedData, captions] = await Promise.all([
      tryYouTubeOembed(url),
      videoId ? tryYouTubeTimedText(videoId) : Promise.resolve(null),
    ]);
    return { ...empty, ...oembedData, content: captions ?? null };
  }

  // TikTok / web / other — try noembed universal oEmbed
  const oembedData = await tryNoembedOembed(url);
  return { ...empty, ...oembedData };
}
