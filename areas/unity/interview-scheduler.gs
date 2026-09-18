/**
 * Unity Trendsetters — availability grid + .edu gate + invite sender (2026-09-18)
 *
 * SUPERSEDES the self-serve booking-page approach in interview-booking.gs.
 * Do not run both: two ways to get scheduled is how a student ends up with two
 * slots and you end up with neither.
 *
 * Why this is the better shape here, not just the one that was asked for:
 *   - A free Google appointment schedule CANNOT gate on .edu. Booker email
 *     verification and custom booking-form questions are both premium.
 *   - It cannot see your Seton Hall class schedule (Microsoft 365), so it would
 *     sell slots on top of classes. A grid you assign from cannot.
 *   - First-come-first-served hands the good slots to whoever refreshes fastest.
 *     You want to assign by seat, not by reflex.
 *
 * Run order:
 *   1. addAvailabilityAndEduGate()   — patch the form. Idempotent. Run once.
 *   2. (applications come in; you type a slot per row in the Responses sheet)
 *   3. previewInterviewInvites()     — DRY RUN. Sends nothing. Run this first.
 *   4. sendInterviewInvites()        — actually sends the calendar invites.
 *
 * DO NOT re-run rebuildOfficerApplicationShort() after step 1. It wipes every
 * item, which deletes the grid and drops the .edu validation back to plain
 * "is an email".
 *
 * The Apps Script IDE points its Run selector at the FIRST function declaration
 * on page load, and that dropdown cannot be opened by automation. Order below is
 * run order on purpose, and the first entry is the harmless idempotent one. Do
 * not tidy the helpers above it.
 */

var SCHED_FORM_ID = '1xsqdBy1U-oRNpvg9_MiHoRq5VIBZNaejz4RrSFnh3zQ';

// Interview window (rev 2, 2026-09-18): TWO days only, hourly 8AM-8PM.
//
// AXES ARE FLIPPED from rev 1. GRID_BLOCKS are the grid's ROWS and GRID_DAYS are
// its COLUMNS, because 12 hourly columns is a horizontal-scroll mess on a phone
// and that is where these get filled. Consequence for anything reading the
// Responses sheet: the headers are now "<T_GRID> [8-9 AM]", one per HOUR, and the
// cell lists the DAYS ticked. availabilityWarning_() below was rewritten to match;
// if you flip the axes back you must flip it too.
//
// rev 3 (2026-09-18): 11 AM-12 PM and 2-3 PM removed, so the blocks SKIP hours 11
// and 14 and are no longer contiguous. GRID_BLOCK_HOURS is the start hour of each
// block on a 24-hour clock and must stay index-aligned with GRID_BLOCKS -- that
// pairing is what lets blockForHour_() look a label up instead of computing it.
// The rev-2 arithmetic (GRID_BLOCKS[hour - 8]) was correct then and would now
// return the WRONG label for every afternoon hour without raising anything.
var GRID_DAYS   = ['Mon Sep 28', 'Wed Sep 30'];
var GRID_BLOCKS = ['8-9 AM', '9-10 AM', '10-11 AM',
                   '12-1 PM', '1-2 PM',
                   '3-4 PM', '4-5 PM', '5-6 PM', '6-7 PM', '7-8 PM'];
var GRID_BLOCK_HOURS = [8, 9, 10, 12, 13, 15, 16, 17, 18, 19];

var INTERVIEW_MINUTES  = 20;
var INTERVIEW_LOCATION = '';   // campus room, or leave '' and add Meet by hand
var ORGANIZER_SIGNOFF  = 'Kenneth\nUnity Trendsetters';

// Item titles written by rebuildOfficerApplicationShort(). Rename a question in
// the Forms UI and you must rename it here too, or the lookups go silent.
var T_NAME  = 'Your name';
var T_EMAIL = 'Seton Hall email';
var T_SEAT  = 'Which seat are you interested in?';
var T_GRID  = 'When are you free that week?';

// Helper columns this script appends to the Responses sheet and finds BY HEADER,
// never by index — the grid shifts column positions and index math would rot.
var C_SLOT = 'Interview slot';
var C_SENT = 'Invite sent';

/* ------------------------------------------------------------------ *
 * 1. Patch the form: .edu gate + availability grid + helper columns
 * ------------------------------------------------------------------ */
function addAvailabilityAndEduGate() {
  var form = FormApp.openById(SCHED_FORM_ID);
  var notes = [];

  // ---- the .edu gate -------------------------------------------------
  // requireTextIsEmail() accepts gmail.com. This does not. Anchored ^...$
  // because Forms pattern matching is otherwise a "contains" test, and an
  // unanchored .edu would pass "me@gmail.com.edu.attacker.net".
  var emailItem = findItemByTitle_(form, T_EMAIL);
  if (!emailItem) {
    throw new Error('No item titled "' + T_EMAIL + '". Was the form rebuilt ' +
                    'or renamed? Fix T_EMAIL at the top of this file.');
  }
  emailItem.asTextItem().setValidation(
    FormApp.createTextValidation()
      .requireTextMatchesPattern('^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\\.edu$')
      .setHelpText('Use your school email — it has to end in .edu.')
      .build());
  emailItem.asTextItem()
    .setTitle(T_EMAIL)
    .setHelpText('Your .edu address. This is where the interview invite goes, ' +
                 'so get it right.');
  notes.push('.edu validation applied to "' + T_EMAIL + '"');

  // ---- the availability grid ----------------------------------------
  // Rows are DAYS and columns are TIME BLOCKS, not the other way round. On a
  // Forms checkbox grid, setRequired(true) means "every ROW needs a tick" — with
  // time blocks as rows that would demand a student be free all twelve hours, so
  // this stays OPTIONAL. Rows are hours and columns are the two days; see the
  // GRID_DAYS/GRID_BLOCKS comment for why that way round.
  var grid = findItemByTitle_(form, T_GRID);
  if (!grid) {
    grid = form.addCheckboxGridItem();
    notes.push('availability grid ADDED');
  } else {
    grid = grid.asCheckboxGridItem();
    notes.push('availability grid updated in place');
  }
  grid.setTitle(T_GRID)
    .setHelpText('Interviews are Monday the 28th and Wednesday the 30th. Tick ' +
                 'every hour that works — a blank row means you cannot do that ' +
                 'hour either day. The more you tick, the sooner you get a slot.')
    .setRows(GRID_BLOCKS)
    .setColumns(GRID_DAYS)
    .setRequired(false);

  // ---- helper columns on the Responses sheet -------------------------
  var dest = form.getDestinationId();
  if (dest) {
    var resp = responsesSheet_(SpreadsheetApp.openById(dest));
    if (resp) {
      ensureHeader_(resp, C_SLOT);
      ensureHeader_(resp, C_SENT);
      notes.push('helper columns "' + C_SLOT + '" + "' + C_SENT + '" present');
    }
  }

  var existing = form.getResponses().length;
  if (existing > 0) {
    notes.push('WARNING: ' + existing + ' response(s) already exist. They have ' +
               'no availability on record — you will have to ask those people ' +
               'directly.');
  }

  var out = notes.join('\n') + '\n\nFORM: ' + form.getPublishedUrl();
  Logger.log(out);
  try { SpreadsheetApp.getUi().alert(out); } catch (err) { /* editor run */ }
  return out;
}

/* ------------------------------------------------------------------ *
 * 2. DRY RUN. Sends nothing. Run this before every send.
 * ------------------------------------------------------------------ */
function previewInterviewInvites() {
  return runInvites_(false);
}

/* ------------------------------------------------------------------ *
 * 3. The real send.
 * ------------------------------------------------------------------ */
function sendInterviewInvites() {
  return runInvites_(true);
}

function runInvites_(reallySend) {
  var form = FormApp.openById(SCHED_FORM_ID);
  var dest = form.getDestinationId();
  if (!dest) { throw new Error('Form has no destination spreadsheet.'); }

  var ss    = SpreadsheetApp.openById(dest);
  var sheet = responsesSheet_(ss);
  if (!sheet) { throw new Error('No Responses sheet found.'); }

  var data = sheet.getDataRange().getValues();
  if (data.length < 2) { return 'No responses yet.'; }

  var head    = data[0].map(function (h) { return String(h).trim(); });
  var iSlot   = head.indexOf(C_SLOT);
  var iSent   = head.indexOf(C_SENT);
  var iName   = headIndexStartsWith_(head, T_NAME);
  var iEmail  = headIndexStartsWith_(head, T_EMAIL);
  var iSeat   = headIndexStartsWith_(head, T_SEAT);
  if (iSlot < 0 || iSent < 0) {
    throw new Error('Missing helper columns. Run addAvailabilityAndEduGate() first.');
  }

  var cal   = CalendarApp.getDefaultCalendar();
  var queued = [], skipped = [], problems = [];
  var seen   = {};   // slot key -> name, for double-booking detection

  for (var r = 1; r < data.length; r++) {
    var row   = data[r];
    var raw   = row[iSlot];
    var sent  = String(row[iSent] || '').trim();
    var name  = iName  >= 0 ? String(row[iName]  || '').trim() : '';
    var email = iEmail >= 0 ? String(row[iEmail] || '').trim() : '';
    var seat  = iSeat  >= 0 ? String(row[iSeat]  || '').trim() : 'the board';

    if (!raw && raw !== 0)  { continue; }                       // not scheduled yet
    if (sent)               { skipped.push(name + ' — already sent ' + sent); continue; }
    if (!email)             { problems.push('row ' + (r + 1) + ': no email'); continue; }
    if (!/\.edu$/i.test(email)) {
      problems.push('row ' + (r + 1) + ': ' + email + ' is not a .edu — this ' +
                    'predates the gate, confirm the address by hand');
    }

    var start;
    try { start = parseSlot_(raw); }
    catch (err) {
      problems.push('row ' + (r + 1) + ' (' + name + '): ' + err.message);
      continue;
    }

    var key = start.getTime();
    if (seen[key]) {
      problems.push('DOUBLE BOOKED ' + fmt_(start) + ' — ' + seen[key] +
                    ' and ' + name);
    }
    seen[key] = name;

    // Did they actually say they were free then? Cheap check, catches the
    // typo that books someone into a block they crossed out.
    var claim = availabilityWarning_(head, row, start);
    if (claim) { problems.push('row ' + (r + 1) + ' (' + name + '): ' + claim); }

    queued.push({ row: r + 1, name: name, email: email, seat: seat, start: start });
  }

  var lines = [];
  lines.push(reallySend ? '=== SENDING ===' : '=== DRY RUN — nothing sent ===');
  lines.push('');

  if (problems.length) {
    lines.push('PROBLEMS (' + problems.length + '):');
    problems.forEach(function (p) { lines.push('  ! ' + p); });
    lines.push('');
  }

  lines.push('WOULD SEND (' + queued.length + '):');
  queued.forEach(function (q) {
    lines.push('  ' + fmt_(q.start) + '  ' + (q.name || '(no name)') +
               '  <' + q.email + '>  ' + q.seat);
  });

  if (skipped.length) {
    lines.push('');
    lines.push('ALREADY SENT (' + skipped.length + ', untouched):');
    skipped.forEach(function (s) { lines.push('  - ' + s); });
  }

  if (reallySend) {
    if (problems.length) {
      throw new Error('Refusing to send with ' + problems.length +
                      ' unresolved problem(s). Fix them, re-run ' +
                      'previewInterviewInvites(), then send.\n\n' +
                      problems.join('\n'));
    }
    var stamp = Utilities.formatDate(new Date(), 'America/New_York', 'yyyy-MM-dd HH:mm');
    queued.forEach(function (q) {
      var end = new Date(q.start.getTime() + INTERVIEW_MINUTES * 60000);
      var ev  = cal.createEvent(
        'Unity Trendsetters — eboard interview: ' + (q.name || q.email),
        q.start, end,
        {
          guests: q.email,
          sendInvites: true,
          location: INTERVIEW_LOCATION,
          description:
            (q.name ? q.name.split(' ')[0] + ',\n\n' : '') +
            'This is your ' + INTERVIEW_MINUTES + '-minute conversation about ' +
            q.seat + '.\n\n' +
            'Come with one thing you would actually do in the seat in the ' +
            'first month. That is the whole interview.\n\n' +
            'If this time stopped working, reply to this invite — do not ' +
            'just decline it.\n\n' + ORGANIZER_SIGNOFF
        });
      ev.addEmailReminder(60 * 24);   // free, and the booking page could not do this
      ev.addPopupReminder(30);
      sheet.getRange(q.row, iSent + 1).setValue(stamp);
    });
    SpreadsheetApp.flush();
    lines.push('');
    lines.push('Sent ' + queued.length + ' invite(s). "' + C_SENT + '" stamped ' +
               stamp + ' — re-running will not double-send.');
  } else {
    lines.push('');
    lines.push('Nothing was sent. Run sendInterviewInvites() when this reads right.');
  }

  var out = lines.join('\n');
  Logger.log(out);
  try { SpreadsheetApp.getUi().alert(out); } catch (err) { /* editor run */ }
  return out;
}

/* ------------------------------------------------------------------ *
 * helpers
 * ------------------------------------------------------------------ */

/**
 * Accepts a real Sheets date cell, or the string form 'YYYY-MM-DD HH:MM' in
 * 24-hour time. Deliberately strict: '9/30 7pm' is ambiguous about the year and
 * about AM/PM, and an invite is not the place to find out you guessed wrong.
 */
function parseSlot_(raw) {
  if (Object.prototype.toString.call(raw) === '[object Date]') {
    if (isNaN(raw.getTime())) { throw new Error('unreadable date cell'); }
    return raw;
  }
  var s = String(raw).trim();
  var m = s.match(/^(\d{4})-(\d{2})-(\d{2})[ T](\d{1,2}):(\d{2})$/);
  if (!m) {
    throw new Error('slot "' + s + '" is not YYYY-MM-DD HH:MM (24h), e.g. ' +
                    '2026-09-30 19:00');
  }
  var d = new Date(+m[1], +m[2] - 1, +m[3], +m[4], +m[5], 0, 0);
  if (isNaN(d.getTime())) { throw new Error('slot "' + s + '" is not a real date'); }
  return d;
}

/**
 * Compares the assigned slot against what the student ticked in the grid.
 * Returns a warning string, or '' when it is consistent (or uncheckable).
 * The grid lands in the sheet as one column per ROW, headed
 * "When are you free that week? [Tue Sep 29]".
 */
// REWRITTEN for the rev-2 axes (2026-09-18). The sheet now has one column PER HOUR
// ("<T_GRID> [8-9 AM]") whose cell lists the DAYS ticked — the exact transpose of
// what this used to read. The old version looked up a column by day and matched a
// block inside the cell; reading the new sheet that way finds no column at all and
// returns '' for every row, i.e. it would have failed SILENTLY and passed every
// double-booked or unavailable student straight through the preview.
function availabilityWarning_(head, row, start) {
  var wantDay = Utilities.formatDate(start, 'America/New_York', 'EEE MMM d')
                  .replace(/ 0(\d)$/, ' $1');
  var block   = blockForHour_(start.getHours());
  if (!block) { return 'starts at ' + start.getHours() + ':00, which is not one of the ' +
                       'blocks offered (' + GRID_BLOCKS.join(', ') + ')'; }

  var col = -1;
  for (var i = 0; i < head.length; i++) {
    if (head[i].indexOf(T_GRID) === 0 && head[i].indexOf('[' + block + ']') > -1) {
      col = i; break;
    }
  }
  if (col < 0) { return ''; }               // hour outside the grid; caller's call
  var ticked = String(row[col] || '').trim();
  if (!ticked) { return 'said they are NOT free ' + block + ' on either day'; }
  if (ticked.indexOf(wantDay) === -1) {
    return 'is free ' + block + ' but not on ' + wantDay +
           ' (they ticked: ' + ticked + ')';
  }
  return '';
}

// Hour -> grid row label, by LOOKUP not arithmetic. The offered hours have gaps in
// them (11 AM and 2 PM were pulled), so (hour - 8) indexes the wrong label rather
// than failing. Returns '' for an hour that is not offered at all, which the caller
// reports rather than swallows.
function blockForHour_(hour) {
  for (var i = 0; i < GRID_BLOCK_HOURS.length; i++) {
    if (GRID_BLOCK_HOURS[i] === hour) { return GRID_BLOCKS[i]; }
  }
  return '';
}

function findItemByTitle_(form, title) {
  var items = form.getItems();
  for (var i = 0; i < items.length; i++) {
    if (items[i].getTitle() === title) { return items[i]; }
  }
  return null;
}

function responsesSheet_(ss) {
  var sheets = ss.getSheets();
  for (var i = 0; i < sheets.length; i++) {
    var n = sheets[i].getName();
    if (n === 'Responses' || n.indexOf('Form Responses') === 0) { return sheets[i]; }
  }
  return null;
}

function ensureHeader_(sheet, title) {
  var lastCol = Math.max(sheet.getLastColumn(), 1);
  var head = sheet.getRange(1, 1, 1, lastCol).getValues()[0]
               .map(function (h) { return String(h).trim(); });
  if (head.indexOf(title) > -1) { return; }
  sheet.getRange(1, lastCol + 1)
    .setValue(title)
    .setFontWeight('bold')
    .setBackground('#e8eef2');
  sheet.setColumnWidth(lastCol + 1, 150);
}

function headIndexStartsWith_(head, prefix) {
  for (var i = 0; i < head.length; i++) {
    if (head[i].indexOf(prefix) === 0) { return i; }
  }
  return -1;
}

function fmt_(d) {
  return Utilities.formatDate(d, 'America/New_York', 'EEE MMM d, h:mm a');
}
