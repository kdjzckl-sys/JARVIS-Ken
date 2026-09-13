/**
 * The Journey - Exit Survey
 * Ludlow House - Monday 14 September 2026
 *
 * Run buildJourneyExitSurvey() ONCE. It creates:
 *   1. The Google Form (all 10 questions from The-Journey-Questions.pdf)
 *   2. A linked Google Sheet ("Responses" tab) capturing every submission
 *   3. A "Dashboard" tab with live analysis formulas
 *   4. A "Follow-ups" tab - who each attendee committed to contact, and when
 *
 * Output: form + sheet URLs are logged and shown in a dialog.
 */

function buildJourneyExitSurvey() {
  var TITLE = 'The Journey — Exit Survey';

  // ---------- 1. FORM ----------
  var form = FormApp.create(TITLE)
    .setTitle(TITLE)
    .setDescription(
      'Ludlow House · Monday 14 September 2026\n\n' +
      'Two minutes. This is the only thing that shapes the next one — ' +
      'what we run, who we bring in, and where we go next year.')
    .setCollectEmail(false)          // Q10 collects it: keeps columns stable, no Google login needed
    .setLimitOneResponsePerUser(false)
    .setProgressBar(true)
    .setAllowResponseEdits(false)
    .setShowLinkToRespondAgain(false)
    .setConfirmationMessage(
      'Got it — thank you. Every answer here goes to the planning team.\n' +
      'If you named someone you are going to contact: do it this week.');

  // Q1 - overall value (ordinal 1-5)
  form.addMultipleChoiceItem()
    .setTitle('Q1. Overall, how worth your time was The Journey?')
    .setChoiceValues(['Not worth it', 'Okay', 'Good', 'Very good', 'Outstanding'])
    .setRequired(true);

  // Q2 - which part carried the value
  form.addMultipleChoiceItem()
    .setTitle('Q2. Which ONE part was most worth your time?')
    .setChoiceValues([
      'The paired conversation with your guest',
      'The group reflection and open questions',
      'Breakfast and the informal networking',
      'Being in the room at all — the access itself'])
    .setRequired(true);

  // Q3 - airtime: the core quality metric for a paired-conversation format
  form.addMultipleChoiceItem()
    .setTitle('Q3. During the paired conversation, how much of it was actually yours?')
    .setChoiceValues([
      'I never really got to speak',
      'I asked one question',
      'I got a few minutes',
      'A real back-and-forth',
      'It felt like a one-on-one'])
    .setRequired(true);

  // Q4 - activation: named person + named day
  form.addTextItem()
    .setTitle('Q4. Name one person from today you are going to contact.')
    .setHelpText('First and last name.')
    .setRequired(false);

  form.addTextItem()
    .setTitle('Q4b. What day will you contact them?')
    .setHelpText('A specific day beats "soon".')
    .setRequired(false);

  // Q5 - contacts exchanged
  form.addMultipleChoiceItem()
    .setTitle('Q5. How many people did you exchange contact info with today?')
    .setHelpText('Check your phone — it is usually more than you remember.')
    .setChoiceValues(['0', '1', '2', '3', '4', '5+'])
    .setRequired(true);

  // Q6 - tangible next step
  form.addMultipleChoiceItem()
    .setTitle('Q6. The last session asked you to name a tangible next step. What is yours?')
    .setChoiceValues([
      'A mentor relationship',
      'An industry introduction',
      'An internship or job lead',
      'A skill I am going to build',
      'A connection I am going to keep up',
      'I did not land on one'])
    .setRequired(true);

  // Q7 - open feedback
  form.addParagraphTextItem()
    .setTitle('Q7. We are building the next one. Name one thing we should do differently — even something small.')
    .setHelpText('This goes straight to the planning team.')
    .setRequired(false);

  // Q8 - commitment / volunteer pipeline
  form.addCheckboxItem()
    .setTitle('Q8. Which of these will you actually do?')
    .setHelpText('Check all that apply.')
    .setChoiceValues([
      'Apply for the next Journey',
      'Bring a friend to the next one',
      'Help run the next one',
      'Not sure yet'])
    .setRequired(true);

  // Q9 - confidence: the outcome the program claims to move
  form.addMultipleChoiceItem()
    .setTitle('Q9. How confident are you starting a conversation with a professional in your field?')
    .setChoiceValues(['Not at all', 'A little', 'Somewhat', 'Confident', 'Very confident'])
    .setRequired(true);

  // Q10 - identity
  var emailItem = form.addTextItem()
    .setTitle('Q10. Your email')
    .setHelpText('So we can send you the next one first.');
  emailItem.setValidation(
    FormApp.createTextValidation().requireTextIsEmail()
      .setHelpText('Enter a valid email address.').build());
  emailItem.setRequired(true);

  form.addTextItem()
    .setTitle('Q10b. Your school · Class year')
    .setHelpText('e.g. Seton Hall · 2029')
    .setRequired(true);

  // ---------- 2. LINKED SPREADSHEET ----------
  var ss = SpreadsheetApp.create(TITLE + ' — Responses');
  form.setDestination(FormApp.DestinationType.SPREADSHEET, ss.getId());
  SpreadsheetApp.flush();

  // Re-open so the newly created response sheet is visible, then rename it.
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
  var f = ss.insertSheet('Follow-ups', 1);

  // Column map on 'Responses':
  // A Timestamp | B Q1 | C Q2 | D Q3 | E Q4 name | F Q4b day | G Q5
  // H Q6 | I Q7 | J Q8 | K Q9 | L Q10 email | M Q10b school

  var N = 'COUNTA(Responses!$A$2:$A)';

  function avg(col, labels) {
    var arr = '{"' + labels.join('";"') + '"}';
    return '=IFERROR(ROUND(AVERAGE(ARRAYFORMULA(IFERROR(MATCH(Responses!$' + col +
           '$2:$' + col + ',' + arr + ',0)))),2),"-")';
  }
  function pctOf(col, labels) {
    var conds = labels.map(function (l) {
      return 'COUNTIF(Responses!$' + col + '$2:$' + col + ',"' + l + '")';
    }).join('+');
    return '=IFERROR(TEXT((' + conds + ')/' + N + ',"0%"),"-")';
  }
  function count(col, label) {
    return '=COUNTIF(Responses!$' + col + '$2:$' + col + ',"' + label + '")';
  }
  function countHas(col, label) {   // checkbox column: substring match
    return '=COUNTIF(Responses!$' + col + '$2:$' + col + ',"*' + label + '*")';
  }
  function share(row) {
    return '=IFERROR(TEXT(B' + row + '/$B$6,"0%"),"-")';
  }

  var rows = [];
  function push(a, b, c) {
    rows.push([a, b === undefined ? '' : b, c === undefined ? '' : c]);
  }

  push('THE JOURNEY — EXIT SURVEY');                              // 1
  push('Ludlow House · Monday 14 September 2026');                // 2
  push('Live. Updates itself as responses land.');                     // 3
  push('');                                                            // 4
  push('HEADLINE');                                                    // 5
  push('Responses', '=' + N);                                          // 6
  push('Overall rating (1-5)',
       avg('B', ['Not worth it', 'Okay', 'Good', 'Very good', 'Outstanding']));            // 7
  push('% Very good or Outstanding', pctOf('B', ['Very good', 'Outstanding']));            // 8
  push('Airtime score (1-5)',
       avg('D', ['I never really got to speak', 'I asked one question', 'I got a few minutes',
                 'A real back-and-forth', 'It felt like a one-on-one']));                  // 9
  push('% who got a real back-and-forth or better',
       pctOf('D', ['A real back-and-forth', 'It felt like a one-on-one']));                // 10
  push('Avg contacts exchanged',
       '=IFERROR(ROUND(AVERAGE(ARRAYFORMULA(IFERROR(MATCH(Responses!$G$2:$G,' +
       '{"0";"1";"2";"3";"4";"5+"},0)-1))),2),"-")');                                      // 11
  push('Confidence (1-5)',
       avg('K', ['Not at all', 'A little', 'Somewhat', 'Confident', 'Very confident']));   // 12
  push('% who named a person AND a day',
       '=IFERROR(TEXT(COUNTIFS(Responses!$E$2:$E,"<>",Responses!$F$2:$F,"<>")/' +
       N + ',"0%"),"-")');                                                                 // 13
  push('% who landed on a next step (Q6)',
       '=IFERROR(TEXT((' + N + '-COUNTIF(Responses!$H$2:$H,"I did not land on one"))/' +
       N + ',"0%"),"-")');                                                                 // 14
  push('');                                                            // 15

  push('YEAR PLANNING — WHO IS ACTUALLY IN', 'Count', 'Share');   // 16
  var q8 = ['Apply for the next Journey', 'Bring a friend to the next one',
            'Help run the next one', 'Not sure yet'];
  for (var a = 0; a < q8.length; a++) { push(q8[a], countHas('J', q8[a]), share(17 + a)); } // 17-20
  push('');                                                            // 21

  push('WHAT WAS MOST WORTH THEIR TIME (Q2)', 'Count', 'Share');       // 22
  var q2 = ['The paired conversation with your guest',
            'The group reflection and open questions',
            'Breakfast and the informal networking',
            'Being in the room at all — the access itself'];
  for (var b = 0; b < q2.length; b++) { push(q2[b], count('C', q2[b]), share(23 + b)); }    // 23-26
  push('');                                                            // 27

  push('THE NEXT STEP THEY NAMED (Q6)', 'Count', 'Share');             // 28
  var q6 = ['A mentor relationship', 'An industry introduction', 'An internship or job lead',
            'A skill I am going to build', 'A connection I am going to keep up',
            'I did not land on one'];
  for (var c = 0; c < q6.length; c++) { push(q6[c], count('H', q6[c]), share(29 + c)); }    // 29-34
  push('');                                                            // 35

  push('AIRTIME DISTRIBUTION (Q3)', 'Count', 'Share');                 // 36
  var q3 = ['I never really got to speak', 'I asked one question', 'I got a few minutes',
            'A real back-and-forth', 'It felt like a one-on-one'];
  for (var e = 0; e < q3.length; e++) { push(q3[e], count('D', q3[e]), share(37 + e)); }    // 37-41
  push('');                                                            // 42

  push('OVERALL RATING DISTRIBUTION (Q1)', 'Count', 'Share');          // 43
  var q1 = ['Not worth it', 'Okay', 'Good', 'Very good', 'Outstanding'];
  for (var g = 0; g < q1.length; g++) { push(q1[g], count('B', q1[g]), share(44 + g)); }    // 44-48
  push('');                                                            // 49

  push('CONTACTS EXCHANGED (Q5)', 'Count', 'Share');                   // 50
  var q5 = ['0', '1', '2', '3', '4', '5+'];
  for (var h = 0; h < q5.length; h++) { push(q5[h], count('G', q5[h]), share(51 + h)); }    // 51-56
  push('');                                                            // 57

  push('CONFIDENCE DISTRIBUTION (Q9)', 'Count', 'Share');              // 58
  var q9 = ['Not at all', 'A little', 'Somewhat', 'Confident', 'Very confident'];
  for (var k = 0; k < q9.length; k++) { push(q9[k], count('K', q9[k]), share(59 + k)); }    // 59-63
  push('');                                                            // 64

  push('WHAT TO DO DIFFERENTLY — VERBATIM (Q7)');                 // 65
  push('=IFERROR(FILTER(Responses!$I$2:$I,Responses!$I$2:$I<>""),"No written feedback yet.")'); // 66

  d.getRange(1, 1, rows.length, 3).setValues(rows);

  d.getRange('A1').setFontSize(16).setFontWeight('bold');
  d.getRange('A2:A3').setFontColor('#666666');
  var bands = [5, 16, 22, 28, 36, 43, 50, 58, 65];
  for (var z = 0; z < bands.length; z++) {
    d.getRange(bands[z], 1, 1, 3).setFontWeight('bold').setBackground('#e8eef2');
  }
  d.getRange('A6:A14').setFontWeight('bold');
  d.getRange('B6:B14').setFontSize(13).setFontWeight('bold');
  d.setColumnWidth(1, 380);
  d.setColumnWidth(2, 110);
  d.setColumnWidth(3, 90);
  d.setFrozenRows(3);

  // ---------- 4. FOLLOW-UPS ----------
  f.getRange('A1').setValue('FOLLOW-UP LEDGER — who each attendee committed to contact')
    .setFontSize(14).setFontWeight('bold');
  f.getRange('A2').setValue('Pulled live from Q4. Chase the rows whose day has passed.')
    .setFontColor('#666666');
  f.getRange('A4:E4')
    .setValues([['Submitted', 'Attendee email', 'School · Class year', 'Will contact', 'By day']])
    .setFontWeight('bold').setBackground('#e8eef2');
  f.getRange('A5').setFormula(
    '=IFERROR(FILTER({Responses!$A$2:$A,Responses!$L$2:$L,Responses!$M$2:$M,' +
    'Responses!$E$2:$E,Responses!$F$2:$F},Responses!$E$2:$E<>""),"No named follow-ups yet.")');
  f.setColumnWidth(1, 150);
  f.setColumnWidth(2, 240);
  f.setColumnWidth(3, 200);
  f.setColumnWidth(4, 200);
  f.setColumnWidth(5, 140);
  f.setFrozenRows(4);

  ss.setActiveSheet(d);

  // ---------- 5. URLS ----------
  var out =
    'FORM (share this):\n' + form.getPublishedUrl() + '\n\n' +
    'SHORT LINK:\n' + safeShortUrl(form) + '\n\n' +
    'EDIT THE FORM:\n' + form.getEditUrl() + '\n\n' +
    'RESPONSES + DASHBOARD:\n' + ss.getUrl();

  Logger.log(out);
  try { SpreadsheetApp.getUi().alert(out); } catch (err) { /* no UI when run from the editor */ }
  return out;
}

/**
 * shortenFormUrl REQUIRES the long URL as an argument; calling it bare throws.
 * It threw at the very END of the build — after the form, the sheet, the
 * dashboard and the follow-up tab were all already created — so the run looked
 * like a failure while having produced a complete, usable instrument. A re-run
 * would not have retried, it would have DUPLICATED.
 * Guarded here so a cosmetic last step can never again kill a finished build.
 */
function safeShortUrl(form) {
  try {
    return form.shortenFormUrl(form.getPublishedUrl());
  } catch (err) {
    return '(shortener unavailable: ' + err.message +
           ' — use Send > link > Shorten URL in the Forms UI)';
  }
}
