/**
 * Unity Trendsetters — Officer Application (2026–27 board)
 *
 * Six seats. Combined per Kenneth 2026-09-17:
 *   Secretary + Treasurer            -> Secretary & Treasurer
 *   Guest Relations + Membership     -> Director of Guest Relations & Membership
 *   Marketing + Media                -> Director of Marketing & Media
 *   NEW                              -> Head of Communications
 *
 * Question set is §3 of Unity-Trendsetters-Package.pdf, unchanged in intent:
 * eight questions, none of which ask an applicant to describe themselves.
 *
 * Run buildOfficerApplication() ONCE. It creates:
 *   1. The Google Form (role sheet embedded, 8 questions, required acknowledgment)
 *   2. A linked Google Sheet ("Responses" tab)
 *   3. A "Dashboard" tab — seat demand, hours, class year, live
 *   4. A "Shortlist" tab — one row per applicant with blank manual scoring columns
 *
 * Output: form + sheet URLs are logged and shown in a dialog. Save all four.
 */

// ---- SET THESE TWO BEFORE RUNNING ----------------------------------------
var OA_CLOSE_DATE = 'Sunday 27 September 2026, 11:59 PM';
var OA_CONTACT    = 'kenneth.lionel73@gmail.com';
// --------------------------------------------------------------------------

var OA_SEATS = [
  {
    name: 'President',
    owns: 'The relationship with Unity national and with the University. Sets the calendar; does not execute it.',
    metric: 'Events chartered and approved; the national relationship intact',
    hrs: '6–8',
    who: 'Someone comfortable being the counterparty to adults who outrank them'
  },
  {
    name: 'Executive Vice President',
    owns: 'Internal execution. Runs the eboard meeting, owns the master calendar and every run-of-show.',
    metric: 'Every event has a written run-of-show 7 days out',
    hrs: '6–8',
    who: 'An operator. The person whose group projects somehow finish'
  },
  {
    name: 'Secretary & Treasurer',
    owns: 'Records and money. Minutes, roster, charter compliance, room bookings, SGA paperwork — and the SGA budget request, sponsorship invoicing, reimbursements and vendors.',
    metric: 'Charter in good standing and roster current; budget submitted on time, zero unreimbursed members',
    hrs: '3–5',
    who: 'Someone precise, who answers email and will chase a $40 receipt for three weeks'
  },
  {
    name: 'Director of Guest Relations & Membership',
    owns: 'Both sides of the room. Outbound: sources, pitches, confirms and briefs every executive guest. Inbound: applications, the seat count, check-in, no-show chasing, the follow-up list.',
    metric: 'Confirmed guests 14 days out · check-ins ÷ tickets issued',
    hrs: '7–9',
    who: 'The strongest person available. This seat decides whether events happen at all — and it is also the person who texts 30 students individually the night before'
  },
  {
    name: 'Director of Marketing & Media',
    owns: 'The feed, the flyer and the camera. The posting calendar across Instagram and LinkedIn; photo and video on event day, edited assets within 24 hours.',
    metric: 'Reach and saves against the ~2% higher-ed engagement benchmark · recap assets delivered by 9 a.m. the next morning',
    hrs: '5–7',
    who: 'A writer with taste who can also shoot, plus the whole of every event day. On event day these two jobs happen at the same time — tell us in Q8 how you intend to handle that'
  },
  {
    name: 'Head of Communications',
    owns: 'Distribution off-feed. The group-chat push, the faculty asks, the member email list, SGA and Unity national correspondence, and every reply to an inbound question.',
    metric: 'Every event’s distribution push executed in full — assigned group chats and faculty emails sent — 5 days out',
    hrs: '4–5',
    who: 'Someone who writes like a person, not a flyer, and who actually sends the message'
  }
];

// NOTE ON FUNCTION ORDER: buildOfficerApplication is declared FIRST on purpose.
// The Apps Script IDE defaults its Run selector to the first function declaration
// in the file, and the helpers below are not things you ever want to run by hand.
// Hoisting makes the order irrelevant to JavaScript; it is only about that menu.

function buildOfficerApplication() {
  var TITLE = 'Unity Trendsetters — Officer Application (2026–27)';

  // ---------- 1. FORM ----------
  var form = FormApp.create(TITLE)
    .setTitle(TITLE)
    .setDescription(
      'Six seats on the board that runs the next Journey.\n\n' +
      'Every seat owns exactly one thing and is measured on exactly one number. ' +
      'There are no general-membership titles on this board.\n\n' +
      'Eight questions, about ten minutes. Applications close ' + OA_CLOSE_DATE + '.\n' +
      'Questions: ' + OA_CONTACT)
    .setCollectEmail(false)          // Q1b collects it — no Google login required to submit
    .setLimitOneResponsePerUser(false)
    .setProgressBar(true)
    .setAllowResponseEdits(true)
    .setShowLinkToRespondAgain(false)
    .setConfirmationMessage(
      'In. Applications close ' + OA_CLOSE_DATE + '.\n\n' +
      'Guest Relations & Membership and Marketing & Media are interviewed in person — ' +
      'twenty minutes, the week after close. Everyone else hears back by email.');

  // ---------- THE ROLE SHEET, EMBEDDED ----------
  // §9 of the package leaves "where the role sheet lives" open. Until there is a
  // public page, the form carries it — nobody should have to leave to read it.
  form.addSectionHeaderItem()
    .setTitle('The six seats')
    .setHelpText(
      'Read this before Q3. Hours are honest estimates built from the event cadence, ' +
      'not from logged time — they will be revised at the end of the fall.');

  OA_SEATS.forEach(function (s) {
    form.addSectionHeaderItem()
      .setTitle(s.name + '  ·  ' + s.hrs + ' hrs/wk')
      .setHelpText(
        'OWNS — ' + s.owns + '\n' +
        'MEASURED BY — ' + s.metric + '\n' +
        'WHO THIS IS FOR — ' + s.who);
  });

  form.addSectionHeaderItem()
    .setTitle('Opening in spring')
    .setHelpText(
      'Director of Alumni Relations · Director of Corporate Partnerships · ' +
      'Director of Programming · Chapter Development Lead.\n' +
      'These open once there is a second event’s worth of guests to keep warm and ' +
      'attendance data to sell against. If one of those is the seat you want, apply now ' +
      'for the closest fit and say so in Q8.');

  // ---------- Q1 — roster ----------
  form.addSectionHeaderItem().setTitle('1. Who you are');

  form.addTextItem()
    .setTitle('Q1. Full name')
    .setRequired(true);

  var emailItem = form.addTextItem()
    .setTitle('Q1b. Seton Hall email')
    .setHelpText('Use your @student.shu.edu address.');
  emailItem.setValidation(
    FormApp.createTextValidation().requireTextIsEmail()
      .setHelpText('Enter a valid email address.').build());
  emailItem.setRequired(true);

  form.addMultipleChoiceItem()
    .setTitle('Q1c. Class year')
    .setChoiceValues(['2027', '2028', '2029', '2030', 'Graduate student'])
    .setRequired(true);

  form.addTextItem()
    .setTitle('Q1d. Major')
    .setRequired(true);

  // ---------- Q2 — seat ----------
  form.addSectionHeaderItem()
    .setTitle('2. The seat')
    .setHelpText('A second choice is worth giving. Most strong applicants are placeable somewhere.');

  form.addListItem()
    .setTitle('Q2. Which seat are you applying for?')
    .setChoiceValues(oaSeatNames())
    .setRequired(true);

  form.addListItem()
    .setTitle('Q2b. Second choice, if any')
    .setChoiceValues(oaSeatNames().concat(['No second choice — this seat or nothing']))
    .setRequired(true);

  // ---------- Q3–Q8 ----------
  form.addSectionHeaderItem().setTitle('3. Eight questions');

  form.addParagraphTextItem()
    .setTitle('Q3. What does that seat own, in your own words?')
    .setHelpText('Two sentences. Your first choice, not both.')
    .setRequired(true);

  form.addParagraphTextItem()
    .setTitle('Q4. Tell us about a time you got someone who owed you nothing to say yes.')
    .setHelpText('What you wanted, who they were, what you actually said, and what happened.')
    .setRequired(true);

  form.addParagraphTextItem()
    .setTitle('Q5. What is the last thing you finished and shipped?')
    .setHelpText('A project, an event, a post, a job. Finished — not started, not planned.')
    .setRequired(true);

  form.addTextItem()
    .setTitle('Q5b. Link it, if it exists.')
    .setHelpText('Optional. A URL beats a description.')
    .setRequired(false);

  form.addMultipleChoiceItem()
    .setTitle('Q6. Realistically, how many hours a week can you give this between now and December?')
    .setHelpText('Answer honestly. An honest 2–4 beats an aspirational 8, and we are asking before you commit rather than after you miss.')
    .setChoiceValues(['Under 2', '2–4', '4–6', '6–8', '8+'])
    .setRequired(true);

  form.addParagraphTextItem()
    .setTitle('Q7. What else are you carrying this semester?')
    .setHelpText('Other orgs, a job, an internship, athletics, a heavy credit load. Not disqualifying — it decides which seat you get.')
    .setRequired(true);

  form.addParagraphTextItem()
    .setTitle('Q8. If you get this seat, what is the first thing you do in week one?')
    .setHelpText('Specific. A name, a message, a document, a date.')
    .setRequired(true);

  // ---------- The acknowledgment ----------
  var ack = form.addCheckboxItem()
    .setTitle('Before you submit')
    .setHelpText(
      'The successor rule is in the charter. Putting it here makes it a condition of ' +
      'accepting the seat rather than a surprise in the spring.')
    .setChoiceValues([
      'I understand this seat is measured on the single number listed above, and that ' +
      'I am expected to name and train a successor by March.'])
    .setRequired(true);
  ack.setValidation(
    FormApp.createCheckboxValidation().requireSelectAtLeast(1).build());

  // ---------- 2. LINKED SPREADSHEET ----------
  var ss = SpreadsheetApp.create(TITLE + ' — Responses');
  form.setDestination(FormApp.DestinationType.SPREADSHEET, ss.getId());
  SpreadsheetApp.flush();

  ss = SpreadsheetApp.openById(ss.getId());
  var resp = null;
  var sheets = ss.getSheets();
  for (var i = 0; i < sheets.length; i++) {
    if (sheets[i].getName().indexOf('Form Responses') === 0) { resp = sheets[i]; break; }
  }
  if (!resp) { resp = sheets[0]; }
  resp.setName('Responses');
  resp.setFrozenRows(1);

  var d = ss.insertSheet('Dashboard', 0);
  var sl = ss.insertSheet('Shortlist', 1);

  // Column map on 'Responses':
  // A Timestamp | B name | C email | D class year | E major
  // F 1st choice | G 2nd choice | H Q3 owns | I Q4 yes | J Q5 shipped | K Q5b link
  // L Q6 hours | M Q7 carrying | N Q8 week one | O acknowledgment

  var N = 'COUNTA(Responses!$A$2:$A)';

  function count(col, label) {
    return '=COUNTIF(Responses!$' + col + '$2:$' + col + ',"' + label + '")';
  }
  function shareOf(row) {
    return '=IFERROR(TEXT(B' + row + '/$B$6,"0%"),"-")';
  }

  var rows = [];
  function push(a, b, c, dd) {
    rows.push([a,
               b  === undefined ? '' : b,
               c  === undefined ? '' : c,
               dd === undefined ? '' : dd]);
    return rows.length;                       // 1-indexed sheet row
  }

  push('UNITY TRENDSETTERS — OFFICER APPLICATIONS');
  push('2026–27 board · six seats · closes ' + OA_CLOSE_DATE);
  push('Live. Updates itself as applications land.');
  push('');

  var rHead  = push('HEADLINE');
  var rTotal = push('Applications', '=' + N);
  var rZero  = push('Seats with ZERO first-choice applicants', 'pending');
  var rThin  = push('Seats with only one first-choice applicant', 'pending');
  push('Applicants offering 6+ hrs/wk',
       '=COUNTIF(Responses!$L$2:$L,"6–8")+COUNTIF(Responses!$L$2:$L,"8+")');
  push('');

  var rSeatHead = push('SEAT DEMAND', '1st choice', '2nd choice', 'Reachable');
  var rSeatFirst = rSeatHead + 1;
  OA_SEATS.forEach(function (s) {
    var r = push(s.name, count('F', s.name), count('G', s.name));
    rows[r - 1][3] = '=B' + r + '+C' + r;
  });
  var rSeatLast = rSeatFirst + OA_SEATS.length - 1;
  push('');

  var rHrsHead = push('HOURS AVAILABLE (Q6)', 'Count', 'Share');
  ['Under 2', '2–4', '4–6', '6–8', '8+'].forEach(function (h) {
    var r = push(h, count('L', h));
    rows[r - 1][2] = shareOf(r);
  });
  push('');

  var rYrHead = push('CLASS YEAR', 'Count', 'Share');
  ['2027', '2028', '2029', '2030', 'Graduate student'].forEach(function (y) {
    var r = push(y, count('D', y));
    rows[r - 1][2] = shareOf(r);
  });
  push('');

  push('Applicants who gave no second choice',
       count('G', 'No second choice — this seat or nothing'));
  push('');

  var rVerbatim = push('WHAT THEY WOULD DO IN WEEK ONE (Q8) — VERBATIM');
  push('=IFERROR(FILTER({Responses!$B$2:$B,Responses!$F$2:$F,Responses!$N$2:$N},' +
       'Responses!$N$2:$N<>""),"No applications yet.")');

  // backfill the two headline formulas now that the seat block is placed
  rows[rZero - 1][1] = '=COUNTIF(B' + rSeatFirst + ':B' + rSeatLast + ',0)';
  rows[rThin - 1][1] = '=COUNTIF(B' + rSeatFirst + ':B' + rSeatLast + ',1)';

  d.getRange(1, 1, rows.length, 4).setValues(rows);

  // The Q8 verbatim FILTER is THREE columns wide. Anything sitting in its spill
  // range turns the whole thing into #REF!, so clear B:D on that row explicitly.
  d.getRange(rVerbatim + 1, 2, 1, 3).clearContent();

  d.getRange('A1').setFontSize(16).setFontWeight('bold');
  d.getRange('A2:A3').setFontColor('#666666');
  [rHead, rSeatHead, rHrsHead, rYrHead, rVerbatim].forEach(function (r) {
    d.getRange(r, 1, 1, 4).setFontWeight('bold').setBackground('#e8eef2');
  });
  d.getRange(rTotal, 1, 4, 1).setFontWeight('bold');
  d.getRange(rTotal, 2, 4, 1).setFontSize(13).setFontWeight('bold');
  d.getRange(rZero, 2).setFontColor('#b00020');
  d.getRange(rSeatFirst, 1, OA_SEATS.length, 1).setFontWeight('bold');
  d.setColumnWidth(1, 420);
  d.setColumnWidth(2, 110);
  d.setColumnWidth(3, 110);
  d.setColumnWidth(4, 110);
  d.setFrozenRows(3);

  // ---------- 4. SHORTLIST ----------
  sl.getRange('A1').setValue('SHORTLIST — score every applicant, then interview')
    .setFontSize(14).setFontWeight('bold');
  sl.getRange('A2').setValue(
    'Columns A–F pull live from Responses and are append-only, so a row never moves. ' +
    'Score in H–K by hand. Do not delete rows in Responses or your scores will drift up a line.')
    .setFontColor('#666666');
  sl.getRange('A3').setValue(
    'Read Q3 first — "did they read the role sheet" eliminates half the field before you read ' +
    'anything else. Interview Guest Relations & Membership and Marketing & Media in person: ' +
    'a phone manner and a reel are not legible from a form.')
    .setFontColor('#666666');

  sl.getRange('A5:M5').setValues([[
    'Submitted', 'Name', 'Email', '1st choice', '2nd choice', 'Hrs/wk', '',
    'Read the sheet (Q3)', 'Got a yes (Q4)', 'Shipped (Q5)', 'Week-one plan (Q8)',
    'TOTAL', 'Decision'
  ]]).setFontWeight('bold').setBackground('#e8eef2').setWrap(true);

  sl.getRange('A6').setFormula(
    '=IFERROR(FILTER({Responses!$A$2:$A,Responses!$B$2:$B,Responses!$C$2:$C,' +
    'Responses!$F$2:$F,Responses!$G$2:$G,Responses!$L$2:$L},Responses!$A$2:$A<>""),' +
    '"No applications yet.")');

  // TOTAL = sum of the four manual 0–3 scores, for 200 rows
  var totals = [];
  for (var t = 6; t <= 205; t++) {
    totals.push(['=IF(COUNT(H' + t + ':K' + t + ')=0,"",SUM(H' + t + ':K' + t + '))']);
  }
  sl.getRange(6, 12, totals.length, 1).setFormulas(totals);

  var scoreRule = SpreadsheetApp.newDataValidation()
    .requireNumberBetween(0, 3)
    .setHelpText('0 = no evidence · 1 = weak · 2 = solid · 3 = the best answer in the pile')
    .build();
  sl.getRange(6, 8, 200, 4).setDataValidation(scoreRule);

  var decisionRule = SpreadsheetApp.newDataValidation()
    .requireValueInList(['Interview', 'Offer', 'Hold', 'No'], true)
    .build();
  sl.getRange(6, 13, 200, 1).setDataValidation(decisionRule);

  sl.setColumnWidth(1, 150);
  sl.setColumnWidth(2, 170);
  sl.setColumnWidth(3, 230);
  sl.setColumnWidth(4, 240);
  sl.setColumnWidth(5, 240);
  sl.setColumnWidth(6, 80);
  sl.setColumnWidth(7, 24);
  for (var w = 8; w <= 11; w++) { sl.setColumnWidth(w, 105); }
  sl.setColumnWidth(12, 80);
  sl.setColumnWidth(13, 100);
  sl.setFrozenRows(5);
  sl.setFrozenColumns(2);

  ss.setActiveSheet(d);

  // ---------- 5. URLS ----------
  var out =
    'FORM (share this — put it behind the recruitment post):\n' + form.getPublishedUrl() + '\n\n' +
    'SHORT LINK (link in bio):\n' + safeShortUrlOA(form) + '\n\n' +
    'EDIT THE FORM:\n' + form.getEditUrl() + '\n\n' +
    'RESPONSES + DASHBOARD + SHORTLIST:\n' + ss.getUrl();

  Logger.log(out);
  try { SpreadsheetApp.getUi().alert(out); } catch (err) { /* no UI when run from the editor */ }
  return out;
}

function oaSeatNames() {
  return OA_SEATS.map(function (s) { return s.name; });
}

/**
 * Same guard as journey-exit-survey.gs: shortenFormUrl threw at the very END of
 * that build, after everything real had been created, making a complete build
 * look like a failure. A re-run would have DUPLICATED, not retried.
 * Named ...OA to avoid colliding with safeShortUrl in the same script project.
 */
function safeShortUrlOA(form) {
  try {
    return form.shortenFormUrl(form.getPublishedUrl());
  } catch (err) {
    return '(shortener unavailable: ' + err.message +
           ' — use Send > link > Shorten URL in the Forms UI)';
  }
}
