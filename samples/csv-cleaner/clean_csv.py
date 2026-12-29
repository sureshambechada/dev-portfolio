#!/usr/bin/env python3
"""Clean a messy contacts CSV.

Usage:
    python3 clean_csv.py input.csv output.csv

What it does
- trims whitespace on every cell
- lowercases emails and checks they look valid (invalid emails are dropped to the report)
- normalises phone numbers to digits (keeps a leading + if present)
- normalises dates to YYYY-MM-DD when they match common formats
- drops exact duplicate rows and rows duplicated by email (first one wins)
- prints a short summary report to stderr

Only the Python standard library is used.
"""
from __future__ import annotations

import csv
import re
import sys
from datetime import datetime
from pathlib import Path

EMAIL_RE = re.compile(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$")
DATE_FORMATS = ("%Y-%m-%d", "%d/%m/%Y", "%m/%d/%Y", "%d-%m-%Y", "%d %b %Y", "%b %d, %Y")


def clean_text(value: str) -> str:
    text = "" if value is None else str(value)
    return re.sub(r"\s+", " ", text.replace("\xa0", " ")).strip()


def clean_email(value: str) -> tuple[str, bool]:
    email = clean_text(value).lower()
    return email, bool(EMAIL_RE.match(email))


def clean_phone(value: str) -> str:
    raw = clean_text(value)
    digits = re.sub(r"\D", "", raw)
    if not digits:
        return ""
    return ("+" if raw.startswith("+") else "") + digits


def clean_date(value: str) -> str:
    raw = clean_text(value)
    if not raw:
        return ""
    for fmt in DATE_FORMATS:
        try:
            return datetime.strptime(raw, fmt).strftime("%Y-%m-%d")
        except ValueError:
            continue
    return raw


def clean_rows(rows: list[dict]) -> tuple[list[dict], dict]:
    stats = {"rows_in": len(rows), "rows_out": 0, "bad_email": 0, "duplicates": 0}
    seen_rows: set[tuple] = set()
    seen_emails: set[str] = set()
    out: list[dict] = []

    for row in rows:
        cleaned: dict[str, str] = {}
        for key, value in row.items():
            if key is None:  # extra unheaded cells (e.g. a stray comma row)
                continue
            k = clean_text(key).lower()
            v = clean_text(value)
            if k == "email":
                v, ok = clean_email(v)
                if v and not ok:
                    stats["bad_email"] += 1
                    v = ""
            elif k in {"phone", "mobile", "contact"}:
                v = clean_phone(v)
            elif k in {"date", "joined", "signup_date"}:
                v = clean_date(v)
            cleaned[k] = v

        # drop fully empty rows
        if not any(cleaned.values()):
            continue

        signature = tuple(cleaned.get(k, "") for k in sorted(cleaned))
        email = cleaned.get("email", "")
        if signature in seen_rows or (email and email in seen_emails):
            stats["duplicates"] += 1
            continue
        seen_rows.add(signature)
        if email:
            seen_emails.add(email)
        out.append(cleaned)

    stats["rows_out"] = len(out)
    return out, stats


def main(argv: list[str]) -> int:
    if len(argv) != 3:
        print("usage: python3 clean_csv.py input.csv output.csv", file=sys.stderr)
        return 2
    src, dst = Path(argv[1]), Path(argv[2])
    with src.open(newline="", encoding="utf-8-sig") as fh:
        rows = list(csv.DictReader(fh))
    out, stats = clean_rows(rows)
    fieldnames = sorted({k for row in out for k in row}) or ["email"]
    with dst.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(out)
    print(
        f"rows in: {stats['rows_in']} | rows out: {stats['rows_out']} | "
        f"duplicates removed: {stats['duplicates']} | bad emails cleared: {stats['bad_email']}",
        file=sys.stderr,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
