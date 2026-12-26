"""Auto-QA: CJK brackets left around Vietnamese text (si_translation_*.md, Dấu câu).

Chinese, Japanese and Korean mark titles with `《》` and quotes with `「」` / `『』`. A Vietnamese translation sets a
title in italics and quotes with `“ ”` / `‘ ’`, so such a bracket pair is only right where it keeps CJK text
verbatim (a reference kept in the original, a quoted sentence). A pair whose content has letters but no CJK
character, such as `《Anh đồng bách vấn》`, is a bracket the translation forgot to convert.

Only visible text counts: `<script>`, `<style>`, `<pre>`, `<code>`, `<textarea>` and comments are skipped, and the
text of a page is read across inline tags (`《<em>…</em>》`).
"""

from __future__ import annotations

import re
from html.parser import HTMLParser

from cjk_text import CJK_CHARS, CJK_RX  # Han, kana and hangul: a bracket around any of them is kept on purpose

_PAGE_ID_RX = re.compile(r"^pdf-page-\d+$")
_SKIP_TAGS = frozenset({"script", "style", "pre", "code", "textarea"})
_LETTER_RX = re.compile(r"[^\W\d_]")
_VI_ACCENT_RX = re.compile(
    r"[àáạảãâầấậẩẫăằắặẳẵèéẹẻẽêềếệểễìíịỉĩòóọỏõôồốộổỗơờớợởỡùúụủũưừứựửữỳýỵỷỹđ"
    r"ÀÁẠẢÃÂẦẤẬẨẪĂẰẮẶẲẴÈÉẸẺẼÊỀẾỆỂỄÌÍỊỈĨÒÓỌỎÕÔỒỐỘỔỖƠỜỚỢỞỠÙÚỤỦŨƯỪỨỰỬỮỲÝỴỶỸĐ]"
)
_CJK_BEFORE_BRACKET_RX = re.compile(rf"[{CJK_CHARS}][A-Za-z0-9._\-/]*$")
_CJK_AFTER_BRACKET_RX = re.compile(rf"^[A-Za-z0-9._\-/]*[{CJK_CHARS}]")
_PAIRS = (("《", "》"), ("「", "」"), ("『", "』"))
_PAIR_RXS = tuple(re.compile(re.escape(o) + r"([^" + re.escape(o + c) + r"]{1,200})" + re.escape(c)) for o, c in _PAIRS)
_SAMPLE_LIMIT = 8


class _PageTextScanner(HTMLParser):
    """Collect the visible text of each `pdf-page-N` section (text outside a section goes under "")."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.pages: dict[str, list[str]] = {}
        self._page = ""
        self._skip_depth = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag in _SKIP_TAGS:
            self._skip_depth += 1
            return
        if tag == "section":
            page_id = (dict(attrs).get("id") or "").strip()
            if _PAGE_ID_RX.match(page_id):
                self._page = page_id

    def handle_endtag(self, tag: str) -> None:
        if tag in _SKIP_TAGS and self._skip_depth:
            self._skip_depth -= 1

    def handle_data(self, data: str) -> None:
        if not self._skip_depth:
            self.pages.setdefault(self._page, []).append(data)


def _is_nested_in_cjk_text(text: str, start: int, end: int, inner: str) -> bool:
    """True when an ASCII/Latin name inside CJK brackets sits directly inside verbatim CJK text
    (e.g. `OpenAI「Operator」を発表` or `生成AI「tsuzumi」等`), never Vietnamese prose."""
    if _VI_ACCENT_RX.search(inner):
        return False
    before = text[max(0, start - 24) : start]
    after = text[end : end + 24]
    return bool(_CJK_BEFORE_BRACKET_RX.search(before) or _CJK_AFTER_BRACKET_RX.match(after))


def find_unconverted_cjk_brackets(html_text: str) -> list[tuple[str, str]]:
    """Return `(page id, bracketed text)` for every `《》` / `「」` / `『』` pair around text with no CJK character."""
    scanner = _PageTextScanner()
    scanner.feed(html_text)
    scanner.close()
    hits: list[tuple[str, str]] = []
    for page, chunks in scanner.pages.items():
        text = "".join(chunks)
        for rx in _PAIR_RXS:
            for m in rx.finditer(text):
                inner = m.group(1)
                if _LETTER_RX.search(inner) and not CJK_RX.search(inner):
                    if _is_nested_in_cjk_text(text, m.start(), m.end(), inner):
                        continue
                    hits.append((page, m.group(0)))
    return hits


def find_cjk_bracket_issues(html_text: str) -> list[str]:
    """Auto-QA message for CJK brackets left around Vietnamese text, or [] when there are none."""
    hits = find_unconverted_cjk_brackets(html_text)
    if not hits:
        return []
    pages = list(dict.fromkeys(p for p, _ in hits if p))
    samples = list(dict.fromkeys(" ".join(t.split()) for _, t in hits))
    shown = ", ".join(samples[:_SAMPLE_LIMIT]) + (f" (+{len(samples) - _SAMPLE_LIMIT} more)" if len(samples) > _SAMPLE_LIMIT else "")
    where = f" on pages: {', '.join(pages)}" if pages else ""
    return [
        f"Found {len(hits)} CJK bracket pair(s) 《》/「」/『』 around Vietnamese text{where} "
        "(set a translated book/journal title in italics, e.g. <em>Anh đồng bách vấn</em>, and a translated quote "
        "in “ ”; keep these brackets only around CJK text kept verbatim): " + shown
    ]
