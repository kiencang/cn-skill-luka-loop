"""Auto-QA: CJK brackets 《》/「」/『』 left around Vietnamese text (scripts/luka/cjk_brackets.py)."""

from __future__ import annotations

import contextlib
import io
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts" / "luka"))

import html_qa as qa  # noqa: E402
from cjk_brackets import find_cjk_bracket_issues, find_unconverted_cjk_brackets  # noqa: E402


def _doc(*pages: str) -> str:
    sections = "".join(
        f'<section id="pdf-page-{i}" class="pdf-page" data-page="{i}">{body}</section>' for i, body in enumerate(pages, 1)
    )
    return f'<!DOCTYPE html><html lang="vi"><head><title>T</title></head><body>{sections}</body></html>'


class FindUnconvertedBracketsTests(unittest.TestCase):
    def test_brackets_around_vietnamese_text_are_found_with_their_page(self) -> None:
        html = _doc(
            "<p>Chủ trị: 《Anh đồng bách vấn》: trẻ nhỏ tưa lưỡi.</p>",
            "<p>Thuật ngữ 「truy cập mở」 và 『lời dẫn lồng』.</p>",
        )
        self.assertEqual(
            find_unconverted_cjk_brackets(html),
            [("pdf-page-1", "《Anh đồng bách vấn》"), ("pdf-page-2", "「truy cập mở」"), ("pdf-page-2", "『lời dẫn lồng』")],
        )

    def test_text_is_read_across_inline_tags(self) -> None:
        html = _doc("<p>Sách 《<em>Cổ kim</em> y giám》 quyển 13.</p>")
        self.assertEqual(find_unconverted_cjk_brackets(html), [("pdf-page-1", "《Cổ kim y giám》")])

    def test_brackets_around_chinese_kept_verbatim_pass(self) -> None:
        html = _doc(
            '<p>王瑞丹．加强和规范我国科学数据管理[J]．<span class="cjk" lang="zh">《中国科技资源导刊》</span>，2018.</p>'
            "<p>Tạp chí <em>Phân tử Thực vật</em> (《分子植物》), 《中国物理B》, 「開放近用」, 『日本語』, 《한국어》.</p>"
        )
        self.assertEqual(find_unconverted_cjk_brackets(html), [])

    def test_nested_latin_brand_inside_verbatim_cjk_title_passes_while_vietnamese_fails(self) -> None:
        ok_html = _doc(
            "<p>日経クロステック「OpenAIがAIエージェント「Operator」を発表、独自ブラウザーで実施」</p>"
            "<p>「Osaka Metro御堂筋線梅田駅で案内ロボット「ugo」と生成AI「tsuzumi」等を使用した社会実験」</p>"
            "<p>『スーパーコンピュータ「富岳」で学習した大規模言語モデル「Fugaku-LLM」を公開』</p>"
        )
        self.assertEqual(find_unconverted_cjk_brackets(ok_html), [])

        bad_html = _doc(
            "<p>Mô hình 「Operator」 của OpenAI vừa ra mắt.</p>"
            "<p>Tạp chí 《Journal》 (《期刊》) và chữ 熱 「nhiệt」 hay 熱 「heat」.</p>"
        )
        self.assertEqual(
            [t for _, t in find_unconverted_cjk_brackets(bad_html)],
            ["《Journal》", "「Operator」", "「nhiệt」", "「heat」"],
        )

    def test_code_style_script_and_comments_are_skipped(self) -> None:
        html = (
            '<!DOCTYPE html><html><head><title>《Tiêu đề》</title><style>.x::before { content: "《a》"; }</style></head>'
            '<body><section id="pdf-page-1" class="pdf-page"><!-- 《ghi chú》 --><pre>《mã》</pre>'
            "<p><code>《mã nguồn》</code> và <textarea>《ô nhập》</textarea></p></section></body></html>"
        )
        self.assertEqual([t for _, t in find_unconverted_cjk_brackets(html)], ["《Tiêu đề》"])

    def test_brackets_without_letters_pass(self) -> None:
        self.assertEqual(find_unconverted_cjk_brackets(_doc("<p>Mục 《1》 và 「…」.</p>")), [])

    def test_issue_message_lists_pages_and_samples(self) -> None:
        issues = find_cjk_bracket_issues(_doc("<p>《Hồi xuân》 và 《Hồi xuân》</p>", "<p>ổn</p>", "<p>「câu」</p>"))
        self.assertEqual(len(issues), 1)
        self.assertIn("Found 3 CJK bracket pair(s)", issues[0])
        self.assertIn("pdf-page-1, pdf-page-3", issues[0])
        self.assertIn("《Hồi xuân》, 「câu」", issues[0])
        self.assertIn("<em>Anh đồng bách vấn</em>", issues[0])
        self.assertEqual(find_cjk_bracket_issues(_doc("<p>Không có ngoặc.</p>")), [])


class AutoQaGateTests(unittest.TestCase):
    def test_gate_is_on_only_when_asked(self) -> None:
        html = _doc("<p>《Anh đồng bách vấn》</p>")
        with contextlib.redirect_stdout(io.StringIO()):
            qa.run_html_qa_check(html, skip_table_wrapper_check=True)
        with self.assertRaises(ValueError) as ctx:
            qa.run_html_qa_check(html, skip_table_wrapper_check=True, check_cjk_brackets=True)
        self.assertIn("CJK bracket pair(s)", str(ctx.exception))

    def test_pack_html_rejects_the_draft_and_keeps_work(self) -> None:
        style = "<style>:root{--font-sans:'Inter',sans-serif}html{font-size:18px}body{font-family:var(--font-sans)}</style>"
        with tempfile.TemporaryDirectory() as td:
            ws = Path(td)
            (ws / "work").mkdir()
            out_rel = "artifacts/file_generation/ttl=63d/output/x_layout_vi.html"

            def pack(body: str) -> subprocess.CompletedProcess[str]:
                (ws / "work" / "draft.html").write_text(
                    f"<!DOCTYPE html><html><head><title>T</title>{style}</head><body>"
                    f'<section id="pdf-page-1" class="pdf-page">{body}</section></body></html>',
                    encoding="utf-8",
                )
                return subprocess.run(
                    [sys.executable, "-B", str(REPO_ROOT / "scripts" / "pack_html.py"),
                     "--html", "work/draft.html", "--out", out_rel, "--clean-dir", "work"],
                    cwd=ws, capture_output=True, text=True, encoding="utf-8", timeout=60,
                )

            proc = pack("<p>Nguồn phương: 《Hồi xuân》 quyển 6.</p>")
            self.assertNotEqual(proc.returncode, 0)
            self.assertIn("《Hồi xuân》", proc.stderr)
            self.assertFalse((ws / out_rel).exists())
            self.assertTrue((ws / "work" / "draft.html").is_file())

            proc = pack("<p>Nguồn phương: <em>Hồi xuân</em> (《回春》) quyển 6.</p>")
            self.assertEqual(proc.returncode, 0, proc.stderr)
            self.assertTrue((ws / out_rel).is_file())


if __name__ == "__main__":
    unittest.main()
