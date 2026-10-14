/**
 * Student M&A Deal Team — application form builder.
 *
 * Run once as kenneth.lionel73@gmail.com (NOT the Auctus account; Auctus and
 * the closing advisor stay unnamed in anything public):
 *   1. script.google.com/u/2/home -> New project
 *   2. Paste this file over the default Code.gs, Save
 *   3. Run buildForm -> Review permissions -> allow (it's your own script)
 *   4. View -> Logs (Execution log) prints the live link + edit link
 *
 * Responses also land in a linked Sheet created alongside the form.
 */
function buildForm() {
  var form = FormApp.create('Student M&A Deal Team: Application');
  form.setDescription(
    'A small, paid team of students working live M&A deals, from finding the business to the close.\n\n' +
    'You source off-market, owner-run businesses, research each owner, email and call them yourself, ' +
    'and qualify the ones open to a sale. You stay on your deals through valuation and buyer outreach, ' +
    'with an experienced M&A advisor leading the close.\n\n' +
    'Takes about five minutes. No cover letter.'
  );
  form.setCollectEmail(false);
  form.setAllowResponseEdits(false);
  form.setLimitOneResponsePerUser(false); // true would force applicants to sign in to Google
  form.setProgressBar(false);
  form.setConfirmationMessage(
    "Got it. I read every application myself and will reach out if it's a fit."
  );

  var emailCheck = FormApp.createTextValidation().requireTextIsEmail()
    .setHelpText('Enter a valid email.').build();
  var urlCheck = FormApp.createTextValidation().requireTextIsUrl()
    .setHelpText('Paste the full URL.').build();

  form.addTextItem().setTitle('Full name').setRequired(true);
  form.addTextItem().setTitle('Email').setRequired(true).setValidation(emailCheck);
  form.addTextItem().setTitle('Phone').setRequired(true);
  form.addTextItem().setTitle('LinkedIn profile URL').setRequired(false).setValidation(urlCheck);
  form.addTextItem().setTitle('School').setRequired(true);
  form.addMultipleChoiceItem().setTitle('Graduation year').setRequired(true)
    .setChoiceValues(['2026', '2027', '2028', '2029', '2030'])
    .showOtherOption(true);
  form.addTextItem().setTitle('Major').setRequired(false);

  form.addCheckboxItem().setTitle('What are you working toward?').setRequired(true)
    .setChoiceValues(['Investment banking', 'Private equity', 'Search fund / buying a business', 'Not sure yet'])
    .showOtherOption(true);
  form.addParagraphTextItem().setTitle('One line: why do you want in?').setRequired(true);
  form.addParagraphTextItem()
    .setTitle('Tell me about a time you cold called, sold, or chased something down. What happened?')
    .setHelpText('Sales job, fundraising, a club, a side business. Results matter more than the title.')
    .setRequired(true);
  form.addScaleItem().setTitle('How comfortable are you calling a business owner you have never met?')
    .setBounds(1, 5).setLabels('I would avoid it', 'I would pick up the phone today').setRequired(true);
  form.addMultipleChoiceItem().setTitle('Hours per week you can commit').setRequired(true)
    .setChoiceValues(['Under 5', '5 to 10', '10 to 15', '15+']);
  form.addTextItem().setTitle('When can you start?').setRequired(true);
  form.addTextItem().setTitle('Resume link (optional)')
    .setHelpText('Google Drive, Dropbox, or any public link. Make sure sharing is on.')
    .setRequired(false).setValidation(urlCheck);
  form.addParagraphTextItem().setTitle('Anything else I should know?').setRequired(false);

  var sheet = SpreadsheetApp.create('Student M&A Deal Team: Applications');
  form.setDestination(FormApp.DestinationType.SPREADSHEET, sheet.getId());

  // Forms made through the API can start unpublished; without this the link 404s for applicants.
  try { form.setPublished(true); } catch (e) { Logger.log('Publish manually: Publish button, top right of the editor.'); }

  Logger.log('LIVE LINK (post this): ' + form.getPublishedUrl());
  Logger.log('SHORT LINK: ' + form.shortenFormUrl(form.getPublishedUrl()));
  Logger.log('EDIT: ' + form.getEditUrl());
  Logger.log('RESPONSES SHEET: ' + sheet.getUrl());
}
