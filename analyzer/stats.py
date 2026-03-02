from typing import Dict


def count_characters(text: str) -> int:
    return len(text)


def count_words(text: str) -> int:
    words = text.split()
    return len(words)


def count_lines(text: str) -> int:
    lines = text.splitlines()
    return len(lines)