"""Chinese books and file names: TOC/chapter vocabulary, CJK title matching, Chinese output names (PyMuPDF)."""

from __future__ import annotations

import contextlib
import io
import json
import sys
import unittest
from pathlib import Path

_TESTS_DIR = Path(__file__).resolve().parent
if str(_TESTS_DIR) not in sys.path:
    sys.path.insert(0, str(_TESTS_DIR))

from _book_splitter_helpers import BookSplitterTestBase, bs, pymupdf  # noqa: E402

import path_guards  # noqa: E402
from book_splitter import constants as C  # noqa: E402
from book_splitter.alignment import _token_match_score  # noqa: E402
from manifest import limit_manifest_words  # noqa: E402

ZH = "china-s"
PROSE = "本章讨论开放获取运动的发展历程与主要成效，并分析学术出版制度对知识共享的影响和意义。"
# one printed line of body text: about 38 characters on an A4 page; the marked lines end a sentence
LINE = PROSE[:38]
LINE_END = PROSE[:37] + "。"
CHAPTERS = [("第一章", "绪论", 1), ("第二章", "学术期刊的发展", 5), ("第三章", "开放获取的现状", 9), ("参考文献", "", 13)]


def _zh_page(doc: pymupdf.Document, *, heading: str = "", footer: str = "", footnote_marks: bool = False) -> None:
    page = doc.new_page(width=595, height=842)
    y = 110.0
    if heading:
        page.insert_text((60, y), heading, fontname=ZH, fontsize=20)
        y += 40
    for i in range(20):
        marked = footnote_marks and i % 3 == 0
        page.insert_text((60, y), LINE_END if marked else LINE, fontname=ZH, fontsize=11.5)
        if marked:
            # a footnote reference printed right after the sentence end, as in Chinese theses
            page.insert_text((520, y - 3), str(30 + i), fontname="helv", fontsize=7)
        y += 18
    if footer:
        page.insert_text((280, 810), footer, fontname=ZH, fontsize=9)


def _make_zh_book(pdf: Path, *, bookmarks: bool = False) -> None:
    """2 front pages, a 目录 page, 16 body pages (printed 1-16, footer `第 N 页`) with footnote marks."""
    doc = pymupdf.open()
    _zh_page(doc, heading="封面")
    _zh_page(doc, heading="前言")
    toc = doc.new_page(width=595, height=842)
    toc.insert_text((260, 90), "目 录", fontname=ZH, fontsize=18)
    y = 140.0
    for label, title, printed in CHAPTERS:
        toc.insert_text((60, y), f"{label} {title}".strip() + "……………………", fontname=ZH, fontsize=11)
        toc.insert_text((520, y), str(printed), fontname="helv", fontsize=11)
        y += 26
    starts = {printed: f"{label} {title}".strip() for label, title, printed in CHAPTERS}
    for n in range(1, 17):
        _zh_page(doc, heading=starts.get(n, ""), footer=f"第 {n} 页", footnote_marks=True)
    if bookmarks:
        doc.set_toc([[1, "前言", 2], [1, "目录", 3]] + [[1, starts[p], p + 3] for p in sorted(starts)])
    doc.save(str(pdf))
    doc.close()


class TestChineseVocabulary(unittest.TestCase):
    def test_toc_heading_and_lists_of_figures(self) -> None:
        for text in ("目 录", "目錄", "目次", "总目录"):
            self.assertTrue(C._TOC_HEADING_RE.search(text), text)
        for text in ("圖目錄", "表 目 錄", "插图目录"):
            self.assertTrue(C._NON_TOC_LIST_RE.search(text), text)
            self.assertFalse(C._TOC_HEADING_RE.search(text) and not C._NON_TOC_LIST_RE.search(text), text)

    def test_chapter_front_and_back_matter(self) -> None:
        for text in ("第一章 绪论", "第十二章", "第3章 方法", "附录A 公式", "壹、國發會新定位", "参考文献"):
            self.assertTrue(C._CHAPTER_HEADING_RE.match(text), text)
        for text in ("第一节 概述", "序列分析", "本章讨论"):
            self.assertFalse(C._CHAPTER_HEADING_RE.match(text), text)
        for text in ("前言", "《天池伤科医学丛书》总前言", "序", "中文摘要", "目 录", "口試委員會審定書"):
            self.assertTrue(C._FRONT_MATTER_RE.match(text), text)
        self.assertFalse(C._FRONT_MATTER_RE.match("序列分析"))
        for text in ("附录天池骨伤流派常用药", "参考文献", "參考文獻", "索引", "后记"):
            self.assertTrue(C._BACK_MATTER_RE.match(text), text)
        self.assertFalse(C._BACK_MATTER_RE.match("第三章 文献综述"))
        self.assertTrue(C._EXPLICIT_CHAPTER_OR_PART_RE.match("第二篇 各论"))
        self.assertTrue(C._PART_LABEL_RE.match("第二篇 各论"))
        self.assertFalse(C._PART_LABEL_RE.match("第二章 方法"))

    def test_chinese_page_footers(self) -> None:
        for text, num in (("第 12 页", "12"), ("第3页 共85页", "3"), ("- 7 -", "7"), ("·12·", "12"), ("12頁", "12")):
            m = C._STANDALONE_PAGE_NUM_RE.match(text)
            self.assertIsNotNone(m, text)
            self.assertEqual(m.group(1), num)

    def test_chinese_titles_match_with_or_without_spaces(self) -> None:
        norm = C._normalize_text
        self.assertEqual(norm("第五章 颈部疾患"), norm("第五章颈部疾患"))
        self.assertEqual(norm("目 录"), "目录")
        self.assertEqual(norm("Chapter 1 Intro"), "chapter 1 intro")
        score = _token_match_score(norm("第五章 颈部疾患"), norm("第五章 颈部疾患", strip_accents=True),
                                   norm("第五章颈部疾患（续）"), norm("第五章颈部疾患（续）", strip_accents=True))
        self.assertGreaterEqual(score, 0.85)
        own = _token_match_score(norm("第一章"), norm("第一章", strip_accents=True),
                                 norm("第一章 治疗"), norm("第一章 治疗", strip_accents=True))
        other = _token_match_score(norm("第一章"), norm("第一章", strip_accents=True),
                                   norm("第十一章 治疗"), norm("第十一章 治疗", strip_accents=True))
        self.assertGreater(own, other + 0.25)

    def test_slugs_and_output_names_keep_chinese(self) -> None:
        self.assertEqual(C._slugify_segment("第一章 刘柏龄学术思想（上）"), "第一章_刘柏龄学术思想_上")
        self.assertEqual(C._slugify_segment("Chapter 1: Intro"), "chapter_1_intro")
        name, _ = path_guards.sanitize_output_filename(Path("x") / "刘柏龄脊柱病学_layout_vi.html")
        self.assertEqual(name.name, "刘柏龄脊柱病学_layout_vi.html")
        name, _ = path_guards.sanitize_output_filename(Path("x") / "國發會報告（草案）_layout_vi.html")
        self.assertEqual(name.name, "國發會報告_草案_layout_vi.html")
        name, _ = path_guards.sanitize_output_filename(Path("x") / "Báo cáo (2026)_vi.html")
        self.assertEqual(name.name, "Bao_cao_2026_vi.html")

    def test_rare_characters_stay_in_names(self) -> None:
        # Compatibility Ideographs: most become their unified form under NFKD (豈 U+F900 -> U+8C48), some have no
        # other form (﨑 U+FA11); Extension B characters (𤋮 U+242EE) appear in classical and medical books.
        name, _ = path_guards.sanitize_output_filename(Path("x") / "\uf900\ufa11山\U000242ee方_layout_vi.html")
        self.assertEqual(name.name, "\u8c48\ufa11山\U000242ee方_layout_vi.html")
        self.assertEqual(C._slugify_segment("第一章 \U000242ee\ufa11"), "第一章_\U000242ee\ufa11")
        # title matching joins the run across the space and spells it as character pairs, the rare one included
        self.assertEqual(C._normalize_text("\U000242ee方 主治"), "\U000242ee方 方主 主治")

    def test_manifest_and_detector_share_the_chinese_word_ratio(self) -> None:
        from cjk_text import CJK_CHARS_PER_WORD
        from figure_detector.model import count_words

        self.assertEqual(count_words("天" * 17), round(17 / CJK_CHARS_PER_WORD))
        kept = "天" * int(20 * CJK_CHARS_PER_WORD - 1)  # just under a 20-word budget
        self.assertEqual(limit_manifest_words(kept, max_words=20), kept)
        cut = limit_manifest_words("天" * 60, max_words=20)
        self.assertEqual(cut, "天" * int(20 * CJK_CHARS_PER_WORD) + "...")

    def test_manifest_text_is_shortened_for_chinese(self) -> None:
        long_zh = PROSE * 3
        short = limit_manifest_words(long_zh, max_words=20)
        self.assertTrue(short.endswith("..."))
        self.assertLessEqual(len(short), 45)
        self.assertEqual(limit_manifest_words("图1.1 2024 年植被生态质量指数对比"), "图1.1 2024 年植被生态质量指数对比")
        self.assertEqual(limit_manifest_words("a b c d", max_words=2), "a b...")


class TestChineseBookSplit(BookSplitterTestBase):
    def test_printed_toc_found_and_resolved_with_chinese_titles(self) -> None:
        pdf = self.root / "input" / "开放获取研究.pdf"
        _make_zh_book(pdf)
        with contextlib.redirect_stdout(io.StringIO()):
            info = bs.inspect_book(pdf, repo_root=self.root)
        self.assertEqual(info["tier"], "tier1_printed_toc")
        self.assertEqual(info["toc_pages"], [3], "body pages with footnote marks must not look like a TOC")

        entries = [
            {"label": label, "title": title or label, "printed_page": printed, "level": 1}
            for label, title, printed in CHAPTERS
        ]
        toc_json = self.root / "work" / "toc.json"
        toc_json.write_text(json.dumps({"toc_pages": [3], "entries": entries}, ensure_ascii=False), encoding="utf-8")
        with contextlib.redirect_stdout(io.StringIO()):
            resolved = bs.resolve_split(pdf, toc_json, repo_root=self.root)
        self.assertEqual([r["pdf_page"] for r in resolved["resolved_entries"]], [4, 8, 12, 16])
        plan = resolved["suggested_plan"]
        self.assertEqual(plan[0]["role"], "front_matter")
        self.assertEqual(plan[-1]["role"], "back_matter")
        self.assertIn("第一章", plan[1]["name"])
        self.assertIn("参考文献", plan[-1]["name"])

    def test_bookmarks_get_chinese_names_and_roles(self) -> None:
        pdf = self.root / "input" / "book.pdf"
        _make_zh_book(pdf, bookmarks=True)
        with contextlib.redirect_stdout(io.StringIO()):
            info = bs.inspect_book(pdf, repo_root=self.root)
        self.assertEqual(info["tier"], "tier0_bookmarks")
        plan = info["suggested_plan"]
        self.assertEqual(plan[0]["role"], "front_matter")
        self.assertEqual(plan[-1]["role"], "back_matter")
        names = [p["name"] for p in plan]
        self.assertTrue(any("第二章" in n for n in names), names)
        self.assertFalse(any(n.endswith("_section") for n in names), names)


if __name__ == "__main__":
    unittest.main()
