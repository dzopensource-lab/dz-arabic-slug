# Copyright (c) 2026 Oussama Boudinar <lionweb01@gmail.com>
# SPDX-License-Identifier: MIT
"""Command-line interface for dz-arabic-slug."""

import sys

from dz_arabic_slug import __author__, __email__, __version__
from dz_arabic_slug.core import slugify


def main():
    """Convert Arabic text from command line to slug."""
    if len(sys.argv) < 2:
        print(f"dz-arabic-slug v{__version__}")
        print(f"Author: {__author__} <{__email__}>")
        print("License: MIT")
        print()
        print('Usage: arabic-slug "text"')
        sys.exit(1)

    text = " ".join(sys.argv[1:])
    print(slugify(text))


if __name__ == "__main__":
    main()