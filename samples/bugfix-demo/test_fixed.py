import unittest

from buggy import paginate as buggy_paginate
from fixed import paginate


class PaginateTests(unittest.TestCase):
    def test_first_page(self):
        self.assertEqual(paginate([1, 2, 3, 4, 5], 0, 2), [1, 2])

    def test_middle_page(self):
        self.assertEqual(paginate([1, 2, 3, 4, 5], 1, 2), [3, 4])

    def test_last_partial_page(self):
        self.assertEqual(paginate([1, 2, 3, 4, 5], 2, 2), [5])

    def test_page_past_end_is_empty(self):
        self.assertEqual(paginate([1, 2, 3], 10, 2), [])

    def test_empty_items(self):
        self.assertEqual(paginate([], 0, 5), [])

    def test_invalid_arguments(self):
        for page, size in [(-1, 2), (0, 0), (0, -3), (True, 2), (0, "2")]:
            with self.subTest(page=page, size=size):
                with self.assertRaises(ValueError):
                    paginate([1, 2, 3], page, size)

    def test_buggy_off_by_one_reproduced(self):
        """Regression evidence: the buggy version returned 3 items for size=2."""
        self.assertEqual(len(buggy_paginate([1, 2, 3, 4, 5], 0, 2)), 3)


if __name__ == "__main__":
    unittest.main()
