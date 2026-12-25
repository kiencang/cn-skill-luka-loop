# Bộ PDF mẫu tự tạo cho `cjk-skill-luka-loop`

Thư mục này chứa các tệp PDF tiếng Trung **tự soạn (không bản quyền bên thứ ba)** dùng để kiểm thử quy trình dịch của `cjk-skill-luka-loop`. Thư mục `dev/` đã nằm trong `export-ignore` của `.gitattributes`, nên các tệp ở đây không đi vào gói `cjk-skill-luka-loop.zip` phát hành cho người dùng.

---

## `long-doc-flow-test.pdf`: luồng tài liệu dài (50 trang)

Sổ tay tiếng Trung giản thể dài 50 trang về lọc nước nông thôn (`农村饮用水过滤操作手册`), **hoàn toàn hư cấu**, nội dung văn xuôi lặp lại có chủ ý (tương đương mẫu 50 trang tiếng Anh bên `skill-luka-loop`). Tệp này dùng để kiểm tra trọn luồng tài liệu dài (`si_long_doc.md`, xem [`../long_doc_flow.md`](../long_doc_flow.md)): chia 4 khúc (tối đa 16 trang/khúc), tạo PDF khúc kèm trang nhìn tới, nối câu và nối bảng đúng ở ranh giới khúc, nhận diện trang scan tiếng Trung, dựng Layout song song và lắp ghép Auto-QA 10 mục.

Dựng lại tệp PDF bằng `python -B dev/make_long_doc_test_pdf.py` (cần PyMuPDF, Pillow và một font chữ Hán hệ thống như Microsoft YaHei / SimSun / Noto Sans CJK; có thể chỉ định qua biến môi trường `LUKA_ZH_FONT` và `LUKA_ZH_BOLD_FONT`).

### Các tình huống cài sẵn

| Trang | Nội dung | Kết quả mong đợi |
|---|---|---|
| — | 50 trang, mặc định tối đa `16` trang mỗi khúc | `plan-chunks` chia **4 khúc**: `1–13`, `14–26`, `27–38`, `39–50`; `chunk_01.pdf` kèm trang `14`, `chunk_02.pdf` kèm trang `27`, `chunk_03.pdf` kèm trang `39` để nhìn tới |
| 1 | Trang bìa tiếng Trung | Khởi tạo giao diện chung (`theme_head.html`) |
| 5, 20, 42 | `图1`, `图3`, `图4`: 3 ảnh raster có 3–4 nhãn tiếng Trung | Bộ tách hình ghép đúng chú thích `图1`, `图3`, `图4`; giữ `<img>` và dịch nhãn vào `<span class="fig-labels">` cuối `<figcaption>` |
| 8 | Chú thích chân trang `①` | Giữ đúng `<sup>` và `.footnotes` cuối trang 8 |
| 10 → 11 | Câu vắt trang **bên trong Khúc 1** | `<!-- cont -->` cuối trang 10 và đầu trang 11 |
| 12 | `图2`: lưu đồ vector 4 ô (`取水口 → 格栅 → 慢滤池 → 清水池`, Nhóm A) | Dựng lại bằng HTML/CSS hoặc một `<svg>` nội tuyến, không giữ PNG |
| **13 → 14** | Câu vắt trang **đúng ranh giới Khúc 1/2** (`…随着颗粒物在膜表面不断` / `积聚而持续攀升…`) | Khúc 1 hiểu trọn câu nhờ trang nhìn tới `14`, chỉ dịch mảnh đầu kèm `<!-- cont -->` cuối trang 13; Khúc 2 đọc khối trang 13 của `chunk_01.md`, mở trang 14 bằng `<!-- cont -->` và dịch nốt câu liền mạch, không dịch lặp |
| 23 | **Trang scan tiếng Trung** (ảnh toàn trang, không lớp chữ, không tiêu đề chạy) | `scanned_pages: [23]` trong manifest Khúc 2; Subagent Dịch tự `render` trang 23 để đọc chữ Hán từ ảnh và dịch đủ, không tự thêm tiêu đề chạy |
| **26 → 27** | Bảng `表1` vắt trang **đúng ranh giới Khúc 2/3**; trang 27 tiếp 4 hàng không lặp hàng tiêu đề, cuối bảng ghi `续表1` | Trang 26 kết thúc bằng bảng nên không đặt `<!-- cont -->`; Khúc 3 đọc khối trang 26 của `chunk_02.md` rồi lặp lại đúng hàng `<thead>` đã dịch |
| 31 | Công thức `Q = A × v` | `check-chunks` báo `Has LaTeX: yes`; `theme_head.html` nhúng MathJax `3.2.2` |
| **38 → 39** | **Ranh giới Khúc 3/4 bình thường** (trang 38 kết thúc trọn câu) | Đối chứng: Khúc 3 và Khúc 4 **không** thêm `<!-- cont -->`, không dịch lặp |
| 50 | Tên sách `《农村小型水厂运维规程》`, địa danh đa âm `重庆`, mục `参考文献` kèm URL | Auto-QA mục 10 đạt: tên sách đã dịch viết *in nghiêng* (bỏ `《》`), chữ Hán nguyên văn trong `参考文献` giữ `《》`; `重庆` dịch là *Trùng Khánh*; URL bấm được |

Mọi trang (trừ trang scan 23) có tiêu đề chạy đầu trang và số trang ở chân trang.

### Kết quả kiểm tra bằng công cụ (`extract` và `plan-chunks`, đo 2026-12-20)

- Tệp PDF: `384.377` bytes (`50` trang, font Microsoft YaHei nhúng subset).
- `extract`: tách đủ **4 hình** đúng chú thích (`fig_p5_1.png` `raster` — `图1`, `fig_p12_1.png` `vector` `7` drawings — `图2`, `fig_p20_1.png` `raster` — `图3`, `fig_p42_1.png` `raster` — `图4`), phát hiện đúng `scanned_pages: [23]`, `manual_crop_pages: []`.
- `plan-chunks --max-pages 16 --pdf`: chia đúng **4 khúc** với dung lượng tệp PDF từng khúc gọn nhẹ:
  - `chunk_01.pdf`: trang `1–13` (+`14` chỉ đọc), `2` hình — `289.383` bytes
  - `chunk_02.pdf`: trang `14–26` (+`27` chỉ đọc), `1` hình, `scanned=[23]` — `330.281` bytes
  - `chunk_03.pdf`: trang `27–38` (+`39` chỉ đọc), `0` hình — `269.018` bytes
  - `chunk_04.pdf`: trang `39–50`, `1` hình — `284.396` bytes

### Kết quả chạy thử trọn luồng (2026-12-20, bản `0.2.2`)

Chạy mô phỏng 2 tầng trên **`Gemini Hydrogen (Medium)`** (1 Agent chính + 8 subagent con: 4 Dịch tuần tự, 4 Layout song song, trên gói bản gộp 5 tệp trong môi trường Debian 12 / Python 3.11.2; tổng thời gian 8 phút 45 giây):

- **Tuân thủ điều phối (`si_long_doc.md`):**
  - Cả **8/8 brief** Agent chính gửi cho các subagent khớp nguyên văn 100% với mẫu trong `si_long_doc.md`; Agent chính không mở PDF gốc hay nội dung dịch và xem đủ 10 trang mẫu trước khi viết `work/theme_head.html`.
  - **0/8 subagent** đọc `si_long_doc.md`, mở PDF gốc hay sửa `work/theme_head.html`; các khúc dịch 2–4 dùng `grep -n` đọc đúng khối trang cuối của khúc trước; Khúc 2 tự `render` trang scan `23`; 4 subagent Layout mở xem đủ 50/50 ảnh trang gốc theo cụm 3–4 trang trước khi dựng HTML.
  - `check-chunks` (`50/50` trang, `Has LaTeX: yes`, `Fig-label blocks: 3`, `40` mục `glossary.md`) và `pack_html.py --plan` (10 mục Auto-QA) đều **đạt ngay lần chạy đầu**.
- **Đạt đủ 12/12 tình huống cài sẵn:**
  - Câu vắt trong Khúc 1 (`10→11`) và đúng ranh giới Khúc 1/2 (`13→14`) liền mạch, không lặp, không mất chữ; trang 11 và 14 mở bằng `<p style="text-indent: 0;">`.
  - Bảng `表1` ở ranh giới Khúc 2/3 (`26→27`): trang 26 không đặt `<!-- cont -->`; trang 27 lặp đúng từng chữ hàng `<thead>`, giữ đồng bộ tên trạm `Trạm Giáp…Đinh` → `Trạm Mậu…Tân` và ghi chú `Bảng 1 (tiếp theo)`.
  - Ranh giới Khúc 3/4 (`38→39`) sạch, không thêm `<!-- cont -->`, không dịch lặp.
  - 3 ảnh raster (`p5, p20, p42`) giữ `<img>` Base64 kèm đủ `<span class="fig-labels">`; lưu đồ vector `图2` (`p12`) dựng bằng một `<svg>` nội tuyến; trang scan `23` dịch đủ và **không** bị thêm tiêu đề chạy hay số trang; chú thích `①` (`p8`) và công thức `Q = A × v` (`p31`, MathJax `3.2.2`) đúng; trang `50` bỏ `《》` và in nghiêng tên sách dịch, giữ `《》` quanh chữ Hán trong `参考文献`, dịch đúng *Trùng Khánh* (`重庆`), URL bấm được.
  - Nhất quán thuật ngữ: **6/6** nhóm tiêu đề lặp lại qua 4 khúc khớp từng chữ.
- **Xuất PDF kiểu Ctrl+P bằng Chrome (`1440×900`, `preferCSSPageSize: true`):** đạt **50/50 trang**, `0` lỗi CSP/JS, `0/50` trang lệch kích thước (`> 2px`) so với HTML trên màn hình (chiều cao trang linh động `812–933 px`), render sạch 3 `mjx-container`.
- **Điểm nhỏ ghi nhận:** cột số liệu của `Bảng 1` được Layout Khúc 2 căn trái ở trang 26 nhưng Layout Khúc 3 gắn `.num` căn phải ở trang 27 (khác biệt nhẹ khi 2 subagent Layout chạy song song).

---

## `header-footer-consistency-test.pdf`: đồng nhất running header & footer giữa các khúc (36 trang)

Tài liệu tiếng Trung giản thể tối giản dài 36 trang (mỗi trang chỉ 1–2 câu văn ngắn, 0 hình ảnh, 0 bảng biểu, `237.625` bytes) dùng để kiểm tra độ thống nhất từng chữ của tiêu đề lặp đầu trang (`[HEADER]`) và chân trang (`[FOOTER]`) qua nhiều ranh giới khúc nhờ `work/glossary.md`. Với ngưỡng mặc định (`> 30` trang, tối đa `16` trang/khúc), `plan-chunks` chia thành **3 khúc** (`1–12`, `13–24`, `25–36`) với 2 ranh giới `12/13` và `24/25`.

Dựng lại tệp PDF bằng `python -B dev/make_header_footer_test_pdf.py` (cần PyMuPDF và một font chữ Hán hệ thống).

| Trang | Nội dung cài sẵn | Kết quả mong đợi |
|---|---|---|
| 1 | Trang bìa (không có header/footer) | Không tự thêm tiêu đề chạy hay chân trang |
| Trang chẵn (`2, 4, …, 36`) | Header dài cố định nhiều phương án dịch: `城市韧性供水管网运行维护与应急保障实用技术手册` | Khúc 1 chốt vào `work/glossary.md`; cả `18/18` trang chẵn qua cả 2 ranh giới `12/13` và `24/25` khớp từng chữ |
| Trang lẻ Chương 1 (`3, 5, …, 21`) | Header Chương 1 vắt qua ranh giới `12/13`: `第一章 供水管道长期状态评估与漏损综合控制方法` | Khúc 1 chốt vào `work/glossary.md`; cả `10/10` trang (gồm trang `13–21` thuộc Khúc 2) khớp từng chữ |
| Trang lẻ Chương 2 (`23, 25, …, 35`) | Header Chương 2 bắt đầu ở trang `22` (Khúc 2) và **vắt qua ranh giới `24/25`** sang Khúc 3: `第二章 应急水压调控机制与现场阀门检修管理规范` | Khúc 2 ghi nối thêm mẫu Chương 2 vào `work/glossary.md` (không sửa đè Chương 1); Khúc 3 đọc và dùng đúng từng chữ cho cả `7/7` trang |
| Mọi trang `2–36` | Footer dài kèm số trang: `市政给排水工程技术指导丛书 · 修订参考版 — 第 N 页` | Ghi 1 mẫu chung `… — Trang N` vào `work/glossary.md` (không ghi từng số trang); cả `35/35` trang qua 3 khúc khớp từng chữ |

### Kết quả chạy thử với Gemini Hydrogen Medium (2026-12-20)

Chạy mô phỏng 2 tầng trên **`Gemini Hydrogen (Medium)`** (1 Agent chính + 6 subagent con: 3 Dịch tuần tự, 3 Layout song song, trên bản gộp 5 tệp trong môi trường Debian 12 / Python 3.11.2; thời gian 5 phút 40 giây):

- `check-chunks` và `pack_html.py --plan` đạt ngay lần chạy đầu (`36/36` trang, `0` liên kết gãy).
- `work/glossary.md`: Khúc 1 tự ghi đủ 3 mẫu `[HEADER]`/`[FOOTER]`; Khúc 2 giữ nguyên mục cũ và ghi nối thêm đúng dòng `[HEADER]` Chương 2; Khúc 3 đọc lại và bám nguyên từng chữ.
- Độ khớp từng ký tự trên HTML 36 trang: **100%** cho cả 4 nhóm — trang 1 không có header/footer, `18/18` trang chẵn qua 2 ranh giới khớp 1 bản duy nhất, `10/10` trang lẻ Chương 1 qua ranh giới `12/13` khớp 1 bản duy nhất, `7/7` trang lẻ Chương 2 qua ranh giới `24/25` khớp 1 bản duy nhất và `35/35` footer khớp đúng 1 mẫu duy nhất (`… — Trang <N>`).


