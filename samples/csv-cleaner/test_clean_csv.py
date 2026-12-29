import unittest

from clean_csv import clean_date, clean_email, clean_phone, clean_rows


class CleanCsvTests(unittest.TestCase):
    def test_email(self):
        self.assertEqual(clean_email("  John.Doe@Example.COM "), ("john.doe@example.com", True))
        self.assertEqual(clean_email("not-an-email"), ("not-an-email", False))

    def test_phone(self):
        self.assertEqual(clean_phone("+91 98765-43210"), "+919876543210")
        self.assertEqual(clean_phone("(044) 1234 5678"), "04412345678")
        self.assertEqual(clean_phone("   "), "")

    def test_date(self):
        self.assertEqual(clean_date("29/12/2026"), "2026-12-29")
        self.assertEqual(clean_date("29 Dec 2026"), "2026-12-29")
        self.assertEqual(clean_date("2026-12-29"), "2026-12-29")
        self.assertEqual(clean_date("unknown"), "unknown")

    def test_clean_rows_dedupes_and_normalises(self):
        rows = [
            {"Name": " Asha  Rao ", "Email": "ASHA@Example.com", "Phone": "+91 90000 00001", "Joined": "01/08/2026"},
            {"Name": "Asha Rao", "Email": "asha@example.com", "Phone": "+91 90000 00001", "Joined": "01/08/2026"},
            {"Name": "Ravi", "Email": "ravi@example.com", "Phone": "(080) 2222 3333", "Joined": "5 Dec 2026"},
            {"Name": "Bad", "Email": "bad@@example", "Phone": "123", "Joined": "2026-12-01"},
            {"Name": "   ", "Email": " ", "Phone": "", "Joined": ""},
        ]
        out, stats = clean_rows(rows)
        self.assertEqual(stats["rows_in"], 5)
        self.assertEqual(stats["rows_out"], 3)
        self.assertEqual(stats["duplicates"], 1)
        self.assertEqual(stats["bad_email"], 1)
        self.assertEqual(out[0], {"name": "Asha Rao", "email": "asha@example.com", "phone": "+919000000001", "joined": "2026-08-01"})
        self.assertEqual(out[1]["joined"], "2026-12-05")
        self.assertEqual(out[2]["email"], "")


if __name__ == "__main__":
    unittest.main()
