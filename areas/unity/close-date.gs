/**
 * Unity Trendsetters -- move the application close date (2026-09-25 rev, close 9/27 -- extended from 9/23).
 *
 * SURGICAL ON PURPOSE. The close date lives in the live form's description and its
 * confirmation message, and rebuildOfficerApplicationShort() is the only thing that
 * normally writes them -- but that function WIPES every item, which would delete the
 * availability grid. So this sets the two strings directly and touches nothing else.
 *
 * Idempotent: re-running it writes the same text. FormApp only, no new OAuth scope.
 * Declared FIRST so the IDE's Run selector defaults to it; see addAvailabilityGrid
 * below for why the first declaration in this file always has to be a harmless one.
 */
function setCloseDate() {
  var FORM_ID = '1xsqdBy1U-oRNpvg9_MiHoRq5VIBZNaejz4RrSFnh3zQ';
  var CLOSE   = 'Sunday 27 September 2026, 11:59 PM';

  var form = FormApp.openById(FORM_ID);
  var beforeDesc = form.getDescription();
  var beforeConf = form.getConfirmationMessage();

  form.setDescription(
    'President is filled. Five seats are open.\n\n' +
    'Tell us which one you want. Two minutes — we follow up to talk.\n' +
    'Applications close ' + CLOSE + '.');

  form.setConfirmationMessage(
    'Got it. Applications close ' + CLOSE + '. Interviews are Monday the 28th or ' +
    'Wednesday the 30th — we email you an invite.');

  var msg = 'CLOSE DATE -> ' + CLOSE +
            '\nstill accepting responses: ' + form.isAcceptingResponses() +
            '\nresponses so far: ' + form.getResponses().length +
            '\nOLD description: ' + beforeDesc.replace(/\n/g, ' | ') +
            '\nOLD confirmation: ' + beforeConf;
  Logger.log(msg);
  return msg;
}

