#!/usr/bin/env node
/**
 * WOW Brand — multi-tenant LEAD FULFILLER.  Runs OFF Vercel, on Kenneth's box.
 *
 *   node bin/wow-lead-fulfiller.js            # drain pending requests + auto-grow
 *   node bin/wow-lead-fulfiller.js --dry-run  # report only, write nothing
 *   node bin/wow-lead-fulfiller.js --no-growth
 *
 * What it does, using the SERVICE-ROLE key (bypasses RLS):
 *   1. Reads public.lead_requests where status = 'pending'.
 *   2. For each, allocates fresh leads the user doesn't already hold from the
 *      MASTER pool (public.wow_leads where user_id is null) and INSERTS private
 *      copies stamped with that user's user_id (work='new', note='').
 *   3. Marks the request 'fulfilled' (delivered>0) or 'failed' (master pool
 *      exhausted for that user — a signal to run the WOW nightly SOURCING chain
 *      to grow the master pool).
 *   4. Standing auto-growth: tops active users up to a floor of new leads.
 *
 * SECURITY / lethal-trifecta hygiene: this process NEVER ingests untrusted web
 * content. It only talks to Supabase + copies already-vetted master rows.
 * GROWING the master pool from the web is a SEPARATE process (wow-nightly.ps1,
 * a different scheduled task), so the service-role key never shares a process
 * with web-sourced text.
 *
 * Env (from areas/internships/wow-brand/.env.local — same file wow-nightly uses):
 *   SUPABASE_URL  (or NEXT_PUBLIC_SUPABASE_URL)
 *   SUPABASE_SERVICE_ROLE_KEY  (or SUPABASE_SERVICE_KEY)   <- server-only secret
 */
const fs = require("fs");
const path = require("path");

const REPO = path.resolve(__dirname, "..");
const ENV_FILE = path.join(
  REPO,
  "areas",
  "internships",
  "wow-brand",
  ".env.local"
);

const DRY = process.argv.includes("--dry-run");
const NO_GROWTH = process.argv.includes("--no-growth");

// Standing auto-growth: keep each active user's "new" bucket at/above this
// floor, topping up in batches this size (bounded to avoid runaway copies).
const GROWTH_FLOOR = 5;
const GROWTH_BATCH = 5;

const LEAD_COLS = [
  "rank",
  "business",
  "owner",
  "title",
  "phone",
  "email",
  "ig_handle",
  "ig_followers",
  "city",
  "region",
  "vertical",
  "hook",
  "confidence",
  "outreach_slug",
  "outreach_md",
  "source",
];

function loadEnv() {
  const out = {};
  if (fs.existsSync(ENV_FILE)) {
    for (const ln of fs.readFileSync(ENV_FILE, "utf8").split(/\r?\n/)) {
      const m = ln.match(/^\s*([A-Z0-9_]+)\s*=\s*(.*)\s*$/);
      if (m && !ln.trim().startsWith("#")) out[m[1]] = m[2].trim();
    }
  }
  return out;
}

let URL_, KEY_;
function api(pathAndQuery, init = {}) {
  return fetch(URL_ + "/rest/v1/" + pathAndQuery, {
    ...init,
    headers: {
      apikey: KEY_,
      authorization: "Bearer " + KEY_,
      "content-type": "application/json",
      ...(init.headers || {}),
    },
  });
}

async function getJSON(pathAndQuery) {
  const r = await api(pathAndQuery);
  if (!r.ok) throw new Error(`GET ${pathAndQuery} -> ${r.status} ${(await r.text()).slice(0, 200)}`);
  return r.json();
}

/** Copy master rows into a user's pool. Returns the number actually inserted. */
async function allocate(userId, masterRows, existingSlugs, want) {
  const picks = [];
  for (const m of masterRows) {
    if (picks.length >= want) break;
    if (existingSlugs.has(m.outreach_slug)) continue;
    picks.push(m);
  }
  if (picks.length === 0) return 0;
  if (DRY) return picks.length;

  const payload = picks.map((m) => {
    const row = { user_id: userId, status: "sourced", work: "new", note: "" };
    for (const c of LEAD_COLS) row[c] = m[c] ?? (c === "region" ? "NY" : null);
    return row;
  });
  const r = await api(
    "wow_leads?on_conflict=user_id,outreach_slug",
    {
      method: "POST",
      headers: { prefer: "resolution=ignore-duplicates,return=representation" },
      body: JSON.stringify(payload),
    }
  );
  if (!r.ok) throw new Error(`INSERT leads -> ${r.status} ${(await r.text()).slice(0, 200)}`);
  const inserted = await r.json();
  // track the newly-held slugs so a later growth pass in the same run won't re-pick
  for (const p of picks) existingSlugs.add(p.outreach_slug);
  return Array.isArray(inserted) ? inserted.length : picks.length;
}

async function patchRequest(id, status, delivered, detail) {
  if (DRY) return;
  const r = await api(`lead_requests?id=eq.${id}`, {
    method: "PATCH",
    headers: { prefer: "return=minimal" },
    body: JSON.stringify({
      status,
      delivered_count: delivered,
      detail: detail || null,
    }),
  });
  if (!r.ok) throw new Error(`PATCH request ${id} -> ${r.status} ${(await r.text()).slice(0, 200)}`);
}

async function existingSlugsFor(userId) {
  const rows = await getJSON(
    `wow_leads?user_id=eq.${userId}&select=outreach_slug`
  );
  return new Set(rows.map((r) => r.outreach_slug));
}

async function main() {
  const env = loadEnv();
  URL_ = (env.SUPABASE_URL || env.NEXT_PUBLIC_SUPABASE_URL || "").replace(/\/$/, "");
  KEY_ = env.SUPABASE_SERVICE_ROLE_KEY || env.SUPABASE_SERVICE_KEY || "";
  if (!URL_ || !KEY_) {
    console.error(
      "wow-lead-fulfiller: need SUPABASE_URL + SUPABASE_SERVICE_ROLE_KEY in " +
        ENV_FILE
    );
    process.exit(2);
  }
  console.log(`wow-lead-fulfiller: start${DRY ? " [dry-run]" : ""}`);

  // Master template pool (already-vetted; never web content in this process).
  const masterRows = await getJSON(
    `wow_leads?user_id=is.null&order=rank.asc&select=${LEAD_COLS.join(",")}`
  );
  console.log(`  master pool: ${masterRows.length} rows`);

  // 1. Drain pending requests -------------------------------------------------
  const pending = await getJSON(
    "lead_requests?status=eq.pending&order=created_at.asc&select=id,user_id,requested_count,criteria"
  );
  console.log(`  pending requests: ${pending.length}`);

  let filled = 0;
  for (const req of pending) {
    try {
      const existing = await existingSlugsFor(req.user_id);
      const delivered = await allocate(
        req.user_id,
        masterRows,
        existing,
        req.requested_count
      );
      if (delivered > 0) {
        await patchRequest(
          req.id,
          "fulfilled",
          delivered,
          delivered < req.requested_count
            ? `delivered ${delivered}/${req.requested_count} — master pool nearly exhausted; run wow-nightly to source more`
            : `delivered ${delivered}/${req.requested_count}`
        );
        filled++;
        console.log(`    req ${req.id.slice(0, 8)} user ${req.user_id.slice(0, 8)}: +${delivered}`);
      } else {
        await patchRequest(
          req.id,
          "failed",
          0,
          "master pool exhausted for this user — run the WOW nightly sourcing chain to grow it"
        );
        console.log(`    req ${req.id.slice(0, 8)}: FAILED (pool exhausted)`);
      }
    } catch (e) {
      console.error(`    req ${req.id.slice(0, 8)}: error ${e.message}`);
      try {
        await patchRequest(req.id, "failed", 0, `fulfiller error: ${e.message}`.slice(0, 400));
      } catch {}
    }
  }

  // 2. Standing auto-growth for active users ---------------------------------
  let grown = 0;
  if (!NO_GROWTH) {
    const userRows = await getJSON(
      "wow_leads?user_id=not.is.null&select=user_id,work,outreach_slug"
    );
    const byUser = new Map();
    for (const r of userRows) {
      let u = byUser.get(r.user_id);
      if (!u) {
        u = { newCount: 0, slugs: new Set() };
        byUser.set(r.user_id, u);
      }
      u.slugs.add(r.outreach_slug);
      if (r.work === "new") u.newCount++;
    }
    for (const [userId, u] of byUser) {
      if (u.newCount >= GROWTH_FLOOR) continue;
      try {
        const added = await allocate(userId, masterRows, u.slugs, GROWTH_BATCH);
        if (added > 0) {
          grown += added;
          console.log(`    grow user ${userId.slice(0, 8)}: +${added} (new was ${u.newCount})`);
        }
      } catch (e) {
        console.error(`    grow user ${userId.slice(0, 8)}: error ${e.message}`);
      }
    }
  }

  console.log(
    `wow-lead-fulfiller: done — ${filled} request(s) filled, ${grown} auto-grown${DRY ? " [dry-run, nothing written]" : ""}`
  );
}

main().catch((e) => {
  console.error("wow-lead-fulfiller:", e.message);
  process.exit(1);
});
