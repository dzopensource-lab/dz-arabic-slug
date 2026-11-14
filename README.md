# dz-arabic-slug

Convert Arabic text into clean, URL-friendly slugs with proper transliteration.

[![Tests](https://github.com/dzopensource-lab/dz-arabic-slug/actions/workflows/test.yml/badge.svg)](https://github.com/dzopensource-lab/dz-arabic-slug/actions/workflows/test.yml)
[![PyPI](https://img.shields.io/pypi/v/dz-arabic-slug.svg)](https://pypi.org/project/dz-arabic-slug/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Fix the broken Arabic URLs problem in your Django, Flask, or FastAPI project - in one line of code.

## The Problem

Standard slug libraries fail with Arabic:

    slugify("كيف تتعلم البرمجة")  # returns "" (empty!)

This breaks SEO, user experience, and social sharing.

## The Solution

    from dz_arabic_slug import slugify
    slugify("كيف تتعلم البرمجة")
    # returns "kayf-tataealam-albarmaja"

## Installation

    pip install dz-arabic-slug

## Quick Start

### Django

    from django.db import models
    from dz_arabic_slug import slugify

    class Article(models.Model):
        title = models.CharField(max_length=200)
        slug = models.SlugField(unique=True, blank=True)

        def save(self, *args, **kwargs):
            if not self.slug:
                self.slug = slugify(self.title)
            super().save(*args, **kwargs)

### Flask

    from dz_arabic_slug import slugify
    new_article.slug = slugify(new_article.title)

### FastAPI

    from fastapi import FastAPI
    from dz_arabic_slug import slugify

    app = FastAPI()

    @app.post("/articles")
    def create_article(title: str):
        return {"slug": slugify(title)}

### Command-line

    arabic-slug "كيف تتعلم البرمجة"
    # output: kayf-tataealam-albarmaja

## API Reference

### slugify(text, separator="-", max_length=None, allow_arabic=False)

| Parameter | Type | Default | Description |
| :--- | :--- | :--- | :--- |
| text | str | required | Input text |
| separator | str | "-" | Character between words |
| max_length | int | None | Max slug length |
| allow_arabic | bool | False | Keep Arabic chars |

### Examples

    slugify("مرحبا")                        # "marhaba"
    slugify("Hello مرحبا 2024")             # "hello-marhaba-2024"
    slugify("مرحبا بك", separator="_")       # "marhaba_bik"
    slugify("مقال طويل", max_length=10)      # "maqal-tawl"
    slugify("مرحبا", allow_arabic=True)      # "مرحبا"

## Transliteration Table

| Arabic | Latin | Arabic | Latin |
| :---: | :---: | :---: | :---: |
| ا | a | ف | f |
| ب | b | ق | q |
| ت | t | ك | k |
| ث | th | ل | l |
| ج | j | م | m |
| ح | h | ن | n |
| خ | kh | ه | h |
| د | d | و | w |
| ذ | dh | ي | y |
| ر | r | ة | a |
| ز | z | ال | al |
| س | s | لا | la |
| ش | sh | | |
| ص | s | | |
| ض | d | | |
| ط | t | | |
| ظ | z | | |
| ع | a | | |
| غ | gh | | |

Diacritics (tashkeel) are automatically removed.

## Testing

    pytest -v

## Contributing

Contributions are welcome! Please fork, create a branch, add tests, and submit a Pull Request.

## License

MIT (c) 2026 Oussama Boudinar <lionweb01@gmail.com> - dzopensource-lab