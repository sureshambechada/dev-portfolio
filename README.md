# Developer & Data Portfolio

Small, working samples of the kind of tasks I take on: **bug fixes with tests**, **CSV / Excel data cleaning**,
**web scraping to Excel/CSV**, and **Google Sheets automation**.

Every folder has a README, run instructions and (where it applies) tests.

| Sample | What it shows | Try it |
|---|---|---|
| [CSV Cleaner](samples/csv-cleaner/) | Cleans messy contacts CSV: trims spaces, validates emails, normalises phones and dates, removes duplicates; prints a summary | `python3 clean_csv.py messy_contacts.csv clean_contacts.csv` |
| [Scraper Demo](samples/scraper-demo/) | Polite stdlib web scraper → clean CSV (20 books from books.toscrape.com in the sample) | `python3 scrape_books.py 2 books.csv` |
| [Google Sheets Automation](samples/sheets-automation/) | Apps Script menu: clean sheet, dedupe emails, summarise domains, email report | Paste `Code.gs` in Extensions → Apps Script |
| [Bugfix Demo](samples/bugfix-demo/) | Off-by-one bug + missing validation, fixed with a regression test and before/after report | `python3 -m unittest discover -s samples/bugfix-demo -p 'test_*.py'` |

## Services

1. **Python bug fixes & small scripts** — one clear bug or feature at a time, delivered with a test and a short report.
2. **Web scraping to CSV / Excel** — public pages or APIs, clean columns, rerunnable script.
3. **Excel / Google Sheets automation** — cleanup, dedupe, summaries, reports, Apps Script menus.
4. **Data cleaning & formatting** — CSV/XLSX cleanup, validation, merging files.

## How a job runs

1. You send the file, error message or link, and the exact result you want.
2. I confirm scope, price and delivery time in writing.
3. You get the working files, the script, and how to run/verify it.

No guesswork: if something is out of scope or not possible (login walls, CAPTCHAs, private data), it is stated before starting.
