"""Utilities for expanding compact numeric range expressions."""

from __future__ import annotations


def expand_numeric_ranges(spec: str) -> list[int]:
    """Expand a comma-separated numeric range spec into a sorted list of ints.

    Examples:
        "1-3,8,10-11" -> [1, 2, 3, 8, 10, 11]

    The upper bound of a range is inclusive.
    """

    if not spec or not spec.strip():
        return []

    values: set[int] = set()

    for raw_segment in spec.split(","):
        segment = raw_segment.strip()
        if not segment:
            continue

        if "-" in segment:
            left, right = segment.split("-", 1)
            start = int(left.strip())
            end = int(right.strip())
            if end < start:
                raise ValueError(f"Range end {end} cannot be less than start {start}")

            # Inclusive upper bound to avoid dropping the final value.
            values.update(range(start, end + 1))
        else:
            values.add(int(segment))

    return sorted(values)
