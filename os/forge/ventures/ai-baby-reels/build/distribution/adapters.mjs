// Platform adapters. Each takes (ctx, m, plat, media) and returns {ok, ...fields} or {ok:false,error}.
// ctx.http records in dry-run and sends in live, so both modes run identical code.
import fsp from "node:fs/promises";
import path from "node:path";
import { ROOT, POSTER_DIR, secret, has, errText, redact, sha256File } from "./lib.mjs";

const IG_VER = "v23.0";
const FB_VER = "v23.0";
const need = (ctx, names) => {
  const missing = names.filter((n) => !has(n));
  return missing.length && !ctx.dry ? `missing creds in secrets.env: ${missing.join(", ")}` : null;
};
/** Final-step outcome unknown (timeout / transport error / 5xx): the platform may have accepted it. Never retry blind. */
export const unknownOutcome = (r) => r.status === 0 || r.status >= 500;
const credStatus = (names) => Object.fromEntries(names.map((n) => [n, has(n) ? "set" : "UNSET"]));

// ---------------- Vercel Blob (public URL host for IG/Buffer; always deleted) ----------------
// REST shape taken from @vercel/blob 0.27.3 source: PUT /?pathname=, Bearer, x-api-version 9.
const BLOB_API = "https://blob.vercel-storage.com";
export async function blobPut(ctx, media, reelId) {
  const e = need(ctx, ["BLOB_READ_WRITE_TOKEN"]);
  if (e) return { ok: false, error: e };
  const bytes = await fsp.readFile(media.abs);
  const pathname = `naptime/${reelId}.mp4`;
  const r = await ctx.http({
    label: "vercel-blob PUT (temporary public host)", method: "PUT",
    url: `${BLOB_API}/?pathname=${encodeURIComponent(pathname)}`,
    headers: { Authorization: `Bearer ${secret("BLOB_READ_WRITE_TOKEN") || "<BLOB_READ_WRITE_TOKEN>"}`, "x-api-version": "9", "x-content-type": "video/mp4", "x-add-random-suffix": "1" },
    binary: ctx.dry ? Buffer.alloc(0) : bytes, note: `file ${media.size} bytes (sha256 verified)`, timeoutMs: 600000,
  }, { fake: { url: `https://DRYRUN.public.blob.vercel-storage.com/${pathname.replace(".mp4", "-RANDOMSUFFIX.mp4")}` } });
  if (ctx.dry && r.dry) ctx.planned[ctx.planned.length - 1].body = { binary_bytes: media.size, note: "master.mp4 streamed as-is" };
  if (!r.ok || !r.json.url) return { ok: false, error: `blob upload failed: ${errText(r)}` };
  return { ok: true, url: r.json.url };
}
export async function blobDel(ctx, url) {
  if (!url) return { ok: true };
  const r = await ctx.http({
    label: "vercel-blob DELETE (cleanup, runs in finally)", method: "POST", url: `${BLOB_API}/delete`,
    headers: { Authorization: `Bearer ${secret("BLOB_READ_WRITE_TOKEN") || "<BLOB_READ_WRITE_TOKEN>"}`, "x-api-version": "9" }, json: { urls: [url] },
  });
  return { ok: r.ok, error: r.ok ? null : errText(r) };
}

// ---------------- YouTube Data API v3 (resumable, scope youtube.upload only) ----------------
const YT_CHUNK = 8 * 1024 * 1024; // multiple of 256 KiB
export async function youtube(ctx, m, p, media, io = {}) {
  const e = need(ctx, ["YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN"]);
  if (e) return { ok: false, error: e };
  let privacy = p.privacy || "public";
  if (secret("YT_PRIVATE_ONLY") === "1" || process.env.YT_PRIVATE_ONLY === "1") privacy = "private"; // unverified-project rule, see SETUP.md
  // 1) refresh access token (secrets in the BODY, never the URL)
  const tok = await ctx.http({
    label: "google oauth refresh", method: "POST", url: "https://oauth2.googleapis.com/token",
    form: { client_id: secret("YT_CLIENT_ID") || "<YT_CLIENT_ID>", client_secret: secret("YT_CLIENT_SECRET") || "<YT_CLIENT_SECRET>", refresh_token: secret("YT_REFRESH_TOKEN") || "<YT_REFRESH_TOKEN>", grant_type: "refresh_token" },
  }, { fake: { access_token: "DRYRUN", expires_in: 3599, token_type: "Bearer" } });
  if (ctx.dry && tok.dry) { const q = ctx.planned[ctx.planned.length - 1]; q.body = { client_id: "***", client_secret: "***", refresh_token: "***", grant_type: "refresh_token" }; }
  if (!tok.ok || !tok.json.access_token) return { ok: false, error: `token refresh failed: ${errText(tok)}` };
  const auth = `Bearer ${tok.json.access_token}`;
  // 2) start resumable session
  const meta = {
    snippet: { title: p.title, description: p.description, tags: p.tags || [], categoryId: String(p.category_id || "23"), defaultLanguage: "en" },
    status: { privacyStatus: privacy, selfDeclaredMadeForKids: p.self_declared_made_for_kids === true, containsSyntheticMedia: p.contains_synthetic_media === true, embeddable: true, publicStatsViewable: true },
  };
  const init = await ctx.http({
    label: "youtube videos.insert (start resumable session)", method: "POST",
    url: "https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status",
    headers: { Authorization: auth, "X-Upload-Content-Length": String(media.size), "X-Upload-Content-Type": "video/mp4" }, json: meta,
  }, { fake: {} });
  let session = init.headers?.get?.("location");
  if (ctx.dry) session = "https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&upload_id=DRYRUN";
  if (!init.ok || !session) return { ok: false, error: `resumable init failed: ${errText(init)}` };
  // 3) chunked PUT with Content-Range; 308 = continue, 200/201 = done
  const chunks = Math.ceil(media.size / YT_CHUNK);
  let video = null;
  if (ctx.dry) {
    await ctx.http({ label: `youtube upload (${chunks} chunk(s) x <=${YT_CHUNK} bytes, PUT, Content-Range)`, method: "PUT", url: session, headers: { Authorization: auth, "Content-Type": "video/mp4", "Content-Range": `bytes 0-${Math.min(YT_CHUNK, media.size) - 1}/${media.size}` }, note: `first chunk shown; file ${media.size} bytes` });
    video = { id: "DRYRUNVIDEOID", status: { privacyStatus: privacy } };
  } else {
    const fh = await fsp.open(media.abs, "r");
    try {
      for (let off = 0; off < media.size; off += YT_CHUNK) {
        const len = Math.min(YT_CHUNK, media.size - off);
        const buf = Buffer.alloc(len); await fh.read(buf, 0, len, off);
        let r;
        const isLast = off + len >= media.size;
        if (isLast) await io.beforeFinal?.(); // ledger marks "final step begun": a crash from here on holds instead of re-posting
        for (let t = 0; t < 3; t++) {
          r = await ctx.http({ label: "youtube chunk", method: "PUT", url: session, headers: { Authorization: auth, "Content-Type": "video/mp4", "Content-Range": `bytes ${off}-${off + len - 1}/${media.size}` }, binary: buf, timeoutMs: 600000 });
          if (r.status === 308 || r.status === 200 || r.status === 201) break;
          if (r.status >= 500 || r.status === 0) { await ctx.sleep(2000 * (t + 1)); continue; }
          break;
        }
        if (r.status === 200 || r.status === 201) video = r.json;
        else if (r.status !== 308) return { ok: false, ambiguous: isLast && unknownOutcome(r), error: `upload chunk @${off} failed: ${errText(r)}` };
      }
    } finally { await fh.close(); }
    if (!video?.id) return { ok: false, ambiguous: true, error: "upload finished without a video id" };
  }
  const notes = [];
  const got = video.status?.privacyStatus;
  if (got && got !== privacy) notes.push(`YT forced privacy ${privacy} -> ${got} (unverified API project: audit needed, see SETUP.md)`);
  // 4) thumbnail, best effort
  if (media.thumb) {
    const t = await ctx.http({ label: "youtube thumbnails.set (best effort)", method: "POST", url: `https://www.googleapis.com/upload/youtube/v3/thumbnails/set?videoId=${video.id}&uploadType=media`, headers: { Authorization: auth, "Content-Type": "image/jpeg" }, binary: ctx.dry ? Buffer.alloc(0) : await fsp.readFile(media.thumb), note: "thumb.jpg raw bytes (size omitted in dry-run)" });
    if (!t.ok) notes.push(`thumbnail not set: ${errText(t)}`);
  }
  return { ok: true, post_id: video.id, url: `https://www.youtube.com/shorts/${video.id}`, notes, creds: ctx.dry ? credStatus(["YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN"]) : undefined };
}

// ---------------- Instagram API with Instagram Login (REELS via public video_url) ----------------
export async function instagram(ctx, m, p, media, io) {
  const e = need(ctx, ["IG_ACCESS_TOKEN", "IG_USER_ID", "BLOB_READ_WRITE_TOKEN"]);
  if (e) return { ok: false, error: e };
  const auth = `Bearer ${secret("IG_ACCESS_TOKEN") || "<IG_ACCESS_TOKEN>"}`;
  const base = `https://graph.instagram.com/${IG_VER}`;
  const uid = secret("IG_USER_ID") || "<IG_USER_ID>";
  // Reuse a public_url only if it is this reel's own unexpired Vercel Blob upload from a prior attempt (Ultron P1:
  // a hand-written public_url must never be published in place of the sha256-pinned master). Else re-upload.
  const ownBlob = (u) => { try { const x = new URL(u); return x.protocol === "https:" && /\.public\.blob\.vercel-storage\.com$/.test(x.hostname) && x.pathname.includes(m.reel_id) && Date.parse(m.media.public_url_expires_at || "") > Date.now(); } catch { return false; } };
  let url = m.media.public_url && ownBlob(m.media.public_url) ? m.media.public_url : null, blobUrl = url;
  let container = p.container_id || null;
  let settled = false; // true once the container reached a terminal state, so the blob can go
  try {
    // resume path: an unfinished container from a previous attempt
    if (container) {
      const s = await ctx.http({ label: "ig container status (resume)", method: "GET", url: `${base}/${container}?fields=status_code`, headers: { Authorization: auth } }, { fake: { status_code: "FINISHED" } });
      const sc = s.json?.status_code;
      if (sc === "PUBLISHED") return { ok: false, ambiguous: true, error: "ig container already PUBLISHED by a prior attempt: verify on the account, then mark-posted.mjs" };
      if (!s.ok || sc === "EXPIRED" || sc === "ERROR") { container = null; url = null; }
    }
    if (!container) {
      if (!url) {
        const up = await blobPut(ctx, media, m.reel_id);
        if (!up.ok) return { ok: false, error: up.error };
        url = blobUrl = up.url;
        io.setPublicUrl?.(url); // manifest: media.public_url + expires (1h)
      }
      const c = await ctx.http({
        label: "ig create REELS container", method: "POST", url: `${base}/${uid}/media`, headers: { Authorization: auth },
        form: { media_type: "REELS", video_url: url, caption: p.caption, share_to_feed: p.share_to_feed === false ? "false" : "true" },
      }, { fake: { id: "DRYRUN_CONTAINER_ID" } });
      if (!c.ok || !c.json.id) { settled = true; return { ok: false, error: `container create failed: ${errText(c)}` }; }
      container = c.json.id;
      io.setContainer?.(container);
    }
    // poll: transcoding can take minutes; docs say <=1/min for <=5 min, we allow 10 min at 15 s
    let status = "IN_PROGRESS";
    const deadline = Date.now() + 10 * 60 * 1000;
    while (true) {
      const s = await ctx.http({ label: "ig poll container status_code", method: "GET", url: `${base}/${container}?fields=status_code,status`, headers: { Authorization: auth } }, { fake: { status_code: "FINISHED" } });
      status = s.json?.status_code || "UNKNOWN";
      if (status === "FINISHED") break;
      if (status === "ERROR" || status === "EXPIRED") { settled = true; return { ok: false, error: `container ${status}: ${redact(s.json?.status || "")}` }; }
      if (Date.now() > deadline) return { ok: false, error: "container still IN_PROGRESS after 10 min; blob kept for retry (expires in 1 h)" };
      await ctx.sleep(15000);
    }
    settled = true;
    await io.beforeFinal?.();
    const pub = await ctx.http({ label: "ig media_publish", method: "POST", url: `${base}/${uid}/media_publish`, headers: { Authorization: auth }, form: { creation_id: container } }, { fake: { id: "DRYRUN_MEDIA_ID" } });
    if (!pub.ok || !pub.json.id) return { ok: false, ambiguous: unknownOutcome(pub) || (pub.ok && !pub.json.id), error: `publish failed: ${errText(pub)}` };
    const pl = await ctx.http({ label: "ig permalink", method: "GET", url: `${base}/${pub.json.id}?fields=permalink`, headers: { Authorization: auth } }, { fake: { permalink: "https://www.instagram.com/reel/DRYRUN/" } });
    return { ok: true, post_id: pub.json.id, container_id: container, url: pl.json?.permalink || null, notes: p.ai_label_manual_due ? ["IG AI-info label not settable via API: Kenneth must toggle it by hand (ai_label_manual_due)"] : [] };
  } finally {
    if (blobUrl && settled) {
      const d = await blobDel(ctx, blobUrl);
      io.clearPublicUrl?.(d.ok);
      if (!d.ok) io.warn?.(`BLOB ORPHAN, delete by hand: ${blobUrl} (${d.error})`);
    }
  }
}

// ---------------- Facebook Page Reels (video_reels start / upload / finish) ----------------
export async function facebook(ctx, m, p, media, io = {}) {
  const e = need(ctx, ["FB_PAGE_ID", "FB_PAGE_TOKEN"]);
  if (e) return { ok: false, error: e };
  const auth = `Bearer ${secret("FB_PAGE_TOKEN") || "<FB_PAGE_TOKEN>"}`;
  const page = secret("FB_PAGE_ID") || "<FB_PAGE_ID>";
  const g = `https://graph.facebook.com/${FB_VER}`;
  const st = await ctx.http({ label: "fb video_reels start", method: "POST", url: `${g}/${page}/video_reels`, headers: { Authorization: auth }, form: { upload_phase: "start" } },
    { fake: { video_id: "DRYRUN_VIDEO_ID", upload_url: `https://rupload.facebook.com/video-upload/${FB_VER}/DRYRUN_VIDEO_ID` } });
  if (!st.ok || !st.json.video_id) return { ok: false, error: `start failed: ${errText(st)}` };
  const vid = st.json.video_id;
  const bytes = ctx.dry ? Buffer.alloc(0) : await fsp.readFile(media.abs);
  const up = await ctx.http({
    label: "fb rupload binary", method: "POST", url: st.json.upload_url || `https://rupload.facebook.com/video-upload/${FB_VER}/${vid}`,
    headers: { Authorization: `OAuth ${secret("FB_PAGE_TOKEN") || "<FB_PAGE_TOKEN>"}`, offset: "0", file_size: String(media.size), "Content-Type": "application/octet-stream" },
    binary: bytes, note: `master.mp4 ${media.size} bytes`, timeoutMs: 600000,
  }, { fake: { success: true } });
  if (ctx.dry) ctx.planned[ctx.planned.length - 1].body = { binary_bytes: media.size, note: "master.mp4 raw body" };
  if (!up.ok || up.json.success === false) return { ok: false, error: `upload failed: ${errText(up)}` };
  const notes = [];
  const finishForm = { upload_phase: "finish", video_id: vid, video_state: "PUBLISHED", description: p.description, ...(p.is_ai_generated ? { is_ai_generated: "true" } : {}) };
  await io.beforeFinal?.();
  let fin = await ctx.http({ label: "fb video_reels finish (PUBLISHED)", method: "POST", url: `${g}/${page}/video_reels`, headers: { Authorization: auth }, form: finishForm }, { fake: { success: true, post_id: "DRYRUN_POST_ID" } });
  if (!fin.ok && /is_ai_generated/i.test(errText(fin))) { // param unverified in public docs: degrade loudly instead of dropping the post
    delete finishForm.is_ai_generated;
    fin = await ctx.http({ label: "fb video_reels finish (retry without is_ai_generated)", method: "POST", url: `${g}/${page}/video_reels`, headers: { Authorization: auth }, form: finishForm });
    notes.push("FB rejected is_ai_generated: toggle the AI label by hand in Meta Business Suite");
  }
  if (!fin.ok) return { ok: false, ambiguous: unknownOutcome(fin), error: `finish failed: ${errText(fin)}` };
  const info = await ctx.http({ label: "fb permalink", method: "GET", url: `${g}/${vid}?fields=permalink_url,status`, headers: { Authorization: auth } }, { fake: { permalink_url: "/reel/DRYRUN" } });
  const pl = info.json?.permalink_url;
  return { ok: true, post_id: String(fin.json.post_id || vid), url: pl ? (pl.startsWith("http") ? pl : `https://www.facebook.com${pl}`) : `https://www.facebook.com/reel/${vid}`, notes };
}

// ---------------- TikTok: manual outbox (default) or Buffer behind a flag ----------------
export const OUTBOX = path.join(POSTER_DIR, "tiktok-outbox");
export async function tiktokOutbox(m, p, media, { write }) {
  const dir = path.join(OUTBOX, m.reel_id);
  const plan = { dir: path.relative(ROOT, dir).replace(/\\/g, "/") || dir, files: ["video.mp4", "caption.txt", "README.txt"], aigc_toggle: "ON (Settings > AI-generated content)", made_for_kids: false, schedule_at: p.schedule_at };
  if (!write) return { ok: true, plan };
  await fsp.mkdir(dir, { recursive: true });
  const dst = path.join(dir, "video.mp4");
  let same = false;
  try { same = (await sha256File(dst)) === (await sha256File(media.abs)); } catch { /* not there */ }
  if (!same) await fsp.copyFile(media.abs, dst);
  await fsp.writeFile(path.join(dir, "caption.txt"), p.caption + "\n", "utf8");
  await fsp.writeFile(path.join(dir, "README.txt"), `Post ${m.reel_id} to TikTok by hand at ${p.schedule_at}.\n1. Upload video.mp4, paste caption.txt.\n2. Turn ON "AI-generated content". Audience: not made for kids.\n3. Then run: node build/distribution/mark-posted.mjs ${m.reel_id} tiktok <url>\n`, "utf8");
  return { ok: true, plan };
}
export async function tiktokBuffer(ctx, m, p, media, io) {
  // UNVERIFIED against live Buffer: written to Buffer's GraphQL createPost shape. Flag-gated (NAPTIME_ENABLE_TIKTOK_BUFFER=1).
  const e = need(ctx, ["BUFFER_API_KEY", "BUFFER_CHANNEL_ID", "BLOB_READ_WRITE_TOKEN"]);
  if (e) return { ok: false, error: e };
  let blobUrl = null, settled = false;
  try {
    const up = await blobPut(ctx, media, m.reel_id);
    if (!up.ok) return { ok: false, error: up.error };
    blobUrl = up.url;
    await io.beforeFinal?.();
    const q = `mutation($i: CreatePostInput!){ createPost(input:$i){ ... on PostActionSuccess { post { id } } ... on MutationError { message } } }`;
    const r = await ctx.http({
      label: "buffer createPost (UNVERIFIED shape)", method: "POST", url: "https://api.buffer.com",
      headers: { Authorization: `Bearer ${secret("BUFFER_API_KEY") || "<BUFFER_API_KEY>"}` },
      json: { query: q, variables: { i: { channelId: secret("BUFFER_CHANNEL_ID") || "<BUFFER_CHANNEL_ID>", text: p.caption, schedulingType: "automatic", mode: "customScheduled", dueAt: new Date(p.schedule_at).toISOString(), assets: { videos: [{ url: blobUrl }] } } } },
    }, { fake: { data: { createPost: { post: { id: "DRYRUN_BUFFER_ID" } } } } });
    settled = true;
    const id = r.json?.data?.createPost?.post?.id;
    if (!r.ok || !id) return { ok: false, ambiguous: unknownOutcome(r) || r.ok, error: `buffer failed: ${errText(r)} ${redact(r.json?.data?.createPost?.message || "")}` };
    return { ok: true, post_id: id, url: null, notes: ["Buffer cannot set TikTok AIGC toggle: confirm it in the TikTok app after publish"] };
  } finally {
    if (blobUrl) { const d = await blobDel(ctx, blobUrl); if (!d.ok) io.warn?.(`BLOB ORPHAN: ${blobUrl}`); }
  }
}

// ---------------- Upload-Post (route B: one scheduler for all four platforms) ----------------
// UNVERIFIED against the live API: no account, no network call has ever been made. Request shape written from the
// public docs as recorded in RESUME.md (one is_ai_generated flag -> TikTok is_aigc / YouTube containsSyntheticMedia).
// Every field name lives in this one function so a first-contact mismatch is a one-place fix. Ultron audits before live.
// One request per platform (platform[] = [name]) so ledger idempotency, caps, backoff and the PAUSE.<platform> switches
// stay per-platform. Timing stays with our poster (immediate upload when due): no server-side scheduling, so the ledger is truth.
export const UPLOADPOST_API = "https://api.upload-post.com/api/upload";
export async function uploadPost(ctx, m, p, media, io = {}) {
  const e = need(ctx, ["UPLOADPOST_API_KEY", "UPLOADPOST_USER"]);
  if (e) return { ok: false, error: e };
  const name = ctx.platform;
  if (!["youtube", "instagram", "facebook", "tiktok"].includes(name)) return { ok: false, error: `unknown platform ${name}` };
  const text = { youtube: p.description, instagram: p.caption, facebook: p.description, tiktok: p.caption }[name];
  let privacy = p.privacy || "public";
  if (secret("YT_PRIVATE_ONLY") === "1") privacy = "private";
  const fields = {
    user: secret("UPLOADPOST_USER") || "<UPLOADPOST_USER>",
    "platform[]": name,
    title: name === "youtube" ? p.title : text,
    description: text,
    is_ai_generated: "true", // the compliance flag; poster validation already refused anything unlabeled
    ...(name === "youtube" ? { privacyStatus: privacy, madeForKids: "false", containsSyntheticMedia: "true" } : {}),
    ...(name === "tiktok" ? { is_aigc: "true", made_for_kids: "false" } : {}),
    ...(name === "facebook" ? { facebook_page_id: secret("UPLOADPOST_FB_PAGE_ID") } : {}),
  };
  await io.beforeFinal?.(); // single-request upload: the whole request is the final step
  const r = await ctx.http({
    label: `upload-post upload (${name})`, method: "POST", url: UPLOADPOST_API,
    headers: { Authorization: `Apikey ${secret("UPLOADPOST_API_KEY") || "<UPLOADPOST_API_KEY>"}` },
    multipart: { fields, file: { field: "video", path: media.abs, filename: `${m.reel_id}.mp4`, type: "video/mp4", size: media.size } },
    timeoutMs: 600000,
  }, { fake: { success: true, results: { [name]: { success: true, url: `https://DRYRUN.example/${name}/${m.reel_id}`, id: "DRYRUN_ID" } } } });
  const res = r.json?.results?.[name];
  if (r.ok && r.json?.success !== false && res?.success !== false) {
    const notes = [];
    if (!res) notes.push("upload-post accepted the request but returned no per-platform result: verify on the platform");
    if (name === "instagram" && p.ai_label_manual_due) notes.push("IG AI-info label: confirm it is set (upload-post support unconfirmed)");
    if (name === "tiktok") notes.push("confirm the TikTok AIGC label in the app after publish");
    return { ok: true, post_id: String(res?.id ?? res?.video_id ?? res?.post_id ?? r.json?.request_id ?? "") || null, url: res?.url ?? res?.post_url ?? null, notes, creds: ctx.dry ? credStatus(["UPLOADPOST_API_KEY", "UPLOADPOST_USER"]) : undefined };
  }
  // Definite platform-level refusal (HTTP 4xx, or an explicit success:false) is safe to retry; anything else is unknown.
  const definite = r.status >= 400 && r.status < 500 || r.json?.success === false || res?.success === false;
  return { ok: false, ambiguous: !definite, error: `upload-post failed: ${errText(r)} ${redact(res?.error || res?.message || "")}`.trim() };
}
