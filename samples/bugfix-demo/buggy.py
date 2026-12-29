"""Buggy version: paginate(items, page, size) has an off-by-one page bug and crashes on bad input."""
from typing import List


def paginate(items: List[int], page: int, size: int) -> List[int]:
    start = page * size
    end = page * size + size + 1
    return items[start:end]
