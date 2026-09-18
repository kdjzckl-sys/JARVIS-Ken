/**
 * Unity Trendsetters -- availability grid ONLY (2026-09-18).
 * Idempotent: adds the grid if it is missing, updates it in place if it is there.
 * FormApp only, so it adds NO new OAuth scope and cannot trigger a consent prompt.
 *
 * DECLARED FIRST ON PURPOSE. The Apps Script IDE points its Run selector at the
 * first function declaration in the file on page load, and that dropdown cannot be
 * opened by automation. Keeping this one first also keeps the destructive
 * rebuildOfficerApplicationShort() -- which WIPES every item -- off the default
 * selector. Do not tidy it downwards.
 *
 * 2026-09-18 (rev 2): TWO days only, Mon Sep 28 and Wed Sep 30, hourly 8AM-8PM.
 * AXES ARE FLIPPED from rev 1 and that is deliberate. Rows are TIME BLOCKS and
 * columns are DAYS, because 12 hourly columns is a horizontal-scroll mess on a
 * phone and these get filled on phones. 10 rows x 2 columns fits. The grid stays
 * OPTIONAL: on a Forms checkbox grid "required" means every ROW needs a tick, and
 * with time blocks as rows that would demand a student be free every hour.
 * Anything reading the Responses sheet must expect headers of the form
 * "When are you free that week? [8-9 AM]" -- see availabilityWarning_() in
 * interview-scheduler.gs, which was rewritten to match.
 *
 * 2026-09-18 (rev 3): 11 AM-12 PM and 2-3 PM REMOVED. The blocks are therefore NO
 * LONGER CONTIGUOUS -- they skip 11 and 14 on the 24-hour clock. Anything mapping a
 * clock hour to a row label must LOOK IT UP, never index by (hour - 8); that
 * arithmetic was correct in rev 2 and is silently wrong now. blockForHour_() in
 * interview-scheduler.gs carries the paired GRID_BLOCK_HOURS array for this.
 */
function addAvailabilityGrid() {
  var FORM_ID = '1xsqdBy1U-oRNpvg9_MiHoRq5VIBZNaejz4RrSFnh3zQ';
  var TITLE   = 'When are you free that week?';
  var DAYS    = ['Mon Sep 28', 'Wed Sep 30'];
  var BLOCKS  = ['8-9 AM', '9-10 AM', '10-11 AM',
                 '12-1 PM', '1-2 PM',
                 '3-4 PM', '4-5 PM', '5-6 PM', '6-7 PM', '7-8 PM'];

  var form = FormApp.openById(FORM_ID);

  var grid = null;
  var items = form.getItems(FormApp.ItemType.CHECKBOX_GRID);
  for (var i = 0; i < items.length; i++) {
    if (items[i].getTitle() === TITLE) { grid = items[i].asCheckboxGridItem(); break; }
  }
  var action = grid ? 'UPDATED' : 'ADDED';
  if (!grid) grid = form.addCheckboxGridItem();

  grid.setTitle(TITLE)
      .setHelpText('Interviews are Monday the 28th and Wednesday the 30th. Tick every ' +
                   'hour that works -- a blank row means you cannot do that hour either ' +
                   'day. The more you tick, the sooner you get a slot.')
      .setRows(BLOCKS)
      .setColumns(DAYS)
      .setRequired(false);

  var msg = action + ' | rows(blocks)=' + BLOCKS.length + ' cols(days)=' + DAYS.length +
            ' | blocks=' + BLOCKS.join(', ') +
            ' | responses so far=' + form.getResponses().length +
            ' | ' + form.getPublishedUrl();
  Logger.log(msg);
  return msg;
}

