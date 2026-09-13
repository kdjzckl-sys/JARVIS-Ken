/**
 * JARVIS Recruiting Sheet — the write endpoint.
 *
 * Paste this into the Apps Script editor bound to the spreadsheet
 * (Extensions -> Apps Script), set a SYNC_TOKEN script property, and deploy it
 * as a Web App. `bin/sheets/sync.mjs` POSTs to the deployment URL.
 *
 * ## Why an Apps Script and not the Sheets API
 *
 * The Sheets API needs a Google Cloud OAuth client. There isn't one on this box
 * (`GOOGLE_CLIENT_ID` is unset, and the connector notes record the Google trio
 * as blocked on Cloud), so that path starts with a console project and ends
 * with a refresh token that can be revoked out from under a scheduled task.
 * That is the failure mode that killed the hosted Vercel MCP: an auth scope
 * that could not survive headless, discovered only when the cron went quiet.
 *
 * An Apps Script bound to the sheet runs as its owner, needs no Cloud project,
 * and holds no token that expires. Setup is one paste and one deploy.
 *
 * ## The merge contract, which is the part that matters
 *
 * Each payload tab declares `headers` and `rows`, and column A is a stable
 * `key`. This script rewrites ONLY the projected columns and restores whatever
 * Kenneth typed to the right of them, matched BY KEY rather than by row number.
 *
 * That is deliberate. Rows reorder constantly — the action queue re-sorts every
 * time a deadline passes, and people move up and down as they come due. A
 * clear-and-rewrite would silently shift a "sent 09-12" note from the person it
 * was about onto whoever landed on that row next. Notes attached to the wrong
 * person are worse than no notes, because they still read as true.
 *
 * A row whose key disappears from the source keeps its notes in `_Archive` for
 * exactly this reason: markdown is the source of truth for who exists, but it
 * is not the source of truth for what Kenneth wrote in his own sheet.
 */

/** Tab holding notes whose key no longer appears in the source markdown. */
var ARCHIVE_TAB = "_Archive";

function doPost(e) {
  try {
    var body = JSON.parse(e.postData.contents);
    var expected = PropertiesService.getScriptProperties().getProperty("SYNC_TOKEN");
    if (!expected) return json({ ok: false, error: "SYNC_TOKEN script property is not set" });
    if (body.token !== expected) return json({ ok: false, error: "bad token" });

    var ss = SpreadsheetApp.getActiveSpreadsheet();
    var results = [];
    var tabs = body.tabs || [];
    for (var i = 0; i < tabs.length; i++) {
      results.push(writeTab(ss, tabs[i]));
    }
    return json({ ok: true, spreadsheet: ss.getName(), url: ss.getUrl(), tabs: results });
  } catch (err) {
    return json({ ok: false, error: String(err && err.stack ? err.stack : err) });
  }
}

/**
 * A GET is a health check, so the deployment can be verified without writing.
 *
 * It says NOTHING about the sheet unless the caller proves it holds the token.
 * The Web App has to be deployed "Anyone" for a script to POST to it, so the
 * URL is the one thing that can leak — and an unauthenticated reply naming the
 * spreadsheet and listing tabs like "People" and "Messages" would tell a finder
 * exactly what they had found. Confirming the endpoint is alive costs nothing;
 * confirming what it is attached to should cost the token.
 */
function doGet(e) {
  var expected = PropertiesService.getScriptProperties().getProperty("SYNC_TOKEN");
  var supplied = e && e.parameter ? e.parameter.token : "";
  var base = { ok: true, endpoint: "jarvis-recruiting-sheet", tokenConfigured: Boolean(expected) };
  if (!expected || supplied !== expected) return json(base);

  var ss = SpreadsheetApp.getActiveSpreadsheet();
  base.spreadsheet = ss.getName();
  base.url = ss.getUrl();
  base.tabs = ss.getSheets().map(function (s) { return s.getName(); });
  return json(base);
}

function json(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj)).setMimeType(
    ContentService.MimeType.JSON,
  );
}

/**
 * Rewrite one tab, preserving user columns by key.
 *
 * @param {Spreadsheet} ss
 * @param {{name: string, headers: string[], rows: Array<Array<*>>}} tab
 */
function writeTab(ss, tab) {
  var name = String(tab.name || "").slice(0, 90);
  if (!name) return { tab: "(unnamed)", ok: false, error: "missing name" };

  var headers = tab.headers || [];
  var rows = tab.rows || [];
  var width = headers.length;
  var sheet = ss.getSheetByName(name);
  var carried = {};
  var userHeaders = [];

  if (sheet) {
    var lastCol = sheet.getLastColumn();
    var lastRow = sheet.getLastRow();
    // Anything to the right of the projected width is Kenneth's, not ours.
    if (lastCol > width && lastRow > 0) {
      var extraWidth = lastCol - width;
      var existing = sheet.getRange(1, 1, lastRow, lastCol).getValues();
      userHeaders = existing[0].slice(width);
      for (var r = 1; r < existing.length; r++) {
        var key = String(existing[r][0] || "");
        if (!key) continue;
        var tail = existing[r].slice(width, width + extraWidth);
        // Only carry a row that actually holds something.
        for (var c = 0; c < tail.length; c++) {
          if (tail[c] !== "" && tail[c] !== null) { carried[key] = tail; break; }
        }
      }
    }
    sheet.clear();
  } else {
    sheet = ss.insertSheet(name);
  }

  var seen = {};
  var out = [headers.concat(userHeaders)];
  for (var i = 0; i < rows.length; i++) {
    var row = rows[i].slice(0, width);
    while (row.length < width) row.push("");
    var k = String(row[0] || "");
    if (k) seen[k] = true;
    out.push(row.concat(carried[k] || []));
  }

  var totalWidth = headers.length + userHeaders.length;
  for (var j = 0; j < out.length; j++) {
    while (out[j].length < totalWidth) out[j].push("");
  }

  if (out.length && totalWidth) {
    sheet.getRange(1, 1, out.length, totalWidth).setValues(out);
    var header = sheet.getRange(1, 1, 1, totalWidth);
    header.setFontWeight("bold").setBackground("#1f2937").setFontColor("#ffffff");
    sheet.setFrozenRows(1);
    if (sheet.getMaxColumns() >= 1) sheet.setColumnWidth(1, 40);
    sheet.getRange(1, 1, out.length, totalWidth).setVerticalAlignment("top");
  }

  var orphans = archiveOrphans(ss, name, carried, seen, userHeaders);
  return { tab: name, ok: true, rows: rows.length, carried: countKeys(carried), orphaned: orphans };
}

/**
 * Park notes whose key vanished from the source.
 *
 * A contact retired from the CRM, or a role file renamed, should not silently
 * take Kenneth's notes with it. They land in `_Archive` with the tab they came
 * from and the date, and nothing is ever deleted.
 */
function archiveOrphans(ss, tabName, carried, seen, userHeaders) {
  var lost = [];
  for (var key in carried) {
    if (!seen[key]) lost.push([new Date(), tabName, key].concat(carried[key]));
  }
  if (!lost.length) return 0;
  var arch = ss.getSheetByName(ARCHIVE_TAB);
  if (!arch) {
    arch = ss.insertSheet(ARCHIVE_TAB);
    arch.appendRow(["archived_at", "tab", "key", "your notes ->"]);
    arch.getRange(1, 1, 1, 4).setFontWeight("bold").setBackground("#7f1d1d").setFontColor("#ffffff");
    arch.setFrozenRows(1);
  }
  var start = arch.getLastRow() + 1;
  var w = 3 + Math.max.apply(null, lost.map(function (r) { return r.length - 3; }));
  for (var i = 0; i < lost.length; i++) {
    while (lost[i].length < w) lost[i].push("");
  }
  arch.getRange(start, 1, lost.length, w).setValues(lost);
  return lost.length;
}

function countKeys(o) {
  var n = 0;
  for (var k in o) n++;
  return n;
}
