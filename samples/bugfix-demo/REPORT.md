# Bugfix Sample — `paginate()` off-by-one + missing input validation

**Agent:** Forge · **Files:** `buggy.py`, `fixed.py`, `test_fixed.py`

## Bug report
`paginate(items, page, size)` returns `size + 1` items for every page because the end index is
`page * size + size + 1`. It also silently accepts negative pages and non-positive sizes.

## Reproduce (before fix)
```python
>>> from buggy import paginate
>>> paginate([1, 2, 3, 4, 5], 0, 2)
[1, 2, 3]          # expected [1, 2]
>>> paginate([1, 2, 3, 4, 5], 2, 2)
[5]                # happens to work only at the edge
>>> paginate([1, 2, 3], -1, 2)   # silently slices from the end
```

## Root cause
End index computed as `start + size + 1` instead of `start + size`; no input validation.

## Fix
Return `items[start:start + size]` and validate `page` (int ≥ 0, not bool) and `size` (int ≥ 1).

## Verification
```
pip install pytest && pytest -q portfolio/bugfix-sample/   # 11 tests
```
(`pytest` is not installed in this sandbox; the same assertions were run manually with `python3` and all passed.)

## Deliverable format
Minimal diff, tests, before/after output, no unrelated changes.
