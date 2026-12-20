"""Build dev/samples/long-doc-flow-test.pdf: a made-up 50-page Simplified Chinese handbook for the long-document flow.

Usage: python -B dev/make_long_doc_test_pdf.py [out.pdf]

Planted cases (50 pages -> 4 chunks with default --max-pages 16: 1-13, 14-26, 27-38, 39-50):
- p1: title page
- p5, p20, p42: raster figures (图1, 图3, 图4) with Chinese labels and captions (Group B -> fig-labels)
- p8: footnote (①)
- p10 -> p11: sentence runs across pages inside chunk 1
- p12: vector flow diagram (图2, Group A, 4 boxes)
- p13 -> p14: sentence runs across the chunk 1/2 boundary
- p23: scanned page (full-page image of Chinese text, no text layer, no running header/footer)
- p26 -> p27: table (表1 / 续表1) runs across the chunk 2/3 boundary (rows continue, no repeated header)
- p31: formula (Q = A × v)
- p38 -> p39: clean chunk 3/4 boundary (negative control: no split sentence, no split table)
- p50: book title in 《》 + polyphonic place name (重庆) + short 参考文献 with URL
"""

from __future__ import annotations

import io
import os
import sys
from pathlib import Path

import pymupdf
from PIL import Image, ImageDraw, ImageFont

W, H = 595, 842
X0, X1 = 64, 531
HEADER = "农村饮用水过滤操作手册"

_NO_LINE_START = set("，。、；：！？）》】」』”’.,;:!?)")

TOPICS = [
    ("引言", "小型社区常常依靠简易过滤装置，将河水处理为安全卫生的饮用水。"),
    ("原水水质", "原水的水质状况直接决定了过滤系统需要提供多大程度的处理能力。"),
    ("慢砂滤池", "慢砂滤池通过较厚的细砂层，在水流缓慢下渗的过程中截留悬浮颗粒。"),
    ("生物膜层", "运行数周后，砂层表面会形成一层薄薄的生物膜，能够有效截留病原微生物。"),
    ("砾石承托层", "铺设在细砂层下方的级配砾石可以防止细砂粒被水流冲入出水管道。"),
    ("过滤流速", "操作人员应保持较低的过滤流速，因为流速过快会把杂质压入滤床深处。"),
    ("膜过滤装置", "在场地受限时可用膜组件替代砂滤池，但膜组件需要更加细致的清洗维护。"),
    ("跨膜压差", "膜组件进出口两侧的压力表读数能够提示操作人员何时应当进行清洗。"),
    ("日常维护", "大多数运行故障源于漏做日常维护，而非过滤装置本身的设计缺陷。"),
    ("水质检测", "定期开展浊度与余氯等简易现场检测，可以快速掌握滤池的运行效果。"),
]
FILLER = [
    "操作流程中的每一步都应形成书面记录，以便新上岗人员无需凭经验摸索即可按规程复现。",
    "连续保存一整年的运行台账能够揭示季节性水质波动，这是单次巡检难以发现的规律。",
    "常用备品备件应就近存放在站点仓库内，因为缺少一只阀门就可能导致整套供水系统停机。",
    "在培训过程中，让操作人员亲自动手拆装和调试设备，往往比单纯旁听讲解更有成效。",
    "就地取材能够有效降低建设成本，但每批滤砂在装填进滤池前都必须经过充分淘洗。",
    "定期召开社区沟通会，有助于向居民说明滤池为何需要按计划暂停供水进行检修。",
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


def pil_font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(BOLD_FONT_PATH if bold else REG_FONT_PATH, size)


def figure_png(labels: list[tuple[str, tuple[int, int]]], title: str) -> bytes:
    img = Image.new("RGB", (900, 520), (246, 248, 250))
    d = ImageDraw.Draw(img)
    d.rectangle([40, 40, 860, 480], outline=(40, 70, 110), width=4)
    d.rectangle([300, 140, 600, 400], fill=(200, 215, 230), outline=(40, 70, 110), width=3)
    for y in range(160, 400, 30):
        d.line([310, y, 590, y], fill=(150, 170, 190), width=2)
    f = pil_font(30)
    for text, (x, y) in labels:
        d.text((x, y), text, fill=(20, 30, 40), font=f)
    d.text((60, 52), title, fill=(90, 40, 40), font=pil_font(28, bold=True))
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    return buf.getvalue()


def _wrap_cjk(text: str, font_obj: pymupdf.Font, size: float, max_width: float) -> list[str]:
    """Wrap mixed Chinese/ASCII text to `max_width` points without breaking ASCII words or leading with punctuation."""
    lines: list[str] = []
    for raw_para in text.split("\n"):
        if not raw_para:
            lines.append("")
            continue
        cur = ""
        i = 0
        n = len(raw_para)
        while i < n:
            ch = raw_para[i]
            # Keep ASCII alphanumeric/URL runs together when possible.
            if ch.isascii() and not ch.isspace():
                j = i + 1
                while j < n and raw_para[j].isascii() and not raw_para[j].isspace():
                    j += 1
                token = raw_para[i:j]
                i = j
            else:
                token = ch
                i += 1
            cand = cur + token
            if not cur or font_obj.text_length(cand, fontsize=size) <= max_width:
                cur = cand
                continue
            if token in _NO_LINE_START and len(cur) > 1:
                # Keep closing/trailing punctuation attached to the current line if minor overflow, else carry 1 char.
                if font_obj.text_length(cand, fontsize=size) <= max_width + size * 0.9:
                    lines.append(cand)
                    cur = ""
                    continue
                lines.append(cur[:-1])
                cur = cur[-1] + token
                continue
            lines.append(cur.rstrip())
            cur = token.lstrip()
        if cur:
            lines.append(cur.rstrip())
    return lines


def write_block(
    page: pymupdf.Page,
    y: float,
    text: str,
    size: float = 11.0,
    bold: bool = False,
    color: tuple[float, float, float] = (0.0, 0.0, 0.0),
    x0: float = X0,
    x1: float = X1,
    gap: float = 10.0,
) -> float:
    fontname = "zhb" if bold else "zh"
    font_obj = _PDF_FONT_BOLD if bold else _PDF_FONT_REG
    line_h = size * 1.48
    lines = _wrap_cjk(text, font_obj, size, x1 - x0)
    baseline = y + size
    for ln in lines:
        if ln:
            page.insert_text((x0, baseline), ln, fontsize=size, fontname=fontname, color=color)
        baseline += line_h
    return baseline - size + gap


def page_text(n: int) -> list[tuple[str, bool]]:
    title, lead = TOPICS[(n - 1) % len(TOPICS)]
    paras: list[tuple[str, bool]] = []
    if n % 3 == 1:
        paras.append((f"{n}. {title}", True))
    paras.append((lead, False))
    paras.append(("".join(FILLER[(n + k) % len(FILLER)] for k in range(2)), False))
    return paras


def draw_table_rows(
    page: pymupdf.Page,
    ty: float,
    rows: list[tuple[str, str, str]],
    *,
    with_header: bool,
) -> float:
    cols = (X0, X0 + 150, X0 + 315)
    if with_header:
        page.insert_text((X0, ty), "表1 各监测站点过滤前后浊度检测结果", fontsize=10.5, fontname="zhb")
        ty += 10
        page.draw_line((X0, ty), (X1, ty), color=(0.1, 0.1, 0.1), width=1.2)
        ty += 16
        for j, hdr in enumerate(("监测站点", "原水浊度（NTU）", "滤后浊度（NTU）")):
            page.insert_text((cols[j], ty), hdr, fontsize=10, fontname="zhb")
        ty += 6
        page.draw_line((X0, ty), (X1, ty), color=(0.2, 0.2, 0.2), width=0.8)
        ty += 16
    else:
        page.draw_line((X0, ty), (X1, ty), color=(0.3, 0.3, 0.3), width=0.8)
        ty += 16
    for row in rows:
        for j, cell in enumerate(row):
            page.insert_text((cols[j], ty), cell, fontsize=10, fontname="zh")
        ty += 6
        page.draw_line((X0, ty), (X1, ty), color=(0.65, 0.65, 0.65), width=0.5)
        ty += 16
    return ty


def main(out: str) -> None:
    out_path = Path(out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    doc = pymupdf.open()

    for n in range(1, 51):
        page = doc.new_page(width=W, height=H)
        if n == 23:  # scanned page: full-page image of Chinese text, no text layer, no running header/footer
            img = Image.new("L", (1240, 1754), 240)
            d = ImageDraw.Draw(img)
            f_title = pil_font(40, bold=True)
            f_body = pil_font(34)
            lines = [
                ("23. 站点巡检现场记录", True),
                ("", False),
                ("三个村级站点的操作人员反映，清洗结束后出水阀门", False),
                ("常被留在半开状态。这会降低细砂层上方的静水压头，", False),
                ("并导致单日处理水量明显减少。", False),
                ("", False),
                ("改进建议：用醒目油漆标明阀门的正常全开位置，", False),
                ("并在每次例行巡检时逐项核对记录。", False),
            ]
            for i, (ln, is_bold) in enumerate(lines):
                if ln:
                    d.text((120, 180 + i * 68), ln, fill=28, font=f_title if is_bold else f_body)
            buf = io.BytesIO()
            img.save(buf, format="PNG")
            page.insert_image(page.rect, stream=buf.getvalue())
            continue

        page.insert_font(fontname="zh", fontfile=REG_FONT_PATH)
        page.insert_font(fontname="zhb", fontfile=BOLD_FONT_PATH)
        page.insert_text((X0, 42), HEADER, fontsize=9, fontname="zh", color=(0.4, 0.4, 0.4))
        page.draw_line((X0, 48), (X1, 48), color=(0.8, 0.8, 0.8), width=0.5)
        num_w = _PDF_FONT_REG.text_length(str(n), fontsize=9)
        page.insert_text(((W - num_w) / 2, 814), str(n), fontsize=9, fontname="zh", color=(0.4, 0.4, 0.4))

        y = 74.0
        if n == 1:
            y = write_block(page, 140, HEADER, size=24, bold=True, gap=16)
            y = write_block(page, y, "小型社区供水系统运维实用指南", size=14, gap=24)
            write_block(page, y, "供培训课程使用 · 第二版", size=11, color=(0.3, 0.3, 0.3))
            continue

        if n == 11:
            y = write_block(page, y, "刮除过深会破坏承担主要净化作用的生物膜层，使出水水质在短期内明显下降。")
        if n == 14:
            y = write_block(page, y, "积聚而持续攀升，因此操作人员必须提前制定清洗计划并做好记录。")
        if n == 27:
            rows_p27 = [
                ("戊站", "11.1", "0.7"),
                ("己站", "13.4", "0.9"),
                ("庚站", "8.2", "0.5"),
                ("辛站", "10.6", "0.6"),
            ]
            y = draw_table_rows(page, y, rows_p27, with_header=False)
            y = write_block(page, y, "续表1 除丙站外，其余各站点均达到低于1 NTU的出水目标。", size=9.5, color=(0.25, 0.25, 0.25), gap=16)

        for para, is_bold in page_text(n):
            y = write_block(page, y, para, size=12.5 if is_bold else 11.0, bold=is_bold)

        if n == 5:
            png = figure_png(
                [("进水口", (90, 200)), ("细砂层", (630, 200)), ("砾石层", (630, 330)), ("出水口", (90, 400))],
                "慢砂滤池",
            )
            page.insert_image(pymupdf.Rect(X0, y + 6, X1, y + 276), stream=png)
            y = write_block(page, y + 286, "图1 慢砂滤池主要滤层剖面示意图。", size=10)

        if n == 8:
            y = write_block(page, y, "清澈的滤后水在便携式浊度仪上的读数通常低于1 NTU①。")
            page.draw_line((X0, 746), (X0 + 180, 746), color=(0.55, 0.55, 0.55), width=0.6)
            write_block(page, 756, "① 浊度以散射浊度单位（NTU）计量。", size=8.5, color=(0.25, 0.25, 0.25))

        if n == 10:
            write_block(page, 700, "刮除滤砂表层时，操作人员只应清除最上方的两厘米厚，因为")

        if n == 12:  # vector flow diagram (Group A, 4 boxes)
            boxes = ["取水口", "格栅", "慢滤池", "清水池"]
            bx = X0
            box_w, box_h, step = 96, 48, 123
            for i, label in enumerate(boxes):
                r = pymupdf.Rect(bx, y + 12, bx + box_w, y + 12 + box_h)
                page.draw_rect(r, color=(0.1, 0.3, 0.5), fill=(0.86, 0.91, 0.96), width=1.2)
                lw = _PDF_FONT_REG.text_length(label, fontsize=10.5)
                page.insert_text((bx + (box_w - lw) / 2, y + 40), label, fontsize=10.5, fontname="zh")
                if i < len(boxes) - 1:
                    ay = y + 36
                    x_start, x_end = bx + box_w, bx + step
                    page.draw_line((x_start, ay), (x_end - 4, ay), color=(0.1, 0.3, 0.5), width=1.5)
                    page.draw_polyline(
                        [(x_end - 8, ay - 4), (x_end - 1, ay), (x_end - 8, ay + 4)],
                        color=(0.1, 0.3, 0.5),
                        fill=(0.1, 0.3, 0.5),
                        closePath=True,
                    )
                bx += step
            y = write_block(page, y + 74, "图2 重力自流净水工艺流程的四个主要阶段。", size=10)

        if n == 13:
            write_block(page, 700, "如果未能按既定周期开展反冲洗，膜组件两侧的压差就会随着颗粒物在膜表面不断")

        if n == 20:
            png = figure_png(
                [("水泵", (90, 200)), ("压力表", (630, 200)), ("阀门", (90, 400))],
                "膜过滤机组",
            )
            page.insert_image(pymupdf.Rect(X0, y + 6, X1, y + 276), stream=png)
            y = write_block(page, y + 286, "图3 小型膜过滤机组及仪表布置图。", size=10)

        if n == 26:
            rows_p26 = [
                ("甲站", "12.0", "0.8"),
                ("乙站", "9.5", "0.6"),
                ("丙站", "15.2", "1.1"),
                ("丁站", "7.8", "0.4"),
            ]
            draw_table_rows(page, 560, rows_p26, with_header=True)

        if n == 31:
            y = write_block(
                page,
                y + 4,
                "滤床的过水流量遵循公式 Q = A × v，其中 A 表示滤床有效截面积，v 表示过滤流速。",
            )

        if n == 42:
            png = figure_png(
                [("过滤前", (90, 200)), ("过滤后", (630, 200)), ("浊度（NTU）", (90, 400))],
                "浊度检测对比",
            )
            page.insert_image(pymupdf.Rect(X0, y + 6, X1, y + 276), stream=png)
            y = write_block(page, y + 286, "图4 某试点站点原水与滤后水浊度对比。", size=10)

        if n == 50:
            y = write_block(
                page,
                y + 6,
                "本手册编写过程中参考了《农村小型水厂运维规程》中的常规巡检条目，并结合了重庆与云南部分村镇站点的运行经验。",
                gap=16,
            )
            y = write_block(page, y, "参考文献", size=12.5, bold=True, gap=8)
            y = write_block(
                page,
                y,
                "[1] 农村饮水安全技术编委会. 《农村小型水厂运维规程》. 北京：水利技术出版社，2023.",
                size=10,
                gap=6,
            )
            write_block(
                page,
                y,
                "[2] 社区净水示范项目组. 《慢砂滤池现场检测指南》. https://example.org/cn-water-guide",
                size=10,
            )

    doc.subset_fonts()
    doc.save(str(out_path), garbage=4, deflate=True)
    print(f"wrote {out_path}: {len(doc)} pages ({out_path.stat().st_size:,} bytes)")
    doc.close()


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "dev/samples/long-doc-flow-test.pdf")
