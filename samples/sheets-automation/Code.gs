/**
 * Google Sheets automation demo (Apps Script).
 *
 * Paste into Extensions → Apps Script, save, then run setupDemo() once to add
 * sample data and try the menu items under "Data Tools".
 *
 * Functions:
 *   cleanActiveSheet()  - trims text, removes blank rows, deletes exact duplicate rows
 *   summariseEmails()   - counts rows per domain in the active sheet's "Email" column
 *   emailReport()       - emails the summary to the sheet owner (or EMAIL_TO)
 */
const EMAIL_TO = ''; // leave blank to email yourself

function onOpen() {
  SpreadsheetApp.getUi()
    .createMenu('Data Tools')
    .addItem('Clean active sheet', 'cleanActiveSheet')
    .addItem('Summarise emails', 'summariseEmails')
    .addItem('Email report', 'emailReport')
    .addToUi();
}

function setupDemo() {
  const sh = SpreadsheetApp.getActiveSpreadsheet().getActiveSheet();
  sh.clear();
  sh.getRange('A1:C5').setValues([
    ['Name', 'Email', 'Joined'],
    [' Asha  Rao ', 'ASHA@Example.com ', '2026-08-01'],
    ['Asha Rao', 'asha@example.com', '2026-08-01'],
    ['Ravi', 'ravi@example.com', ' 2026-12-05 '],
    ['', '', ''],
  ]);
}

function cleanActiveSheet() {
  const sh = SpreadsheetApp.getActiveSheet();
  const values = sh.getDataRange().getValues();
  if (values.length < 2) return;
  const header = values.shift().map(function (h) { return String(h).trim(); });
  const seen = {};
  const out = [];
  values.forEach(function (row) {
    const cleaned = row.map(function (cell) {
      return typeof cell === 'string' ? cell.replace(/\s+/g, ' ').trim() : cell;
    });
    if (cleaned.join('') === '') return; // blank row
    const emailIdx = header.findIndex(function (h) { return h.toLowerCase() === 'email'; });
    if (emailIdx >= 0 && cleaned[emailIdx]) {
      cleaned[emailIdx] = String(cleaned[emailIdx]).toLowerCase();
      if (seen[cleaned[emailIdx]]) return; // duplicate by email
      seen[cleaned[emailIdx]] = true;
    }
    out.push(cleaned);
  });
  sh.clearContents();
  sh.getRange(1, 1, 1, header.length).setValues([header]);
  if (out.length) sh.getRange(2, 1, out.length, header.length).setValues(out);
  SpreadsheetApp.getActiveSpreadsheet().toast('Kept ' + out.length + ' rows, removed ' + (values.length - out.length) + '.');
}

function summariseEmails() {
  const sh = SpreadsheetApp.getActiveSheet();
  const values = sh.getDataRange().getValues();
  const header = values.shift().map(function (h) { return String(h).trim().toLowerCase(); });
  const idx = header.indexOf('email');
  if (idx < 0) throw new Error('No Email column found');
  const counts = {};
  values.forEach(function (row) {
    const email = String(row[idx] || '').trim().toLowerCase();
    if (!email || email.indexOf('@') < 0) return;
    const domain = email.split('@').pop();
    counts[domain] = (counts[domain] || 0) + 1;
  });
  const out = Object.keys(counts).sort().map(function (d) { return [d, counts[d]]; });
  let dest = SpreadsheetApp.getActiveSpreadsheet().getSheetByName('Email Summary');
  if (!dest) dest = SpreadsheetApp.getActiveSpreadsheet().insertSheet('Email Summary');
  dest.clear();
  dest.getRange(1, 1, 1, 2).setValues([['Domain', 'Count']]);
  if (out.length) dest.getRange(2, 1, out.length, 2).setValues(out);
  return out;
}

function emailReport() {
  const summary = summariseEmails();
  const lines = summary.map(function (r) { return r[0] + ': ' + r[1]; });
  const to = EMAIL_TO || Session.getActiveUser().getEmail();
  MailApp.sendEmail(to, 'Email domain summary', lines.join('\n') || 'No emails found');
}
