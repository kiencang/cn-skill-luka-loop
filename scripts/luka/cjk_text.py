"""CJK character classes, diacritic stripping and the CJK word ratio, shared by every script handling CJK text.

- `HAN_CHARS`: Chinese / Han ideographs — CJK Unified Ideographs, Extension A, the Compatibility Ideographs block and
  planes 2–3 (Extensions B–I and the Compatibility Supplement, where the rare characters of classical and medical
  books live).
- `KANA_CHARS`: Japanese Hiragana and Katakana letters, iteration marks, and the prolonged sound mark `ー` (U+30FC),
  excluding punctuation such as the middle dot `・` (U+30FB) and double hyphen `゠` (U+30A0).
- `HANGUL_CHARS`: Modern Korean Hangul syllables (U+AC00..U+D7AF).
- `CJK_FILENAME_CHARS`: `HAN_CHARS + KANA_CHARS + HANGUL_CHARS` — CJK characters preserved in output and chapter
  filenames (and width estimates).
- `HAN_KANA_CHARS`: `HAN_CHARS + KANA_CHARS` — spaceless CJK scripts (Chinese and Japanese) where character-pair
  tokenization and character-based word budgets apply.
- `CJK_CHARS`: `HAN_CHARS` plus full kana block and Hangul, for checks that must not mistake any CJK script for
  Latin text (figure detector word counts, the CJK-bracket Auto-QA check).
- `CJK_CHARS_PER_WORD`: Chinese and Japanese have no spaces between words; a word is ~1.5–2 characters on average,
  so a run of spaceless CJK characters counts as one word per this many characters wherever a word budget applies.

The class strings are meant to go inside a regex character class: `f"[{CJK_FILENAME_CHARS}]"`.
"""

from __future__ import annotations

import re
import unicodedata
from collections.abc import Callable
from typing import Any

HAN_CHARS = "㐀-䶿一-鿿豈-﫿\U00020000-\U0003ffff"
KANA_CHARS = "ぁ-ゖゝ-ゟァ-ヺー-ヿ"
HANGUL_CHARS = "가-힯"
HAN_KANA_CHARS = HAN_CHARS + KANA_CHARS
CJK_FILENAME_CHARS = HAN_CHARS + KANA_CHARS + HANGUL_CHARS
CJK_CHARS = HAN_CHARS + "぀-ヿ가-힯"

HAN_RX = re.compile(f"[{HAN_CHARS}]")
KANA_LETTER_RX = re.compile(r"[ぁ-ゖァ-ヺ]")
HAN_KANA_RX = re.compile(f"[{HAN_KANA_CHARS}]")
HANGUL_RX = re.compile(f"[{HANGUL_CHARS}]")
CJK_FILENAME_RX = re.compile(f"[{CJK_FILENAME_CHARS}]")
CJK_RX = re.compile(f"[{CJK_CHARS}]")
CJK_CHARS_PER_WORD = 1.7

TRANSLATION_GUIDE_BY_LANG: dict[str, str] = {
    "zh": "si_translation_zh.md",
    "ja": "si_translation_ja.md",
    "ko": "si_translation_ko.md",
}


def strip_latin_diacritics(text: str, *, compatibility: bool = False) -> str:
    """Strip combining diacritics from non-CJK characters while preserving CJK in NFC/NFKC.

    Running NFKD across an entire string splits Korean Hangul syllables into Jamo (U+1100..U+11FF)
    and strips Japanese kana dakuten/handakuten (U+3099/U+309A, category `Mn`). Normalizing to
    NFC/NFKC first keeps Hangul and kana intact (even if the input was macOS NFD) while folding
    compatibility forms (fullwidth digits, halfwidth katakana, CJK compatibility ideographs).
    """
    s = unicodedata.normalize("NFKC" if compatibility else "NFC", text)
    out: list[str] = []
    for ch in s:
        if CJK_FILENAME_RX.match(ch):
            out.append(ch)
        else:
            decomp = unicodedata.normalize("NFKD", ch)
            out.append("".join(c for c in decomp if unicodedata.category(c) != "Mn"))
    return "".join(out)


def sample_body_page_indices(total_pages: int, sample_count: int = 5) -> list[int]:
    """Return up to `sample_count` 0-based body-page indices, skipping cover/front pages when possible."""
    if total_pages <= 0 or sample_count <= 0:
        return []
    if total_pages <= sample_count:
        return list(range(total_pages))
    if total_pages <= 12:
        lo, hi = 1, total_pages - 1
    else:
        lo, hi = int(total_pages * 0.15), int(total_pages * 0.85)
    if hi - lo + 1 <= sample_count:
        return list(range(lo, hi + 1))
    if sample_count == 1:
        return [(lo + hi) // 2]
    step = (hi - lo) / float(sample_count - 1)
    indices: list[int] = []
    for k in range(sample_count):
        idx = int(round(lo + k * step))
        if idx not in indices:
            indices.append(idx)
    return indices


def detect_cjk_language_from_text(text: str) -> str:
    """Classify body text as `'zh'`, `'ja'`, `'ko'`, or `'unknown'` using Unicode CJK script counts."""
    if not text:
        return "unknown"
    norm = unicodedata.normalize("NFKC", text)
    han = len(HAN_RX.findall(norm))
    kana = len(KANA_LETTER_RX.findall(norm))
    hangul = len(HANGUL_RX.findall(norm))
    total_cjk = han + kana + hangul
    if total_cjk < 20:
        return "unknown"
    hangul_ratio = hangul / float(total_cjk)
    kana_ratio = kana / float(total_cjk)
    # Genuinely bilingual JA+KO text: let the Agent decide visually rather than guessing.
    if hangul_ratio >= 0.20 and kana_ratio >= 0.20:
        return "unknown"
    if hangul >= 15 and hangul_ratio >= 0.20:
        return "ko"
    if kana >= 10 and kana_ratio >= 0.08:
        return "ja"
    if han >= 20:
        return "zh"
    return "unknown"


def detect_cjk_language(
    doc: Any,
    *,
    sample_count: int = 5,
    skip_page: Callable[[Any], bool] | None = None,
) -> str:
    """Detect the main CJK body language (`'zh'`, `'ja'`, `'ko'`, or `'unknown'`) across up to 5 body pages."""
    total_pages = len(doc)
    if total_pages <= 0:
        return "unknown"

    def _read_pages(indices: list[int]) -> str:
        chunks: list[str] = []
        for idx in indices:
            page = doc[idx]
            if skip_page is not None and skip_page(page):
                continue
            txt = page.get_text("text") or ""
            if txt:
                chunks.append(txt)
        return "\n".join(chunks)

    primary = sample_body_page_indices(total_pages, sample_count=sample_count)
    combined = _read_pages(primary)
    lang = detect_cjk_language_from_text(combined)
    if lang != "unknown" or total_pages <= len(primary):
        return lang

    # If the 5 primary body pages were mostly images/blank (or heavy skipped pages), probe up to 5 fallback pages.
    used = set(primary)
    fallback_candidates = [0, total_pages // 2, total_pages // 4, (3 * total_pages) // 4, total_pages - 1]
    extras = [p for p in fallback_candidates if 0 <= p < total_pages and p not in used]
    if not extras:
        return "unknown"
    extra_text = _read_pages(extras[:sample_count])
    if not extra_text:
        return "unknown"
    return detect_cjk_language_from_text(combined + "\n" + extra_text)
