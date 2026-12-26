# Nhật ký thay đổi

Phiên bản hiện tại của Skill ghi trong tệp [version.txt](./version.txt). Bản phát hành đầy đủ xem tại [GitHub Releases](https://github.com/kiencang/cjk-skill-luka-loop/releases).

## [0.3.6] - 2026-12-26
- **Nối đúng chú thích cho biểu đồ đóng khung (có tên hình nằm bên trong viền trên/dưới):** khi hai biểu đồ đóng khung đặt cạnh nhau (như `図表Ⅰ-1-2-7` và `図表Ⅰ-1-2-8` trong sách trắng CNTT Nhật Bản), mỗi khung nay giữ đúng chú thích bên trong mình thay vì bỏ trống `caption` hoặc để khung bên trái nhận nhầm chú thích của khung bên phải; nhờ vậy Agent không còn bị đánh lừa đảo vị trí hai hình khi dựng HTML.
- **Giảm cảnh báo giả ở bước Auto-QA kiểm tra ngoặc CJK (`「」`/`『』`/`《》`):** không còn báo nhầm các tên sản phẩm/mô hình bằng chữ Latin nằm lồng trực tiếp trong tiêu đề bài báo tiếng Nhật/Trung giữ nguyên văn ở chú thích chân trang (như `OpenAI「Operator」を発表`, `案内ロボット「ugo」と生成AI「tsuzumi」`), trong khi vẫn chặn chặt mọi ngoặc CJK bị sót quanh chữ tiếng Việt.

## [0.3.5] - 2026-12-26
- **Nâng độ chính xác bộ tách hình trên tài liệu Trung–Nhật–Hàn (cho cả bộ PyMuPDF lẫn bộ dự phòng trên Gemini Task):**
  - **Sửa lỗi lệch khung ảnh ở bộ dự phòng với PDF xuất từ InDesign / có lề xén in ấn (`MediaBox` gốc khác `0`):** hình vẽ vector, bóng nền và vùng cắt nay khớp sát tọa độ với PyMuPDF thay vì bị trượt khung (độ đồng nhất trên sách trắng CNTT Nhật Bản tăng từ 4,1% lên 94,4%, kéo nhóm sách Nhật lên 88,7%).
  - **Không còn hút nhầm dòng thân bài hay tiêu đề mục CJK vào khung hình, và lọc sạch bảng chữ thuần bị tách nhầm thành ảnh:** bộ tách hình tính đúng mật độ chữ cho văn bản Trung–Nhật–Hàn không khoảng trắng, giữ sạch mép ảnh ở các báo cáo/sách trắng khí tượng–kinh tế, đồng thời bảo toàn các biểu đồ đóng khung có chú thích nằm bên trong viền, biểu đồ cột nhiều màu, bản đồ vector và biểu đồ kèm phụ đề tóm tắt hoặc tiểu mục toàn chiều rộng (`（１）`, `（２）`).
  - **Cứu các biểu đồ cột có số hiệu cách tên hình một khoảng tab cùng hàng (`圖3-2   歷年產檢平均利用率`):** nhãn số và tên hình được ghép thành chú thích đầy đủ để biểu đồ không bị nhầm thành bảng và giữ trọn nội dung chú thích.
  - **Phân biệt chuẩn hơn giữa chú thích thật và câu văn trích dẫn hình/bảng CJK:** xử lý chữ dùng bộ thủ Khang Hi (như `展⽰了`), trợ từ Nhật/Hàn/Trung đứng sau `Fig. N` / `Table N` (`Fig. 12 に移動…`, `図7 にQR…`, `Fig. 1은…`), tham chiếu kết bằng dấu đóng ngoặc (`图2-16）`, `図（２））`) và dấu kết câu `。！？`.
  - Kiểm chứng trên 66 tài liệu PDF Trung–Nhật–Hàn (57 bài báo/báo cáo + 9 cuốn sách dày, 2.023 trang × 2 bộ tách hình) kèm soi đối chiếu trực tiếp bằng mắt: 0 lỗi treo/crash, toàn bộ 428 test đơn vị và bản gộp đạt 100%.

## [0.3.4] - 2026-12-26
- Chuẩn hóa cách diễn đạt mục tên người, địa danh và ví dụ chữ đa âm trong hướng dẫn dịch tiếng Trung (`si_translation_zh.md`) theo hướng trung lập về ngôn ngữ học; các quy tắc kỹ thuật dịch thuật không thay đổi.

## [0.3.3] - 2026-12-26
- **Nâng độ chính xác chia sách cho tài liệu tiếng Trung (giản thể & phồn thể) và sách scan có sẵn mục lục:**
  - **Sách scan có sẵn Bookmark chương nay được chia đúng theo chương** thay vì cắt đều từng đoạn 35 trang (rất hữu ích cho sách scan cổ hoặc sách chữ dọc đã được người số hóa gắn sẵn mục lục chương); các sách scan chỉ có bookmark đánh số từng trang (`1, 2, 3…`) hoặc không có bookmark vẫn tự chia đều an toàn tối đa 35 trang mỗi phần.
  - **Lọc sạch bookmark rác từ Word/InDesign:** tự loại bỏ các bookmark chú thích hình, bảng, hộp chuyên mục (`图`, `表`, `专栏`, `Figure`, `Table`, `Box`…) xen lẫn giữa các chương thật để không xé vụn chương, đồng thời loại bỏ cụm bookmark "ma" sinh ra từ chính các dòng trên trang Mục lục ở đầu sách.
  - **Chống nhận nhầm bảng nhỏ làm mục lục & phát hiện mục lục bị lỗi mã font (ToUnicode CMap):** sách không có mục lục sẽ không còn bị nhận nhầm một bảng số liệu nhỏ trong thân bài làm mục lục in; với PDF phồn thể/CJK bị lỗi ánh xạ font khiến chữ trích xuất trộn nhiều ký tự ngoại lai, công cụ tự gắn cờ cảnh báo để Agent xuất ảnh trang mục lục và đọc trực tiếp bằng mắt.
  - **Chia chương dài và phân loại đầu/cuối sách chính xác hơn:** chương dài trên 100 trang có mục con dồn ở đầu chương vẫn tự quét tiêu đề bên trong để cắt đúng đầu mục thay vì cắt giữa bảng; nhận diện đầy đủ hơn các phần đầu/cuối sách tiếng Trung (`《...》总前言`, `丛书序`, `推荐语`, `院長序`, `局長序言`, `6 附錄`, `第 16 章 附录`, `附表`, `版權頁`, `封底`).
  - Kiểm chứng trên 36 tài liệu tiếng Trung dày (21 sách born-digital giản/phồn thể hơn 6.000 trang, 5 báo cáo dài, 10 sách scan) và đối chiếu lại toàn bộ 60 cuốn Nhật–Hàn (18.258 trang): khắc phục trọn vẹn các ca lệch cắt và 0 hồi quy.

## [0.3.2] - 2026-12-26
- **Nâng độ chính xác khi chia sách lớn tiếng Nhật và tiếng Hàn thành các chương:**
  - **Nhận diện mục lục in sạch và chắc hơn:** không còn nhận nhầm bảng số liệu thương mại/thống kê không có mục lục thành trang mục lục; loại bỏ bảng danh mục chuyên mục và hộp trích dẫn (`コラム目次`, `コラム索引`, `글상자 차례`); lọc sạch dải chữ chỉ mục dọc chạy ngoài mép trang ở sách trắng Nhật; nhận thêm trang cuối mục lục dùng dấu gạch dưới (`참고문헌_127`, `부록_139`); và không còn cảnh báo nhầm trang danh mục bảng tiếng Hàn dùng đường chấm dẫn của HWP là trang lỗi chữ.
  - **Mở đúng cây bookmark và căn trang chính xác từng trang:** tự mở qua các nút bọc nhiều lớp từ phần mềm HWP (`책갈피`), tách đúng các chương nằm dưới `第1部`/`第2部` mà không để phần mở đầu nuốt nhầm Phần 1 khi trang đầu phần đánh số La Mã; nhận diện số trang có gạch dưới ở chân trang và tiêu đề chạy đầu trang kiểu Hàn Quốc để căn điểm cắt khớp chính xác.
  - **Chia nhỏ chương dài và phân loại đầu/cuối sách gọn hơn:** chương dài trên 100 trang được cắt tại đúng tiêu đề con tiếng Trung/Nhật/Hàn thay vì cắt cứng ở giữa chương; gom đúng các mục hậu phụ mang ký hiệu trang trí hoặc tên chuẩn Nhật–Hàn (`[부록]`, `❙참고문헌❙`, `用語の説明`, `解答例`, `付属統計資料`, `裏表紙`, `ABSTRACT` cuối sách…) vào phần cuối sách trong khi vẫn giữ gọn phần tóm tắt đầu sách (`국문요약(full version)`).
  - Kiểm chứng trên 60 cuốn sách dày (hơn 18.200 trang) từ 28 cơ quan, viện nghiên cứu và trường đại học Nhật–Hàn cùng 9 cuốn sách tiếng Trung (kèm đối chiếu trực tiếp bằng mắt các trang cắt): sửa triệt để các ca lệch cắt và 0 hồi quy.

## [0.3.1] - 2026-12-26
- Bước chuẩn bị đầu phiên không còn đoán ngôn ngữ nguồn theo tên tệp PDF: chỉ nạp trước chỉ dẫn dịch khi người dùng nêu rõ ngôn ngữ trong câu lệnh; nếu chỉ gõ `Dịch sang tiếng Việt.`, skill luôn xác định ngôn ngữ Trung / Nhật / Hàn từ nội dung 5 trang thân bài để tránh chọn nhầm khi tên tệp đặt bằng ngôn ngữ khác.

## [0.3.0] - 2026-12-26
- **Đổi tên thành `cjk-skill-luka-loop` và mở rộng hỗ trợ đầy đủ 3 ngôn ngữ Đông Á (CJK):** ngoài **tiếng Trung** (giản thể và phồn thể), skill nay dịch chính xác tài liệu PDF **tiếng Nhật** và **tiếng Hàn** (kể cả bản scan và chữ dọc) sang HTML tiếng Việt giữ nguyên bố cục, hình ảnh, sơ đồ và công thức.
- **Tách riêng 3 bộ chỉ dẫn dịch học thuật theo ngôn ngữ và tự động nhận diện ngôn ngữ nguồn:** chỉ cần gửi đúng câu lệnh `Dịch sang tiếng Việt.`, công cụ tự lấy mẫu 5 trang thân bài (tránh bị nhầm bởi trang bìa toàn chữ Hán) để nhận diện Trung / Nhật / Hàn và chỉ nạp đúng 1 bộ quy tắc tương ứng (với bản scan không có lớp chữ, Agent nhìn trực tiếp các trang thân bài để chọn):
  - **Tiếng Nhật:** bỏ qua chữ phiên âm Furigana/Ruby không dịch lặp; dùng tên riêng Romaji (không phiên Hán Việt); quy đổi niên hiệu (`令和`/`平成`/`昭和`), năm tài khóa (`年度`), `万`/`億`/`兆` và ước lượng có hướng (`強`/`弱`); trả từ vay mượn Katakana và tiếng Anh kiểu Nhật (`和製英語`) về thuật ngữ chuẩn; xử lý cấu trúc động từ cuối câu, liên từ dẫn nhập `〜が、`, phủ định kép, bị động trung tính, trạng thái `〜ている`, cho–nhận (`授受表現`) và phân tầng pháp quy (`及び`/`並びに`, `又は`/`若しくは`).
  - **Tiếng Hàn:** xử lý ký tự vùng riêng (PUA) từ tài liệu HWP và chữ Hán (Hanja) chèn trong ngoặc; dùng tên riêng La-tinh hóa chuẩn (không phiên Hán Việt); quy đổi `만`/`억`/`조`, quý/nửa năm và ước lượng có hướng (`여`/`남짓`); tránh bẫy đồng âm Hangul không kèm Hanja, chuỗi danh từ hóa `-화` và Konglish; xử lý văn phong báo cáo đuôi `-임`/`-함`, liên kết `-는데`, bị động–sai khiến đồng hình, phủ định kép và thuật ngữ pháp lý (`내지`, `본다`/`추정한다`, `준용`).
  - **Tiếng Trung:** giữ nguyên toàn bộ chất lượng và quy tắc trước đây (đối chiếu 21 tài liệu tiếng Trung cho 0 thay đổi phân loại).
- **Tách hình và chia sách tiếng Nhật & tiếng Hàn:** nhận diện đầy đủ chú thích hình/bảng Nhật–Hàn (gồm cả số La Mã như `図表Ⅰ-1-2-9`, `[그림 I - 1]`, `<표 II - 1>`, `표 ⅰ - 1` và chú thích ảnh `写真：…`), giữ nguyên chữ Kana và Hangul trong tên tệp bản dịch và tên chương khi chia sách, hỗ trợ dấu chấm dẫn mục lục Nhật (`・`, `本編目次`), và tự loại trang danh mục bảng/hình (`표 목 차`, `그 림 목 차`, `図表索引`…) kể cả khi đầu trang lặp tiêu đề chạy `목 차` hay `Contents`.
- Kiểm chứng trên 40 bài báo khoa học–kinh tế–kỹ thuật và 20 cuốn sách dày trên 200 trang (hơn 7.100 trang) tiếng Nhật–Hàn cùng 4 phiên dịch thử nghiệm mù với Gemini Helium Medium (chỉ dùng câu lệnh `Dịch sang tiếng Việt.`): 4/4 tự phát hiện đúng ngôn ngữ, giữ bố cục và vượt qua kiểm định ngay lần chạy đầu.

## [0.2.5] - 2026-12-21
- (Theo `skill-luka-loop` 1.0.47) Siết chặt lớp bảo vệ của bản dịch HTML xuất ra: thẻ bảo mật CSP, lớp chắn liên kết MathJax và kịch bản in theo kích thước trang (`Ctrl+P`) vẫn được gắn đúng ngay cả khi thuộc tính của thẻ `<head>`, `<style>`, `<script>` hay `<section>` có chứa dấu `>` trong ngoặc kép/đơn; đồng thời Auto-QA chặn thêm các thuộc tính SVG (`fill`, `stroke`, `filter`, `clip-path`, `mask`, `marker*`, `cursor`) trỏ `url(...)` ra địa chỉ bên ngoài (vẫn cho phép tham chiếu nội bộ `#id` và ảnh nhúng `data:image/*`).
- Chặn đọc nhầm lối tắt (symlink/junction) ở tệp PDF, tệp HTML bản nháp và tệp đặc tả cắt ảnh đầu vào, kèm giới hạn đuôi `.json`, dung lượng tối đa 10 MB và số mục cắt an toàn cho tệp đặc tả cắt ảnh.
- Tránh nguy cơ treo CPU do biểu thức chính quy quay lui bậc hai khi kiểm định bảng Markdown hoặc quy tắc CSS bất thường, nhắc thoát dấu nháy đơn trong đường dẫn PDF khi điều phối subagent ở chế độ tài liệu dài, và kiểm tra định dạng số phiên bản khi chạy tay quy trình phát hành trên GitHub. Cách sử dụng và kết quả dịch bình thường không thay đổi.

## [0.2.4] - 2026-12-20
- (Theo `skill-luka-loop` 1.0.46) Tiêu đề lặp đầu trang và chân trang (`[HEADER]`/`[FOOTER]`) nay được giữ thống nhất xuyên suốt cả tài liệu dài: khi chia lô hoặc chia khúc bằng subagent, khúc đầu chốt mẫu tiêu đề lặp đầu trang và chân trang (kiểu ghi `Trang N`) ngay trong bảng thuật ngữ dùng chung `work/glossary.md`, các khúc sau bám theo và chỉ ghi nối thêm dòng mới khi sang chương mới đổi header. Thử trên tài liệu tiếng Trung 36 trang (3 khúc, đổi chương vắt ranh giới khúc 2/3) với Gemini Hydrogen Medium: khớp 100% từng chữ trên cả 36 trang.
- Gói tải về `cn-skill-luka-loop.zip` gọn hơn: loại `README.md` khỏi gói (tài liệu hướng dẫn cùng ảnh minh họa vẫn ở trang GitHub; giữ nguyên `version.txt`, `LICENSE`, `THIRD_PARTY_NOTICES.md` và toàn bộ chỉ dẫn/script của skill).

## [0.2.3] - 2026-12-20
- Nâng chất lượng dịch tài liệu khoa học Trung–Việt trong `si_translation.md` theo thói quen của dịch thuật viên chuyên nghiệp: đọc nắm mạch cả đoạn để giữ đúng chủ ngữ qua các câu lược chủ ngữ (`话题链`), phá khung chuỗi giới từ lồng nhau ở đầu câu (`在…条件下，针对…问题，对…进行了…`) sang động từ tiếng Việt trực tiếp, và tự rà nhanh bản dịch (gọt cụm Hán hóa, đối chiếu con số, đơn vị và biên logic) trước khi chốt từng lô.
- Giữ chặt biên logic và rào đón khoa học: phân biệt điều kiện đủ `只要…就…` với điều kiện cần `只有…才…`, giữ đúng sắc thái `未必 / 不一定` (*chưa chắc đã*, không đẩy thành *không*), và không rút gọn phủ định bằng chứng (`未发现…`, `未见显著差异`) thành *"không có..."*.
- Chuẩn hóa thuật ngữ và chú thích trong ngoặc: thay các ví dụ đời thường bằng bẫy thuật ngữ khoa học hay dịch lệch (`实验`/`试验`, `精度`/`准确度`/`精密度`, `表征`, `响应`, `拟合`, `文献`); mở ngoặc tiếng Anh ở lần đầu (khi cần) cho thuật ngữ khoa học quốc tế, chỉ mở ngoặc chữ Hán cho tên riêng, cơ quan hoặc khái niệm đặc thù Trung Quốc/Đài Loan.
- Siết độ chính xác số liệu và đồng bộ ví dụ mẫu: sửa ví dụ `不良率降至0.5%以下` khớp đúng quy tắc tính mốc (*không quá 0,5%*), phân biệt `余` (*hơn*), `近` (*gần*), `约/左右` (*khoảng*) và thứ tự `分别为`; giữ nguyên dấu chấm trong số mục (`Mục 2.1.3`), số phiên bản và mã tiêu chuẩn; bảng biểu có nhiều đơn vị truyền thống (`斤`, `亩`…) giữ gọn ô và ghi chú thích quy đổi dưới bảng.

## [0.2.2] - 2026-12-20
- (Theo `skill-luka-loop` 1.0.42–1.0.44) Bản dịch in ra PDF đẹp như trên màn hình: mở tệp HTML bằng Chrome hoặc Edge, nhấn **Ctrl+P** rồi chọn **Lưu dưới dạng PDF**, mỗi trang của bản dịch thành đúng một trang PDF cùng kích thước, giữ nguyên bố cục, màu nền, bảng, sơ đồ và công thức (không còn bị ép về khổ A4 với chữ nhỏ và lề rộng). Không cần chỉnh khổ giấy hay lề trong hộp thoại in. Thông báo cuối của Agent hướng dẫn luôn cách làm này; các ghi chú in khổ A4 còn sót trong chỉ dẫn bố cục được bỏ đi. Cách hiển thị trên màn hình không thay đổi. Nên in từ máy tính, cửa sổ trình duyệt mở rộng bình thường: nếu cửa sổ hẹp hơn trang (điện thoại, cửa sổ thu nhỏ), trang được in theo khổ tỷ lệ A4 dự phòng. Thử trọn luồng với Gemini Hydrogen Medium trên bài báo tiếng Trung 4 trang (2 cột, 6 bảng) rồi xuất PDF bằng Chrome: 4/4 trang khớp đúng kích thước hiển thị trên màn hình.

## [0.2.1] - 2026-12-19
- Chỉ dẫn dịch cân bằng hơn giữa các thể loại, không còn nghiêng về y học cổ truyền: hai ví dụ mẫu mới cho văn bản báo cáo, chính sách (lược động từ đệm như `进行`, `推进…工作`, và dịch `我国` thành *Trung Quốc*) và cho tài liệu kỹ thuật chữ phồn thể (từ đồng hình khác nghĩa như `資料` là *dữ liệu*, `檢討` là *rà soát*; câu không chủ ngữ), thay cho ví dụ đơn thuốc Đông y. Phần Đông y được rút gọn nhưng vẫn giữ các quy tắc chính: thuật ngữ Hán Việt chuẩn, giữ đủ chữ bào chế, không tự đồng nhất bệnh danh Đông y với bệnh Tây y.
- Đơn vị cổ (`斤`, `两`, `钱`, `分`, `升`…) giữ nguyên tên Hán Việt và không tự quy đổi trong mọi văn bản cổ, không chỉ trong y văn; `我国` dịch thành tên quốc gia hoặc vùng lãnh thổ tương ứng (*Trung Quốc*, hoặc *Đài Loan* với tài liệu xuất bản tại Đài Loan).
- Phân biệt `等` liệt kê còn tiếp (*… v.v.*) với `等` chốt đủ số lượng: `A、B、C等3个因素` dịch là *3 yếu tố gồm A, B và C*, không thêm *v.v.*.
- Công thức LaTeX viết `\%` cho ký hiệu phần trăm để không bị hiểu là chú thích; dấu câu toàn khổ được giữ nguyên trong phần chữ gốc của Tài liệu tham khảo.
- Mục bản địa hóa trong `si_translation.md` được chia thành 3 phần (tên riêng và thuật ngữ; số liệu, đơn vị, dấu câu; trích dẫn, tài liệu tham khảo và LaTeX) để Agent tra cứu dễ hơn; nội dung bảng thuật ngữ lũy tiến không đổi.

## [0.2.0] - 2026-12-18
- (Theo `skill-luka-loop` 1.0.44) Chế độ dịch tài liệu dài (trên 30 trang) nhẹ hơn: mỗi subagent dịch nhận một tệp PDF riêng chỉ gồm các trang của khúc mình cộng 1 trang kế tiếp để đọc, không còn phải nạp cả cuốn sách. Trang scan vẫn được dựng thành ảnh rõ nét để đọc đúng chữ Hán. Thử trên 2 tài liệu tiếng Trung (69 trang có lớp chữ và 63 trang scan): mọi trang trong các tệp khúc khớp đúng chữ và hình với bản gốc, tệp khúc lớn nhất khoảng 1–2 MB.
- Câu văn vắt qua ranh giới hai khúc được nối như một người dịch viết tiếp bản dở của đồng nghiệp: khúc trước nhìn trang đầu của khúc sau để hiểu trọn câu rồi dịch phần đầu câu; khúc sau đọc trang cuối bản dịch của khúc trước rồi viết nốt câu cho liền mạch, không lặp và không mất chữ. Bảng hay mục đang dở ở ranh giới cũng được nối đúng (trang sau lặp lại hàng tiêu đề bảng đã dịch).
- Agent chính gửi cho mỗi subagent (dịch, dựng bố cục) nguyên văn một bản hướng dẫn mẫu, nên quy tắc đến tay mọi subagent đầy đủ và như nhau: subagent dịch biết cách đọc trang scan và cắt hình trên trang cần cắt thủ công, subagent dựng bố cục không sửa khung CSS chung của cả tài liệu.
- Khi phiên bị gián đoạn (hết hạn mức, lỗi giữa chừng), Agent làm tiếp từ chỗ dở: giữ các khúc đã dịch xong, chỉ giao lại khúc còn thiếu; lỗi kiểm định ở bước đóng gói được sửa ngay trong tệp của khúc chứa trang lỗi.
- Chia sách khi môi trường không có PyMuPDF (bộ dự phòng) không còn chép kèm những trang mà liên kết trong sách trỏ tới, nên các phần không bị phình dung lượng: thử trên 8 tài liệu tiếng Trung có liên kết, các phần nay ngang bản chia bằng PyMuPDF (chênh dưới 1%).
- Hình chụp hay biểu đồ bị mờ chữ được làm lại bằng cách dựng riêng trang đó ở độ phân giải cao rồi cắt lại, không phải chạy lại bước tách hình cho cả tài liệu.

## [0.1.9] - 2026-12-17
- (Theo `skill-luka-loop` 1.0.41) Sơ đồ đơn giản (lưu đồ, cây quyết định, sơ đồ tổ chức, chu trình, làn xử lý, sơ đồ kiến trúc…) nay có thể được dựng lại bằng một hình SVG nằm ngay trong trang, thay cho ô HTML kèm lớp đường nối. Đường gấp khúc, vòng lặp, rẽ nhánh và hợp nhánh vì thế nối đúng vào từng ô, chữ được ngắt dòng gọn trong ô. Hình co giãn theo đúng chỗ của nó trong bản gốc (cả bề ngang trang, trang rộng hay một cột của bố cục 2 cột) và chữ trong sơ đồ không nhỏ hơn cỡ 13. Biểu đồ số liệu, hình kỹ thuật và ảnh chụp vẫn giữ nguyên ảnh gốc, không bị vẽ lại.

## [0.1.8] - 2026-12-17
- (Theo `skill-luka-loop` 1.0.40) Bước chuẩn bị đầu phiên không còn có thể đứng chờ cả phút khi môi trường không cài được PyMuPDF (thường gặp ở Gemini Task bản miễn phí): lần thử cài chỉ chờ mạng tối đa khoảng 10 giây rồi chuyển ngay sang bộ dự phòng, và không gọi mạng thêm để kiểm tra phiên bản `pip`. Môi trường cài được PyMuPDF vẫn cài như trước.

## [0.1.7] - 2026-12-17
- Tên người và địa danh có chữ đa âm (多音字) được phiên đúng âm Hán Việt theo cách đọc trong tên, không theo âm thông dụng nhất của chữ: `重庆` là *Trùng Khánh* (không phải *Trọng Khánh*), họ `曾` là *Tăng*, họ `区` là *Âu*, họ `单` là *Thiện* (trừ tên đã quen gọi khác ở Việt Nam như *Đơn Hùng Tín*); họ cũng không bị đoán theo pinyin đồng âm (`解` là *Giải*, không phải *Tạ*). Khi không chắc âm đúng, bản dịch giữ chữ Hán kèm pinyin ở lần đầu.
- Chỉ dẫn cho tài liệu dài khớp lại với quy trình thật: ghi đúng 10 mục Auto-QA (gồm mục kiểm ngoặc chữ Hán), dẫn đúng bước chốt giao diện chung và dựng bố cục, và ví dụ báo tiến độ dùng khúc 16 trang như thực tế.

## [0.1.6] - 2026-12-16
- (Theo `skill-luka-loop` 1.0.39) Trang bản dịch không còn co lại thành một dải mỏng khi trang gốc để trắng hoặc chỉ có vài dòng (trang mở chương, trang chuyển phần, mục lục ngắn): khi xem trên màn hình, mỗi trang cao tối thiểu `800px` (trang bảng khổ ngang `600px`), nên vẫn nhận ra đó là một trang riêng như trong bản gốc. Trang có nội dung đầy vẫn tự giãn theo chữ như trước, và bản in hay PDF không thay đổi. Trang gốc để trắng được giữ lại kèm một dòng chú thích mờ *(Trang này để trống trong bản gốc.)* thay vì bị bỏ đi. Đối chiếu trên 445 trang bản dịch thật: chỉ 2 trang thưa thay đổi chiều cao, mọi trang khác giữ nguyên.

## [0.1.5] - 2026-12-16
- Câu dịch mẫu trong chỉ dẫn dịch chuẩn hơn, nên bản dịch học theo cũng rõ và đúng hơn: tên phương pháp đặt cụm *dựa trên học sâu* sát chữ *phương pháp* để không bị hiểu lệch; `31个省份` được dịch là *31 đơn vị hành chính cấp tỉnh* (gồm cả thành phố trực thuộc trung ương và khu tự trị) thay vì *31 tỉnh*; kết quả thống kê viết liền *tương quan nghịch có ý nghĩa thống kê* như văn khoa học tiếng Việt.

## [0.1.4] - 2026-12-16
- Y văn cổ: liều thuốc tính bằng `斤`, `两`, `钱`, `分`, `升` (như trong *Thương hàn luận*) được giữ nguyên đơn vị, không bị quy đổi theo cân 500 g ngày nay, vì giá trị các đơn vị này khác nhau theo thời kỳ.
- Đông y: tên vị thuốc giữ đủ chữ bào chế (`炙甘草` là *Chích cam thảo*, `制附子` là *Phụ tử chế*), vì bào chế đổi tác dụng và độc tính; bệnh danh Đông y không bị đồng nhất với bệnh Tây y (`消渴` là *Tiêu khát*, không phải *đái tháo đường*); vị thuốc không chắc tên Hán Việt chuẩn được giữ chữ Hán gốc thay vì đoán.
- Y học hiện đại: đơn vị liều `毫克`, `微克`, `毫升`, `国际单位` được ghi đúng *mg*, *μg*, *mL*, *IU* và đối chiếu với ảnh trang từng con số; tên thuốc không chắc tên chung quốc tế được giữ tên Hán thay vì đoán.

## [0.1.3] - 2026-12-16
- Số tiền, số lượng có `万亿` được quy đổi đúng (`2.3万亿元` là *2.300 tỷ nhân dân tệ*): ví dụ mẫu trong chỉ dẫn dịch trước đây ghi nhầm gấp 10 lần, dễ khiến bản dịch sai theo.
- Các cách nói số lần và mức thay đổi được dịch chính xác: phân biệt *gấp N lần* với *tăng thêm N lần* (`增加到N倍` / `增加了N倍`), `翻两番` là *gấp 4 lần*, *giảm N%* với *giảm còn N%*, `同比` / `环比` là *so với cùng kỳ năm trước* / *so với kỳ liền trước*; `以上`, `以下` được hiểu là tính cả mốc (*từ X trở lên*, *từ X trở xuống*).
- Đơn vị `斤` được ghi là *cân Trung Quốc* (500 g) để không nhầm với cân 1 kg quen dùng ở Việt Nam.

## [0.1.2] - 2026-12-16
- Gọn mã bên trong, không đổi cách dùng (theo `skill-luka-loop` 1.0.37): bước kiểm tra đường dẫn (giữ cho các script chỉ đọc, ghi và dọn tệp bên trong thư mục làm việc, chặn mọi lối tắt symlink/junction trỏ ra ngoài) nay dùng chung một chỗ thay vì chép lại ở nhiều nơi. Tên lệnh, tham số, thông báo lỗi và kết quả dịch giữ nguyên.
- Bộ dự phòng (dùng khi máy chủ không cài được PyMuPDF) được kiểm tra kỹ hơn: hình vẽ, vùng cắt, khung trang, chữ chéo và mọi kiểu ảnh màu được đối chiếu trực tiếp với PyMuPDF, nên tách hình vẫn cho kết quả như nhau dù chạy bằng bộ nào.

## [0.1.1] - 2026-12-16
- Thuật ngữ khoa học hiện đại được dịch theo khái niệm quốc tế thay vì đọc âm Hán Việt từng chữ, nên ra đúng từ người Việt trong ngành vẫn dùng (ví dụ `同行评审` là *phản biện đồng cấp*); thuật ngữ phiên âm và thuật ngữ mang tên người trở về dạng quốc tế (`基因` → *gen*, `傅里叶变换` → *biến đổi Fourier*), tên thuốc theo tên chung quốc tế.
- Câu văn tự nhiên hơn: bỏ các từ chung chung mà tiếng Trung hay thêm vào (`建设`, `工作`, `问题`…), nên không còn kiểu *"thành quả nghiên cứu"*, *"xây dựng tạp chí"*; câu không có chủ ngữ được viết lại cho rõ, chữ *"bị"* chỉ dùng cho việc không mong muốn.
- Quan hệ giữa các vế câu được nói rõ bằng từ nối, nhưng không tự biến điều kiện hay trình tự thành nguyên nhân khi bản gốc không nói vậy.
- Bài báo tạp chí Trung Quốc: các nhãn như `摘要`, `关键词`, `中图分类号`, `基金项目`, `通信作者` có cách dịch thống nhất; tiêu đề, tóm tắt và từ khóa tiếng Anh đi kèm bài được giữ nguyên, không dịch thành bản tóm tắt thứ hai.

## [0.1.0] - 2026-12-16
- Bản đầu tiên của `cn-skill-luka-loop`: dịch PDF **tiếng Trung (giản thể và phồn thể) sang HTML tiếng Việt** giữ bố cục từng trang, kế thừa toàn bộ quy trình, bố cục và kiểm định của `skill-luka-loop` 1.0.36.
- Chỉ dẫn dịch viết lại cho tiếng Trung học thuật: đọc đúng chữ khi lớp chữ của PDF bị lỗi mã (dấu câu, bộ thủ, chữ toàn khổ), đọc trang scan và chữ dọc, phiên tên người và địa danh theo Hán Việt, trả tên nước ngoài về dạng gốc, quy đổi đúng `万`/`亿` và đơn vị đo truyền thống, dùng thuật ngữ Hán Việt chuẩn cho y học cổ truyền.
- Tách hình nhận ra chú thích hình và bảng tiếng Trung (`图1`, `圖 2-3`, `图一`, `表1`, `续表2`…), nên ảnh được ghép đúng chú thích và cắt gọn hơn; đoạn văn tiếng Trung cạnh hình không còn bị cắt lẫn vào ảnh.
- Chia sách tiếng Trung theo chương: nhận ra trang mục lục `目录`/`目錄` (không nhầm với `圖目錄`, `表目錄` hay trang thân bài có số chú thích), chương `第X章`, phần `第X篇/编`, phần đầu sách (`前言`, `序`, `摘要`…) và phần cuối sách (`附录`, `参考文献`, `索引`, `后记`…), đọc được số trang kiểu `第 12 页`, và khớp tiêu đề chữ Hán dù có hay không có khoảng trắng.
- Chia sách **bản scan** (thuần ảnh, như các bộ từ điển, sách cổ chụp lại): thay vì từ chối, công cụ tự chia thành các phần đều nhau, **mỗi phần tối đa 35 trang** (ví dụ 250 trang thành 8 phần 31–32 trang, không để sót một phần cuối chỉ vài trang), vì bản scan không có lớp chữ để dò chương.
- Tên tệp bản dịch và tên các tệp chương khi chia sách **giữ nguyên chữ Hán** (ví dụ `刘柏龄脊柱病学_layout_vi.html`, `01_第一章_绪论.pdf`) thay vì bị rút thành tên chung chung.
- Trang **scan** được chụp lại theo đúng độ phân giải của ảnh gốc (tối đa 2.500 px bề ngang) khi Agent nhìn trang, nên chữ Hán nhỏ, dày nét hay chữ chú chèn dòng ở sách cổ đọc rõ hơn, không phải tự phóng to.
- Bản dịch không còn lọt dấu ngoặc tên sách `《》` (hay `「」`, `『』`) quanh chữ tiếng Việt: bước kiểm tra tự động báo lỗi để tên sách được in nghiêng; ngoặc chỉ được giữ quanh chữ Hán nguyên văn như trong tài liệu tham khảo.
- Không có tính năng dịch chữ trực tiếp trên ảnh: nhãn chữ trên hình được dịch và ghi dưới hình.
