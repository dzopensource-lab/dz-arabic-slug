# Copyright (c) 2026 Oussama Boudinar <lionweb01@gmail.com>
# SPDX-License-Identifier: MIT
"""Arabic to Latin transliteration mapping."""

ARABIC_TO_LATIN = {
    "ا": "a", "أ": "a", "إ": "i", "آ": "aa",
    "ب": "b", "ت": "t", "ث": "th",
    "ج": "j", "ح": "h", "خ": "kh",
    "د": "d", "ذ": "dh",
    "ر": "r", "ز": "z",
    "س": "s", "ش": "sh",
    "ص": "s", "ض": "d",
    "ط": "t", "ظ": "z",
    "ع": "a", "غ": "gh",
    "ف": "f", "ق": "q",
    "ك": "k", "ل": "l",
    "م": "m", "ن": "n",
    "ه": "h", "و": "w", "ي": "y",
    "ى": "a", "ة": "a", "ء": "", "ؤ": "w", "ئ": "y",
    "َ": "", "ُ": "", "ِ": "", "ْ": "", "ّ": "", "ً": "", "ٌ": "", "ٍ": "",
    "ـ": "",
}

COMBINATIONS = {
    "لا": "la", "لأ": "la", "لإ": "li", "لآ": "laa",
    "ال": "al",
}