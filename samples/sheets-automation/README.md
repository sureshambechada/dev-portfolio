# Google Sheets automation demo (Apps Script)

`Code.gs` adds a **Data Tools** menu to any Google Sheet:

- **Clean active sheet** — trims spaces, removes blank rows and duplicate emails (first row wins).
- **Summarise emails** — counts rows per email domain into an `Email Summary` sheet.
- **Email report** — sends that summary to the sheet owner (or `EMAIL_TO`).

**Try it**

1. Open a Google Sheet → Extensions → Apps Script → paste `Code.gs` → Save.
2. Run `setupDemo()` once (authorise the script), reload the sheet.
3. Use the **Data Tools** menu → Clean active sheet.

This is the pattern used for real "fix my Google Sheet / automate my report" jobs: a menu, no manual copy-paste, safe re-runs.
