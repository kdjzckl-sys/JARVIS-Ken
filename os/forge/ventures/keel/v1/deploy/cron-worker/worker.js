// keel-cron: an UNDEPLOYED FALLBACK trigger for Keel's worker pass. Since 2026-11-07 the 15-minute
// trigger is Vercel Schedules (vercel.json); deploy this only if that stops working (see README.md).
//
// A Cloudflare Worker with a cron trigger and NO fetch handler, so it answers no HTTP request.
// Every 15 minutes it calls GET KEEL_WORKER_URL with `Authorization: Bearer CRON_SECRET`. Both are
// Worker secrets (`wrangler secret put`), never in wrangler.toml. If deployed, it would be the only
// holder of CRON_SECRET outside Vercel (ultron D-4: a dedicated value, shared with nothing else).
//
// It logs the HTTP status code and nothing else: never the secret, the URL or the response body
// (the body is `{ ok }` only, but the rule is simpler than the exception).

// Longer than the route's maxDuration (60 s), so the Worker never aborts a pass that is still inside its
// time limit and logs a failed run for one that finished (ultron 2026-11-07).
export const TIMEOUT_MS = 70_000;
export const MIN_SECRET_LENGTH = 32; // the route refuses anything shorter (lib/http/cron.ts)

/**
 * One trigger. Returns the status code, or null when nothing was sent. Throws a fixed message on
 * any failure, so the Cron Events log marks the run failed without carrying a value.
 */
export async function trigger(env, fetchImpl = fetch, log = console.log) {
  const secret = typeof env.CRON_SECRET === "string" ? env.CRON_SECRET : "";
  const raw = typeof env.KEEL_WORKER_URL === "string" ? env.KEEL_WORKER_URL : "";
  if (secret.length < MIN_SECRET_LENGTH || !raw) {
    log("keel-cron: not configured (CRON_SECRET or KEEL_WORKER_URL missing)");
    throw new Error("keel-cron: not configured");
  }
  let url;
  try {
    url = new URL(raw);
  } catch {
    log("keel-cron: KEEL_WORKER_URL is not a URL");
    throw new Error("keel-cron: bad KEEL_WORKER_URL");
  }
  // The Bearer token never travels in clear text.
  if (url.protocol !== "https:") {
    log("keel-cron: KEEL_WORKER_URL must be https");
    throw new Error("keel-cron: bad KEEL_WORKER_URL");
  }
  let res;
  try {
    res = await fetchImpl(url.toString(), {
      method: "GET",
      headers: { Authorization: `Bearer ${secret}` },
      // A redirect is reported, never followed: the header must not go anywhere else.
      redirect: "manual",
      signal: AbortSignal.timeout(TIMEOUT_MS),
    });
  } catch (err) {
    // The error name only: a network error message can carry the host.
    const name = err && typeof err === "object" && typeof err.name === "string" ? err.name : "Error";
    log(`keel-cron: request failed (${name})`);
    throw new Error("keel-cron: request failed");
  }
  // The body is never read or logged; cancel it so the connection is released.
  try {
    await res.body?.cancel();
  } catch {
    /* nothing to release */
  }
  log(`keel-cron: status ${res.status}`);
  if (res.status < 200 || res.status >= 300) throw new Error(`keel-cron: status ${res.status}`);
  return res.status;
}

export default {
  // Awaited, not waitUntil: a throw then marks this run "exception" in the Cron Events log.
  async scheduled(_controller, env) {
    await trigger(env);
  },
};
