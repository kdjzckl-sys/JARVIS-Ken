/**
 * SUPERSEDED 2026-09-18 by areas/unity/interview-scheduler.gs.
 *
 * Kenneth chose an availability grid he assigns from, over a self-serve booking
 * page. Three reasons it is the better call and not just a preference:
 *   - a free Google booking page CANNOT gate on .edu (booker email verification
 *     and custom booking-form questions are both premium),
 *   - it cannot see the Seton Hall class schedule, so it books over classes,
 *   - first-come-first-served hands the good slots to whoever refreshes fastest.
 *
 * Kept, not deleted: if the assign-by-hand load ever gets too heavy, this is the
 * self-serve fallback and it still works. DO NOT run both — two scheduling paths
 * is how a student gets two slots and you get neither.
 *
 * Unity Trendsetters — interview booking wiring (2026-09-18)
 *
 * The appointment schedule ITSELF cannot be created from here. Google Calendar
 * API v3 exposes exactly eight resources — Acl, CalendarList, Calendars,
 * Channels, Colors, Events, Freebusy, Settings — and none of them is an
 * appointment schedule. Apps Script's CalendarApp has no service for it either.
 * Booking pages are a Calendar UI feature, full stop. Runbook for the clicks:
 * areas/unity/interview-booking-runbook.md
 *
 * What THIS file does is the half that is automatable: it puts the booking link
 * in front of the applicant at the moment of submit, which is the only moment
 * their intent is at peak. Everything after that is you chasing them by email.
 *
 * Run setInterviewBookingLink() AFTER pasting BOOKING_URL below.
 *
 * DO NOT re-run rebuildOfficerApplicationShort() to do this. That function
 * wipes the items and calls SpreadsheetApp.create() — it would strand a THIRD
 * responses sheet and orphan the 'By seat' tab you are actually reading. This
 * file only patches form-level text. It is idempotent and touches no items.
 *
 * Entry point is the FIRST declaration on purpose — the Apps Script IDE points
 * its Run selector at the first function in the file on load, and the selector
 * dropdown cannot be opened by automation. Do not tidy the helpers above it.
 */

// PASTE THE BOOKING LINK HERE. Google hands you a short calendar.app.google/...
// URL when you press "Share" on the appointment schedule. Nothing below works
// until this is filled in — the functions throw rather than ship a dead link.
var BOOKING_URL = '';

var SHORT_FORM_ID = '1xsqdBy1U-oRNpvg9_MiHoRq5VIBZNaejz4RrSFnh3zQ';
var SHORT_CLOSE   = 'Sunday 27 September 2026, 11:59 PM';
var INTERVIEW_WEEK = 'the week of September 28';

// Item titles as written by rebuildOfficerApplicationShort(). If you rename a
// question in the Forms UI, rename it here too or the auto-email goes silent.
var Q_NAME  = 'Your name';
var Q_EMAIL = 'Seton Hall email';
var Q_SEAT  = 'Which seat are you interested in?';

/**
 * Patches the form's confirmation message so every submitter gets the booking
 * link on the thank-you screen. Safe to re-run.
 */
function setInterviewBookingLink() {
  requireBookingUrl_();

  var form = FormApp.openById(SHORT_FORM_ID);

  // Forms renders the confirmation message as PLAIN TEXT — it does not
  // hyperlink a URL. That is why the link sits alone on its own line and why
  // the short calendar.app.google form of it is the one to paste: the
  // applicant has to be able to read it off the screen and type it.
  form.setConfirmationMessage(
    'Got it — you are in.\n\n' +
    'Next step is a 20-minute conversation ' + INTERVIEW_WEEK + '. ' +
    'Pick your slot now, it is the only thing left to do:\n\n' +
    BOOKING_URL + '\n\n' +
    'Slots are first come, first served and they do not reopen. ' +
    'Applications close ' + SHORT_CLOSE + '.');

  form.setShowLinkToRespondAgain(false);

  var out = 'Confirmation message updated.\n\n' +
            'FORM: ' + form.getPublishedUrl() + '\n' +
            'BOOKING: ' + BOOKING_URL + '\n\n' +
            'Submit a test response and confirm the link reads correctly on ' +
            'the thank-you screen. It will NOT be clickable — that is Forms, ' +
            'not a bug.';
  Logger.log(out);
  try { SpreadsheetApp.getUi().alert(out); } catch (err) { /* editor run */ }
  return out;
}

/**
 * OPTIONAL and OFF BY DEFAULT. Installs an on-submit trigger that emails each
 * applicant the booking link from kenneth.lionel73@gmail.com.
 *
 * This SENDS MAIL to real students without a further approval step, so it is a
 * deliberate, separate decision from setInterviewBookingLink(). Do not install
 * it as a matter of course. Free Gmail caps MailApp at 100 recipients/day;
 * a 25-applicant drive is nowhere near it.
 *
 * Why it exists: on a free personal Google account the appointment schedule has
 * NO reminder emails and NO booking-form questions (both are premium). The
 * thank-you screen is therefore the only free touchpoint, and a thank-you
 * screen is gone the moment the tab closes. This puts the link somewhere the
 * applicant can find it again.
 */
function installInterviewInviteTrigger() {
  requireBookingUrl_();
  removeInterviewInviteTrigger();
  ScriptApp.newTrigger('onOfficerFormSubmit')
    .forForm(FormApp.openById(SHORT_FORM_ID))
    .onFormSubmit()
    .create();
  var out = 'Auto-email INSTALLED. Every new submission now gets the booking ' +
            'link by email. Remove with removeInterviewInviteTrigger().';
  Logger.log(out);
  return out;
}

function removeInterviewInviteTrigger() {
  var t = ScriptApp.getProjectTriggers();
  var n = 0;
  for (var i = 0; i < t.length; i++) {
    if (t[i].getHandlerFunction() === 'onOfficerFormSubmit') {
      ScriptApp.deleteTrigger(t[i]); n++;
    }
  }
  Logger.log('Removed ' + n + ' trigger(s).');
  return n;
}

function onOfficerFormSubmit(e) {
  if (!BOOKING_URL) { return; }              // never send a dead link
  if (!e || !e.namedValues) { return; }

  var email = firstValue_(e.namedValues[Q_EMAIL]);
  if (!email || email.indexOf('@') === -1) { return; }

  var name = firstValue_(e.namedValues[Q_NAME]) || 'there';
  var seat = firstValue_(e.namedValues[Q_SEAT]) || 'the board';
  var first = name.split(' ')[0];

  MailApp.sendEmail({
    to: email,
    subject: 'Unity Trendsetters — book your interview',
    body:
      first + ',\n\n' +
      'Thanks for putting your name in for ' + seat + '.\n\n' +
      'Next step is a 20-minute conversation ' + INTERVIEW_WEEK + '. ' +
      'Grab a slot here:\n\n' +
      BOOKING_URL + '\n\n' +
      'First come, first served — the seats with the most interest fill ' +
      'their slots first.\n\n' +
      'Kenneth\nUnity Trendsetters'
  });
}

function requireBookingUrl_() {
  if (!BOOKING_URL) {
    throw new Error(
      'BOOKING_URL is empty. Create the appointment schedule in Google ' +
      'Calendar first (areas/unity/interview-booking-runbook.md), press ' +
      'Share, copy the calendar.app.google link, and paste it at the top of ' +
      'this file. Refusing to write a dead link into the form.');
  }
}

function firstValue_(v) {
  if (!v) { return ''; }
  return String(Array.isArray(v) ? v[0] : v).trim();
}
