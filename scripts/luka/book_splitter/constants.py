"""Shared limits, compiled patterns, and pure text/number helpers for `book_splitter`."""

from __future__ import annotations

import re
import unicodedata
from typing import Any

from cjk_text import CJK_FILENAME_CHARS, HAN_KANA_CHARS, HANGUL_CHARS, strip_latin_diacritics

_CJK_RUN_RE = re.compile(f"[{HAN_KANA_CHARS}]+")
_CJK_INNER_SPACE_RE = re.compile(f"(?<=[{HAN_KANA_CHARS}])\\s+(?=[{HAN_KANA_CHARS}])")
_HANGUL_RUN_RE = re.compile(f"[{HANGUL_CHARS}]+")
_WIDE_CHAR_RE = re.compile(f"[{CJK_FILENAME_CHARS}]+")
# Chinese/Japanese numerals as used in chapter labels (第十二章, 第三篇, 壹、, 第1回)
_ZH_NUM = r"[0-9０-９一二三四五六七八九十百千零〇两兩壹贰貳叁參肆伍陆陸柒捌玖拾]+"
_KO_NUM = r"(?:[0-9０-９]+|[Ⅰ-Ⅹ]+|(?:I{1,3}|IV|VI{0,3}|IX|X)(?=\s*[장부편권과]))"
_ZH_CHAPTER = rf"(?:第\s*{_ZH_NUM}\s*(?:章|篇|编|編|部分|部|卷|讲|講|课|課|单元|單元|回)|제\s*{_KO_NUM}\s*(?:장|부|편|권|과))"
_ZH_PART = rf"(?:第\s*{_ZH_NUM}\s*(?:篇|编|編|部分|部|卷)|제\s*{_KO_NUM}\s*(?:부|편|권))"
_ZH_APPENDIX = r"(?:附\s*[录錄]|付\s*録|부\s*록|별\s*첨)"
_ZH_TOC = r"(?:(?:(?:[总總]|本\s*編)\s*)?目\s*[录錄次]|も\s*く\s*じ|(?:총\s*)?목\s*차|차\s*례)"
_ZH_PREFACE = (
    r"(?:(?:《[^》]{1,40}》\s*)?(?:[总總]\s*|自\s*|代\s*|再版\s*|新版\s*|修[订訂]版\s*|丛书\s*|叢書\s*|"
    r"出版\s*|推[荐薦]\s*|作者\s*|[编編]者\s*|主[编編]\s*|译者\s*|譯者\s*|"
    r"院[长長]\s*|局[长長]\s*|署[长長]\s*|部[长長]\s*|校[长長]\s*|主任\s*)?"
    r"(?:前\s*言|序\s*言|序\s*文|序(?=\s*[一二三四五六七八九十0-9]?\s*$))"
    r"|(?:はじめに|まえがき|はしがき|서\s*문|머\s*리\s*말|발\s*간\s*사|추\s*천\s*사|프\s*롤\s*로\s*그|들\s*어\s*가\s*며)"
    r"(?=$|[\s:：(\[（\-–—]))"
)
_ZH_REFERENCES = (
    r"(?:(?:主要)?(?:参\s*考\s*文\s*献|參\s*考\s*文\s*獻|参考书目|參考書目|引用文献|引用文獻|文献|文獻)"
    r"|참\s*고\s*문\s*헌|인\s*용\s*문\s*헌)"
)
_ZH_BACK = (
    rf"{_ZH_APPENDIX}|{_ZH_REFERENCES}\s*$|索\s*引|(?:[图圖図]\s*(?:表\s*)?|表\s*)索\s*引|[后後]\s*[记記]|致\s*[谢謝]|[谢謝]\s*[辞辭]|鸣\s*谢|鳴\s*謝|"
    r"术语表|術語表|名词解释|名詞解釋|名词索引|名詞索引|附\s*[表图圖](?=$|[\s:：(\[（\-–—])|作者简介|作者簡介|参考答案|參考答案|习题解答|習題解答|"
    r"版\s*[权權]\s*[页頁]\s*$|封\s*底\s*$|"
    r"(?:おわりに|あとがき|謝\s*辞|用\s*語\s*(?:集|解説|の説明|一覧)|補\s*遺|解\s*答\s*例?|演習問題の解答|"
    r"付\s*属\s*(?:統\s*計\s*)?(?:資\s*料|図\s*表)|附\s*属\s*(?:統\s*計\s*)?資\s*料|資\s*料\s*編|"
    r"찾\s*아\s*보\s*기|용\s*어\s*(?:집|해설|정리)|해\s*답|정\s*답|"
    r"맺\s*음\s*말|에\s*필\s*로\s*그|감사의\s*글|저자\s*소개)(?=$|[\s:：(\[（\-–—])|"
    r"(?:奥\s*付|裏\s*表\s*紙|付\s*[表図]|색\s*인|판\s*권|뒷\s*표\s*지)\s*$"
)

# Generous hard caps for high reliability while keeping token usage tightly bounded
MAX_SPLIT_PAGES = 3000  # safety ceiling for book splitting (0 disables in Python dev calls)
DEFAULT_MAX_CHAPTER_PAGES = 100
# A scanned book has no text to find chapters in: `inspect` plans equal parts of at most this many pages instead
SCAN_SPLIT_PART_PAGES = 35
DEFAULT_MIN_CHAPTER_PAGES = 5  # merge <5p fragments into same-role neighbors on books >= 30p
MIN_PAGES_FOR_TINY_MERGE = 30
SUSPICIOUS_CHAPTER_PAGES = 200  # trigger Agent visual TOC check if any resolved chapter/gap > 200 pages
SUSPICIOUS_CHAPTER_RATIO = 0.35  # trigger Agent visual TOC check if any resolved chapter/gap > 35% of book
MIN_PAGES_FOR_RATIO_GUARD = 60  # skip >35% ratio trigger on tiny <60p booklets with 2-3 natural parts
MIN_TOC_COVERAGE_RATIO = 0.60  # warn in Tier-1 InspectBook if numeric TOC max page < 60% of total pages
SCAN_SAMPLE_COUNT = 20
MIN_TEXT_CHARS_PER_PAGE = 30
MIN_TEXT_PAGE_RATIO = 0.25

TOC_SCAN_WINDOW = 60  # scan first 60 pages internally (0 tokens) to locate printed TOC
MAX_TOC_PAGES_OUT = 25  # max TOC text pages emitted to stdout
MAX_TOC_BYTES_OUT = 48 * 1024  # 48 KB hard cap for printed TOC text
MAX_PROBE_PAGES = 25  # max pages per explicit --probe-pages request
MAX_BOOKMARK_ITEMS = 400
MAX_BOOKMARK_BYTES = 32 * 1024

MAX_SNIPPET_ENTRIES = 12  # max uncertain entries with candidate snippets
MAX_SNIPPET_CANDIDATES = 5  # candidate pages per uncertain entry
MAX_SNIPPET_CHARS = 700  # max chars per candidate page snippet
MAX_SNIPPET_TOTAL_BYTES = 24 * 1024

MAX_PLAN_STDOUT_ITEMS = 120  # compact stdout plan preview only above 120 parts (when --plan-out saves full JSON)
MAX_PLAN_STDOUT_BYTES = 40 * 1024  # 40 KB soft ceiling for stdout suggested_plan / resolved_entries preview
MAX_SPLIT_STDOUT_FILES = 150  # print every split filename up to 150 files; summarize head+tail beyond that
MAX_SUBDIR_COLLISIONS = 9999  # hard cap for auto-numbered book-split/<stem>_N collision loop

# Security caps against PDF outline bombs, disk amplification, invisible prompt injection, and oversized JSON specs
MAX_BOOKMARK_TITLE_CHARS = 300  # soft truncation cap per bookmark/plan title (never applied to raw TOC page rows)
MAX_RAW_TOC_ABS = 50_000  # absolute hard cap on raw bookmarks
MAX_RAW_TOC_FLOOR = 5_000  # minimum raw-bookmark allowance for short PDFs
MAX_RAW_TOC_PER_PAGE = 15  # density-scaled allowance: min(50_000, max(5_000, total_pages * 15))
RAW_TOC_PRUNE_THRESHOLD = 10_000  # above 10k raw bookmarks, keep levels <= 3 cleanly in O(N)
MAX_SPLIT_PARTS = 500  # hard cap on output PDF files in split_book (safe for 3,000p books, blocks disk bombs)
MAX_RESOLVE_ENTRIES = 1000  # hard cap on Tier-1 ResolveSplit TOC entries (prevents O(E*P) CPU exhaustion)
MAX_BOOKMARK_SNAP_UNIQUE_PAGES = 250  # unique page-parse budget in _snap_off_by_one_bookmarks
MAX_SPEC_JSON_BYTES = 10 * 1024 * 1024  # 10 MB hard cap for --spec files

_TOC_HEADING_RE = re.compile(
    r"(?:^|\b)(?:table\s+of\s+contents?|brief\s+contents?|detailed\s+contents?|contents|mục\s+lục|muc\s+luc)(?:\b|$)|"
    rf"^\s*+{_ZH_TOC}(?:\s|$)|"
    rf"(?:^|[\s0-9０-９）》」』】\]]){_ZH_TOC}\s*$",
    re.IGNORECASE,
)
_TOC_TABLE_HEADER_RE = re.compile(
    r"\b(?:sl\.?|s\.?\s*no\.?|sr\.?\s*no\.?|chapter(?:/s)?|title)\b[^\n]{0,80}\bpage(?:\s*no\.?)?\b",
    re.IGNORECASE,
)
_TOC_PROSE_MENTION_RE = re.compile(r"\bthe\s+contents\s+of\b", re.IGNORECASE)
_NON_TOC_LIST_RE = re.compile(
    r"(?:^|\b)(?:(?:list\s*of|table\s+of)\s+(?:figures(?:\s+and\s+tables)?|tables(?:\s+and\s+figures)?|"
    r"illustrations|abbreviations|symbols|acronyms|boxes|maps|plates|charts|graphs|diagrams|"
    r"examples|algorithms|(?:code\s+)?listings|changes)|"
    r"errata|change\s+log|revision\s+history|document\s+history|record\s+of\s+changes|summary\s+of\s+changes|"
    r"danh\s+mục\s+(?:hình|bảng|từ\s+viết\s+tắt))(?:\b|$)|"
    r"^\s*+(?:(?:[图圖図表]\s*(?:表\s*)?|插\s*[图圖表]\s*|附\s*[图圖表]\s*|付\s*[図表]\s*|写\s*真\s*|"
    r"コ\s*ラ\s*ム\s*|事\s*例\s*|ボ\s*ッ\s*ク\s*ス\s*|专\s*栏\s*|專\s*欄\s*|框\s*文\s*)目\s*[录錄次]"
    r"|(?:[图圖図]\s*(?:表\s*)?|表\s*|コ\s*ラ\s*ム\s*|事\s*例\s*)索\s*引"
    r"|(?:コ\s*ラ\s*ム|事\s*例)\s*一\s*覧)|"
    r"^\s*+(?:그\s*림|표|도\s*표|사\s*진|글\s*상\s*자|상\s*자|박\s*스|칼\s*럼)\s*(?:목\s*차|차\s*례)(?=$|[\s|｜])|"
    r"^\s*+(?:figures|tables|boxes|illustrations|maps|charts|graphs|diagrams|plates)\s*$",
    re.IGNORECASE,
)
_FIG_TAB_ROW_ID_PAT = (
    r"(?:[0-9０-９]|[A-Z][.\-．－–—−]?[0-9０-９]|[Ⅰ-Ⅻⅰ-ⅻ]"
    r"|(?:X?I{1,3}|X?IV|X?VI{0,3}|IX|X)(?![A-Za-z]))"
)
# Matches rows in a List of Figures / List of Tables (including continuation pages with no heading).
_LIST_OF_FIG_TAB_ROW_RE = re.compile(
    r"^\s*+[<\[（(〈《【［]?\s*+"
    r"(?:(?:figures?\.?|figs?\.?|tables?\.?|tabs?\.?|plates?\.?|maps?\.?|charts?\.?|boxes|box|"
    r"hình|bảng|sơ\s+đồ|biểu\s+đồ)(?:(?<=\.)\s*+|\s++)" + _FIG_TAB_ROW_ID_PAT +
    r"|(?:(?:附|付|补|補|续|續|参考)?(?:図表|[图圖図表]|写真)|그림|도표|사진|부도|부표|표)\s*+[\-－–—−]?\s*+"
    + _FIG_TAB_ROW_ID_PAT +
    r"|第\s*+[0-9０-９一二三四五六七八九十.\-．－–—−]{1,12}\s*+(?:図表|図|表|写真))",
    re.IGNORECASE,
)
_TOC_STOP_PROSE_HEAD_RE = re.compile(
    r"^\s*+(?:preface|foreword|acknowledg(?:e)?ments?|executive\s+summary|introduction|abbreviations(?:\s+and\s+acronyms)?)\s*$|"
    rf"^\s*+(?:{_ZH_PREFACE}|摘\s*要|中文摘要|英文摘要|引\s*言|[导導]\s*言|[绪緒]\s*[论論]|致\s*[谢謝]|誌\s*謝|"
    r"要\s*旨|概\s*要|謝\s*辞|요\s*약|초\s*록|서\s*론)\s*$",
    re.IGNORECASE,
)
_STRICT_ROMAN_PAGE_PAT = (
    r"(?:c(?:xc|xl|l?x{0,3})?(?:ix|iv|v?i{0,3})?|"
    r"(?:xc|xl|l?x{1,3}|l)(?:ix|iv|v?i{0,3})?|"
    r"(?:ix|iv|v?i{1,3}|v))"
)
_POS_PAGE_NUM_PAT = r"(?:0{0,2}[1-9]\d{0,2}|[1-9]\d{3})"
_TOC_PAGE_TOKEN_RE = re.compile(
    rf"^(?:{_POS_PAGE_NUM_PAT}|{_STRICT_ROMAN_PAGE_PAT}|[1-9]\d?-[1-9]\d{{0,2}}|[A-Z]{{1,2}}-[1-9]\d{{0,2}})$",
    re.IGNORECASE,
)
_TOC_LINE_TRAILING_PAGE_RE = re.compile(
    rf"^(?P<head>.{{3,}}?|[{CJK_FILENAME_CHARS}]{{2}})"
    rf"(?:(?<![.·・\-–—_\ufffd])[.·・\-–—_\ufffd]{{2,}}+|(?<=[{CJK_FILENAME_CHARS}])_|(?<!\s)\s++)\s*+"
    rf"(?P<page>{_POS_PAGE_NUM_PAT}|{_STRICT_ROMAN_PAGE_PAT}|[1-9]\d?-[1-9]\d{{0,2}}|[A-Z]{{1,2}}-[1-9]\d{{0,2}})[ \t]*+$",
    re.IGNORECASE,
)
_TOC_LINE_LEADING_PAGE_RE = re.compile(
    rf"^(?P<page>{_POS_PAGE_NUM_PAT}|{_STRICT_ROMAN_PAGE_PAT})\s++(?P<tail>[\"'“‘«《「『〈]?[A-Za-zÀ-Ỹ{CJK_FILENAME_CHARS}][^\n]{{2,}})$",
    re.IGNORECASE,
)
_BARE_TOC_STRUCTURAL_LABEL_RE = re.compile(
    rf"^(?:\d{{1,3}}[.)]\s++)?"
    rf"(?:chapter|ch\.|part|unit|section|book|module|lesson|appendix|annex|volume|vol\.|phần|chương)"
    rf"\s++(?:\d{{1,3}}|{_STRICT_ROMAN_PAGE_PAT}|[A-Z])\.?\s*+$|"
    rf"^{_ZH_CHAPTER}\s*$",
    re.IGNORECASE,
)
_RUNNING_TOC_HEADER_RE = re.compile(
    rf"^(?:(?:\d{{1,4}}|{_STRICT_ROMAN_PAGE_PAT})\s++(?:table\s+of\s+)?contents|"
    rf"(?:table\s+of\s+)?contents\s++(?:\d{{1,4}}|{_STRICT_ROMAN_PAGE_PAT}))$",
    re.IGNORECASE,
)
_MONTH_YEAR_TAIL_RE = re.compile(
    r"\b(?:jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|jun(?:e)?|jul(?:y)?|"
    r"aug(?:ust)?|sep(?:t(?:ember)?)?|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?)"
    r",?\s+(?:1[89]\d{2}|20\d{2})\s*$",
    re.IGNORECASE,
)
_WEAK_TOC_HEAD_END_RE = re.compile(r"[=+\-,({\[<>，、；：。！？]$")
# A Chinese sentence or clause that ends in this punctuation before a number is prose with a footnote mark, not a TOC row
_CJK_PROSE_END_RE = re.compile(r"[，、；：。！？」』]$")
_TOC_DOTTED_RE = re.compile(r"(?:\.{3,}|·{3,}|・{3,}|-{3,}|–{3,}|—{3,}|_{3,}|…{2,}|\ufffd{3,})")
_LONG_DOT_LEADER_RE = re.compile(
    r"(?:(?:\. ?){4,}|(?:· ?){4,}|(?:・ ?){4,}|(?:- ?){4,}|(?:– ?){4,}|(?:— ?){4,}|(?:_ ?){4,}|…{2,}|(?:\ufffd ?){3,})"
)
_WORD_NUM_PAT = r"(?:one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve)"
_PART_LABEL_RE = re.compile(
    rf"^(?:part|phần|phan|book|section)\s+(?:[ivxlcdm]+|\d+|{_WORD_NUM_PAT})\b|^{_ZH_PART}",
    re.IGNORECASE,
)
_SECTION_LABEL_RE = re.compile(
    rf"^section\s+(?:[ivxlcdm]+|\d+|{_WORD_NUM_PAT})\b",
    re.IGNORECASE,
)
_WORD_INTERNAL_BOOKMARK_RE = re.compile(
    r"^_(?:Hlk|Ref|Toc|GoBack|Hlt|OLE_LINK|BookMark)\w*$",
    re.IGNORECASE,
)
_FILENAME_BOOKMARK_RE = re.compile(
    r"(?:\.(?:pdf|docx?|indd|qxd|fm|eps|ps|ai)\s*$|"
    r"^(?!.*\s).*(?:cover[-_]?front|cover[-_]?back|front[-_]?cover|back[-_]?cover|"
    r"blank[-_]?page|interior[-_]?screen|pdfx\d|press[-_]?ready|print[-_]?ready|final[-_]?v?\d))",
    re.IGNORECASE,
)
_AUX_BOOKMARK_CONTAINER_RE = re.compile(
    r"^(?:list\s+of\s+)?(?:boxes|figures|tables|maps|charts|illustrations|diagrams|text\s+boxes|"
    r"tables\s+and\s+figures|figures\s+and\s+tables)$",
    re.IGNORECASE,
)
# Leaf figure/table/box caption bookmarks mixed into L1 outlines (e.g. Word exports of World Bank / MOJ reports).
_BOOKMARK_FIG_TAB_BOX_RE = re.compile(
    _LIST_OF_FIG_TAB_ROW_RE.pattern
    + r"|^\s*+(?:专栏|專欄|コラム|칼럼|글상자|box)\s*+[\-－–—−]?\s*+"
    + r"(?:[0-9０-９]{1,3}(?:[.\-－][0-9０-９]{1,3})?|[一二三四五六七八九十]{1,3})(?=$|[\s.:：\-－)）])",
    re.IGNORECASE,
)
# Bare per-page numeric bookmarks (e.g. `1`, `2`, `163`, `Page 4`, `第5页`) that carry no chapter structure.
_PAGE_ONLY_BOOKMARK_RE = re.compile(
    r"^(?:(?:page|p\.?|trang)\s*+\d{1,5}|\d{1,5}|第\s*+\d{1,5}\s*+[页頁])$",
    re.IGNORECASE,
)
_BARE_SPLIT_CHAPTER_LABEL_RE = re.compile(
    rf"^(?:chapter|ch\.|chương|chuong|appendix|annex)\s+(?:\d+|[A-Z]|[ivxlcdm]+|{_WORD_NUM_PAT})\.?\s*$|"
    rf"^(?:{_ZH_CHAPTER}|{_ZH_APPENDIX}\s*{_ZH_NUM}?)\s*$",
    re.IGNORECASE,
)
_BARE_ROMAN_PART_RE = re.compile(
    rf"^(?P<rom>(?:X{{1,3}}(?:IX|IV|V?I{{0,3}})?|IX|IV|VI{{0,3}}|I{{1,3}}|[Ⅰ-Ⅹ]))(?:[.:]|\s+[-–—])?\s+[A-ZÀ-Ỹ{CJK_FILENAME_CHARS}]"
)
_EXPLICIT_CHAPTER_OR_PART_RE = re.compile(
    rf"^(?:chapter|ch\.|chương|chuong|part|phần|phan|unit|module)\s+(?:\d+|[ivxlcdm]+|{_WORD_NUM_PAT})\b|^{_ZH_CHAPTER}",
    re.IGNORECASE,
)
_BARE_NUMBERED_CH1_RE = re.compile(r"^1(?:[.:]\s*|\s+)\S")
_BODY_START_STOP_RE = re.compile(
    rf"^(?:chapter|ch\.|chương|chuong|part|phần|phan|unit|module)\s+(?:\d+|[ivxlcdm]+|{_WORD_NUM_PAT})\b|"
    rf"^\d+(?:\.|:)?\s+[A-ZÀ-Ỹ{CJK_FILENAME_CHARS}]|^introduction\s*$|"
    rf"^{_ZH_CHAPTER}|^(?:[绪緒]\s*[论論]|[导導]\s*[论論言]|引\s*言|序\s*章|서\s*론)\s*$",
    re.IGNORECASE,
)
_CHAPTER_HEADING_RE = re.compile(
    rf"^(?:chapter|ch\.|chương|chuong|part|phần|phan|unit|module|lesson|bài|bai)\s+"
    rf"(?:\d+|[ivxlcdm]+|{_WORD_NUM_PAT})(?:\b|[:.\-\s])|"
    r"^(?:appendix|annex(?:es)?|phụ\s+lục|phu\s+luc)(?:\s+[a-z0-9]+)?(?:\b|[:.\-\s])|"
    r"^(?:preface|foreword|introduction|epilogue|references|bibliography|index|glossary|"
    r"lời\s+nói\s+đầu|lời\s+mở\s+đầu|tài\s+liệu\s+tham\s+khảo|chỉ\s+mục)\s*$|"
    rf"^{_ZH_CHAPTER}|^{_ZH_APPENDIX}|^[壹贰貳叁參肆伍陆陸柒捌玖拾]+\s*[、．.]|^[一二三四五六七八九十]+\s*、|"
    rf"^(?:{_ZH_PREFACE}|引\s*言|[导導]\s*[言论論]|[绪緒]\s*[论論]|[结結]\s*[语語论論]|{_ZH_REFERENCES}|索\s*引|[后後]\s*[记記]|"
    r"序\s*章|終\s*章|おわりに|あとがき|서\s*론|결\s*론|색\s*인|찾\s*아\s*보\s*기)\s*$",
    re.IGNORECASE,
)
_BACK_MATTER_RE = re.compile(
    r"^(?:appendi(?:x|ces|xes)|statistical\s+appendi(?:x|ces|xes)|(?:general\s+|statistical\s+|technical\s+)?annex(?:es)?|back\s+matter|"
    r"(?:list\s+of\s+|statistical\s+)?references|bibliography|selected\s+bibliography|works\s+cited|"
    r"index|symbol\s+index|glossary|acronyms|abbreviations|"
    r"(?:end)?notes|further\s+reading|suggested\s+reading|(?:exercise\s+)?solutions|answers|answer\s+key|"
    r"(?:statistical|aid|distribution)\s+tables|dissenting\s+statements?|"
    r"colophon|back\s*cover|"
    r"(?:photo|image|figure|illustration)\s+credits|versioning\s+history|links\s+for\s+print(?:\s+edition)?|"
    r"phụ\s+lục|tài\s+liệu\s+tham\s+khảo|chỉ\s+mục|thuật\s+ngữ)\b|"
    r"^\d+[.:]?\s+(?:references|bibliography|glossary|index)\s*$|"
    r"^\d+[.:、]?\s*(?:附录|附錄|附表|参考文献|參考文獻|索引|付録|부록|참고문헌|색인)(?=$|[\s:：(\[（\-–—])|"
    r"^第\s*[0-9０-９一二三四五六七八九十]+\s*章\s*(?:附录|附錄)\s*$|"
    rf"^(?:{_ZH_BACK})",
    re.IGNORECASE,
)
_BARE_APPENDIX_TITLE_RE = re.compile(rf"^(?:appendi(?:x|ces|xes)|{_ZH_APPENDIX})\s*$", re.IGNORECASE)
_BARE_WRAPPER_BACK_RE = re.compile(rf"^(?:appendi(?:x|ces|xes)|annex(?:es)?|back\s+matter|{_ZH_APPENDIX})\s*$", re.IGNORECASE)
_BACK_WRAPPER_UNWRAP_RE = re.compile(
    rf"^(?:appendi(?:x|ces|xes)|annex(?:es)?|back\s+matter|dissenting\s+statements?|{_ZH_APPENDIX})\s*$",
    re.IGNORECASE,
)
_EXPLICIT_APPENDIX_CHILD_RE = re.compile(
    rf"^(?:(?i:appendix|annex)\s+[A-Za-z0-9]+|[A-Z][.:]\s+\S|[IVXLCDM]+[.:]\s+\S|{_ZH_APPENDIX}\s*(?:{_ZH_NUM}|[A-Za-z]))"
)
_BACK_MATTER_INDEX_SUFFIX_RE = re.compile(
    rf"^[A-Za-zÀ-Ỹ].*\bindex(?:es)?$|^[{CJK_FILENAME_CHARS}\s]{{1,12}}(?:索引|색인)$",
    re.IGNORECASE,
)
_BACK_MATTER_LIST_RE = re.compile(
    r"^list\s+of\s+(?:figures|tables|exercises|problems|illustrations|symbols|notations|algorithms|listings|abbreviations|acronyms)\b",
    re.IGNORECASE,
)
_BACK_MATTER_ABOUT_AUTHOR_RE = re.compile(r"^about\s+(?:the\s+)?authors?\b", re.IGNORECASE)
_BACK_MATTER_TRAILING_ACK_RE = re.compile(
    r"^acknowledg(?:e)?ments?\b|^(?:致\s*[谢謝]|[谢謝]\s*[辞辭]|誌\s*謝|鸣\s*谢|鳴\s*謝|謝\s*辞|감사의\s*글|사\s*사)",
    re.IGNORECASE,
)
_BACK_MATTER_TRAILING_CONTRIBUTORS_RE = re.compile(
    r"^(?:contributors?|collaborators?|exhibition\s+credits)\b",
    re.IGNORECASE,
)
_BACK_MATTER_TRAILING_ABSTRACT_RE = re.compile(
    r"^(?:abstract|executive\s*summary)\s*$|^(?:영문\s*요약|英文\s*(?:摘要|要旨))(?:\s*[(\[（][^)\]）]{1,40}[)\]）])?\s*$",
    re.IGNORECASE,
)
_MID_BOOK_CAUTION_BACK_RE = re.compile(
    r"^(?:glossary|abbreviations|acronyms|notes|index)\b",
    re.IGNORECASE,
)
_LETTERED_APPENDIX_RE = re.compile(r"^([A-Z])(?:\.|:)?\s+\S")
_CHAPTER_END_SECTION_RE = re.compile(
    r"^(?:exercises?|problems?|problem\s+sets?|review\s+questions?|study\s+questions?|"
    r"discussion\s+questions?|key\s+terms?|chapter\s+summary|summary|conclusions?|"
    r"further\s+reading|suggested\s+reading|bibliographical\s+(?:remarks?|notes?)|"
    r"historical\s+notes?|notes\s+and\s+references?|references?\s+and\s+notes?|"
    r"习\s*题|習\s*題|练\s*习|練\s*習|思考题|思考題|复习题|複習題|本章小结|本章小結|小\s*结|小\s*結|本章参考文献|本章參考文獻|"
    r"演習問題|練習問題|章末問題|本章のまとめ|まとめ|연습문제|장\s*요약)\s*$",
    re.IGNORECASE,
)
_FRONT_MATTER_RE = re.compile(
    r"^(?:cover|front\s*cover|title\s+page|half[\s-]+title|copyright|license|dedications?|contributors?|collaborators?|epigraph|"
    r"contents|table\s+of\s+contents|brief\s+contents|summary\s+of\s+contents|series\s+page|"
    r"list\s+of\s+(?:figures|tables|contributors|abbreviations|acronyms|symbols|boxes|maps|plates|charts|illustrations|cases)|"
    r"(?:photo|image|figure|illustration)\s+credits|"
    r"abstract|keywords|errata|executive\s+summary|short\s+summary|key\s+findings|overview\s+of\s+methodology|"
    r"revision\s+history|change\s+log|reader['’]s\s+guide|note\s+on\s+the\s+text|"
    r"(?:(?:translators?|authors?|editors?)['’]?\s+)?preface|foreword|acknowledg(?:e)?ments?|"
    r"about\s+(?:the|this)\s+(?:[\w'’\-]+\s+){0,4}(?:author|book|manual|report|project|edition|handbook|guide)|"
    r"how\s+to\s+use|(?:summary\s+of\s+|standard\s+)?notations?|abbreviations(?:\s+and\s+glossary)?|"
    r"commissioners?(?:\s+votes|\s+staff\s+list)?|"
    r"bìa|mục\s+lục|lời\s+nói\s+đầu|lời\s+tựa|lời\s+cảm\s+ơn)\b|"
    rf"^(?:{_ZH_PREFACE}|{_ZH_TOC}|封\s*面|封\s*底|扉\s*[页頁]|版\s*[权權]|出版[说說]明|[编編]写[说說]明|編寫說明|[编編]者的[话話]|"
    r"推[荐薦][语語]|[编編]者按|"
    r"凡\s*例|[内內]容提要|[内內]容[简簡]介|摘\s*要|中文摘要|英文摘要|[关關][键鍵][词詞]|致\s*[谢謝]|誌\s*謝|[谢謝]\s*[辞辭]|"
    r"[编編]委[会會]|口試委員(?:會)?審定書|[图圖図]\s*(?:表\s*)?目\s*[录錄次]|表\s*目\s*[录錄次]|插[图圖]目[录錄]|[缩縮]略[语語]|符[号號][说說]明|"
    r"(?:表\s*紙|見返し|扉|緒\s*言|発刊によせて|前\s*文|要\s*旨|概\s*要|謝\s*辞|エグゼクティブ\s*[・･]?\s*サマリー|"
    r"〈?\s*요\s*약\s*〉?|초\s*록|일\s*러\s*두\s*기|범\s*례|표\s*지|감사의\s*글|사\s*사)\s*$|"
    r"(?:本書で取り上げた(?:事例|コラム)一覧|本文を読む前に(?:[（(]凡例[）)])?|(?:事例|コラム)\s*一覧)|"
    r"(?:국문|영문)\s*요\s*약(?:\s*[(\[（][^)\]）]{1,40}[)\]）])?\s*$|"
    r"(?:그\s*림|표|도\s*표|사\s*진|글\s*상\s*자|상\s*자|박\s*스)\s*(?:목\s*차|차\s*례))|"
    r"^distribution\s*$|"
    r"(?>^.*?creative\s+commons).*?\bpreface\s*$",
    re.IGNORECASE,
)
_STRICT_ROMAN_PAGE_ONLY_RE = re.compile(rf"^{_STRICT_ROMAN_PAGE_PAT}$", re.IGNORECASE)
_UTF16BE_HEX_PREFIX_RE = re.compile(r"<FEFF([0-9A-Fa-f]*)>", re.IGNORECASE)
_TOC_SELF_ENTRY_RE = re.compile(
    rf"^(?:table\s+of\s+contents?|brief\s+contents?|detailed\s+contents?|contents|mục\s+lục|{_ZH_TOC})\s*$",
    re.IGNORECASE,
)
_TRAILING_BACK_MATTER_RESCUE_RE = re.compile(
    r"^(?:bibliography|works\s+cited|references|index|(?:author|subject|name|general)\s+index)$|"
    rf"^(?:{_ZH_REFERENCES}|索\s*引|名[词詞]索引|主[题題]索引|색\s*인|찾\s*아\s*보\s*기)$",
    re.IGNORECASE,
)
_TRAILING_REFS_RESCUE_RE = re.compile(
    rf"^(?:bibliography|works\s+cited|references|{_ZH_REFERENCES})$",
    re.IGNORECASE,
)
_STANDALONE_PAGE_NUM_RE = re.compile(
    r"^(?:page\s+|trang\s+|p\.?\s*|第\s*)?[—–\-\|•·\[\(]*+\s*+(\d{1,4})\s*+(?:[页頁](?:\s*共\s*\d{1,4}\s*[页頁])?|ページ|쪽|페이지)?[—–\-\|•·\]\)]*+$",
    re.IGNORECASE,
)
_STANDALONE_ROMAN_PAGE_RE = re.compile(
    rf"^(?:page\s+|trang\s+|p\.?\s*)?[—–\-\|•·\[\(]*+\s*+({_STRICT_ROMAN_PAGE_PAT})\s*+[—–\-\|•·\]\)]*+$",
    re.IGNORECASE,
)
_EDGE_LOWER_ROMAN_PAGE_RE = re.compile(
    rf"(?:^|(?<!\s)\s{{2,}}+|\|\s*+|[—–]\s*+)({_STRICT_ROMAN_PAGE_PAT})\s*+$|"
    rf"^\s*+({_STRICT_ROMAN_PAGE_PAT})(?:\s{{2,}}+|\s*+\||\s*+[—–])"
)
_EDGE_PAGE_NUM_RE = re.compile(
    rf"(?:^|(?<!\s)\s{{2,}}+|\|\s*+|[—–]\s*+|(?<!\s)\s++_\s*+)({_POS_PAGE_NUM_PAT})\s*+$|"
    rf"^\s*+({_POS_PAGE_NUM_PAT})(?:\s{{2,}}+|\s*+\||\s*+[—–]|\s*+_\s++)"
)
_LETTERSPACED_EDGE_NUM_RE = re.compile(
    r"(?:^|(?<!\s)\s{2,}+|\|\s*+)(\d(?: \d){1,3})\s*+$|^\s*+(\d(?: \d){1,3})(?:\s{2,}+|\s*+\|)"
)
_PUA_DIGIT_TRANS = str.maketrans(
    {
        **{0xF643 + i: str(i) for i in range(10)},  # Adobe Minion/Garamond/Caslon Pro oldstyle PUA digits
        **{0xF730 + i: str(i) for i in range(10)},  # Adobe Corporate Use standard oldstyle PUA digits
    }
)
_PUA_SYMBOL_RE = re.compile(r"[\ue000-\uf8ff]")
_LEADING_BULLET_RE = re.compile(r"^[•●▪▫▸‣◆◇○■□❙❘┃│\-\s]+")
_ROLE_ORNAMENT_LSTRIP = " \t\r\n\u3000•●▪▫▸‣◆◇○■□❙❘┃│"
_ROLE_ORNAMENT_RSTRIP = " \t\r\n\u3000❙❘┃│"
_ROLE_BRACKET_PAIRS: tuple[tuple[str, str], ...] = (
    ("[", "]"),
    ("【", "】"),
    ("〈", "〉"),
    ("《", "》"),
    ("「", "」"),
    ("『", "』"),
    ("(", ")"),
    ("（", "）"),
)
_NON_ALNUM_RE = re.compile(r"[^\w\s]+", re.UNICODE)
_CTRL_CHARS_RE = re.compile(r"[\x00-\x1f\x7f]+")
_WHITESPACE_RE = re.compile(r"\s+")
_STOPWORDS = frozenset(
    {
        "the", "and", "for", "with", "from", "into", "that", "this", "of", "in", "on", "to", "a", "an",
        "by", "at", "as", "or", "is", "are", "be", "via", "using",
        "và", "của", "các", "những", "trong", "về", "cho", "với", "từ", "đến", "một",
    }
)
_HEADING_STRUCT_STOPWORDS = frozenset(
    {
        "chapter", "ch", "part", "section", "sec", "appendix", "annex",
        "unit", "module", "lesson", "book", "volume", "vol",
    }
)


# ------------------------------------------------------------------------------


def _normalize_pua_digits(text: str) -> str:
    """Convert Adobe Expert/Pro PUA oldstyle digits (U+F643..F64C, U+F730..F739) to ASCII '0'..'9'."""
    if not text:
        return ""
    return text.translate(_PUA_DIGIT_TRANS)


def _clean_bookmark_title(raw: Any, *, max_chars: int = 0) -> str:
    """Strip control/NUL bytes and invisible Unicode `Cf` chars (Zero-Width, Bidi, Tag), normalize PUA digits & whitespace."""
    s = _normalize_pua_digits(_CTRL_CHARS_RE.sub(" ", str(raw or "")))
    # Strip invisible Unicode Format characters (Cf): Zero-Width (U+200B..U+200F, U+FEFF),
    # Bidi overrides (U+202A..U+202E, U+2066..U+2069), soft hyphen (U+00AD), and Unicode Tag block (U+E0000..U+E007F).
    if any(ord(ch) >= 0xAD for ch in s):
        s = "".join(ch for ch in s if unicodedata.category(ch) != "Cf")
    s = _WHITESPACE_RE.sub(" ", s).strip()
    if max_chars > 0 and len(s) > max_chars:
        s = s[:max_chars].rstrip()
    return s


def _decode_page_label(raw: Any) -> str:
    """Normalize native PDF PageLabels, decoding raw UTF-16BE hex prefixes like `<FEFF>1` or `<FEFF0031002D>1`."""
    s = str(raw or "")
    if "<FEFF" in s or "<feff" in s:

        def _repl(m: re.Match[str]) -> str:
            hex_body = m.group(1)
            if not hex_body or len(hex_body) % 4 != 0:
                return ""
            try:
                return bytes.fromhex(hex_body).decode("utf-16-be", errors="ignore")
            except ValueError:
                return ""

        s = _UTF16BE_HEX_PREFIX_RE.sub(_repl, s)
    return _clean_bookmark_title(s)


def _entry_full_title(entry: dict[str, Any]) -> str:
    """Combine `label` and `title` without duplicating a prefix already present in `title`."""
    title = str(entry.get("title") or "").strip()
    label = str(entry.get("label") or "").strip()
    if not label:
        return title
    if not title:
        return label
    t_low = title.lower()
    l_low = label.lower().rstrip(".: ")
    if l_low and t_low.startswith(l_low) and (len(t_low) == len(l_low) or not t_low[len(l_low)].isalnum()):
        return title
    return f"{label} {title}"


def _is_roman_numeral_page(val: Any) -> bool:
    """Return True when `val` is a strict Roman numeral page label (e.g. 'iv', 'xii', 'xxviii')."""
    if val is None or isinstance(val, int):
        return False
    s = _normalize_pua_digits(str(val)).strip()
    return bool(s and _STRICT_ROMAN_PAGE_ONLY_RE.match(s))


_TEXT_DICT_NO_IMAGES_FLAGS: int | None = None


def _page_get_text_dict(page: Any) -> dict[str, Any]:
    """Call `page.get_text('dict')` without extracting raw image bytes (3-5x faster on illustrated PDFs)."""
    global _TEXT_DICT_NO_IMAGES_FLAGS
    if _TEXT_DICT_NO_IMAGES_FLAGS is None:
        try:
            import pymupdf

            _TEXT_DICT_NO_IMAGES_FLAGS = int(pymupdf.TEXTFLAGS_DICT) & ~int(pymupdf.TEXT_PRESERVE_IMAGES)
        except Exception:
            _TEXT_DICT_NO_IMAGES_FLAGS = 0
    if _TEXT_DICT_NO_IMAGES_FLAGS:
        try:
            return page.get_text("dict", flags=_TEXT_DICT_NO_IMAGES_FLAGS)
        except TypeError:
            pass
    return page.get_text("dict")


def _normalize_text(text: str, *, strip_accents: bool = False) -> str:
    s = unicodedata.normalize("NFKC", text or "")
    s = s.replace("\u00ad", "")  # soft hyphen
    if strip_accents:
        s = s.replace("đ", "d").replace("Đ", "D")
        s = strip_latin_diacritics(s, compatibility=True)
    s = _NON_ALNUM_RE.sub(" ", s.lower())
    # Chinese & Japanese titles have no spaces ("第五章 颈部疾患" / "第1章 はじめに"): join Han/Kana runs, then
    # spell each run as overlapping character pairs so token recall, containment and fuzzy matching work as for words.
    s = _CJK_INNER_SPACE_RE.sub("", s)
    s = _CJK_RUN_RE.sub(_cjk_pairs, s)
    return _WHITESPACE_RE.sub(" ", s).strip()


def _cjk_pairs(m: re.Match[str]) -> str:
    run = m.group(0)
    if len(run) <= 2:
        return f" {run} "
    return " " + " ".join(run[i : i + 2] for i in range(len(run) - 1)) + " "


def _is_match_token(tok: str) -> bool:
    """Token worth matching a title on: 3+ chars, a Han/Kana pair, or a 2+ syllable Hangul word."""
    return len(tok) >= 3 or bool(_CJK_RUN_RE.match(tok)) or (len(tok) >= 2 and bool(_HANGUL_RUN_RE.fullmatch(tok)))


def _display_len(text: str) -> int:
    """Printed width of `text` in Latin-letter units: a CJK character is about two letters wide."""
    return len(text) + sum(len(r) for r in _WIDE_CHAR_RE.findall(text))


def _slugify_segment(text: str, max_len: int = 48) -> str:
    """Create a clean, portable filename slug (ASCII plus CJK characters) from a chapter title."""
    s = (text or "").replace("đ", "d").replace("Đ", "D")
    s = strip_latin_diacritics(s, compatibility=True).strip()
    s = re.sub(rf"[^A-Za-z0-9{CJK_FILENAME_CHARS}]+", "_", s).strip("_").lower()
    if len(s) > max_len:
        s = s[:max_len].rstrip("_")
    return s or "section"


def _parse_printed_page(val: Any) -> tuple[int | None, str]:
    """Return `(int_page_or_None, normalized_label_str)`."""
    if val is None:
        return None, ""
    if isinstance(val, int) and val >= 1:
        return val, str(val)
    s = _normalize_pua_digits(str(val)).strip()
    if s.isdigit():
        n = int(s)
        return (n if n >= 1 else None), s
    return None, s.lower()


_ROLE_QUOTE_ONLY_PAIRS: frozenset[str] = frozenset({"《", "「", "『"})


def _strip_role_ornaments(text: str) -> str:
    """Strip decorative bullets/bars and leading/enclosing brackets (`[부록]`, `❙참고문헌❙`, `▪부록`) for role matching.

    Preserves leading book-title quotes (`《...》总前言`, `「...」說明`) unless the pair wraps the entire string.
    """
    s = (text or "").lstrip(_ROLE_ORNAMENT_LSTRIP).rstrip(_ROLE_ORNAMENT_RSTRIP)
    for op, cl in _ROLE_BRACKET_PAIRS:
        if s.startswith(op):
            close_idx = s.find(cl, 1)
            if close_idx == len(s) - 1:
                s = s[1:-1].strip()
            elif close_idx > 1 and op not in _ROLE_QUOTE_ONLY_PAIRS:
                s = f"{s[1:close_idx].strip()} {s[close_idx + 1 :].strip()}".strip()
            elif close_idx < 0 and op not in _ROLE_QUOTE_ONLY_PAIRS:
                s = s[1:].strip()
            break
    return s


def _roman_to_int(tok: str, *, max_val: int = 39) -> int | None:
    """Convert strict Roman numeral (I..C, including fullwidth Ⅰ..Ⅹ) to integer within `1..max_val`, else None."""
    if not tok:
        return None
    s = unicodedata.normalize("NFKC", tok).strip().upper()
    if not s or not _STRICT_ROMAN_PAGE_ONLY_RE.match(s):
        return None
    vals = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100}
    total = 0
    prev = 0
    for ch in reversed(s):
        v = vals.get(ch)
        if v is None:
            return None
        if v < prev:
            total -= v
        else:
            total += v
            prev = v
    return total if 1 <= total <= max_val else None


def _parse_bare_roman_part(title: str) -> int | None:
    """Parse LaTeX-style bare uppercase Roman Part titles like `I Fundamentals`, `II. Methods`."""
    t = (title or "").strip()
    if not t or _PART_LABEL_RE.match(t):
        return None
    m = _BARE_ROMAN_PART_RE.match(t)
    if not m:
        return None
    return _roman_to_int(m.group("rom"))


def _entry_numeric_page(entry: dict[str, Any]) -> int | None:
    if "pdf_page" in entry and entry["pdf_page"] is not None:
        try:
            v = int(entry["pdf_page"])
            return v if v >= 1 else None
        except (TypeError, ValueError):
            return None
    return _parse_printed_page(entry.get("printed_page"))[0]


def _avg_entry_page_gap(entries: list[dict[str, Any]]) -> float | None:
    pages = [p for p in (_entry_numeric_page(e) for e in entries) if p is not None]
    gaps = [p2 - p1 for p1, p2 in zip(pages, pages[1:]) if p2 >= p1]
    if len(gaps) < 2:
        return None
    return sum(gaps) / float(len(gaps))


def _page_rotation_matrix(page: Any) -> tuple[float, float, float, float, float, float] | None:
    """Return affine `(a, b, c, d, e, f)` mapping `get_text('dict')` cropbox coords to rotated `page.rect` coords."""
    rot = int(getattr(page, "rotation", 0) or 0) % 360
    if not rot:
        return None
    mat = getattr(page, "rotation_matrix", None)
    if mat is None:
        return None
    return (float(mat.a), float(mat.b), float(mat.c), float(mat.d), float(mat.e), float(mat.f))


def _display_bbox(
    bbox: Any,
    rot_mat: tuple[float, float, float, float, float, float] | None,
) -> tuple[float, float, float, float]:
    """Convert raw `get_text('dict')` bbox into rotated visual display coordinates matching `page.rect`."""
    x0, y0, x1, y1 = float(bbox[0]), float(bbox[1]), float(bbox[2]), float(bbox[3])
    if rot_mat is None:
        return x0, y0, x1, y1
    a, b, c, d, e, f = rot_mat
    px0 = a * x0 + c * y0 + e
    py0 = b * x0 + d * y0 + f
    px1 = a * x1 + c * y1 + e
    py1 = b * x1 + d * y1 + f
    return (
        px0 if px0 <= px1 else px1,
        py0 if py0 <= py1 else py1,
        px1 if px0 <= px1 else px0,
        py1 if py0 <= py1 else py0,
    )
