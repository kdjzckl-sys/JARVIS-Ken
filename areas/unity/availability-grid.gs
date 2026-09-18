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
 */
function addAvailabilityGrid() {
  var FORM_ID = '1xsqdBy1U-oRNpvg9_MiHoRq5VIBZNaejz4RrSFnh3zQ';
  var TITLE   = 'When are you free that week?';
  var DAYS    = ['Tue Sep 29', 'Wed Sep 30', 'Thu Oct 1', 'Fri Oct 2'];
  var BLOCKS  = ['6:00-7:00 PM', '7:00-8:00 PM', '8:00-9:00 PM'];

  var form = FormApp.openById(FORM_ID);

  // Rows are DAYS, columns are TIME BLOCKS -- not the other way round. On a Forms
  // checkbox grid, required means "every ROW needs a tick"; with time blocks as rows
  // that would demand a student be free at all three times. Days as rows lets a blank
  // row mean the honest thing: that day is out.
  var grid = null;
  var items = form.getItems(FormApp.ItemType.CHECKBOX_GRID);
  for (var i = 0; i < items.length; i++) {
    if (items[i].getTitle() === TITLE) { grid = items[i].asCheckboxGridItem(); break; }
  }
  var action = grid ? 'UPDATED' : 'ADDED';
  if (!grid) grid = form.addCheckboxGridItem();

  grid.setTitle(TITLE)
      .setHelpText('Tick every block that works. A blank row means that day is out. ' +
                   'The more you tick, the sooner you get a slot.')
      .setRows(DAYS)
      .setColumns(BLOCKS)
      .setRequired(false);

  var msg = action + ' | rows=' + DAYS.length + ' cols=' + BLOCKS.length +
            ' | responses so far=' + form.getResponses().length +
            ' | ' + form.getPublishedUrl();
  Logger.log(msg);
  return msg;
}

