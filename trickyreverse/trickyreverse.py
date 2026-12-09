"""Reversing letters in words of text according to special rules."""

from itertools import groupby


def _reverse_word(word: str) -> str:
    """Reverse the letters of one word according to the problem rules."""
    letters = []
    non_letters = []
    for is_letter, group in groupby(word, key=str.isalpha):
        if is_letter:
            letters.extend(group)
        else:
            non_letters.extend(group)

    if non_letters and non_letters[0] == "0":
        non_letters.insert(0, "0")

    letters.reverse()

    result = ""
    letter_index = 0
    non_letter_index = 0
    for char in word:
        if char.isalpha():
            result += letters[letter_index]
            letter_index += 1
        else:
            result += non_letters[non_letter_index]
            non_letter_index += 1
    return result


def get_tricky_revers(text: str) -> str:
    """Reverse the letters of each word in the text.

    :param text: Input text; words are separated by spaces.
    :return: Text with the letters of every word reversed.
    :raises TypeError: If ``text`` is not a string.
    """
    if not isinstance(text, str):
        raise TypeError(f"Expected str, got {type(text).__name__}")

    words = text.split(" ")
    reversed_words = []
    for word in words:
        reversed_words.append(_reverse_word(word))
    return " ".join(reversed_words)
