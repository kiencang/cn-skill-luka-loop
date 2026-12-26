"""Japanese and Korean CJK support: captions, prose filters, book splitter, filenames, and manifest (PyMuPDF)."""

from __future__ import annotations

import contextlib
import io
import json
import os
import sys
import unicodedata
import unittest
from pathlib import Path

_TESTS_DIR = Path(__file__).resolve().parent
if str(_TESTS_DIR) not in sys.path:
    sys.path.insert(0, str(_TESTS_DIR))

from _book_splitter_helpers import BookSplitterTestBase, bs, pymupdf  # noqa: E402

import figure_detector as fd  # noqa: E402
import path_guards  # noqa: E402
from book_splitter import constants as C  # noqa: E402
from book_splitter.alignment import _token_match_score  # noqa: E402
from cjk_text import (  # noqa: E402
    detect_cjk_language_from_text,
    sample_body_page_indices,
    strip_latin_diacritics,
)
from figure_detector.extract import extract_images  # noqa: E402
from figure_detector.pipeline import _run_page_pipeline  # noqa: E402
from manifest import limit_manifest_words  # noqa: E402


class TestJapaneseAndKoreanCaptions(unittest.TestCase):
    def test_japanese_figure_and_table_captions(self) -> None:
        cases = {
            "図1 GiNZA v4 Pipeline Architecture": "fig_caption",
            "図 2. バッテリ電圧と電源起因のSAFEHOLD": "fig_caption",
            "図１ 総人口の推移": "fig_caption",
            "図-1 首都圏全体での資料請求量の推移": "fig_caption",
            "（図１）家計の中長期インフレ予想の推移": "fig_caption",
            "第１－１－１図 ＧＤＰの推移": "fig_caption",
            "第2-1-3図(1) 賃金上昇率の内訳": "fig_caption",
            "付図1-1 労働参加率の推移": "fig_caption",
            "図表1 景気動向指数": "fig_caption",
            "図表Ⅰ-1-2-9 AI関連市場規模の推移": "fig_caption",
            "図表Ⅱ-2-1-3 通信トラヒックの動向": "fig_caption",
            "図I-1 システム構成": "fig_caption",
            "写真1 供試体の外観": "fig_caption",
            "写真：スーパーコンピュータ「富岳」": "fig_caption",
            "写真：中央が、長野克己ものづくりマイスター": "fig_caption",
            "写真：ものづくり現場の様子": "fig_caption",
            "参考写真：実験装置の外観": "fig_caption",
            "図1 はりの曲げ応力分布": "fig_caption",
            "図1 より高い精度のモデル": "fig_caption",
            "表1 気象観測地点ごとの観測期間": "tab_caption",
            "表Ⅱ-1 主要指標一覧": "tab_caption",
            "表-1 分析データの概要": "tab_caption",
            "（表１）記述統計量": "tab_caption",
            "第1-2表 業種別の生産性比較": "tab_caption",
            "付表2 推計に用いたデータ一覧": "tab_caption",
        }
        for text, kind in cases.items():
            with self.subTest(text=text):
                self.assertEqual(fd._classify_text_block(text), kind)

    def test_japanese_prose_citing_figure_or_table_is_not_a_caption(self) -> None:
        samples = (
            "表１の推計結果から、オフショアリングの係数は有意である。",
            "表２は、推計結果を示したものである。",
            "図３は、生まれ年毎にみた生涯平均インフレ率の推移を示している。",
            "図３によると、中央値よりも高金利になった場合は円安となる。",
            "図４では、実際のドル円レートをプロットしている。",
            "図５同様にやや格差が拡大していることを示唆している。",
            "図 10 のように，バッテリ電圧値の周期を統一する。",
            "図5 の様に格納データを符号化する。",
            "図1c は，スキップ接続を行わないモジュールを示している。",
            "第２－１－２図は、横軸に５年前の人手不足割合をとっている。",
            "図表Ⅰ-1-2-9は、市場規模の推移を示している。",
            "表Intro 解説",
            "写真：",
            "（図１）。",
            "（図１）を参照されたい。",
            "図る。",
            "図中に記載している。",
            "表す（例：a，a）。",
            "表現する「Quick Response」に由来している。",
        )
        for text in samples:
            with self.subTest(text=text):
                self.assertEqual(fd._classify_text_block(text), "text")

    def test_korean_figure_and_table_captions(self) -> None:
        cases = {
            "그림 1 연구 모형 개요": "fig_caption",
            "<그림 1> 의료정보 공유 블록체인 네트워크 구조": "fig_caption",
            "[그림 3-1] 공연수요의 가격탄력성": "fig_caption",
            "[그림 I - 1] 총인구 및 성비 추이": "fig_caption",
            "[그림 Ⅲ - 8] 연령별 고용률 변화": "fig_caption",
            "그림 ⅷ - 5 지역별 격차": "fig_caption",
            "〈그림 2〉 시스템 구성도": "fig_caption",
            "도표 1 연도별 성장 추이": "fig_caption",
            "사진 1 실험 장치 전경": "fig_caption",
            "부도 A-1 지역별 분포": "fig_caption",
            "표 1. 기초통계량": "tab_caption",
            "표 1: 변수 정의": "tab_caption",
            "<표 2-1> 2022년 하반기~2024년 상반기 평균 티켓가격": "tab_caption",
            "<표 II - 1> 일반가구의 평균 가구원 수": "tab_caption",
            "표 ⅰ - 1 인구감소지역 현황": "tab_caption",
            "표 VIII - 9 국민 평균 통근시간": "tab_caption",
            "표 XII - 1 연도별 10대 수출상품": "tab_caption",
            "<표 3-1> 가격제도 정의 및 특징": "tab_caption",
            "<표 3> 가설 3 검정을 위한 모형": "tab_caption",
            "[표 1] 표본 구성": "tab_caption",
            "부표 1 산업별 세부 지표": "tab_caption",
        }
        for text, kind in cases.items():
            with self.subTest(text=text):
                self.assertEqual(fd._classify_text_block(text), kind)

    def test_korean_prose_citing_figure_or_table_is_not_a_caption(self) -> None:
        samples = (
            "[그림 3-4]는 각각 관객수 영향과 매출액 영향을 제시한 결과임",
            "[그림 I - 1]은 총인구 추이를 보여준다.",
            "<표 II - 1>에서 확인되는 바와 같이",
            "표Intro 설명",
            "<표 3>은 비트코인 일별 수익률과 변수 간 상관분석 결과이다.",
            "<표 4>는 이상의 변수들을 바탕으로 한 회귀분석 결과를 나타낸다.",
            "<표 8>과 같다. 행사가격이 조정된 경우 평균 수익률은 높다.",
            "<표 9>에서 +1일과 +2일에 초과수익률이 음(-)으로 나타났다.",
            "<표 2>와 같이 방향성을 가질 것으로 기대하고 있다.",
            "그림 1은 실험 결과를 보여준다.",
            "표 1의 결과를 바탕으로 분석하였다.",
            "그림 1 및 그림 2를 비교하면 차이가 뚜렷하다.",
            "표 1, 표 2는 서로 다른 표본을 사용한다.",
            "표본구성과 연구방법 및 검증가설",
            "표준편차가 크게 증가하였다.",
        )
        for text in samples:
            with self.subTest(text=text):
                self.assertEqual(fd._classify_text_block(text), "text")


class TestJapaneseAndKoreanPageDetection(unittest.TestCase):
    def setUp(self) -> None:
        if os.environ.get("LUKA_FORCE_COMPAT", "").strip().lower() in ("1", "true", "yes"):
            self.skipTest("PyMuPDF test, skipped under LUKA_FORCE_COMPAT=1")

    def _draw_chart(self, page: pymupdf.Page) -> None:
        shape = page.new_shape()
        for i in range(5):
            shape.draw_rect(pymupdf.Rect(140 + i * 55, 310 - i * 24, 175 + i * 55, 380))
        shape.draw_line((130, 380), (440, 380))
        shape.draw_line((130, 380), (130, 170))
        shape.finish(color=(0, 0, 0), fill=(0.2, 0.45, 0.75))
        shape.commit()

    def test_japanese_caption_links_to_vector_chart(self) -> None:
        doc = pymupdf.open()
        page = doc.new_page(width=595, height=842)
        body = "我が国経済においては、賃上げや設備投資が堅調に推移しており、成長軌道が維持されている。"
        for i in range(4):
            page.insert_text((72, 90 + i * 15), body[:30], fontname="japan", fontsize=10.5)
        self._draw_chart(page)
        page.insert_text((180, 405), "第１－１－１図 実質ＧＤＰの推移", fontname="japan", fontsize=9.5)
        for i in range(4):
            page.insert_text((72, 440 + i * 15), body[:30], fontname="japan", fontsize=10.5)
        ctx, candidates, _ = _run_page_pipeline(page)
        doc.close()
        self.assertEqual(len(candidates), 1)
        self.assertIsNotNone(candidates[0].caption_idx)
        self.assertIn("第１－１－１図", ctx.fig_captions[candidates[0].caption_idx].text)

    def test_korean_bracketed_caption_links_to_vector_chart(self) -> None:
        doc = pymupdf.open()
        page = doc.new_page(width=595, height=842)
        body = "본 연구는 공연시장의 변동가격제 도입이 관객수와 매출액에 미치는 영향을 실증적으로 분석하였다."
        for i in range(4):
            page.insert_text((72, 90 + i * 15), body[:34], fontname="korea", fontsize=10.5)
        self._draw_chart(page)
        page.insert_text((180, 405), "[그림 3-1] 공연수요의 가격탄력성", fontname="korea", fontsize=9.5)
        for i in range(4):
            page.insert_text((72, 440 + i * 15), body[:34], fontname="korea", fontsize=10.5)
        ctx, candidates, _ = _run_page_pipeline(page)
        doc.close()
        self.assertEqual(len(candidates), 1)
        self.assertIsNotNone(candidates[0].caption_idx)
        self.assertIn("[그림 3-1]", ctx.fig_captions[candidates[0].caption_idx].text)

    def test_cjk_caption_prose_edge_cases_and_section_headings(self) -> None:
        from figure_detector.model import _SECTION_HEADING_RE, TextBlock
        from figure_detector.text import _is_short_axis_label, _merge_caption_continuations

        # Kangxi radicals (U+2F70 ⽰ -> 示, U+2F64 ⽤ -> 用) are NFKC-folded before matching.
        self.assertEqual(fd._classify_text_block("图6.4.2展\u2f70了使\u2f641×1卷积核的效果。"), "text")
        self.assertEqual(fd._classify_text_block("图1 卷积核\u2f64法示意"), "fig_caption")

        # CJK particles/prose after English Fig./Table labels vs genuine CJK titles after English labels.
        for prose in (
            "Fig. 12 に移動の軌跡を示す。",
            "Fig. 3 は本手法の構成を示す。",
            "Fig. 4 の結果より明らかである。",
            "Table 2 では実験条件をまとめる。",
            "図7 にQR コードの広がり状況を示す。",
            "Fig. 1은 실험 결과를 보여준다.",
            "Fig. 2展示了模型结构。",
            "図（２））、返済額は増加する。",
            "图2-16）",
            "그림 3-1)에서 볼 수 있듯이",
            "图2统计了数据期刊的分布情况。",
            "表3总结了主要实验参数。",
        ):
            with self.subTest(prose=prose):
                self.assertEqual(fd._classify_text_block(prose), "text")

        for cap, expected in (
            ("Fig. 1 制御バリア関数の概念図", "fig_caption"),
            ("Fig. 1 はりの曲げ応力分布", "fig_caption"),
            ("Fig. 1 より高い精度のモデル", "fig_caption"),
            ("Fig. 1 中国经济发展趋势", "fig_caption"),
            ("Fig. 1 가격제도 정의 및 특징", "fig_caption"),
            ("图2 统计结果", "fig_caption"),
            ("表3 报告摘要", "tab_caption"),
        ):
            with self.subTest(cap=cap):
                self.assertEqual(fd._classify_text_block(cap), expected)

        # CJK section headings vs numeric unit labels.
        for heading in ("2.1.1 世界と日本における二酸化炭素", "第1章 概要", "四、2000—2024年气候变化", "はじめに"):
            self.assertTrue(_SECTION_HEADING_RE.match(heading), heading)
        for non_heading in ("1.5 億円", "2.3 万人", "1. 入力"):
            self.assertFalse(_SECTION_HEADING_RE.match(non_heading), non_heading)

        # CJK word_count keeps body lines out of short-axis-label classification.
        zh_body = TextBlock(pymupdf.Rect(70, 200, 420, 214), "北方大部地区（图1.9右）气温偏高。", "text", rows=1)
        self.assertGreaterEqual(zh_body.word_count, 8)
        self.assertFalse(_is_short_axis_label(zh_body))

        # CJK sentence-ending caption stops vertical continuation merge.
        cap_blk = TextBlock(pymupdf.Rect(70, 300, 320, 315), "图1 区域气候变化示意图。", "fig_caption", rows=1)
        body_blk = TextBlock(pymupdf.Rect(70, 318, 340, 333), "由图可见北方地区气温明显上升。", "text", rows=1)
        merged_stop = _merge_caption_continuations([cap_blk, body_blk], [])
        self.assertEqual(len(merged_stop), 2)

        # Bare caption label + tab gap on same row merges with its title, but NOT with prose.
        bare = TextBlock(pymupdf.Rect(63.2, 374.4, 90.2, 404.3), "圖3-2", "fig_caption", rows=1)
        title = TextBlock(pymupdf.Rect(110.1, 373.4, 211.3, 404.8), "歷年產檢平均利用率", "text", rows=1)
        merged_tab = _merge_caption_continuations([bare, title], [])
        self.assertEqual(len(merged_tab), 1)
        self.assertEqual(merged_tab[0].kind, "fig_caption")
        self.assertEqual(merged_tab[0].text, "圖3-2 歷年產檢平均利用率")
        self.assertAlmostEqual(merged_tab[0].rect.x1, 211.3, places=1)

        bare_en = TextBlock(pymupdf.Rect(60.0, 200.0, 95.0, 214.0), "Fig. 12", "fig_caption", rows=1)
        ja_tail = TextBlock(pymupdf.Rect(110.0, 200.0, 260.0, 214.0), "に移動の軌跡を示す。", "text", rows=1)
        not_merged = _merge_caption_continuations([bare_en, ja_tail], [])
        self.assertEqual(len(not_merged), 2)

    def test_cjk_heading_and_body_line_do_not_bleed_into_figure_and_tab_caption_links(self) -> None:
        doc = pymupdf.open()
        page = doc.new_page(width=595, height=842)
        # Heading and CJK prose line sit just 10 pt above the chart: Phase 6 must not pull them in.
        page.insert_text((72, 130), "2.1.1 世界と日本における二酸化炭素", fontname="japan", fontsize=11)
        page.insert_text((72, 152), "北方大部地区气温变化趋势明显偏高（图1.9右）。", fontname="china-s", fontsize=10)
        self._draw_chart(page)
        # Bare caption label separated from its same-row title by a 20 pt tab stop.
        page.insert_text((130, 405), "圖3-2", fontname="china-t", fontsize=10)
        page.insert_text((180, 405), "歷年產檢平均利用率", fontname="china-t", fontsize=10)
        ctx, candidates, _ = _run_page_pipeline(page)
        doc.close()
        self.assertEqual(len(candidates), 1)
        cand = candidates[0]
        self.assertGreater(cand.rect.y0, 158.0, f"heading/body line bled into figure: {cand.rect}")
        self.assertIsNotNone(cand.caption_idx)
        self.assertIn("歷年產檢平均利用率", ctx.fig_captions[cand.caption_idx].text)

    def test_framed_cjk_chart_with_inner_caption_and_subtitle_panels(self) -> None:
        doc = pymupdf.open()
        page = doc.new_page(width=595, height=842)
        # Framed figure card containing its own caption, date ticks, and chart source/note footers.
        shape = page.new_shape()
        shape.draw_rect(pymupdf.Rect(60, 80, 520, 300))
        for i in range(6):
            shape.draw_rect(pymupdf.Rect(100 + i * 55, 220 - i * 15, 130 + i * 55, 245))
        shape.draw_line((90, 245), (460, 245))
        shape.finish(color=(0, 0, 0), fill=(0.25, 0.5, 0.8))
        shape.commit()
        page.insert_text((72, 96), "図表Ⅰ-1-1-12 クラウドサービスの利用状況の推移", fontname="japan", fontsize=9.5)
        page.insert_text((95, 260), "2019年5月 2020年5月 2021年5月 2022年5月 2023年5月 2024年5月", fontname="japan", fontsize=7.5)
        page.insert_text((72, 276), "※全社での利用と一部事業所または部門での利用を合計した値である", fontname="japan", fontsize=7.5)
        page.insert_text((72, 290), "（出典）総務省「通信利用動向調査」を基に作成", fontname="japan", fontsize=7.5)

        # Body paragraph separating the two figures, then an above-figure caption + subtitle + subpanel + unit.
        page.insert_text((72, 330), "我が国経済においては、賃上げや設備投資が堅調に推移しており、成長軌道が維持されている。", fontname="japan", fontsize=10)
        page.insert_text((72, 380), "第１－１－２図　ＧＤＰギャップ・潜在成長率の動向", fontname="japan", fontsize=9.5)
        page.insert_text((100, 394), "ＧＤＰギャップは振れを伴いながらも改善傾向。潜在成長率は低位にとどまる。", fontname="japan", fontsize=8.5)
        page.insert_text((72, 408), "（１）実質ＧＤＰと潜在ＧＤＰの推移", fontname="japan", fontsize=8.5)
        page.insert_text((100, 420), "（実質ＧＤＰに対する前期比寄与度、％）", fontname="japan", fontsize=8.0)
        shape2 = page.new_shape()
        for i in range(5):
            shape2.draw_rect(pymupdf.Rect(140 + i * 55, 500 - i * 18, 175 + i * 55, 560))
        shape2.draw_line((130, 560), (440, 560))
        shape2.draw_line((130, 560), (130, 435))
        shape2.finish(color=(0, 0, 0), fill=(0.2, 0.45, 0.75))
        shape2.commit()

        ctx, candidates, _ = _run_page_pipeline(page)
        doc.close()
        self.assertEqual(len(candidates), 2, [c.rect for c in candidates])
        # Second figure (lower) must link to 第１－１－２図 across the subtitle & subpanel lines.
        lower = max(candidates, key=lambda c: c.rect.y0)
        self.assertIsNotNone(lower.caption_idx)
        self.assertIn("第１－１－２図", ctx.fig_captions[lower.caption_idx].text)

    def test_side_by_side_framed_cards_keep_their_own_inner_captions(self) -> None:
        doc = pymupdf.open()
        page = doc.new_page(width=595, height=842)
        for x0, x1, label in (
            (63, 290, "図表Ⅰ-1-2-7 生成AIサービス利用経験（国別）"),
            (308, 535, "図表Ⅰ-1-2-8 生成AIサービス利用経験（年代別、日本）"),
        ):
            shape = page.new_shape()
            shape.draw_rect(pymupdf.Rect(x0, 192, x1, 405))
            for k in range(4):
                shape.draw_rect(pymupdf.Rect(x0 + 30 + k * 40, 320 - k * 15, x0 + 52 + k * 40, 360))
            shape.draw_line((x0 + 20, 360), (x1 - 20, 360))
            shape.finish(color=(0, 0, 0), fill=(0.25, 0.5, 0.8))
            shape.commit()
            page.insert_text((x0 + 8, 208), label, fontname="japan", fontsize=8.5)

        ctx, candidates, _ = _run_page_pipeline(page)
        doc.close()
        self.assertEqual(len(candidates), 2, [c.rect for c in candidates])
        candidates.sort(key=lambda c: c.rect.x0)
        left, right = candidates
        self.assertIsNotNone(left.caption_idx)
        self.assertIsNotNone(right.caption_idx)
        self.assertEqual(left.caption_side, "inner")
        self.assertEqual(right.caption_side, "inner")
        self.assertIn("図表Ⅰ-1-2-7", ctx.fig_captions[left.caption_idx].text)
        self.assertIn("図表Ⅰ-1-2-8", ctx.fig_captions[right.caption_idx].text)


class TestCjkFilenamesSlugsAndManifest(unittest.TestCase):
    def test_strip_latin_diacritics_preserves_kana_dakuten_and_hangul(self) -> None:
        # Both composed NFC and macOS-style decomposed NFD inputs must keep dakuten & Hangul intact.
        self.assertEqual(strip_latin_diacritics("がぎぐげご_パピプペポ", compatibility=True), "がぎぐげご_パピプペポ")
        nfd_kana = unicodedata.normalize("NFD", "がぎぐげご_パピプペポ")
        self.assertEqual(strip_latin_diacritics(nfd_kana, compatibility=True), "がぎぐげご_パピプペポ")
        self.assertEqual(strip_latin_diacritics("ﾃﾞｰﾀ", compatibility=True), "データ")
        nfd_ko = unicodedata.normalize("NFD", "딥러닝 개론")
        self.assertEqual(strip_latin_diacritics(nfd_ko, compatibility=True), "딥러닝 개론")
        self.assertEqual(strip_latin_diacritics("Báo cáo định lượng", compatibility=True), "Bao cao đinh luong")

    def test_output_filenames_keep_japanese_and_korean(self) -> None:
        cases = {
            "機械学習入門_はじめてのAI_layout_vi.html": "機械学習入門_はじめてのAI_layout_vi.html",
            "がぎぐげご_パピプペポ_layout_vi.html": "がぎぐげご_パピプペポ_layout_vi.html",
            "データ解析・入門_layout_vi.html": "データ解析_入門_layout_vi.html",
            "딥러닝_개론_기초_layout_vi.html": "딥러닝_개론_기초_layout_vi.html",
            "2023_기업지배구조원칙_OECD_layout_vi.html": "2023_기업지배구조원칙_OECD_layout_vi.html",
        }
        for raw, expected in cases.items():
            with self.subTest(raw=raw):
                out, _ = path_guards.sanitize_output_filename(Path("x") / raw)
                self.assertEqual(out.name, expected)

    def test_chapter_slugs_and_title_normalization_for_ja_ko(self) -> None:
        self.assertEqual(C._slugify_segment("第1章 はじめに・経済の動向"), "第1章_はじめに_経済の動向")
        self.assertEqual(C._slugify_segment("付録A データの詳細"), "付録a_データの詳細")
        self.assertEqual(C._slugify_segment("제1장 서론 및 연구 배경"), "제1장_서론_및_연구_배경")
        self.assertEqual(C._slugify_segment("부록 1. 통계 자료"), "부록_1_통계_자료")
        self.assertEqual(C._slugify_segment("はじめに"), "はじめに")
        self.assertEqual(C._slugify_segment("목차"), "목차")

        # strip_accents=True must NOT turn Hangul into Jamo or strip Kana dakuten.
        self.assertEqual(C._normalize_text("제1장 서론", strip_accents=True), "제1장 서론")
        self.assertEqual(C._normalize_text("データの詳細", strip_accents=True), C._normalize_text("データの詳細"))

        # Two-syllable Korean nouns and Kana pairs count as match tokens.
        self.assertTrue(C._is_match_token("서론"))
        self.assertTrue(C._is_match_token("부록"))
        self.assertFalse(C._is_match_token("및"))
        self.assertTrue(C._is_match_token("はじ"))

        ja_score = _token_match_score(
            C._normalize_text("第1章 データの詳細"),
            C._normalize_text("第1章 データの詳細", strip_accents=True),
            C._normalize_text("第1章データの詳細（補足）"),
            C._normalize_text("第1章データの詳細（補足）", strip_accents=True),
        )
        self.assertGreaterEqual(ja_score, 0.8)

    def test_manifest_truncation_for_japanese_and_korean(self) -> None:
        ja_cap = (
            "図1 機械学習を用いた宇宙機の故障予兆検知システムにおける異常スコアの"
            "時系列変化と閾値設定の比較結果および従来手法との精度検証"
        )
        ja_short = limit_manifest_words(ja_cap, max_words=20)
        self.assertTrue(ja_short.endswith("..."))
        self.assertLessEqual(len(ja_short), 42)

        ko_cap = (
            "그림 1 딥러닝 기반 단기 전력부하 예측 모델의 원-핫 인코딩 입력 구조와 "
            "시간대별 예측 오차 비교 분석 결과 및 성능 지표 요약 보고서"
        )
        ko_short = limit_manifest_words(ko_cap, max_words=10)
        self.assertTrue(ko_short.endswith("..."))
        self.assertEqual(len(ko_short[:-3].split()), 10)


class TestJapaneseAndKoreanBookVocabulary(unittest.TestCase):
    def test_toc_and_non_toc_lists(self) -> None:
        for text in ("目 次", "本編目次", "もくじ", "목차", "목 차", "총목차", "차례"):
            self.assertTrue(C._TOC_HEADING_RE.search(text), text)
        for text in (
            "図目次",
            "表目次",
            "図表目次",
            "図表索引",
            "表索引",
            "표 목차",
            "표 목 차",
            "그림 목차",
            "그 림 목 차",
            "도 표 목 차",
            "도표 차례",
        ):
            self.assertTrue(C._NON_TOC_LIST_RE.search(text), text)
            self.assertFalse(C._TOC_HEADING_RE.search(text) and not C._NON_TOC_LIST_RE.search(text), text)

        ja_line = "第1節　AI進展の経緯と生成AIのインパクト・・・・・・・35"
        self.assertTrue(C._TOC_DOTTED_RE.search(ja_line))
        self.assertTrue(C._LONG_DOT_LEADER_RE.search(ja_line))
        m_ja = C._TOC_LINE_TRAILING_PAGE_RE.match(ja_line)
        self.assertIsNotNone(m_ja)
        self.assertEqual(m_ja.group("page"), "35")

        for row in (
            "<표 1-1> 정부의 연구개발 개입 논거 2",
            "[그림 6-1] 전력산업기반기금 운용규모 135",
            "표 I - 1 총인구, 성비 및 외국인 인구 34",
            "표 VIII -10 주요 열악 통근 통행권 160",
            "그림 ⅷ - 5 지역별 격차 210",
            "図表Ⅰ-1-2-9 AI関連市場規模 45",
            "第1-1-1図 実質GDPの推移 12",
            "Figure 2.1 Overview of Pipeline 18",
            "Table A-3 Summary Statistics 95",
        ):
            self.assertTrue(C._LIST_OF_FIG_TAB_ROW_RE.match(row), row)
        for row in (
            "Ⅰ. 정부연구개발예산의 개요 1",
            "제1장 서론 및 연구 배경 1",
            "第1節 AI進展の経緯 35",
            "표지 및 일러두기 2",
            "Table of Contents 3",
            "Figures and Tables 7",
        ):
            self.assertFalse(C._LIST_OF_FIG_TAB_ROW_RE.match(row), row)

    def test_chapters_front_and_back_matter(self) -> None:
        for text in ("第1章 はじめに", "第1回 概要", "付録A データ", "제1장 서론", "제2부 분석", "부록 1 통계"):
            self.assertTrue(C._CHAPTER_HEADING_RE.match(text), text)
        for text in ("제1절 개요", "第1節 概要"):
            self.assertFalse(C._CHAPTER_HEADING_RE.match(text), text)

        for text in (
            "はじめに",
            "まえがき",
            "もくじ",
            "서 문",
            "머리말",
            "요약",
            "〈요약〉",
            "국문요약 (Full Version)",
            "영문요약 (Executive Summary)",
            "그 림 목 차",
            "프롤로그",
            "목차",
        ):
            self.assertTrue(C._FRONT_MATTER_RE.match(text), text)
        for text in ("표지 유전자 분석", "사사로운 기록", "요약 통계량 분석"):
            self.assertFalse(C._FRONT_MATTER_RE.match(text), text)

        for text in (
            "付録A データ",
            "図表索引",
            "表索引",
            "おわりに",
            "あとがき",
            "参考文献",
            "索引",
            "부록 1",
            "참고문헌",
            "색인",
            "찾아보기",
            "맺음말",
        ):
            self.assertTrue(C._BACK_MATTER_RE.match(text), text)

        for text, num in (("12 ページ", "12"), ("15쪽", "15"), ("8 페이지", "8")):
            m = C._STANDALONE_PAGE_NUM_RE.match(text)
            self.assertIsNotNone(m, text)
            self.assertEqual(m.group(1), num)

    def test_role_ornaments_cjk_vocabulary_and_edge_separators(self) -> None:
        # _strip_role_ornaments must keep balanced parenthetical suffixes intact while removing enclosing/leading tags.
        ornament_cases = {
            "국문요약(full version)": "국문요약(full version)",
            "[부록] 정부연구개발예산 주요 통계": "부록 정부연구개발예산 주요 통계",
            "[부록]": "부록",
            "❙참고문헌❙": "참고문헌",
            "▪부록": "부록",
            "〈요약〉": "요약",
            "【付録】": "付録",
            "[ 用語集 ]": "用語集",
        }
        for raw, expected in ornament_cases.items():
            with self.subTest(raw=raw):
                self.assertEqual(C._strip_role_ornaments(raw), expected)

        # Front-matter regex still matches Korean parenthetical summaries after ornament stripping.
        for text in (
            "국문요약(full version)",
            "エグゼクティブサマリー",
            "事例一覧",
            "コラム一覧",
            "本文を読む前に",
            "見返し",
            "扉",
            "緒言",
            "発刊によせて",
            "글상자 차례",
        ):
            self.assertTrue(C._FRONT_MATTER_RE.match(C._strip_role_ornaments(text)), text)

        for text in (
            "用語の説明",
            "用語一覧",
            "解答例",
            "付属統計資料",
            "資料編",
            "裏表紙",
            "뒷표지",
            "해답",
            "[부록] 주요 통계",
            "❙참고문헌❙",
        ):
            self.assertTrue(C._BACK_MATTER_RE.match(C._strip_role_ornaments(text)), text)

        for text in ("事項索引", "人名索引", "주제색인"):
            self.assertTrue(C._BACK_MATTER_INDEX_SUFFIX_RE.match(text), text)

        for text in ("ABSTRACT", "Executive Summary", "영문요약", "英文摘要"):
            self.assertTrue(C._BACK_MATTER_TRAILING_ABSTRACT_RE.match(text), text)

        # Book-titled TOC headings and CJK column/box lists.
        for text in ("令和6年版 通商白書 目次", "目次 労働経済の分析"):
            self.assertTrue(C._TOC_HEADING_RE.search(text), text)
        for text in ("コラム目次", "コラム索引", "글상자 차례", "상자 목차", "专栏目录"):
            self.assertTrue(C._NON_TOC_LIST_RE.search(text), text)

        # Underscore TOC separator, 2-char CJK heads, zero-padded pages valid, bare 0/00 rejected.
        for line, expected_page in (("참고문헌_127", "127"), ("부록_139", "139"), ("索引  07", "07")):
            m = C._TOC_LINE_TRAILING_PAGE_RE.match(line)
            self.assertIsNotNone(m, line)
            self.assertEqual(m.group("page"), expected_page)
        for bad in ("項目  0", "項目  00", "부록_0"):
            self.assertIsNone(C._TOC_LINE_TRAILING_PAGE_RE.match(bad), bad)

        # KEDI underscore header/footer edge page numbers; reject page 0.
        for line, expected in (("20 _ 제1장 서론", "20"), ("Ⅰ. 서론 _21", "21"), ("15 _ 부록", "15")):
            m = C._EDGE_PAGE_NUM_RE.search(line)
            self.assertIsNotNone(m, line)
            self.assertEqual(m.group(1) or m.group(2), expected)
        self.assertIsNone(C._EDGE_PAGE_NUM_RE.search("0 _ 표지"))

        # Fullwidth Roman bare parts.
        self.assertEqual(C._parse_bare_roman_part("Ⅰ. 서론"), 1)
        self.assertEqual(C._parse_bare_roman_part("Ⅱ 総論"), 2)
        self.assertEqual(C._parse_bare_roman_part("Ⅲ. 정책 방향"), 3)


class TestJapaneseAndKoreanBookSplit(BookSplitterTestBase):
    def _make_book(
        self,
        pdf: Path,
        *,
        fontname: str,
        front_heading: str,
        toc_heading: str,
        list_heading: str,
        chapters: list[tuple[str, str, int]],
        prose: str,
        footer_fmt: str,
        bookmarks: bool = False,
    ) -> None:
        doc = pymupdf.open()
        # Cover + preface
        p1 = doc.new_page(width=595, height=842)
        p1.insert_text((60, 120), front_heading, fontname=fontname, fontsize=20)
        for i in range(12):
            p1.insert_text((60, 170 + i * 18), prose[:34], fontname=fontname, fontsize=11)

        # Printed TOC
        toc = doc.new_page(width=595, height=842)
        toc.insert_text((250, 90), toc_heading, fontname=fontname, fontsize=18)
        y = 140.0
        for label, title, printed in chapters:
            toc.insert_text((60, y), f"{label} {title}".strip() + "................", fontname=fontname, fontsize=11)
            toc.insert_text((520, y), str(printed), fontname="helv", fontsize=11)
            y += 26

        # List of tables (must NOT be misclassified as TOC)
        lot = doc.new_page(width=595, height=842)
        lot.insert_text((240, 90), list_heading, fontname=fontname, fontsize=16)
        for k in range(1, 5):
            lot.insert_text((60, 130 + k * 24), f"Table {k} ........", fontname="helv", fontsize=10.5)
            lot.insert_text((520, 130 + k * 24), str(k * 3), fontname="helv", fontsize=10.5)

        starts = {printed: f"{label} {title}".strip() for label, title, printed in chapters}
        for n in range(1, 17):
            pg = doc.new_page(width=595, height=842)
            y0 = 110.0
            if n in starts:
                pg.insert_text((60, y0), starts[n], fontname=fontname, fontsize=20)
                y0 += 40
            for i in range(18):
                pg.insert_text((60, y0 + i * 18), prose[:34], fontname=fontname, fontsize=11)
            pg.insert_text((275, 810), footer_fmt.format(n=n), fontname=fontname, fontsize=9)

        if bookmarks:
            doc.set_toc(
                [[1, front_heading, 1], [1, toc_heading, 2]]
                + [[1, starts[p], p + 3] for p in sorted(starts)]
            )
        doc.save(str(pdf))
        doc.close()

    def test_japanese_printed_toc_and_resolve(self) -> None:
        chapters = [
            ("第1章", "マクロ経済の動向", 1),
            ("第2章", "労働市場と賃金", 5),
            ("付録", "推計データ一覧", 9),
            ("参考文献", "", 13),
        ]
        pdf = self.root / "input" / "経済財政白書.pdf"
        self._make_book(
            pdf,
            fontname="japan",
            front_heading="はじめに",
            toc_heading="目 次",
            list_heading="図目次",
            chapters=chapters,
            prose="我が国経済は緩やかな回復を続けており設備投資や個人消費の動向が注目されている。",
            footer_fmt="{n} ページ",
        )
        with contextlib.redirect_stdout(io.StringIO()):
            info = bs.inspect_book(pdf, repo_root=self.root)
        self.assertEqual(info["tier"], "tier1_printed_toc")
        self.assertEqual(info["toc_pages"], [2])

        entries = [{"label": lb, "title": tt or lb, "printed_page": p, "level": 1} for lb, tt, p in chapters]
        toc_json = self.root / "work" / "toc_ja.json"
        toc_json.write_text(json.dumps({"toc_pages": [2], "entries": entries}, ensure_ascii=False), encoding="utf-8")
        with contextlib.redirect_stdout(io.StringIO()):
            resolved = bs.resolve_split(pdf, toc_json, repo_root=self.root)
        self.assertEqual([r["pdf_page"] for r in resolved["resolved_entries"]], [4, 8, 12, 16])
        plan = resolved["suggested_plan"]
        self.assertEqual(plan[0]["role"], "front_matter")
        self.assertEqual(plan[-1]["role"], "back_matter")
        self.assertIn("マクロ経済の動向", plan[1]["name"])
        self.assertIn("付録", plan[3]["name"])

    def test_korean_bookmarks_keep_hangul_names_and_roles(self) -> None:
        chapters = [
            ("제1장", "서론 및 연구 배경", 1),
            ("제2장", "실증 분석 결과", 5),
            ("부록", "통계 자료", 9),
            ("참고문헌", "", 13),
        ]
        pdf = self.root / "input" / "변동가격제_연구.pdf"
        self._make_book(
            pdf,
            fontname="korea",
            front_heading="머리말",
            toc_heading="목차",
            list_heading="표 목차",
            chapters=chapters,
            prose="본 연구는 공연시장에서 변동가격제가 관객수와 매출액에 미치는 영향을 실증적으로 분석하였다.",
            footer_fmt="{n}쪽",
            bookmarks=True,
        )
        with contextlib.redirect_stdout(io.StringIO()):
            info = bs.inspect_book(pdf, repo_root=self.root)
        self.assertEqual(info["tier"], "tier0_bookmarks")
        plan = info["suggested_plan"]
        self.assertEqual(plan[0]["role"], "front_matter")
        self.assertEqual(plan[-1]["role"], "back_matter")
        names = [p["name"] for p in plan]
        self.assertTrue(any("제1장_서론" in n for n in names), names)
        self.assertTrue(any("부록" in n for n in names), names)
        self.assertTrue(any("참고문헌" in n for n in names), names)
        self.assertFalse(any(n.endswith("_section") for n in names), names)

    def test_korean_printed_toc_skips_list_of_tables_and_resolves(self) -> None:
        chapters = [
            ("제1장", "서론 및 연구 배경", 1),
            ("제2장", "실증 분석 결과", 5),
            ("부록", "통계 자료", 9),
            ("참고문헌", "", 13),
        ]
        pdf = self.root / "input" / "변동가격제_목차.pdf"
        self._make_book(
            pdf,
            fontname="korea",
            front_heading="서 문",
            toc_heading="목 차",
            list_heading="표 목차",
            chapters=chapters,
            prose="본 연구는 공연시장에서 변동가격제가 관객수와 매출액에 미치는 영향을 실증적으로 분석하였다.",
            footer_fmt="{n}쪽",
            bookmarks=False,
        )
        with contextlib.redirect_stdout(io.StringIO()):
            info = bs.inspect_book(pdf, repo_root=self.root)
        self.assertEqual(info["tier"], "tier1_printed_toc")
        self.assertEqual(info["toc_pages"], [2], "표 목차 on page 3 must not be included in toc_pages")

        entries = [{"label": lb, "title": tt or lb, "printed_page": p, "level": 1} for lb, tt, p in chapters]
        toc_json = self.root / "work" / "toc_ko.json"
        toc_json.write_text(json.dumps({"toc_pages": [2], "entries": entries}, ensure_ascii=False), encoding="utf-8")
        with contextlib.redirect_stdout(io.StringIO()):
            resolved = bs.resolve_split(pdf, toc_json, repo_root=self.root)
        self.assertEqual([r["pdf_page"] for r in resolved["resolved_entries"]], [4, 8, 12, 16])
        plan = resolved["suggested_plan"]
        self.assertEqual(plan[0]["role"], "front_matter")
        self.assertEqual(plan[-1]["role"], "back_matter")
        self.assertIn("제1장_서론", plan[1]["name"])

    def test_japanese_katakana_dot_leader_two_col_toc(self) -> None:
        pdf = self.root / "input" / "情報通信白書_目次.pdf"
        doc = pymupdf.open()
        p1 = doc.new_page(width=595, height=842)
        p1.insert_text((60, 120), "はじめに", fontname="japan", fontsize=20)
        p1.insert_text((60, 170), "本書は情報通信の動向をまとめた白書である。", fontname="japan", fontsize=11)

        toc = doc.new_page(width=595, height=842)
        toc.insert_text((60, 72), "本編目次", fontname="japan", fontsize=24)
        left_items = [
            "第1章 AI進展の経緯・・・・・・・1",
            "第1節 生成AIの概要・・・・・・・2",
            "第2節 社会基盤化・・・・・・・・4",
            "第2章 デジタル政策・・・・・・・6",
            "第1節 経済成長・・・・・・・・・・7",
        ]
        right_items = [
            "第3章 国際連携・・・・・・・・・10",
            "第1節 G7とOECD・・・・・・・・11",
            "第2節 郵政行政・・・・・・・・・13",
            "付録 統計データ・・・・・・・・・15",
            "図表索引・・・・・・・・・・・・17",
        ]
        for idx, txt in enumerate(left_items):
            toc.insert_text((45, 160 + idx * 24), txt, fontname="japan", fontsize=9.5)
        for idx, txt in enumerate(right_items):
            toc.insert_text((320, 160 + idx * 24), txt, fontname="japan", fontsize=9.5)

        for n in range(1, 19):
            pg = doc.new_page(width=595, height=842)
            pg.insert_text((60, 100), f"本文ページ {n} 情報通信分野の最新動向と課題について概観する。", fontname="japan", fontsize=11)
            pg.insert_text((280, 810), str(n), fontname="helv", fontsize=9)
        doc.save(str(pdf))
        doc.close()

        with contextlib.redirect_stdout(io.StringIO()):
            info = bs.inspect_book(pdf, repo_root=self.root)
        self.assertEqual(info["tier"], "tier1_printed_toc")
        self.assertEqual(info["toc_pages"], [2])
        toc_txt = info["toc_pages_text"][0]["text"]
        self.assertIn("本編目次", toc_txt)
        self.assertIn("第3章 国際連携", toc_txt)
        self.assertNotIn("・・・・・・・", toc_txt)

    def test_korean_list_of_tables_and_figures_with_running_toc_header_rejected(self) -> None:
        pdf = self.root / "input" / "kistep_kostat_toc_guard.pdf"
        doc = pymupdf.open()
        # p1: cover/preface
        p1 = doc.new_page(width=595, height=842)
        p1.insert_text((60, 120), "발 간 사", fontname="korea", fontsize=20)
        p1.insert_text((60, 170), "본 보고서는 정부연구개발예산 현황을 종합적으로 분석한다.", fontname="korea", fontsize=11)

        # p2: real chapter TOC
        p2 = doc.new_page(width=595, height=842)
        p2.insert_text((60, 74), "목 차", fontname="korea", fontsize=9)
        p2.insert_text((240, 130), "목 차", fontname="korea", fontsize=20)
        for idx, (title, pg_no) in enumerate(
            [
                ("Ⅰ. 정부연구개발예산의 개요", 1),
                ("제1절 개념 정의", 1),
                ("Ⅱ. 부처별 예산 현황", 5),
                ("Ⅲ. 회계별 예산 현황", 9),
                ("Ⅳ. 기금별 예산 현황", 13),
            ]
        ):
            p2.insert_text((60, 200 + idx * 26), f"{title}············", fontname="korea", fontsize=11)
            p2.insert_text((520, 200 + idx * 26), str(pg_no), fontname="helv", fontsize=11)

        # p3: List of Tables WITH running header "목 차" at top
        p3 = doc.new_page(width=595, height=842)
        p3.insert_text((60, 74), "목 차", fontname="korea", fontsize=9)
        p3.insert_text((230, 130), "표 목 차", fontname="korea", fontsize=20)
        for k in range(1, 7):
            p3.insert_text((60, 200 + k * 24), f"<표 1-{k}> 예산 항목 현황············", fontname="korea", fontsize=10)
            p3.insert_text((520, 200 + k * 24), str(k * 2), fontname="helv", fontsize=10)

        # p4: Continuation of List of Tables WITH running header "Contents" (KOSTAT pattern)
        p4 = doc.new_page(width=595, height=842)
        p4.insert_text((500, 52), "Contents", fontname="helv", fontsize=13)
        for k, rom in enumerate(("I", "II", "III", "VIII", "XII"), start=1):
            p4.insert_text((60, 150 + k * 24), f"표 {rom} - {k} 연도별 주요 지표", fontname="korea", fontsize=9.5)
            p4.insert_text((520, 150 + k * 24), str(k * 3), fontname="helv", fontsize=9.5)

        # p5: Spaced "그 림 목 차" WITH running header "목 차"
        p5 = doc.new_page(width=595, height=842)
        p5.insert_text((60, 74), "목 차", fontname="korea", fontsize=9)
        p5.insert_text((220, 130), "그 림 목 차", fontname="korea", fontsize=20)
        for k in range(1, 7):
            p5.insert_text((60, 200 + k * 24), f"[그림 1-{k}] 재원구조 추이············", fontname="korea", fontsize=10)
            p5.insert_text((520, 200 + k * 24), str(k * 2 + 1), fontname="helv", fontsize=10)

        # p6: Short continuation of List of Figures (5 rows + running header "목 차")
        p6 = doc.new_page(width=595, height=842)
        p6.insert_text((60, 74), "목 차", fontname="korea", fontsize=9)
        for k in range(1, 6):
            p6.insert_text((60, 150 + k * 24), f"[그림 6-{k}] 기금별 운용규모 추이············", fontname="korea", fontsize=10)
            p6.insert_text((520, 150 + k * 24), str(10 + k), fontname="helv", fontsize=10)

        for n in range(1, 17):
            pg = doc.new_page(width=595, height=842)
            pg.insert_text((60, 110), f"본문 {n}쪽 정부연구개발예산 현황분석 내용이다.", fontname="korea", fontsize=11)
            pg.insert_text((275, 810), str(n), fontname="helv", fontsize=9)

        doc.save(str(pdf))
        doc.close()

        with contextlib.redirect_stdout(io.StringIO()):
            info = bs.inspect_book(pdf, repo_root=self.root)
        self.assertEqual(info["tier"], "tier1_printed_toc")
        self.assertEqual(info["toc_pages"], [2], "List of Tables/Figures pages (p3-p6) must be excluded")

    def test_cjk_subsplit_uses_pure_cjk_heading_without_latin(self) -> None:
        pdf = self.root / "input" / "ja_long_chapter_subsplit.pdf"
        doc = pymupdf.open()
        prose = "我が国経済における設備投資と労働生産性の関係について長期的な統計データから検証する。"
        # p1: cover, p2..p20: Chapter 1 (19p > max_chapter_pages=10) with a pure Japanese heading on p11, p21..p25: Chapter 2
        p1 = doc.new_page(width=595, height=842)
        p1.insert_text((60, 120), "はじめに", fontname="japan", fontsize=20)
        for pno in range(2, 26):
            pg = doc.new_page(width=595, height=842)
            y = 100.0
            if pno == 2:
                pg.insert_text((60, y), "第1章 マクロ経済の長期分析", fontname="japan", fontsize=20)
                y += 40
            elif pno == 11:
                pg.insert_text((60, y), "第2節 賃金動向と設備投資の展望", fontname="japan", fontsize=17)
                y += 36
            elif pno == 21:
                pg.insert_text((60, y), "第2章 今後の政策課題", fontname="japan", fontsize=20)
                y += 40
            for i in range(16):
                pg.insert_text((60, y + i * 18), prose, fontname="japan", fontsize=10.5)
        doc.set_toc(
            [
                [1, "はじめに", 1],
                [1, "第1章 マクロ経済の長期分析", 2],
                [2, "第1節 概況", 2],
                [1, "第2章 今後の政策課題", 21],
            ]
        )
        doc.save(str(pdf))
        doc.close()

        with contextlib.redirect_stdout(io.StringIO()):
            info = bs.inspect_book(pdf, max_chapter_pages=10, repo_root=self.root)
        self.assertEqual(info["tier"], "tier0_bookmarks")
        ch1_parts = [p for p in info["suggested_plan"] if "第1章" in p["name"]]
        self.assertEqual(len(ch1_parts), 2, ch1_parts)
        self.assertEqual(ch1_parts[0]["end_page"], 10)
        self.assertEqual(ch1_parts[1]["start_page"], 11)
        self.assertEqual(ch1_parts[1].get("split_basis"), "heading")

    def test_headless_numeric_table_rejected_as_printed_toc(self) -> None:
        pdf = self.root / "input" / "ja_trade_matrix_not_toc.pdf"
        doc = pymupdf.open()
        prose = "世界貿易投資動向の統計表に関する解説であり各国別の増減率を一覧化した資料である。"
        for pno in range(1, 21):
            pg = doc.new_page(width=595, height=842)
            if pno in (4, 5, 6):
                # Numeric matrix rows with non-monotonic trailing numbers including 0 and no TOC heading/leaders
                rows = [
                    ("北米地域輸出額前年比", "14"),
                    ("欧州連合向け投資残高", "0"),
                    ("アジア新興国貿易収支", "87"),
                    ("中南米資源輸出構成比", "12"),
                    ("中東エネルギー輸入量", "65"),
                    ("アフリカ直接投資件数", "3"),
                    ("大洋州農産品貿易比率", "41"),
                    ("東アジア電子部品推移", "9"),
                    ("東南アジア製造業比率", "52"),
                    ("南アジア情報産業推移", "18"),
                ]
                for idx, (label, val) in enumerate(rows):
                    pg.insert_text((60, 120 + idx * 24), label, fontname="japan", fontsize=10.5)
                    pg.insert_text((500, 120 + idx * 24), val, fontname="helv", fontsize=10.5)
            else:
                for i in range(14):
                    pg.insert_text((60, 100 + i * 18), prose, fontname="japan", fontsize=10.5)
        doc.save(str(pdf))
        doc.close()

        with contextlib.redirect_stdout(io.StringIO()):
            info = bs.inspect_book(pdf, repo_root=self.root)
        self.assertEqual(info["tier"], "tier2_no_toc_detected")
        with pymupdf.open(str(pdf)) as check_doc:
            self.assertEqual(bs.printed_toc._detect_printed_toc_pages(check_doc), [])

    def test_chained_bookmark_wrapper_and_ornament_roles(self) -> None:
        pdf = self.root / "input" / "ko_hwp_chained_wrapper.pdf"
        doc = pymupdf.open()
        prose = "본 보고서는 국가 연구개발 투자 현황과 주요 정책 과제를 실증적으로 분석한 결과이다."
        for pno in range(1, 31):
            pg = doc.new_page(width=595, height=842)
            for i in range(14):
                pg.insert_text((60, 100 + i * 18), prose, fontname="korea", fontsize=10.5)
        doc.set_toc(
            [
                [1, "report_2025_final.pdf", 1],
                [2, "책갈피", 1],
                [3, "국문요약(full version)", 2],
                [3, "제1장 서론", 5],
                [3, "제2장 분석 결과", 12],
                [3, "제3장 결론", 19],
                [3, "❙참고문헌❙", 24],
                [3, "[부록] 통계 자료", 26],
                [3, "ABSTRACT", 29],
            ]
        )
        doc.save(str(pdf))
        doc.close()

        with contextlib.redirect_stdout(io.StringIO()):
            info = bs.inspect_book(pdf, repo_root=self.root)
        self.assertEqual(info["tier"], "tier0_bookmarks")
        plan = info["suggested_plan"]
        self.assertEqual((plan[0]["role"], plan[0]["start_page"], plan[0]["end_page"]), ("front_matter", 1, 4))
        chapters = [p for p in plan if p["role"] == "chapter"]
        self.assertEqual(len(chapters), 3, plan)
        self.assertEqual((chapters[0]["start_page"], chapters[-1]["end_page"]), (5, 23))
        backs = [p for p in plan if p["role"] == "back_matter"]
        self.assertGreaterEqual(len(backs), 1, plan)
        self.assertEqual((backs[0]["start_page"], backs[-1]["end_page"]), (24, 30))
        back_text = " ".join(
            [b["title"] for b in backs] + [t for b in backs for t in b.get("merged_titles", [])]
        )
        for marker in ("참고문헌", "부록", "ABSTRACT"):
            self.assertIn(marker, back_text)

    def test_part_wrapper_with_leaf_front_stubs_and_pagelabels_guard(self) -> None:
        pdf = self.root / "input" / "ja_part_wrapper_pagelabels.pdf"
        doc = pymupdf.open()
        prose = "科学技術イノベーションの俯瞰報告書として重要領域の研究開発動向を整理する。"
        for _ in range(40):
            pg = doc.new_page(width=595, height=842)
            for i in range(12):
                pg.insert_text((60, 100 + i * 18), prose, fontname="japan", fontsize=10.5)
        # Roman i..vi on PDF pages 1..6, Arabic 1..34 on PDF pages 7..40.
        # Part 1 starts on Roman page vi (PDF page 6) right before Arabic 1 (PDF page 7).
        doc.set_page_labels([{"startpage": 0, "style": "r", "firstpagenum": 1}, {"startpage": 6, "style": "D", "firstpagenum": 1}])
        doc.set_toc(
            [
                [1, "はじめに", 2],
                [1, "目次", 4],
                [1, "第1部 分野別俯瞰編", 6],
                [2, "第1章 AI技術", 7],
                [2, "第2章 ロボティクス", 15],
                [1, "第2部 領域別動向編", 23],
                [2, "第3章 社会実装", 24],
                [2, "第4章 国際動向", 31],
                [1, "用語の説明", 37],
                [1, "裏表紙", 40],
            ]
        )
        doc.save(str(pdf))
        doc.close()

        with contextlib.redirect_stdout(io.StringIO()):
            info = bs.inspect_book(pdf, repo_root=self.root)
        self.assertEqual(info["tier"], "tier0_bookmarks")
        plan = info["suggested_plan"]
        self.assertEqual(plan[0]["role"], "front_matter")
        # Front matter must NOT swallow Part 1 (p6..22).
        self.assertLessEqual(plan[0]["end_page"], 6, plan)
        chapters = [p for p in plan if p["role"] == "chapter"]
        self.assertGreaterEqual(len(chapters), 4, plan)
        self.assertTrue(any("第1章" in p["name"] for p in chapters), chapters)
        self.assertTrue(any("第4章" in p["name"] for p in chapters), chapters)
        backs = [p for p in plan if p["role"] == "back_matter"]
        self.assertGreaterEqual(len(backs), 1, plan)
        self.assertTrue(any("用語の説明" in p["name"] for p in backs), backs)

    def test_korean_underscore_toc_kedi_kihasa_anchors_and_control_leader_guard(self) -> None:
        pdf = self.root / "input" / "ko_kmi_kedi_kihasa_combined.pdf"
        doc = pymupdf.open()
        prose = "본 연구는 해양물류 및 교육정책의 중장기 발전 전략과 재정 투입 효과를 분석한다."

        p1 = doc.new_page(width=595, height=842)
        p1.insert_text((60, 120), "요약", fontname="korea", fontsize=20)

        # p2: main TOC with underscore separators
        p2 = doc.new_page(width=595, height=842)
        p2.insert_text((240, 90), "목 차", fontname="korea", fontsize=18)
        for idx, line in enumerate(("제1장 서론_1", "제2장 현황 분석_6", "제3장 결론 및 제언_11")):
            p2.insert_text((60, 150 + idx * 28), line, fontname="korea", fontsize=11)

        # p3: continuation TOC with only 2 trailing back-matter lines (including 2-char 부록)
        p3 = doc.new_page(width=595, height=842)
        p3.insert_text((60, 140), "참고문헌_15", fontname="korea", fontsize=11)
        p3.insert_text((60, 168), "부록_17", fontname="korea", fontsize=11)

        # p4: List of Tables with HWP/InDesign \x1e dot-leader control bytes (readable Korean, NOT garbled)
        p4 = doc.new_page(width=595, height=842)
        p4.insert_text((240, 90), "표 차례", fontname="korea", fontsize=18)
        for k in range(1, 7):
            p4.insert_text((60, 140 + k * 24), f"<표 1-{k}> 주요 현황\x1e\x1e\x1e\x1e\x1e\x1e\x1e\x1e {k * 2}", fontname="korea", fontsize=10)

        # p5..p24: printed pages 1..20 alternating KEDI underscore footer and KIHASA split-span header
        starts = {1: "제1장 서론", 6: "제2장 현황 분석", 11: "제3장 결론 및 제언", 15: "참고문헌", 17: "부록"}
        for n in range(1, 21):
            pg = doc.new_page(width=595, height=842)
            if n % 2 == 1:
                pg.insert_text((50, 810), f"{n} _ 제1장 서론", fontname="korea", fontsize=9)
            else:
                # Two adjacent spans: bare page number + running title separated by single space
                pg.insert_text((50, 42), str(n), fontname="helv", fontsize=9)
                pg.insert_text((66, 42), " 제2장 현황 분석", fontname="korea", fontsize=9)
            y = 110.0
            if n in starts:
                pg.insert_text((60, y), starts[n], fontname="korea", fontsize=19)
                y += 38
            for i in range(14):
                pg.insert_text((60, y + i * 18), prose, fontname="korea", fontsize=10.5)
        doc.save(str(pdf))
        doc.close()

        with contextlib.redirect_stdout(io.StringIO()):
            info = bs.inspect_book(pdf, repo_root=self.root)
        self.assertEqual(info["tier"], "tier1_printed_toc")
        self.assertEqual(info["toc_pages"], [2, 3], "p3 underscore back-matter must be included, p4 표 차례 excluded")
        self.assertEqual(info.get("garbled_toc_adjacent_pages", []), [])

        toc_json = self.root / "work" / "toc_kmi.json"
        toc_json.write_text(
            json.dumps(
                {
                    "toc_pages": [2, 3],
                    "entries": [
                        {"label": "제1장", "title": "서론", "printed_page": 1, "level": 1},
                        {"label": "제2장", "title": "현황 분석", "printed_page": 6, "level": 1},
                        {"label": "제3장", "title": "결론 및 제언", "printed_page": 11, "level": 1},
                        {"label": "", "title": "참고문헌", "printed_page": 15, "level": 1},
                        {"label": "", "title": "부록", "printed_page": 17, "level": 1},
                    ],
                },
                ensure_ascii=False,
            ),
            encoding="utf-8",
        )
        with contextlib.redirect_stdout(io.StringIO()):
            resolved = bs.resolve_split(pdf, toc_json, repo_root=self.root)
        self.assertEqual([r["pdf_page"] for r in resolved["resolved_entries"]], [5, 10, 15, 19, 21])
        self.assertTrue(all(r["confidence"] != "low" for r in resolved["resolved_entries"]), resolved["resolved_entries"])
        plan = resolved["suggested_plan"]
        self.assertEqual([p["role"] for p in plan[-2:]], ["back_matter", "back_matter"])

    def test_japanese_thumb_index_stripped_and_titled_toc_and_column_list_excluded(self) -> None:
        pdf = self.root / "input" / "ja_thumb_index_and_column_list.pdf"
        doc = pymupdf.open()
        prose = "通商政策および原子力安全の最新動向に関する詳細な解説である。"

        p1 = doc.new_page(width=595, height=842)
        p1.insert_text((60, 120), "はじめに", fontname="japan", fontsize=20)

        # p2: titled TOC heading + vertical right-margin thumb-index strip (x=572 >= 92.5% of 595)
        p2 = doc.new_page(width=595, height=842)
        p2.insert_text((60, 72), "令和6年版 通商白書 目次", fontname="japan", fontsize=18)
        for idx, (title, pg_no) in enumerate(
            [
                ("第1章 世界経済の動向", 1),
                ("第2章 サプライチェーンの強靱化", 6),
                ("第3章 今後の通商政策", 11),
                ("用語集", 16),
            ]
        ):
            p2.insert_text((60, 150 + idx * 28), f"{title}・・・・・・・・・・", fontname="japan", fontsize=11)
            p2.insert_text((500, 150 + idx * 28), str(pg_no), fontname="helv", fontsize=11)
        for idx, ch in enumerate(("は", "じ", "め", "に", "第", "１", "章", "第", "２", "章", "用", "語")):
            p2.insert_text((572, 110 + idx * 22), ch, fontname="japan", fontsize=9)

        # p3: column list (must NOT be included in toc_pages)
        p3 = doc.new_page(width=595, height=842)
        p3.insert_text((60, 72), "コラム索引", fontname="japan", fontsize=18)
        for k in range(1, 8):
            p3.insert_text((60, 140 + k * 24), f"コラム {k} 国際貿易の最新事例・・・・・・", fontname="japan", fontsize=10)
            p3.insert_text((500, 140 + k * 24), str(k * 2), fontname="helv", fontsize=10)

        for n in range(1, 21):
            pg = doc.new_page(width=595, height=842)
            for i in range(14):
                pg.insert_text((60, 100 + i * 18), prose, fontname="japan", fontsize=10.5)
            pg.insert_text((280, 810), str(n), fontname="helv", fontsize=9)

        doc.save(str(pdf))
        doc.close()

        with contextlib.redirect_stdout(io.StringIO()):
            info = bs.inspect_book(pdf, repo_root=self.root)
        self.assertEqual(info["tier"], "tier1_printed_toc")
        self.assertEqual(info["toc_pages"], [2], "コラム索引 on p3 must be excluded")
        toc_txt = info["toc_pages_text"][0]["text"]
        self.assertIn("第1章 世界経済の動向", toc_txt)
        # Vertical thumb-index single-character lines must be stripped from TOC output
        lines = [ln.strip() for ln in toc_txt.splitlines() if ln.strip()]
        self.assertLessEqual(sum(1 for ln in lines if len(ln) == 1), 1, lines)


class TestCjkLanguageDetection(BookSplitterTestBase):
    def test_sample_body_page_indices(self) -> None:
        self.assertEqual(sample_body_page_indices(0), [])
        self.assertEqual(sample_body_page_indices(3), [0, 1, 2])
        self.assertEqual(sample_body_page_indices(5), [0, 1, 2, 3, 4])
        # >5 pages skips cover page 0 so a Kanji-only Japanese cover cannot skew detection
        self.assertEqual(sample_body_page_indices(6), [1, 2, 3, 4, 5])
        s30 = sample_body_page_indices(30)
        self.assertEqual(len(s30), 5)
        self.assertGreaterEqual(s30[0], 3)
        self.assertLessEqual(s30[-1], 26)

    def test_detect_cjk_language_from_text(self) -> None:
        self.assertEqual(
            detect_cjk_language_from_text("基于2015—2020年31个省份的面板数据，本研究发现数字经济发展水平与碳排放强度呈显著负相关。"),
            "zh",
        )
        self.assertEqual(
            detect_cjk_language_from_text("我が国経済においては、設備投資や個人消費が緩やかに回復している。"),
            "ja",
        )
        self.assertEqual(
            detect_cjk_language_from_text("본 연구는 공연시장의 변동가격제 도입이 관객수와 매출액에 미치는 영향을 분석하였다."),
            "ko",
        )
        # Korean academic prose with frequent parenthetical Hanja still classifies as Korean
        self.assertEqual(
            detect_cjk_language_from_text("전(前)분기 대비 선(先)행연구 검토 결과 소(小)규모 기업의 성장률이 높았다."),
            "ko",
        )
        # Pure English or too few stray CJK chars -> unknown
        self.assertEqual(detect_cjk_language_from_text("Abstract: This paper analyzes macroeconomic policy."), "unknown")
        self.assertEqual(detect_cjk_language_from_text("Author: 山田太郎 (University of Tokyo)"), "unknown")
        # Genuinely bilingual JA+KO text -> unknown (let Agent inspect visually)
        self.assertEqual(
            detect_cjk_language_from_text("これは日本語の本文です。ここには十分なひらがなが含まれます。본 연구는 한국어 본문으로 충분한 한글을 포함합니다."),
            "unknown",
        )

    def test_extract_images_detects_japanese_despite_kanji_only_cover(self) -> None:
        pdf = self.root / "input" / "report_2025.pdf"
        doc = pymupdf.open()
        # Page 1: Kanji-only cover (looks identical to Chinese!)
        p0 = doc.new_page(width=595, height=842)
        p0.insert_text((120, 200), "経済財政白書 情報通信白書 線形代数", fontname="japan", fontsize=20)
        # Pages 2-6: Japanese body pages
        for n in range(2, 7):
            pg = doc.new_page(width=595, height=842)
            pg.insert_text((60, 120), f"第{n}ページ 我が国経済は緩やかな回復を続けており設備投資が増加している。", fontname="japan", fontsize=11)
        doc.save(str(pdf))
        doc.close()

        out_dir = self.root / "work" / "assets_ja"
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            extract_images(pdf, out_dir, write_meta=True, stdout_meta=True)
        out_txt = buf.getvalue()
        self.assertIn("Detected language: ja (use si_translation_ja.md)", out_txt)
        manifest = json.loads((out_dir / "manifest.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["detected_language"], "ja")

    def test_extract_images_detects_korean_chinese_and_scanned_unknown(self) -> None:
        cases = [
            ("doc_ko.pdf", "korea", "본 연구는 정부연구개발예산 현황과 산업정책의 효과를 실증적으로 분석하였다.", "ko", "si_translation_ko.md"),
            ("doc_zh.pdf", "china-s", "基于面板数据模型，本研究系统分析了数字经济发展对区域碳排放强度的影响。", "zh", "si_translation_zh.md"),
        ]
        for fname, fontname, body, expected_lang, expected_guide in cases:
            with self.subTest(expected_lang=expected_lang):
                pdf = self.root / "input" / fname
                doc = pymupdf.open()
                for _ in range(3):
                    pg = doc.new_page(width=595, height=842)
                    pg.insert_text((60, 120), body, fontname=fontname, fontsize=11)
                doc.save(str(pdf))
                doc.close()
                out_dir = self.root / "work" / f"assets_{expected_lang}"
                buf = io.StringIO()
                with contextlib.redirect_stdout(buf):
                    extract_images(pdf, out_dir, write_meta=True, stdout_meta=True)
                self.assertIn(f"Detected language: {expected_lang} (use {expected_guide})", buf.getvalue())
                manifest = json.loads((out_dir / "manifest.json").read_text(encoding="utf-8"))
                self.assertEqual(manifest["detected_language"], expected_lang)

        # Scanned/blank PDF with zero text layer -> unknown
        scan_pdf = self.root / "input" / "scan_only.pdf"
        doc = pymupdf.open()
        for _ in range(3):
            doc.new_page(width=595, height=842)
        doc.save(str(scan_pdf))
        doc.close()
        out_scan = self.root / "work" / "assets_scan"
        buf_scan = io.StringIO()
        with contextlib.redirect_stdout(buf_scan):
            extract_images(scan_pdf, out_scan, write_meta=True, stdout_meta=True)
        self.assertIn("Detected language: unknown", buf_scan.getvalue())
        manifest_scan = json.loads((out_scan / "manifest.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest_scan["detected_language"], "unknown")


class TestChineseBookSplitImprovements(BookSplitterTestBase):
    def test_chinese_front_back_roles_and_book_title_quote_preservation(self) -> None:
        # Book-title quotes (`《...》`, `「...」`) at the start of a longer title must stay intact,
        # while full-string wrappers (`《요약》`) and bracketed prefixes (`[부록] ...`) are still stripped.
        self.assertEqual(C._strip_role_ornaments("《天池伤科医学丛书》总前言"), "《天池伤科医学丛书》总前言")
        self.assertEqual(C._strip_role_ornaments("「金融健全參考指標」編製說明"), "「金融健全參考指標」編製說明")
        self.assertEqual(C._strip_role_ornaments("《요약》"), "요약")
        self.assertEqual(C._strip_role_ornaments("[부록] 주요 통계"), "부록 주요 통계")

        for text in ("《天池伤科医学丛书》总前言", "《国医大师临床研究》丛书序", "推荐语", "院長序", "局長序言", "編者按"):
            self.assertTrue(C._FRONT_MATTER_RE.match(C._strip_role_ornaments(text)), text)

        for text in ("6 附錄", "6. 附录", "第 16 章 附录", "附表：金融健全參考指標", "版權頁", "封底"):
            self.assertTrue(C._BACK_MATTER_RE.match(C._strip_role_ornaments(text)), text)

    def test_leaf_fig_tab_box_bookmarks_stripped_while_preserving_real_chapters(self) -> None:
        pdf = self.root / "input" / "zh_wb_fig_bookmarks.pdf"
        doc = pymupdf.open()
        prose = "本研究系统分析中国低碳转型与气候适应的宏观经济影响及行业脱碳政策路径。"
        for _ in range(90):
            pg = doc.new_page(width=595, height=842)
            pg.insert_text((60, 100), prose, fontname="china-s", fontsize=10.5)
        doc.set_toc(
            [
                [1, "致谢", 2],
                [1, "概述", 6],
                [1, "图0.5 脱碳对分配的影响", 10],
                [1, "表0.3 短期优先政策", 14],
                [1, "1. 报告简介", 18],
                [1, "图10 不同省份的转型风险", 24],
                [1, "2. 气候挑战框架", 28],
                [1, "专栏1. 加速脱碳情景", 34],
                [1, "图12 气候政策组合", 38],
                [1, "3. 脱碳政策路径", 44],
                [1, "表5 基于自然的解决方案", 56],
                [1, "4. 气候适应路径", 64],
                [1, "专栏7. 全球气候政策行动", 70],
                [1, "附录：宏观经济模拟结果", 76],
                [1, "参考文献", 84],
            ]
        )
        doc.save(str(pdf))
        doc.close()

        with contextlib.redirect_stdout(io.StringIO()):
            info = bs.inspect_book(pdf, repo_root=self.root)
        self.assertEqual(info["tier"], "tier0_bookmarks")
        plan = info["suggested_plan"]
        titles = [p["title"] for p in plan]
        self.assertFalse(any(t.startswith(("图", "表", "专栏")) for t in titles), titles)
        self.assertEqual(plan[0]["role"], "front_matter")
        self.assertEqual([p["role"] for p in plan[-2:]], ["back_matter", "back_matter"])
        self.assertEqual(len([p for p in plan if p["role"] == "chapter"]), 5, plan)

    def test_phantom_toc_echo_bookmarks_stripped_without_affecting_numbered_chapters(self) -> None:
        pdf = self.root / "input" / "zh_moj_toc_echo.pdf"
        doc = pymupdf.open()
        prose = "本報告分析年度犯罪狀況與長期趨勢，並提出刑事政策與司法革新建議。"
        for _ in range(100):
            pg = doc.new_page(width=595, height=842)
            pg.insert_text((60, 100), prose, fontname="china-t", fontsize=10.5)
        doc.set_toc(
            [
                # Phantom bookmarks exported from printed TOC pages 5..8 (carrying trailing page numbers)
                [1, "第一篇 犯罪趨勢分析 1", 5],
                [2, "第一章 刑案概況 2", 5],
                [1, "第二篇 犯罪之處理 20", 6],
                [2, "第一章 偵查程序 21", 6],
                [1, "第三篇 少年事件處理 45", 7],
                [1, "第四篇 法務革新 68", 8],
                [1, "第五篇 結論與建議 85", 8],
                # Real body bookmarks (no trailing printed page numbers)
                [1, "第一章 刑案概況", 15],
                [1, "第二篇 犯罪之處理", 32],
                [1, "第三篇 少年事件處理", 55],
                [1, "第四篇 法務革新", 75],
                [1, "第五篇 結論與建議", 90],
            ]
        )
        doc.save(str(pdf))
        doc.close()

        with contextlib.redirect_stdout(io.StringIO()):
            info = bs.inspect_book(pdf, repo_root=self.root)
        self.assertEqual(info["tier"], "tier0_bookmarks")
        plan = info["suggested_plan"]
        self.assertEqual((plan[0]["role"], plan[0]["start_page"], plan[0]["end_page"]), ("front_matter", 1, 14), plan)
        self.assertEqual(plan[1]["start_page"], 15, plan)

        # Genuine sequential `Chapter 1`..`Chapter 12` must NOT be stripped as TOC echoes.
        pdf2 = self.root / "input" / "numbered_chapters_ok.pdf"
        doc2 = pymupdf.open()
        for _ in range(120):
            pg = doc2.new_page(width=595, height=842)
            pg.insert_text((60, 100), "Body content for sequential numbered chapter validation.", fontname="helv", fontsize=10.5)
        doc2.set_toc([[1, f"Chapter {i}", (i - 1) * 10 + 1] for i in range(1, 13)])
        doc2.save(str(pdf2))
        doc2.close()
        with contextlib.redirect_stdout(io.StringIO()):
            info2 = bs.inspect_book(pdf2, repo_root=self.root)
        self.assertEqual(len(info2["suggested_plan"]), 12, info2["suggested_plan"])

    def test_tiny_headless_undotted_body_table_rejected_as_printed_toc(self) -> None:
        pdf = self.root / "input" / "zh_datawhale_pricing_table.pdf"
        doc = pymupdf.open()
        prose = (
            "大型语言模型在实际应用开发中需要结合上下文长度、推理成本与任务复杂度综合选型，"
            "以下结合开放接口文档对主流模型的计费方式与典型应用场景进行系统对比说明。"
        )
        for pno in range(1, 31):
            pg = doc.new_page(width=595, height=842)
            if pno == 8:
                for i in range(5):
                    pg.insert_text((50, 120 + i * 18), prose, fontname="china-s", fontsize=10.0)
                for idx, (model, price) in enumerate(
                    [
                        ("GPT-3.5-turbo-instruct 4k 指令模型 1.5", "2"),
                        ("GPT-4 8k 性能更强 30", "60"),
                        ("GPT-4-32k 32k 性能强长上下文 60", "120"),
                        ("GPT-4-turbo 128k 性能最强 10", "30"),
                    ]
                ):
                    pg.insert_text((55, 280 + idx * 24), model, fontname="china-s", fontsize=10.0)
                    pg.insert_text((500, 280 + idx * 24), price, fontname="helv", fontsize=10.0)
            else:
                for i in range(12):
                    pg.insert_text((50, 100 + i * 18), prose, fontname="china-s", fontsize=10.0)
        doc.save(str(pdf))
        doc.close()

        with contextlib.redirect_stdout(io.StringIO()):
            info = bs.inspect_book(pdf, repo_root=self.root)
        self.assertEqual(info["tier"], "tier2_no_toc_detected")
        with pymupdf.open(str(pdf)) as check_doc:
            self.assertEqual(bs.printed_toc._detect_printed_toc_pages(check_doc), [])

    def test_mixed_script_garbled_cmap_detector(self) -> None:
        # Realistic broken ToUnicode CMap interleaving >=5 unrelated scripts with Han chars (HK Policy pattern)
        garbled = (
            "ͦ፽ 頁 Б݁ ڗ֜ 1 ۃԊ 1-2 2 ɓ਷ՇՓ БᖢߧჃ ੶化ط理᜗ӻ 3-11 "
            "਺֛ 不୅஫࿏一਷兩制方০ 7 ၪ護਷家τ全 7 ໝ實愛਷٫ط港ࡡۆ 7 "
            "ҁ善地區ط理 7 ቩո法ط 10 ڭღτ全 10 ၪ護กᆎ 10 推動ຫݭ 11"
        )
        self.assertTrue(bs.printed_toc._is_garbled_cmap_text(garbled))
        # Normal Chinese math/science page with Greek letters and Kangxi radicals must NOT trigger garbled CMap
        benign = (
            "深度学习模型通过梯度下降最小化损失函数 L(θ) = Σ α_i β_i + Δ_k，"
            "其中学习率 η 与正则化系数 λ 控制收敛速度，标准差 σ 与圆周率 π 用于正态分布核估计。"
            "常見部首測試：⼀ ⼆ ⼃ ⼄ ⼅ ⼆ ⼇ ⼈ ⼉ ⼊ ⼋ ⼌ ⼍ ⼎ ⼏。"
        )
        self.assertFalse(bs.printed_toc._is_garbled_cmap_text(benign))

    def test_long_chapter_with_clustered_early_subsections_scans_headings(self) -> None:
        pdf = self.root / "input" / "zh_hkma_clustered_subs.pdf"
        doc = pymupdf.open()
        prose = "外匯基金財務報表附註詳細列示各類金融資產負債的會計政策及公平值計量基準。"
        p1 = doc.new_page(width=595, height=842)
        p1.insert_text((60, 120), "目錄", fontname="china-t", fontsize=20)
        for pno in range(2, 31):
            pg = doc.new_page(width=595, height=842)
            y = 95.0
            if pno == 2:
                pg.insert_text((60, y), "外匯基金", fontname="china-t", fontsize=20)
                y += 40
            elif pno == 13:
                pg.insert_text((60, y), "17 聯營公司及合營公司權益", fontname="china-t", fontsize=16)
                y += 34
            elif pno == 25:
                pg.insert_text((60, y), "附錄及附表", fontname="china-t", fontsize=20)
                y += 40
            for i in range(15):
                pg.insert_text((60, y + i * 18), prose, fontname="china-t", fontsize=10.0)
        # All 3 subsections cluster in the first 4 pages (p3, p4, p5), leaving p5..24 = 20p <= max_chapter_pages=20?
        # Here chapter spans p2..24 (23p > max_chapter_pages=15), subs at p3..5 leave 20p gap OR with max=20 subs miss midpoint!
        doc.set_toc(
            [
                [1, "目錄", 1],
                [1, "外匯基金", 2],
                [2, "收支帳目", 3],
                [2, "資產負債表", 4],
                [2, "財務報表附註", 5],
                [1, "附錄及附表", 25],
            ]
        )
        doc.save(str(pdf))
        doc.close()

        # max_chapter_pages=21 -> chapter span=23 (>21), gap 25-5=20 (<=21), yet target=13 has no nearby sub -> scans headings!
        with contextlib.redirect_stdout(io.StringIO()):
            info = bs.inspect_book(pdf, max_chapter_pages=21, repo_root=self.root)
        self.assertEqual(info["tier"], "tier0_bookmarks")
        ef_parts = [p for p in info["suggested_plan"] if "外匯基金" in p["name"]]
        self.assertEqual(len(ef_parts), 2, ef_parts)
        self.assertEqual(ef_parts[1]["start_page"], 13)
        self.assertEqual(ef_parts[1].get("split_basis"), "heading")

    def test_scanned_pdf_uses_valid_chapter_bookmarks_and_rejects_page_only_bookmarks(self) -> None:
        # Scanned PDF A: image-only pages WITH real chapter bookmarks -> Tier 0 bookmarks
        pdf_bm = self.root / "input" / "zh_scan_with_chapter_bm.pdf"
        doc_a = pymupdf.open()
        for _ in range(30):
            doc_a.new_page(width=595, height=842)
        doc_a.set_toc(
            [
                [1, "目录", 2],
                [1, "一 氧化反应", 5],
                [1, "二 水化反应", 13],
                [1, "三 中和反应", 22],
            ]
        )
        doc_a.save(str(pdf_bm))
        doc_a.close()

        buf_a = io.StringIO()
        with contextlib.redirect_stdout(buf_a):
            info_a = bs.inspect_book(pdf_bm, repo_root=self.root)
        self.assertEqual(info_a["tier"], "tier0_bookmarks")
        self.assertEqual(info_a["scan_check"]["text_ratio"], 0.0)
        self.assertIn("Tier 0 bookmarks, scanned PDF", buf_a.getvalue())
        self.assertEqual([p["start_page"] for p in info_a["suggested_plan"]], [1, 5, 13, 22])

        # Scanned PDF B: image-only pages WITH bare per-page numeric bookmarks (`1`, `2`, ..., `30`) -> scanned_even_split
        pdf_num = self.root / "input" / "zh_scan_page_num_bm.pdf"
        doc_b = pymupdf.open()
        for _ in range(30):
            doc_b.new_page(width=595, height=842)
        doc_b.set_toc([[1, str(p), p] for p in range(1, 31)])
        doc_b.save(str(pdf_num))
        doc_b.close()

        with contextlib.redirect_stdout(io.StringIO()):
            info_b = bs.inspect_book(pdf_num, repo_root=self.root)
        self.assertEqual(info_b["tier"], "scanned_even_split")


if __name__ == "__main__":
    unittest.main()
