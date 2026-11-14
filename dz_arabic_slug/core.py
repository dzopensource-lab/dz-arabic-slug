# Copyright (c) 2026 Oussama Boudinar <lionweb01@gmail.com>
# SPDX-License-Identifier: MIT
"""Core slugify function."""

import re
import unicodedata

from dz_arabic_slug.mapping import ARABIC_TO_LATIN, COMBINATIONS

_ARABIC_RANGE = re.compile(r"[\u0600-\u06FF]+")
_NON_WORD = re.compile(r"[^\w\s-]")
_MULTI_DASH = re.compile(r"[-\s]+")


def _is_arabic(char):
    return bool(_ARABIC_RANGE.match(char))


def _transliterate(text):
    for arabic, latin in COMBINATIONS.items():
        text = text.replace(arabic, latin)

    result = []
    for char in text:
        if _is_arabic(char):
            result.append(ARABIC_TO_LATIN.get(char, ""))
        else:
            result.append(char)

    return "".join(result)


def slugify(text, separator="-", max_length=None, allow_arabic=False):
    """Convert text into a URL-friendly slug.

    Args:
        text: Input text (Arabic, Latin, or mixed).
        separator: Character to separate words (default: "-").
        max_length: Maximum slug length (default: None = unlimited).
        allow_arabic: Keep Arabic characters instead of transliterating.

    Returns:
        A URL-safe slug.
    """
    if not text:
        return ""

    text = unicodedata.normalize("NFKD", text)

    if not allow_arabic:
        text = _transliterate(text)

    text = _NON_WORD.sub("", text)
    text = _MULTI_DASH.sub(separator, text).strip(separator)
    text = text.lower()

    if max_length and len(text) > max_length:
        text = text[:max_length].rstrip(separator)

    return text