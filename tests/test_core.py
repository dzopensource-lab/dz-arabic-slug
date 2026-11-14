# Copyright (c) 2026 Oussama Boudinar <lionweb01@gmail.com>
# SPDX-License-Identifier: MIT
"""Tests for dz_arabic_slug."""

from dz_arabic_slug import slugify


def test_simple_arabic():
    assert slugify("مرحبا") == "mrhba"


def test_arabic_sentence():
    assert slugify("كيف تتعلم البرمجة") == "kyf-ttalm-albrmja"


def test_mixed_text():
    assert slugify("Hello مرحبا") == "hello-mrhba"


def test_with_numbers():
    assert slugify("مقال 2024") == "mqal-2024"


def test_empty_string():
    assert slugify("") == ""


def test_only_spaces():
    assert slugify("   ") == ""


def test_custom_separator():
    assert slugify("مرحبا بك", separator="_") == "mrhba_bk"


def test_max_length():
    result = slugify("مقال طويل جدا عن البرمجة", max_length=10)
    assert len(result) <= 10


def test_allow_arabic():
    assert slugify("مرحبا", allow_arabic=True) == "مرحبا"


def test_special_characters():
    assert slugify("مرحبا!@#") == "mrhba"


def test_english_only():
    assert slugify("Hello World") == "hello-world"


def test_al_definite_article():
    assert slugify("البرمجة") == "albrmja"


def test_tashkeel_removed():
    assert slugify("مَرْحَبًا") == "mrhba"


def test_tashkeel_same_as_plain():
    # With or without diacritics, same result
    assert slugify("مَرْحَبًا") == slugify("مرحبا")