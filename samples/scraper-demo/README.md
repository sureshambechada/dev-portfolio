# Scraper Demo — public website → clean CSV

`scrape_books.py` crawls `books.toscrape.com` (a public demo bookstore), follows the "next" link,
and writes a clean CSV: `title, price_gbp, rating_out_of_5, availability, url`.

**Run**

```bash
python3 scrape_books.py 2 books.csv      # 2 pages = 40 rows (default is 2)
python3 scrape_books.py 5 books.csv      # 5 pages = 100 rows
```

The checked-in `sample_books.csv` is real output from page 1 (20 rows).

**Notes**

- Only the Python standard library is used (`urllib`, `html.parser`, `csv`).
- Politeness: one request at a time, 0.5 s delay between pages, custom User-Agent.
- Parse targets (product card, price, star rating, stock text, next link) live in `BookListParser`
  and can be swapped for another site's markup.
- Works on static HTML sites. Sites behind login, heavy JavaScript or CAPTCHAs need a different
  approach (headless browser or official API) — that gets scoped before starting.
