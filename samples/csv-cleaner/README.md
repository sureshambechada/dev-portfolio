# CSV Cleaner — demo

Cleans a messy contacts CSV with only the Python standard library.

**Run**

```bash
python3 clean_csv.py messy_contacts.csv clean_contacts.csv
python3 -m unittest -q test_clean_csv.py
```

**Input → output**

- `messy_contacts.csv` → `clean_contacts.csv`
- summary printed to stderr: rows in / out, duplicates removed, bad emails cleared

**What it fixes**

| Problem | Result |
|---|---|
| Extra spaces / non-breaking spaces | trimmed and collapsed |
| `ASHA@Example.com` | `asha@example.com` |
| Invalid email like `bad@@example` | cleared from the row, counted in the report |
| `+91 90000 00001`, `(080) 2222 3333` | `+919000000001`, `08022223333` |
| `01/08/2026`, `5 Dec 2026` | `2026-08-01`, `2026-12-05` |
| Duplicate rows / same email twice | first row kept, rest removed |
| Blank rows | dropped |

Tested with `unittest` (5 tests). Works on any CSV with these column names; column order and extra columns are preserved.
