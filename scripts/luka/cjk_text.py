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

HAN_CHARS = "㐀-䶿一-鿿豈-﫿\U00020000-\U0003ffff"
KANA_CHARS = "ぁ-ゖゝ-ゟァ-ヺー-ヿ"
HANGUL_CHARS = "가-힯"
HAN_KANA_CHARS = HAN_CHARS + KANA_CHARS
CJK_FILENAME_CHARS = HAN_CHARS + KANA_CHARS + HANGUL_CHARS
CJK_CHARS = HAN_CHARS + "぀-ヿ가-힯"

HAN_RX = re.compile(f"[{HAN_CHARS}]")
HAN_KANA_RX = re.compile(f"[{HAN_KANA_CHARS}]")
HANGUL_RX = re.compile(f"[{HANGUL_CHARS}]")
CJK_FILENAME_RX = re.compile(f"[{CJK_FILENAME_CHARS}]")
CJK_RX = re.compile(f"[{CJK_CHARS}]")
CJK_CHARS_PER_WORD = 1.7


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
