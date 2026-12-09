"""Unit tests for the trickyreverse package."""

from typing import Any
from unittest import main

from unittest_parametrize import ParametrizedTestCase, param, parametrize

from trickyreverse import get_tricky_revers


class TestGetTrickyRevers(ParametrizedTestCase):
    """Tests for get_tricky_revers."""

    @parametrize(
        "text,expected",
        [
            param("", "", id="empty"),
            param("qwerty", "ytrewq", id="one_word"),
            param("abcd efgh", "dcba hgfe", id="two_words"),
            param("2a%bcd efg!h", "2d%cba hgf!e", id="fixed_non_letters"),
            param("as01! hgf_0ert", "sa001 tre_0fgh", id="leading_zero_doubled"),
            param("123", "123", id="no_letters"),
            param("0abc", "0cba", id="single_leading_zero"),
            param("ab  cd", "ba  dc", id="double_space"),
        ],
    )
    def test_typical_input(self, text: str, expected: str) -> None:
        """Strings are reversed according to the task rules."""
        self.assertEqual(get_tricky_revers(text), expected)

    @parametrize(
        "value",
        [
            param(None, id="none"),
            param(123, id="int"),
            param(4.5, id="float"),
            param(True, id="bool"),
            param(["abc"], id="list"),
            param(("abc",), id="tuple"),
            param({"a": 1}, id="dict"),
            param(b"abc", id="bytes"),
        ],
    )
    def test_non_string_input(self, value: Any) -> None:
        """Non-string input raises TypeError."""
        with self.assertRaises(TypeError):
            get_tricky_revers(value)


if __name__ == "__main__":
    main()

