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


if __name__ == "__main__":
    unittest.main()
