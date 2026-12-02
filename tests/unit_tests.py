"""Unit tests for the trickyreverse package."""

import unittest

from trickyreverse import get_tricky_revers


class TestGetTrickyRevers(unittest.TestCase):
    """Tests for get_tricky_revers."""

    def test_typical_input(self) -> None:
        """Strings are reversed according to the task rules."""
        cases = (
            ("", ""),
            ("qwerty", "ytrewq"),
            ("abcd efgh", "dcba hgfe"),
            ("2a%bcd efg!h", "2d%cba hgf!e"),
            ("as01! hgf_0ert", "sa001 tre_0fgh"),
            ("123", "123"),
            ("0abc", "0cba"),
            ("ab  cd", "ba  dc"),
        )
        for text, expected in cases:
            with self.subTest(text=text):
                self.assertEqual(get_tricky_revers(text), expected)

    def test_non_string_input(self) -> None:
        """Non-string input raises TypeError."""
        cases = (None, 123, 4.5, True, ["abc"], ("abc",), {"a": 1}, b"abc")
        for value in cases:
            with self.subTest(value=value):
                with self.assertRaises(TypeError):
                    get_tricky_revers(value)


if __name__ == "__main__":
    unittest.main()
