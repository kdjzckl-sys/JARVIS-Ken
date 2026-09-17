/**
 * Unity Trendsetters — Officer Application, SHORT version (2026-09-17)
 *
 * Kenneth is taking President, so it is off the list. Five seats open.
 * Replaces the eight-question instrument with an interest form: who you are,
 * which seat you want, what else you would take, one line on why.
 *
 * Rebuilds the EXISTING form in place (same URL, same banner, same theme), so
 * the link already in state.md keeps working and the header image survives.
 * Item deletion does not touch form-level appearance settings.
 *
 * Run rebuildOfficerApplicationShort() ONCE. It is safe to re-run: it wipes and
 * rewrites the items rather than appending, which is exactly what makes it
 * different from buildOfficerApplication() below (that one is NOT idempotent).
 */

var SHORT_FORM_ID = '1xsqdBy1U-oRNpvg9_MiHoRq5VIBZNaejz4RrSFnh3zQ';
var SHORT_CLOSE = 'Sunday 27 September 2026, 11:59 PM';

var SHORT_SEATS = [
  ['Executive Vice President',
   'Runs the eboard meeting, owns the master calendar and every run-of-show.'],
  ['Secretary & Treasurer',
   'Minutes, roster, charter compliance and room bookings — plus the budget, invoicing and reimbursements.'],
  ['Director of Guest Relations & Membership',
   'Books the executives, and owns the student side: applications, check-in, follow-up.'],
  ['Director of Marketing & Media',
   'The feed, the flyer and the camera. Posts the calendar, shoots event day, turns assets around.'],
  ['Head of Communications',
   'Distribution off the feed: the group-chat push, the faculty asks, the email list.']
];

// shortSeatNames is declared BELOW the entry point on purpose: the Apps Script
// IDE defaults its Run selector to the first function declaration in the file.

function rebuildOfficerApplicationShort() {
  var form = FormApp.openById(SHORT_FORM_ID);

  // ---------- 1. wipe every existing item ----------
  var items = form.getItems();
  for (var i = items.length - 1; i >= 0; i--) {
    form.deleteItem(items[i]);
  }

  // ---------- 2. framing ----------
  form.setTitle('Unity Trendsetters — Eboard Interest (2026–27)')
    .setDescription(
      'President is filled. Five seats are open.\n\n' +
      'Tell us which one you want. Two minutes — we follow up to talk.\n' +
      'Applications close ' + SHORT_CLOSE + '.')
    .setCollectEmail(false)
    .setProgressBar(false)
    .setAllowResponseEdits(true)
    .setShowLinkToRespondAgain(false)
    .setConfirmationMessage(
      'Got it. We will reach out about next steps before ' + SHORT_CLOSE + '.');

  // ---------- 3. the seats, one line each ----------
  var sheet = SHORT_SEATS.map(function (s) {
    return s[0] + ' — ' + s[1];
  }).join('\n\n');

  form.addSectionHeaderItem()
    .setTitle('The five open seats')
    .setHelpText(sheet);

  // ---------- 4. the questions ----------
  form.addTextItem()
    .setTitle('Your name')
    .setRequired(true);

  var email = form.addTextItem()
    .setTitle('Seton Hall email')
    .setRequired(true);
  email.setValidation(
    FormApp.createTextValidation().requireTextIsEmail()
      .setHelpText('Enter a valid email address.').build());

  form.addListItem()
    .setTitle('Which seat are you interested in?')
    .setChoiceValues(shortSeatNames())
    .setRequired(true);

  form.addCheckboxItem()
    .setTitle('Any others you would take?')
    .setHelpText('Optional. Tick as many as apply.')
    .setChoiceValues(shortSeatNames())
    .setRequired(false);

  form.addParagraphTextItem()
    .setTitle('Why that seat?')
    .setHelpText('Optional, a sentence or two. Anything you have already done that fits.')
    .setRequired(false);

  // ---------- 5. a fresh response sheet for the new columns ----------
  // The old destination was built for the 15-column instrument; its Dashboard
  // and Shortlist formulas are all wrong now. Point at a clean sheet rather
  // than leave live formulas quietly reading the wrong columns.
  var ss = SpreadsheetApp.create('Unity Trendsetters — Eboard Interest — Responses');
  form.setDestination(FormApp.DestinationType.SPREADSHEET, ss.getId());
  SpreadsheetApp.flush();

  ss = SpreadsheetApp.openById(ss.getId());
  var sheets = ss.getSheets();
  var resp = null;
  for (var j = 0; j < sheets.length; j++) {
    if (sheets[j].getName().indexOf('Form Responses') === 0) { resp = sheets[j]; break; }
  }
  if (!resp) { resp = sheets[0]; }
  resp.setName('Responses');
  resp.setFrozenRows(1);

  // Columns: A Timestamp | B name | C email | D seat | E also open to | F why
  var d = ss.insertSheet('By seat', 0);
  var rows = [];
  rows.push(['UNITY TRENDSETTERS — EBOARD INTEREST', '', '']);
  rows.push(['Five seats. President is filled. Closes ' + SHORT_CLOSE, '', '']);
  rows.push(['Live — updates itself as responses land.', '', '']);
  rows.push(['', '', '']);
  rows.push(['Responses', '=COUNTA(Responses!$A$2:$A)', '']);
  var zeroRow = rows.length + 1;
  rows.push(['Seats with nobody interested', 'pending', '']);
  rows.push(['', '', '']);
  var headRow = rows.length + 1;
  rows.push(['SEAT', 'First choice', 'Also open to']);
  var firstSeatRow = rows.length + 1;
  SHORT_SEATS.forEach(function (s) {
    rows.push([s[0],
               '=COUNTIF(Responses!$D$2:$D,"' + s[0] + '")',
               '=COUNTIF(Responses!$E$2:$E,"*' + s[0] + '*")']);
  });
  var lastSeatRow = firstSeatRow + SHORT_SEATS.length - 1;
  rows[zeroRow - 1][1] = '=COUNTIF(B' + firstSeatRow + ':B' + lastSeatRow + ',0)';
  rows.push(['', '', '']);
  var whoRow = rows.length + 1;
  rows.push(['WHO APPLIED', '', '']);
  rows.push(['=IFERROR(FILTER({Responses!$B$2:$B,Responses!$C$2:$C,Responses!$D$2:$D,' +
             'Responses!$F$2:$F},Responses!$A$2:$A<>""),"No responses yet.")', '', '']);

  d.getRange(1, 1, rows.length, 3).setValues(rows);
  // the WHO APPLIED filter is four columns wide — keep its spill clear
  d.getRange(rows.length, 2, 1, 2).clearContent();

  d.getRange('A1').setFontSize(16).setFontWeight('bold');
  d.getRange('A2:A3').setFontColor('#666666');
  [headRow, whoRow].forEach(function (r) {
    d.getRange(r, 1, 1, 3).setFontWeight('bold').setBackground('#e8eef2');
  });
  d.getRange(5, 1, 2, 1).setFontWeight('bold');
  d.getRange(5, 2, 2, 1).setFontSize(13).setFontWeight('bold');
  d.getRange(zeroRow, 2).setFontColor('#b00020');
  d.getRange(firstSeatRow, 1, SHORT_SEATS.length, 1).setFontWeight('bold');
  d.setColumnWidth(1, 420);
  d.setColumnWidth(2, 120);
  d.setColumnWidth(3, 120);
  d.setFrozenRows(3);
  ss.setActiveSheet(d);

  var out =
    'FORM (unchanged URL):\n' + form.getPublishedUrl() + '\n\n' +
    'EDIT:\n' + form.getEditUrl() + '\n\n' +
    'NEW RESPONSES + BY SEAT:\n' + ss.getUrl() + '\n\n' +
    'items now: ' + form.getItems().length;

  Logger.log(out);
  try { SpreadsheetApp.getUi().alert(out); } catch (err) { /* editor run */ }
  return out;
}

function shortSeatNames() {
  return SHORT_SEATS.map(function (s) { return s[0]; });
}
