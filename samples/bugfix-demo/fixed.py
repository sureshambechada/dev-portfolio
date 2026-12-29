"""Fixed version: correct bounds, validates inputs, empty result for out-of-range pages."""
from typing import List, TypeVar

T = TypeVar("T")


def paginate(items: List[T], page: int, size: int) -> List[T]:
    """Return a slice of ``items``.

    ``page`` is zero-based and must be >= 0; ``size`` must be >= 1.
    Pages past the end return an empty list.
    """
    if not isinstance(page, int) or isinstance(page, bool) or page < 0:
        raise ValueError("page must be a non-negative integer")
    if not isinstance(size, int) or isinstance(size, bool) or size < 1:
        raise ValueError("size must be a positive integer")
    start = page * size
    return items[start:start + size]
