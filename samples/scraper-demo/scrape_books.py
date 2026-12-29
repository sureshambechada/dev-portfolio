#!/usr/bin/env python3
"""Scrape book listings from books.toscrape.com into a CSV.

Usage:
    python3 scrape_books.py [pages] [output.csv]

Why this demo: it shows the same pattern used for most "scrape a website into
Excel/CSV" jobs — polite crawl with a small delay, resilient parsing, clean
column names, and a CSV that opens directly in Excel.

Only the Python standard library is used.
"""
from __future__ import annotations

import csv
import re
import sys
import time
import urllib.request
from html.parser import HTMLParser
from urllib.parse import urljoin

BASE = "https://books.toscrape.com/"
HEADERS = {"User-Agent": "Mozilla/5.0 (portfolio demo; polite scraper)"}
RATING_WORDS = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}


def fetch(url: str) -> str:
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read().decode("utf-8", errors="replace")


class BookListParser(HTMLParser):
    """Collects product cards (title, price, rating, availability, link) and the next-page link."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.books: list[dict] = []
        self.next_page: str | None = None
        self._stack: list[str] = []
        self._cur: dict | None = None
        self._depth = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        a = dict(attrs)
        cls = a.get("class") or ""
        if tag == "article" and "product_pod" in cls:
            self._cur = {"title": "", "price": "", "rating": "", "availability": "", "url": ""}
            self._depth = 1
            return
        if self._cur is not None:
            self._depth += 1
            if tag == "a" and self._cur["url"] == "" and a.get("href"):
                self._cur["url"] = urljoin(BASE + "catalogue/", a["href"])
            if tag == "p" and "star-rating" in cls:
                for word, num in RATING_WORDS.items():
                    if word in cls:
                        self._cur["rating"] = str(num)
            if tag == "img" and a.get("alt"):
                self._cur["title"] = a["alt"].strip()
            self._stack.append(tag)
        if tag == "li" and "next" in cls:
            self._pending_next = True
        if tag == "a" and getattr(self, "_pending_next", False) and a.get("href"):
            self.next_page = a["href"]
            self._pending_next = False

    def handle_endtag(self, tag: str) -> None:
        if self._cur is not None:
            self._depth -= 1
            if self._stack:
                self._stack.pop()
            if self._depth <= 0:
                b = self._cur
                b["title"] = re.sub(r"\s+", " ", b["title"]).strip()
                b["price"] = re.sub(r"[^0-9.]", "", b["price"])
                b["availability"] = re.sub(r"\s+", " ", b["availability"]).strip()
                self.books.append(b)
                self._cur = None
        if tag == "li":
            self._pending_next = False

    def handle_data(self, data: str) -> None:
        if self._cur is None:
            return
        text = data.strip()
        if not text:
            return
        if text.startswith("£"):
            self._cur["price"] = text
        elif "In stock" in text or "Out of stock" in text:
            self._cur["availability"] = text


def scrape(pages: int) -> list[dict]:
    url = BASE + "catalogue/page-1.html"
    rows: list[dict] = []
    for page in range(1, pages + 1):
        parser = BookListParser()
        parser.feed(fetch(url))
        rows.extend(parser.books)
        print(f"page {page}: {len(parser.books)} books", file=sys.stderr)
        if not parser.next_page:
            break
        url = urljoin(url, parser.next_page)
        time.sleep(0.5)
    return rows


def main(argv: list[str]) -> int:
    pages = int(argv[1]) if len(argv) > 1 else 2
    out = argv[2] if len(argv) > 2 else "books.csv"
    rows = scrape(pages)
    with open(out, "w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=["title", "price_gbp", "rating_out_of_5", "availability", "url"])
        writer.writeheader()
        for r in rows:
            writer.writerow({
                "title": r["title"],
                "price_gbp": r["price"],
                "rating_out_of_5": r["rating"],
                "availability": r["availability"],
                "url": r["url"],
            })
    print(f"wrote {len(rows)} rows to {out}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
