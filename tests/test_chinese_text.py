"""Chinese text in the figure detector: 图/圖/表 captions, CJK word counts and the main-text guard (PyMuPDF)."""

from __future__ import annotations

import os
import sys
import unittest
from pathlib import Path

import pymupdf

REPO_ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = REPO_ROOT / "scripts" / "luka"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

import figure_detector as fd  # noqa: E402
from figure_detector.main_text import main_text_score  # noqa: E402
from figure_detector.model import cjk_fraction, count_words  # noqa: E402
from figure_detector.pipeline import _run_page_pipeline  # noqa: E402

PARAGRAPH = "本研究基于多源遥感数据构建了区域生态质量评价模型，并对二〇一五年至二〇二〇年的变化趋势进行了系统分析。"


def _zh_lines(page: pymupdf.Page, y: float, lines: int, x0: float = 72.0, text: str = PARAGRAPH) -> float:
    for i in range(lines):
        page.insert_text((x0, y + i * 15), text[: 32], fontname="china-s", fontsize=10.5)
    return y + lines * 15


class TestChineseCaptionClassifier(unittest.TestCase):
    def test_figure_and_table_captions(self) -> None:
        cases = {
            "图1 研究区位置示意图": "fig_caption",
            "圖 2-3 系統架構": "fig_caption",
            "图１．２　年平均气温": "fig_caption",
            "图一 ARL圖書館經費支出趨勢": "fig_caption",
            "图（二）流程": "fig_caption",
            "附图3 样本分布": "fig_caption",
            "图2": "fig_caption",
            "表1 样本描述性统计": "tab_caption",
            "表 3-1：变量定义": "tab_caption",
            "续表2 统计结果": "tab_caption",
            "續表 4 調查結果": "tab_caption",
        }
        for text, kind in cases.items():
            with self.subTest(text=text):
                self.assertEqual(fd._classify_text_block(text), kind)

    def test_prose_citing_a_figure_is_not_a_caption(self) -> None:
        for text in ("图1所示的结果表明", "图1中可以看出", "图1和图2", "图12显示了趋势", "表3表明两者相关",
                     "图书在版编目数据", "表明了", "表示", "如图1所示，"):
            with self.subTest(text=text):
                self.assertEqual(fd._classify_text_block(text), "text")

    def test_english_captions_are_unchanged(self) -> None:
        self.assertEqual(fd._classify_text_block("Figure 3. Results of the survey"), "fig_caption")
        self.assertEqual(fd._classify_text_block("Table 2: Variables"), "tab_caption")
        self.assertEqual(fd._classify_text_block("Figure 3 shows the results"), "text")


class TestCjkWordCount(unittest.TestCase):
    def test_latin_text_keeps_the_whitespace_count(self) -> None:
        self.assertEqual(count_words("The quick brown fox jumps"), 5)
        self.assertEqual(count_words(""), 0)

    def test_cjk_characters_count_as_short_words(self) -> None:
        self.assertEqual(count_words("天池伤科为东北地区骨伤学派的代表流派"), 11)  # 18 characters / 1.7
        self.assertEqual(count_words("采用 CT 和 MRI 检查"), 2 + 3)  # CT, MRI + 6 CJK characters
        self.assertEqual(count_words("图"), 1)

    def test_cjk_fraction(self) -> None:
        self.assertEqual(cjk_fraction("abc"), 0.0)
        self.assertEqual(cjk_fraction("研究区 abc"), 0.5)

    def test_chinese_prose_scores_as_main_text_but_axis_labels_do_not(self) -> None:
        pw = 595.0
        line = ((72, 100, 520, 112), {10.5: 32}, {"SimSun": 32})
        prose = "".join(PARAGRAPH[:32] for _ in range(4))
        rect = pymupdf.Rect(72, 100, 520, 160)
        lines = [((72, 100 + 15 * i, 520, 112 + 15 * i), line[1], line[2]) for i in range(4)]
        self.assertGreaterEqual(main_text_score(prose, rect, count_words(prose), lines, 10.5, "SimSun", pw), 70)

        labels = "扩大研究成果的传播范围\n加速研究成果的出版\n期刊的要求"
        lrect = pymupdf.Rect(106, 420, 214, 470)
        llines = [((106, 420 + 12 * i, 214, 430 + 12 * i), {7.5: 10}, {"SimSun": 10}) for i in range(3)]
        self.assertLess(main_text_score(labels, lrect, count_words(labels), llines, 10.5, "SimSun", pw), 70)


class TestChinesePageDetection(unittest.TestCase):
    def setUp(self) -> None:
        if os.environ.get("LUKA_FORCE_COMPAT", "").strip().lower() in ("1", "true", "yes"):
            self.skipTest("PyMuPDF test, skipped under LUKA_FORCE_COMPAT=1")

    def _page_with_drawing(self) -> tuple[pymupdf.Document, pymupdf.Page]:
        doc = pymupdf.open()
        page = doc.new_page(width=595, height=842)
        _zh_lines(page, 90, 4)
        shape = page.new_shape()
        for i in range(6):  # a small bar chart drawn with vector paths
            shape.draw_rect(pymupdf.Rect(140 + i * 50, 300 - i * 25, 170 + i * 50, 380))
        shape.draw_line((130, 380), (450, 380))
        shape.draw_line((130, 380), (130, 160))
        shape.finish(color=(0, 0, 0), fill=(0.2, 0.4, 0.8))
        shape.commit()
        page.insert_text((210, 410), "图3 各年份数据论文数量", fontname="china-s", fontsize=9)
        _zh_lines(page, 440, 5)
        return doc, page

    def test_chinese_caption_is_linked_to_the_figure(self) -> None:
        _doc, page = self._page_with_drawing()
        ctx, candidates, _ = _run_page_pipeline(page)
        self.assertEqual(len(candidates), 1, [c.rect for c in candidates])
        cand = candidates[0]
        self.assertIsNotNone(cand.caption_idx, "图3 caption below the chart must be linked")
        self.assertTrue(ctx.fig_captions[cand.caption_idx].text.startswith("图3"))
        self.assertGreater(cand.rect.y0, 145, f"the paragraph above must stay out of the figure: {cand.rect}")
        self.assertLess(cand.rect.y1, 430, f"the paragraph below must stay out of the figure: {cand.rect}")


if __name__ == "__main__":
    unittest.main()
