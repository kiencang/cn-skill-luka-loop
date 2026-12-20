"""Build dev/samples/header-footer-consistency-test.pdf: a minimal 36-page Simplified Chinese PDF to test running
header and running footer consistency across chunks via work/glossary.md.

Usage: python -B dev/make_header_footer_test_pdf.py [out.pdf]

Design (36 pages -> 3 chunks with default --max-pages 16: 1-12, 13-24, 25-36; seams at 12/13 and 24/25):
- p1: cover page (no running header or footer)
- Even pages (2, 4, ..., 36): fixed long running header with multiple valid Vietnamese phrasings
- Odd pages (3, 5, ..., 35): chapter running header that changes at Chapter 2 (p22):
  - Chapter 1 (p2-p21): crosses the chunk 1/2 seam (12/13)
  - Chapter 2 (p22-p36): starts inside chunk 2 and crosses the chunk 2/3 seam (24/25)
- All pages 2-36: fixed long running footer ending with "第 N 页"
- Body text: 1-2 short sentences per page, no figures or tables, so runs stay fast and cheap.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

import pymupdf

W, H = 595, 842
X0, X1 = 64, 531

EVEN_HEADER = "城市韧性供水管网运行维护与应急保障实用技术手册"
CH1_HEADER = "第一章 供水管道长期状态评估与漏损综合控制方法"
CH2_HEADER = "第二章 应急水压调控机制与现场阀门检修管理规范"
FOOTER_PREFIX = "市政给排水工程技术指导丛书 · 修订参考版 — 第"

CH1_LINES = [
    "例行声学检漏能够在路面出现渗水迹象之前定位地下管道暗漏。",
    "分区计量仪表通过对比夜间最小流量与常规居民用水量来识别异常损耗。",
    "抢修班组在每次开挖后都会详细记录管材类型、土壤湿度及接口磨损情况。",
    "对老旧铸铁干管定期实施冲洗作业，有助于清除管壁沉积的水垢与杂质。",
    "准确完整的阀门分布图能够显著缩短主干管失压时的应急关阀响应时间。",
    "按月编制的水量平衡表可为工程人员划定重点管段更新改造顺序提供依据。",
]
CH2_LINES = [
    "减压阀能够在水泵突发停机时稳定下游供水片区的运行压力。",
    "现场运维人员每年启闭检修两次隔离阀门，防止阀杆在长期静置后锈蚀卡阻。",
    "计划性主干管检修期间，可通过临时旁通软管保障医院与学校的不间断供水。",
    "排空后的输水干管重新充水时，操作人员应逐一核查排气阀的工作状态。",
    "调度中心与现场维修班组保持顺畅联络，可有效避免操作不当引发的水锤冲击。",
    "修复完成后连续记录管网压力曲线，用以确认供水服务指标满足市政运行标准。",
]

_REG_FONT_CANDIDATES = [
    r"C:\Windows\Fonts\msyh.ttc",
    r"C:\Windows\Fonts\simsun.ttc",
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
    "/usr/share/fonts/truetype/noto/NotoSansCJK-Regular.ttc",
    "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc",
]
_BOLD_FONT_CANDIDATES = [
    r"C:\Windows\Fonts\msyhbd.ttc",
    r"C:\Windows\Fonts\msyh.ttc",
    r"C:\Windows\Fonts\simsun.ttc",
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc",
    "/usr/share/fonts/truetype/noto/NotoSansCJK-Bold.ttc",
    "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc",
]
_NO_LINE_START = set("，。、；：！？）》】」』”’.,;:!?)")


def _pick_font(candidates: list[str], env_var: str) -> str:
    override = os.environ.get(env_var, "").strip()
    if override and Path(override).is_file():
        return override
    for path in candidates:
        if Path(path).is_file():
            return path
    raise FileNotFoundError(f"No Chinese font found for {env_var}; checked: {candidates}")


REG_FONT_PATH = _pick_font(_REG_FONT_CANDIDATES, "LUKA_ZH_FONT")
BOLD_FONT_PATH = _pick_font(_BOLD_FONT_CANDIDATES, "LUKA_ZH_BOLD_FONT")
_PDF_FONT_REG = pymupdf.Font(fontfile=REG_FONT_PATH)
_PDF_FONT_BOLD = pymupdf.Font(fontfile=BOLD_FONT_PATH)


def _wrap_cjk(text: str, font_obj: pymupdf.Font, size: float, max_width: float) -> list[str]:
    lines: list[str] = []
    for raw_para in text.split("\n"):
        if not raw_para:
            lines.append("")
            continue
        cur = ""
        for ch in raw_para:
            cand = cur + ch
            if not cur or font_obj.text_length(cand, fontsize=size) <= max_width:
                cur = cand
                continue
            if ch in _NO_LINE_START and len(cur) > 1:
                if font_obj.text_length(cand, fontsize=size) <= max_width + size * 0.9:
                    lines.append(cand)
                    cur = ""
                    continue
                lines.append(cur[:-1])
                cur = cur[-1] + ch
                continue
            lines.append(cur.rstrip())
            cur = ch.lstrip()
        if cur:
            lines.append(cur.rstrip())
    return lines


def write_block(
    page: pymupdf.Page,
    y: float,
    text: str,
    size: float = 11.0,
    bold: bool = False,
    gap: float = 10.0,
) -> float:
    fontname = "zhb" if bold else "zh"
    font_obj = _PDF_FONT_BOLD if bold else _PDF_FONT_REG
    line_h = size * 1.48
    lines = _wrap_cjk(text, font_obj, size, X1 - X0)
    baseline = y + size
    for ln in lines:
        if ln:
            page.insert_text((X0, baseline), ln, fontsize=size, fontname=fontname)
        baseline += line_h
    return baseline - size + gap


def main(out: str) -> None:
    out_path = Path(out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    doc = pymupdf.open()

    for n in range(1, 37):
        page = doc.new_page(width=W, height=H)
        page.insert_font(fontname="zh", fontfile=REG_FONT_PATH)
        page.insert_font(fontname="zhb", fontfile=BOLD_FONT_PATH)

        if n == 1:
            y = write_block(page, 140, EVEN_HEADER, size=20, bold=True, gap=14)
            y = write_block(page, y, "市政给排水工程技术指导丛书 · 修订参考版", size=12.5, gap=20)
            write_block(page, y, "供运维培训与长文档页眉页脚一致性测试使用。", size=10.5)
            continue

        header = EVEN_HEADER if n % 2 == 0 else (CH1_HEADER if n <= 21 else CH2_HEADER)
        footer = f"{FOOTER_PREFIX} {n} 页"

        page.insert_text((X0, 42), header, fontsize=8.5, fontname="zh", color=(0.35, 0.35, 0.35))
        page.draw_line((X0, 48), (X1, 48), color=(0.78, 0.78, 0.78), width=0.5)
        page.draw_line((X0, 796), (X1, 796), color=(0.78, 0.78, 0.78), width=0.5)
        page.insert_text((X0, 812), footer, fontsize=8.5, fontname="zh", color=(0.35, 0.35, 0.35))

        y = 78.0
        if n == 2:
            y = write_block(page, y, CH1_HEADER, size=14, bold=True, gap=12)
        elif n == 22:
            y = write_block(page, y, CH2_HEADER, size=14, bold=True, gap=12)

        pool = CH1_LINES if n <= 21 else CH2_LINES
        line1 = pool[(n - 2) % len(pool)]
        line2 = pool[(n + 1) % len(pool)]
        y = write_block(page, y, f"第 {n - 1} 节 现场记录", size=11.5, bold=True, gap=8)
        write_block(page, y, f"{line1}{line2}", size=11)

    doc.subset_fonts()
    doc.save(str(out_path), garbage=4, deflate=True)
    print(f"wrote {out_path}: {len(doc)} pages ({out_path.stat().st_size:,} bytes)")
    doc.close()


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "dev/samples/header-footer-consistency-test.pdf")
