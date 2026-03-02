import unittest

from expanding import expand_numeric_ranges


class ExpandNumericRangesTests(unittest.TestCase):
    def test_inclusive_upper_bound(self) -> None:
        self.assertEqual(expand_numeric_ranges("1-3"), [1, 2, 3])

    def test_mixed_segments(self) -> None:
        self.assertEqual(expand_numeric_ranges("1-2, 4, 6-7"), [1, 2, 4, 6, 7])

    def test_duplicate_values_are_deduped_and_sorted(self) -> None:
        self.assertEqual(expand_numeric_ranges("3,1-3"), [1, 2, 3])

    def test_empty_input(self) -> None:
        self.assertEqual(expand_numeric_ranges("  "), [])

    def test_invalid_reverse_range(self) -> None:
        with self.assertRaises(ValueError):
            expand_numeric_ranges("9-4")


if __name__ == "__main__":
    unittest.main()
