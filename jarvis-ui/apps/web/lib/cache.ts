/**
 * Server-side micro-cache for the cockpit's vault reads.
 *
 * The dashboard SSR path and four API routes (/api/agents, /api/kpis,
 * /api/goals, /api/status) all read the same handful of vault files, and
 * RollupClient re-polls every 4s. Without a cache that's dozens of fs reads/sec
 * and the slowest read blocks first paint. Next runs one persistent Node
 * process, so a module-level cache is shared across SSR + every route handler.
 *
 * Two primitives:
 *   cached() — TTL memoize with in-flight coalescing. Concurrent callers within
 *              the window share ONE underlying read (fixes the 2-tabs storm).
 *   swr()    — stale-while-revalidate. After the first load, always returns the
 *              last value instantly and refreshes in the background. Used for
 *              /markets so a slow/cold upstream never blocks paint again.
 *
 * Both are intentionally tiny and dependency-free.
 */

type Entry<T> = { value: Promise<T>; expires: number };
const ttlStore = new Map<string, Entry<unknown>>();

/**
 * Return `fn()`'s result, memoized under `key` for `ttlMs`. Concurrent calls
 * during a miss share the same in-flight promise. On rejection the entry is
 * evicted so the next call retries (we never cache a failed read).
 */
export function cached<T>(key: string, ttlMs: number, fn: () => Promise<T>): Promise<T> {
  const now = Date.now();
  const hit = ttlStore.get(key) as Entry<T> | undefined;
  if (hit && hit.expires > now) return hit.value;

  const value = fn().catch((err) => {
    ttlStore.delete(key);
    throw err;
  });
  ttlStore.set(key, { value, expires: now + ttlMs });
  return value;
}

type SwrEntry<T> = { value: T; ts: number; refreshing: boolean };
const swrStore = new Map<string, SwrEntry<unknown>>();

/**
 * Stale-while-revalidate. The FIRST call awaits `fn()` once (cold start is
 * unavoidable). Every later call returns the cached value immediately; if it's
 * older than `ttlMs` a single background refresh is kicked off. A failed
 * refresh is swallowed — we keep serving the last good value.
 */
export async function swr<T>(key: string, ttlMs: number, fn: () => Promise<T>): Promise<T> {
  const now = Date.now();
  const e = swrStore.get(key) as SwrEntry<T> | undefined;

  if (e) {
    if (now - e.ts > ttlMs && !e.refreshing) {
      e.refreshing = true;
      fn()
        .then((v) => swrStore.set(key, { value: v, ts: Date.now(), refreshing: false }))
        .catch(() => {
          e.refreshing = false; // keep stale value; retry next tick
        });
    }
    return e.value;
  }

  const value = await fn();
  swrStore.set(key, { value, ts: Date.now(), refreshing: false });
  return value;
}
