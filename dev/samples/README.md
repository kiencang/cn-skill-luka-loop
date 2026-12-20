# Bộ PDF mẫu tự tạo cho `cn-skill-luka-loop`

Thư mục này chứa các tệp PDF tiếng Trung **tự soạn (không bản quyền bên thứ ba)** dùng để kiểm thử quy trình dịch của `cn-skill-luka-loop`. Thư mục `dev/` đã nằm trong `export-ignore` của `.gitattributes`, nên các tệp ở đây không đi vào gói `cn-skill-luka-loop.zip` phát hành cho người dùng.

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

