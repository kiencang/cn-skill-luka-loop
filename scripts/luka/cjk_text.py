"""Chinese character classes and the Chinese word ratio, shared by every script that handles Chinese text.

- `HAN_CHARS`: Chinese characters — CJK Unified Ideographs, Extension A, the Compatibility Ideographs block and
  planes 2–3 (Extensions B–I and the Compatibility Supplement, where the rare characters of classical and medical
  books live). Used where only Chinese counts: output and chapter filenames, book-title matching, manifest captions.
- `CJK_CHARS`: `HAN_CHARS` plus Japanese kana and Korean hangul, for checks that must not mistake any CJK script for
  Latin text (figure detector word counts, the Chinese-bracket Auto-QA check).
- `CJK_CHARS_PER_WORD`: Chinese has no spaces between words; a word is 1.5–2 characters on average, so a run of
  Chinese characters counts as one word per this many characters wherever a word budget or threshold applies.

The class strings are meant to go inside a regex character class: `f"[{HAN_CHARS}]"`.
"""

from __future__ import annotations

import re

HAN_CHARS = "㐀-䶿一-鿿豈-﫿\U00020000-\U0003ffff"
CJK_CHARS = HAN_CHARS + "぀-ヿ가-힯"
HAN_RX = re.compile(f"[{HAN_CHARS}]")
CJK_RX = re.compile(f"[{CJK_CHARS}]")
CJK_CHARS_PER_WORD = 1.7
