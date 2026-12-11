"""Card metadata for the blog index.

Sets on every article:
- `thumbnail`: the `Image:` metadata if present, else the first content image
  that is not a small icon (width or height attribute below MIN_SIZE px).
- `reading_time`: estimated minutes to read, at least 1.
- `lede`: the summary, unless the content already starts with it.
"""
import html
import math
import re

from pelican import signals

MIN_SIZE = 120
WORDS_PER_MINUTE = 200

IMG = re.compile(r'<img\b[^>]*>', re.IGNORECASE)
ATTR = re.compile(r'([a-z-]+)\s*=\s*(?:"([^"]*)"|\'([^\']*)\'|([^\s>]+))', re.IGNORECASE)
TAG = re.compile(r'<[^>]+>')


def _attrs(tag):
    return {m.group(1).lower(): next(g for g in m.groups()[1:] if g is not None) for m in ATTR.finditer(tag)}


def _size(value):
    m = re.match(r'\s*(\d+)', value or '')
    return int(m.group(1)) if m else None


def first_image(html):
    for tag in IMG.findall(html):
        attrs = _attrs(tag)
        src = attrs.get('src')
        if not src:
            continue
        sizes = [s for s in (_size(attrs.get('width')), _size(attrs.get('height'))) if s is not None]
        if sizes and min(sizes) < MIN_SIZE:
            continue
        return src
    return None


def annotate(generator):
    for article in generator.articles:
        content = article.content
        article.thumbnail = getattr(article, 'image', None) or first_image(content)
        text = ' '.join(html.unescape(TAG.sub(' ', content)).split())
        article.reading_time = max(1, math.ceil(len(text.split()) / WORDS_PER_MINUTE))
        summary = ' '.join(html.unescape(TAG.sub(' ', getattr(article, 'summary', '') or '')).split())
        # Show the summary as lede only if the post does not already open with it
        article.lede = summary if summary and not text.startswith(summary[:60]) else None


def register():
    signals.article_generator_finalized.connect(annotate)
