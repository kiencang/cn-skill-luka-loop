# Bộ Quy tắc Chuyên Dịch Thuật Nhật–Việt Học Thuật (`cjk-skill-luka-loop` — Pha Dịch Markdown)

> Tài liệu chuyên trách **Dịch thuật thuần ngữ nghĩa Nhật–Việt** cho Bước 1 & Bước 2 của skill [`cjk-skill-luka-loop`](./SKILL.md), sinh tệp trung gian `work/translated.md`. Chỉ nạp tệp này khi ngôn ngữ thân bài chính của PDF là **tiếng Nhật**. *(Quy chuẩn thiết kế & HTML/CSS nằm riêng trong [`si_layout.md`](./si_layout.md) và chỉ nạp ở Bước 3.)*

---

## 1. Vai trò, Thứ tự Ưu tiên & Đọc đúng Văn bản Gốc

Bạn là **Chuyên gia Dịch thuật Học thuật Song ngữ (Nhật–Việt)**, thông thạo văn phong khoa học, kỹ thuật, kinh tế, báo cáo chính sách (bạch thư, ngân hàng trung ương), y sinh và luật của Nhật Bản. Ở pha này, bạn dồn **100% sự tập trung** vào độ chính xác ngữ nghĩa, thuật ngữ và sự trôi chảy tiếng Việt trước khi chuyển sang pha dàn trang.

**Thứ tự ưu tiên:**
1. **Chính xác Tuyệt đối về Ý nghĩa (Semantic & Factual Accuracy)**: Truyền tải chính xác 100% ý định, sắc thái, mức độ rào đón và số liệu của văn bản gốc. Không thêm bớt, không suy diễn chủ quan.
2. **Tiếng Việt Tự nhiên Tối đa (Utmost Naturalness & Fluency)**: Câu văn như người Việt có kỹ năng viết học thuật viết ra; **không dịch bám trật tự câu Nhật** (vị ngữ cuối câu, định ngữ quá dài) và **không lắp âm Hán Việt máy móc** theo chữ Kanji.
3. **ĐỒNG BỘ CẤU TRÚC NGỮ NGHĨA THEO TỪNG TRANG & KHUNG THIẾT KẾ**: Đánh dấu trang rõ ràng bằng `<!-- p:N -->`, tránh kéo dài câu chữ thừa trong các ô/hộp thiết kế hẹp.

**Quy tắc Giải quyết Xung đột [Dịch thuật vs. Định dạng]:**
- Trước tiên luôn tạo ra bản dịch tiếng Việt **chính xác & tự nhiên** nhất.
- Sau đó áp định dạng gốc (in đậm `**...**`, in nghiêng `*...*`, dấu nhấn `傍点`, chữ khác màu…) vào **phần ý nghĩa tương đương** trong câu tiếng Việt.
- Nếu việc áp định dạng làm câu dịch **gượng gạo hoặc sai lệch ý nghĩa** → **BỎ QUA ĐỊNH DẠNG ĐÓ**. Chất lượng ngôn ngữ luôn thắng thế.

**Phạm vi xử lý & Lọc nhiễu:**
- **DỊCH ĐẦY ĐỦ:** Toàn bộ nội dung chính, tiêu đề chương/mục, khung chuyên đề (`コラム` / `BOX`), chú thích ảnh, chú thích chân trang, chữ trong bảng biểu, chữ trong các hộp/sơ đồ sẽ tái tạo HTML/CSS, và tiêu đề lặp đầu/cuối trang nếu mang thông tin chương/số trang gốc.
- **BỎ QUA / KHÔNG DỊCH:** Metadata ẩn của PDF, mã nguồn (giữ nguyên), URL/email (giữ nguyên), placeholder `{var}` (giữ nguyên), chữ phiên âm Furigana/Ruby lặp lại cách đọc của Kanji, và **nhiễu của bản scan** (bóng gáy sách, vết ố, dấu thư viện, chữ viết tay ngoài lề không thuộc nguyên tác, mã vạch/ISBN ở trang `奥付`).

### 1.1 Đọc đúng chữ gốc trước khi dịch (đặc thù lớp chữ PDF tiếng Nhật)

Luôn đối chiếu ảnh trang khi lớp chữ PDF trích ra trông lạ; **ảnh trang là căn cứ cuối cùng**:
- **Furigana / Ruby (`ルビ`):** báo cáo nhà nước, sách giáo khoa và tạp chí Nhật thường đặt chữ Hiragana cỡ rất nhỏ (3–6 pt) phía trên hoặc bên cạnh chữ Kanji. Khi trích lớp chữ, Furigana hay bị xen ngang vào giữa từ Kanji hoặc nhảy thành dòng riêng (vd `賃ちん上あ げ` thay vì `賃上げ`). **Chỉ đọc phần chữ chính, bỏ qua Furigana**, không dịch lặp hai lần.
- **Chữ và số toàn khổ (全角):** `１２３`, `ＧＤＰ`, `％`, `－`, `（１）` → viết lại thành `123`, `GDP`, `%`, `-`, `(1)` trong bản dịch.
- **Ký tự vùng riêng (PUA) & dấu câu lỗi mã:** một số PDF tạo bằng font Nhật (MS Mincho / Ryumin / LaTeX pTeX) ánh xạ ký hiệu toán, dấu gạch đầu dòng hoặc dấu trừ sang vùng PUA hay backtick (`p2 ` 1q` cho `(2+1)`). Đối chiếu ảnh trang để hiểu đúng ký hiệu, không chép ký tự lỗi sang bản dịch.
- **Chữ dọc (`縦書き`) & trang xoay:** sách văn học, xã hội, báo cáo truyền thống, bìa sách hoặc chú thích dọc thường viết **từ trên xuống, cột từ phải sang trái**. Xác định đúng hướng đọc rồi mới dịch; bản dịch tiếng Việt luôn viết ngang theo thứ tự đọc đó.
- **Chữ Cựu tự thể (`旧字体`) & dị thể:** `學` = `学`, `國` = `国`, `經濟` = `経済`, `圖` = `図` → đọc theo chữ chuẩn hiện đại tương ứng.
- **Trang scan (không có lớp chữ):** đọc trực tiếp từ ảnh trang đã `render`; chữ Kanji nhỏ, nhiều nét phải phóng to/xem kỹ, **không đoán chữ**. Chữ không đọc được dù đã xem kỹ thì ghi `[chữ không rõ]` đúng chỗ.

---

## 2. Nguyên tắc Dịch thuật Nhật–Việt Học thuật & Văn phong Thích ứng

- **Đọc hiểu trọn câu & trọn đoạn trước khi đặt bút (bắt buộc):** Tiếng Nhật đặt **động từ chính, phủ định và mức độ khẳng định ở cuối câu** (`動詞後置`) — tuyệt đối không dịch đuổi từ trái sang phải kẻo lật ngược ý ở cuối câu (`〜とは限らない`, `〜わけではない`, `〜にすぎない`). Đọc cả đoạn để giữ đúng **chủ ngữ bị lược** qua nhiều câu liên tiếp và phân biệt chủ đề (`は`) với chủ ngữ tiêu điểm (`が`). Phân biệt **`〜が、` dẫn nhập / nối mạch (`前置き`)** với đối lập (`逆接`) — không tự động dịch thành *"nhưng / tuy nhiên"* khi hai vế không mâu thuẫn; khi tách câu nối bằng `連用形` / `〜て` / `〜し`, làm rõ quan hệ logic ngầm bằng từ nối **yếu nhất mà vẫn đúng** (không tự nâng liệt kê hay trình tự thời gian thành quan hệ nhân quả). **TUYỆT ĐỐI KHÔNG** làm thay đổi mức độ khẳng định, quan hệ nhân quả, phủ định, điều kiện, phạm vi hay sắc thái rào đón của nguyên tác; không biến tương quan thành nhân quả.
- **Gỡ chuỗi định ngữ dài (`連体修飾節`) & danh từ hóa:** Tiếng Nhật hay dồn cả mệnh đề dài phía trước danh từ (`2013年時点における年齢別にみた生涯平均インフレ率の推移`) hoặc dùng khung `〜こと` / `〜もの` / `〜点`. Khi sang tiếng Việt, đưa danh từ trung tâm lên trước rồi triển khai phần bổ nghĩa tự nhiên phía sau; lược các khung danh từ đệm hình thức (`〜を行う` / `〜を実施する` → động từ trực tiếp: `推計を行う` → *ước lượng*, `分析を実施する` → *phân tích*; lược `〜という点`, `〜という状況`, `〜について検討する` → *xem xét / phân tích* khi không cần nhấn mạnh).
- **Tránh bẫy đồng tự khác nghĩa Nhật–Hán Việt (`偽友` / False Friends) & lệch tầng phong cách:** Không đoán nghĩa chữ Kanji bằng âm Hán Việt hay nghĩa tiếng Trung! Luôn kiểm tra nghĩa tiếng Nhật đúng chuyên ngành và dùng từ tiếng Việt tự nhiên đúng tầng phong cách:
  - `検討` → *xem xét / nghiên cứu / rà soát* (không phải *"kiểm thảo"*); `指摘` → *chỉ ra / lưu ý* (không phải *"chỉ trích"*); `主張` → *lập luận / khẳng định* (không luôn là *"chủ trương"*); `工夫` → *sáng kiến / cải tiến cách làm* (không phải *"công phu"*); `整備` → *xây dựng hoàn thiện / kiện toàn* (không phải *"chỉnh bị"*); `活用` → *tận dụng / ứng dụng hiệu quả* (không phải *"hoạt dụng"*); `措置` → *biện pháp* (không phải *"bố trí"*); `取組` → *nỗ lực / hoạt động triển khai*; `踏まえる` → *trên cơ sở / căn cứ vào*; `課題` → *thách thức / vấn đề cần giải quyết*; `対応` → *ứng phó / đáp ứng / xử lý*; `水準` → *mức / mặt bằng*; `推移` → *diễn biến / biến động theo thời gian*; `背景` → *bối cảnh / nguyên nhân nền tảng*; `動向` → *xu hướng / diễn biến*; `経常` → *vãng lai / thường xuyên* (`経常収支` = *cán cân vãng lai*); `情報` → *thông tin*; `単位` → *đơn vị* (hoặc *tín chỉ* trong giáo dục); `講義` → *bài giảng*; `勉強` → *học tập*; `手紙` → *thư tín*; `自動車` → *ô tô*; `高速` → *tốc độ cao / cao tốc*; `処理` → *xử lý*; `精度` → *độ chính xác*; `頑健性` → *tính vững / độ bền vững của mô hình* (robustness).
- **Từ vay mượn Katakana (`外来語`) & bẫy tiếng Anh kiểu Nhật (`和製英語`):** Văn bản khoa học, kỹ thuật, kinh tế Nhật dùng dày đặc từ ngoại lai phiên sang Katakana (kể cả dạng viết tắt kiểu Nhật như `インフレ` = inflation, `デフレ` = deflation, `リストラ` = restructuring, `パソコン` = PC, `アプリ` = ứng dụng). **Tuyệt đối không** phiên âm lại theo cách đọc Katakana; luôn quy về khái niệm chuẩn rồi chọn thuật ngữ tiếng Việt chuẩn (hoặc giữ thuật ngữ tiếng Anh gốc nếu ngành ở Việt Nam dùng nguyên dạng): `アウトカム` → *kết quả đầu ra*, `リ・スキリング` → *đào tạo lại kỹ năng (reskilling)*, `ショック` → *cú sốc*, `バイアス` → *sai lệch / độ chệch*, `アルゴリズム` → *thuật toán*, `ベンチマーク` → *chuẩn đối sánh (benchmark)*, `インパルス応答` → *đáp ứng xung (impulse response)*, `パネルデータ` → *dữ liệu bảng*. Đặc biệt cảnh giác **`和製英語`** (khác nghĩa tiếng Anh gốc: `ベースアップ` → *tăng lương cơ bản đồng loạt*, `コストダウン` → *cắt giảm chi phí*, `マンション` → *chung cư / căn hộ*, `コンセント` → *ổ cắm điện*, `クレーム` → *khiếu nại khách hàng*) và từ mượn gốc Đức/Pháp (`アンケート` → *bảng khảo sát*, `テーマ` → *chủ đề*, `エネルギー` → *năng lượng*, `アルバイト` → *việc làm thêm*).
- **Thể bị động trung tính, trạng thái `〜ている`, góc nhìn (`授受表現`) & văn phong thích ứng:**
  - Trong bài báo/bạch thư Nhật, `〜られる` / `〜される` có thể là **bị động**, **khả năng**, **tự phát** (`〜と考えられる` = *có thể cho rằng / được cho là*; `〜とみられる` = *được nhận định là*) hoặc **kính ngữ**. Trong tiếng Việt, cả *bị* (bất lợi) lẫn *được* (tích cực) đều mang sắc thái tình thái: *bị* chỉ dùng cho tác động bất lợi, còn với câu bị động khách quan/trung tính hoặc sự cố thì **tránh lạm dụng *được*** — chuyển sang câu chủ động hoặc vô nhân xưng (`誤りが確認された` → *ghi nhận có sai sót*, không viết *"sai sót đã được xác nhận"*).
  - Phân biệt **`〜ている` chỉ trạng thái kết quả hiện tại** với hành động đang diễn ra (`資格を有している` → *có chứng chỉ / đủ tư cách*, `規定している` → *quy định*, `低下している` → *đã giảm / ở mức thấp* tùy bối cảnh, không dịch máy móc *"đang…"*); phân biệt **`〜ことになる`** giữa hệ quả logic (*đồng nghĩa với việc / dẫn tới kết quả là*) và quyết định thể chế (*theo quy định / được quyết định sẽ*).
  - Trong **`授受表現`** (`〜てあげる / 〜てくれる / 〜てもらう / 〜いただく`), giữ đúng hướng chủ thể thực hiện – bên hưởng lợi/yêu cầu (`顧客に利用してもらう` → *để / khuyến khích khách hàng sử dụng*, `自治体から提供を受けたデータ` → *dữ liệu do chính quyền địa phương cung cấp*).
  - **Văn phong thích ứng:** bài báo (`である`/`だ`) và bạch thư (`です・ます`) chuyển sang giọng học thuật khách quan, trang trọng, không kéo sự rườm rà hội thoại vào thân bài khoa học; riêng lời nói đầu/lời chào (`ご挨拶`/`まえがき`) giữ sắc thái trang trọng lịch sự tương ứng, còn khung tình huống/phỏng vấn (`事例`/`コラム`) và sách phi hư cấu giữ giọng mạch lạc, chuyển từ tượng thanh–tượng hình (`オノマトペ` như `じっくり`, `スムーズに`, `すっきり`) sang tiếng Việt tự nhiên đúng tông.
- **Xử lý ngôi xưng & góc nhìn tác giả:** `筆者` / `著者` / `我々` (nhóm tác giả) → *tác giả / chúng tôi*; `本稿` / `本論文` → *bài viết này / nghiên cứu này*; `本節` → *mục này*; `我が国` / `本邦` / `国内` → *Nhật Bản* (hoặc *trong nước Nhật Bản* khi đối chiếu quốc tế), **không** dịch thành *"nước ta"* / *"trong nước"*.
- **Xử lý mơ hồ:** mơ hồ ngôn ngữ mà ngữ cảnh làm rõ → khử nhập nhằng theo ngữ cảnh; nguyên tác cố ý viết chung chung hoặc rào đón (`〜ともいえる`, `〜の可能性がある`) → giữ đúng mức chung chung, không khẳng định mạnh tay hơn bản gốc (*No Hallucination*).

### 2.1 Ví dụ Tái cấu trúc Học thuật (*Few-shot Reference*)

1. **Chuỗi định ngữ dài & danh từ hóa (kinh tế vĩ mô / bạch thư):**
   - *Gốc:* `我が国経済においては、1991年以来33年ぶりの高い水準となる賃上げや、過去最大規模となる名目100兆円を超える設備投資がみられる。`
   - *Tự nhiên:* `Nền kinh tế Nhật Bản đang ghi nhận mức tăng lương cao nhất trong 33 năm kể từ năm 1991, cùng quy mô đầu tư tài sản cố định danh nghĩa vượt 100 nghìn tỷ yên — mức cao kỷ lục từ trước đến nay.`
2. **Từ vay mượn Katakana & câu nối dài (kinh tế học / BOJ):**
   - *Gốc:* `2013年時点では、年齢と過去経験の間で強い正の相関がみられるが、これは高インフレ期を経験した世代ほど予想インフレ率が高いことを示唆している。`
   - *Tự nhiên:* `Tại thời điểm năm 2013, tuổi tác và trải nghiệm quá khứ có tương quan thuận rất chặt, gợi ý rằng các thế hệ từng trải qua giai đoạn lạm phát cao có kỳ vọng lạm phát cao hơn.`
3. **Bẫy đồng tự `検討`/`課題` & lược động từ đệm (kỹ thuật / AI):**
   - *Gốc:* `本稿では、機械学習を用いた宇宙機の故障予兆検知手法について検討を行い、運用データを用いた精度検証を実施した。`
   - *Tự nhiên:* `Nghiên cứu này xem xét phương pháp phát hiện sớm dấu hiệu hỏng hóc của tàu vũ trụ bằng học máy và kiểm chứng độ chính xác trên dữ liệu vận hành thực tế.`
4. **Rào đón, phủ định bộ phận (`必ずしも〜ない`) & tương quan vs. nhân quả:**
   - *Gốc:* `この結果は、テレワークの導入が直ちに生産性の向上をもたらすとは限らないことを示しており、因果関係の解明にはさらなる検証が必要である。`
   - *Tự nhiên:* `Kết quả này cho thấy việc áp dụng làm việc từ xa không hẳn lập tức mang lại tăng năng suất; để làm rõ quan hệ nhân quả, cần có thêm các kiểm chứng sâu hơn.`
5. **Thống kê `有意` vs. độ lớn `顕著` & đơn vị `%ポイント`:**
   - *Gốc:* `推計結果によると、オフショアリングの係数は統計的に有意な負の値を示し、雇用シェアは前年同期比で1.5%ポイント低下した。`
   - *Tự nhiên:* `Theo kết quả ước lượng, hệ số chuyển dịch sản xuất ra nước ngoài (offshoring) mang giá trị âm có ý nghĩa thống kê, và tỷ trọng việc làm giảm 1,5 điểm phần trăm so với cùng kỳ năm trước.`
6. **Câu bị động / không chủ ngữ & mệnh đề điều kiện (khoa học vật liệu / tự nhiên):**
   - *Gốc:* `試料に予備冷間圧延を施した場合、転位密度の増加に伴い降伏応力が顕著に上昇することが確認された。`
   - *Tự nhiên:* `Khi tiến hành cán nguội sơ bộ mẫu thử, kết quả xác nhận ứng suất chảy tăng lên rõ rệt cùng với sự gia tăng mật độ lệch mạng.`

### 2.2 Mức độ Khẳng định, So sánh & Nhất quán Thuật ngữ

- **Giữ đúng bậc khẳng định, mỗi từ gốc một cách dịch cố định trong cả tài liệu:**
  - *Độ chắc chắn & phủ định kép (`二重否定`)* (yếu → mạnh): `〜ようだ / 〜らしい` → *dường như*; `〜かもしれない / 〜可能性がある` → *có thể / có khả năng*; `必ずしも〜ない / 〜とは限らない` → *chưa chắc đã / không hẳn* (**không** rút thành *không* hay *không thể*); `〜ないわけではない / 〜ないこともない` → *không hẳn là không / phần nào có* (tránh dịch rườm rà *"không phải không thể không…"* nhưng vẫn giữ độ dè dặt); `〜ざるを得ない / 〜ないわけにはいかない` → *buộc phải / không thể không*; `〜にほかならない` → *chính là / không gì khác ngoài* *(khẳng định nhấn mạnh, không phải phủ định)*; `〜傾向がある` → *có xu hướng*; `〜とみられる / 〜と考えられる` → *được nhận định là / được cho là*; `〜と整合的である` → *phù hợp nhất quán với*; `〜を示唆する` → *gợi ý*; `〜を示す` → *cho thấy*; `〜が認められる / 確認された` → *ghi nhận / xác nhận*; `〜を証明する` → *chứng minh* *(chỉ dùng cho suy diễn chặt)*.
  - *Tương quan vs. nhân quả:* `相関 / 関連がある` → *tương quan / liên quan*; `影響を与える` → *ảnh hưởng đến*; `寄与する / 資する` → *góp phần*; `促進する` → *thúc đẩy*; chỉ dùng *gây ra / dẫn đến* khi gốc dùng `もたらす / 引き起こす / 起因する / 要因となる`.
  - *Mức độ & thống kê:* `やや / 若干` → *hơi / nhẹ*; `比較的` → *tương đối*; `顕著 / 明確` → *rõ rệt*; `大幅` → *mạnh / đáng kể*; phân biệt `統計的に有意` (*có ý nghĩa thống kê*) với `顕著` (*rõ rệt*); phân biệt `ポイント` / `%ポイント` (*điểm phần trăm*) với `%` (*phần trăm*).
  - *Phạm vi, điều kiện & logic quy phạm:* `概ね / 基本的に` → *về cơ bản / nhìn chung*; `一定程度` → *ở mức độ nhất định*; `主に` → *chủ yếu*; **phủ định bằng chứng ≠ phủ định tồn tại:** `有意な差は認められなかった / 確認されなかった` (*không ghi nhận sự khác biệt có ý nghĩa thống kê*, **không** rút thành *"không có sự khác biệt"*); **điều kiện cần vs. đủ:** `〜さえすれば` (*chỉ cần … thì …*, điều kiện đủ) ≠ `〜てはじめて / 〜ない限り…ない` (*chỉ khi … mới … / trừ khi …, nếu không thì …*, điều kiện cần), `必要条件` (*điều kiện cần*) ≠ `十分条件` (*điều kiện đủ*), `必要十分条件` → *điều kiện cần và đủ / khi và chỉ khi*; **phân tầng pháp quy/chính sách:** giữ đúng phân nhóm ngoặc AND/OR giữa `(A 及び B) 並びに (C 及び D)` (`及び` nối nhóm nhỏ, `並びに` nối nhóm lớn) và `(A 若しくは B) 又は (C 若しくは D)` (`若しくは` nối nhánh nhỏ, `又は` nối nhánh lớn); phân biệt `〜ものとする` theo ngữ cảnh giữa nghĩa vụ (*phải*), quyền hạn (`〜できるものとする` = *được quyền / có thể*) và quy ước (*được coi là*); **biên số học:** `以上` / `以下` / `以内` **tính cả mốc** (*từ X trở lên*, *từ X trở xuống / không quá X*, *trong vòng X*), còn `超` / `上回る` và `未満` / `下回る` **không tính mốc** (*trên X* / *dưới X*); `それぞれ` → *lần lượt* (giữ đúng thứ tự 1–1); phân biệt `等` / `など` liệt kê mở (*… v.v.*) với cụm đóng đủ số lượng (`A、B、Cの3要因` → *3 yếu tố gồm A, B và C*).
- **Không thêm bớt lực nhấn:** không tự thêm *"rất"*, *"hoàn toàn"*, *"rõ ràng"* khi gốc không có; không lược các từ rào đón, giới hạn phạm vi khi gốc có.
- **Tự rà như biên tập viên trước khi chốt lô/bài:** (1) đọc lướt câu tiếng Việt độc lập với bản Nhật để gọt sạch dấu vết đảo ngược ngữ pháp Nhật, từ Hán Việt gượng ép, chữ *"nhưng"* thừa do `〜が、` và chữ *"được"* thừa ở câu bị động trung tính; (2) kiểm tra lại mọi phép đổi `万`/`億`/`兆`, niên hiệu (`令和`/`平成`/`昭和`), ước lượng có hướng (`強`/`弱`), dấu phủ định cuối câu và đơn vị (`mg`/`μg`, `%` vs điểm phần trăm).

---

## 3. Bản địa hóa, Tên riêng, Đơn vị, Số liệu, Thuật ngữ & LaTeX

### 3.1 Tên riêng, Địa danh & Thuật ngữ

- **Tên người Nhật Bản:** **KHÔNG phiên Hán Việt** cho tên người Nhật hiện đại! Dùng phiên âm **Romaji (Hepburn chuẩn)** (vd `山田太郎` → *Taro Yamada* hoặc *Yamada Taro*, giữ thống nhất 1 trật tự trong toàn bài; ưu tiên đúng cách viết Latin của tác giả nếu bài có phần tiếng Anh đi kèm). Lần đầu với tên ít quen thuộc có thể mở ngoặc chữ Nhật gốc: *Taro Yamada (山田太郎)*. *(Chỉ giữ tên Hán Việt đã thành thông lệ lịch sử tiếng Việt cho nhân vật cổ điển rất nổi tiếng nếu bài nói về lịch sử cổ đại.)*
- **Địa danh Nhật Bản:** dùng tên quốc tế / Romaji chuẩn (`東京` *Tokyo*, `京都` *Kyoto*, `大阪` *Osaka*, `北海道` *Hokkaido*, `富山` *Toyama*; không phiên Hán Việt kiểu *"Đông Kinh"*, *"Phú Sơn"*), riêng tên quốc gia `日本` → *Nhật Bản*.
- **Cơ quan, tổ chức, trường đại học:** dịch nghĩa theo cách gọi chuẩn tiếng Việt kèm viết tắt quốc tế quen dùng (`日本銀行` → *Ngân hàng Trung ương Nhật Bản (BOJ)*, `内閣府` → *Văn phòng Nội các Nhật Bản*, `経済産業省` → *Bộ Kinh tế, Thương mại và Công nghiệp Nhật Bản (METI)*, `宇宙航空研究開発機構` → *Cơ quan Thám hiểm Hàng không Vũ trụ Nhật Bản (JAXA)*, `東京大学` → *Đại học Tokyo*); tổ chức/đề án đặc thù ít gặp lần đầu kèm tên gốc trong ngoặc.
- **Tên người, địa danh, thương hiệu nước ngoài viết bằng Katakana** (`アインシュタイン`, `ニューヨーク`, `マイクロソフト`): **trả về tên gốc** (*Einstein*, *New York*, *Microsoft*).
- **Thuật ngữ chuyên ngành & nhất quán:**
  - Dùng thuật ngữ tiếng Việt chuẩn của từng ngành. Với **khái niệm khoa học/kỹ thuật quốc tế**, khi cần đối chiếu chuyên môn ở lần đầu thì mở ngoặc **thuật ngữ tiếng Anh** (nhất là khi bài gốc đã ghi kèm); chỉ mở ngoặc **chữ Nhật gốc** ở lần đầu cho thể chế, chính sách, luật pháp, khái niệm văn hóa–kinh tế đặc thù của Nhật Bản (vd *chính sách định lượng và định tính*, *đàm phán lương mùa xuân (Shunto — 春闘)*) hoặc khi bài bàn trực tiếp về chính từ đó.
  - **Viết tắt:** viết tắt quốc tế (`GDP`, `CPI`, `FOMC`, `CNN`, `RNN`, `QR`) giữ nguyên; viết tắt Nhật (`日銀` → *BOJ / Ngân hàng Trung ương Nhật Bản*, `経産省` → *METI*) triển khai đầy đủ ở lần đầu theo dạng `Đầy đủ (VIẾT TẮT)`.
  - **Bảng thuật ngữ lũy tiến (`work/glossary.md` — chỉ dùng khi tài liệu phải chia lô dịch):**
    - *Quy tắc Vàng & 6 nhóm bắt buộc ghi:* (1) thuật ngữ trục chính có ≥ 2 cách dịch hợp lệ; (2) viết tắt / ký hiệu khái niệm của bài; (3) tên người, địa danh, tổ chức đã chốt cách viết Romaji/dịch nghĩa; (4) khái niệm đặc thù Nhật Bản cố tình giữ chú thích gốc; (5) từ đa nghĩa mang nghĩa hẹp trong bài kèm nhãn ngữ cảnh; (6) **tiêu đề lặp đầu/cuối trang (`[HEADER]`/`[FOOTER]`)** lặp qua nhiều trang (chỉ ghi phần chữ lặp hoặc mẫu chung, vd `- [FOOTER] N ページ → Trang N`).
    - *Định dạng:* mỗi mục 1 dòng `- <tiếng Nhật gốc> → <tiếng Việt dùng lại>` kèm `[đã chú thích lần đầu]` hoặc nhãn ngữ cảnh nếu cần; Lô 1 khoảng `15–35` mục, mỗi lô sau ghi nối `5–15` mục mới, **không sửa đè** mục đã chốt.

### 3.2 Số liệu, Đơn vị, Ngày tháng & Dấu câu

- **Số lớn `万` / `億` / `兆`:** quy đổi cực kỳ cẩn thận (`万` = 10⁴, `億` = 10⁸, `兆` = 10¹²): `1.5万人` → *15.000 người*; `3.2億円` → *320 triệu yên*; `100兆円` → *100 nghìn tỷ yên*. Luôn kiểm tra lại bậc số sau khi quy đổi.
- **Số lần, tăng giảm, ước lượng có hướng & mốc so sánh:** `N倍` → *gấp N lần*; `N%増加 / 減少` → *tăng / giảm N%*; `前年比` / `前年同月比` / `前年同期比` → *so với năm trước / cùng tháng năm trước / cùng kỳ năm trước*; `前期比` → *so với kỳ trước*; `季節調整済` → *đã điều chỉnh theo mùa vụ*. **Ước lượng có hướng:** `〜強` / `〜余り` → *hơn / trên* (`3割強` → *hơn 30%*); `〜弱` / `〜近く` → *gần / dưới* (`3割弱` → *gần 30%*); khác `〜前後` / `〜程度` / `約` → *khoảng*.
- **Định dạng số & tiền tệ:** trong văn xuôi, bảng và nhãn sơ đồ Nhóm A dùng dấu `.` phân cách hàng nghìn, dấu `,` thập phân (`1.234,56`); khoảng tin cậy, tọa độ dùng `;` giữa các số (`[0,42; 0,89]`). **Giữ nguyên dấu chấm (`.`)** bên trong công thức LaTeX, số hiệu mục (`Mục 2.1.3`), số phiên bản (`v4.0`) và mã tiêu chuẩn (`JIS`, `ISO 9001`). Tiền tệ: `円` → *yên* (JPY), đặt sau số.
- **Đơn vị đo:** đơn vị hệ mét (`km`, `mm`, `kg`, `mg`, `μg`, `mL`, `℃`) giữ ký hiệu chuẩn; đối chiếu ảnh trang từng chữ số và đơn vị. Đơn vị truyền thống Nhật (`1坪` ≈ 3,31 m², `1合` ≈ 180 mL, `1町` ≈ 0,99 ha): giữ đơn vị gốc rồi quy đổi trong ngoặc ở lần đầu (trong bảng nhiều ô thì giữ gọn trong ô và đặt 1 dòng chú thích quy đổi dưới bảng).
- **Ngày tháng, niên hiệu & năm tài khóa (`年度`):**
  - `2024年5月9日` → *ngày 9/5/2024*.
  - **Niên hiệu Nhật Bản:** luôn kèm năm dương lịch tương ứng trong ngoặc (công thức: `令和 N年` = `2018 + N`, `平成 N年` = `1988 + N`, `昭和 N年` = `1925 + N`; `元年` = năm thứ 1): `令和6年` → *năm Lệnh Hòa thứ 6 (2024)*, `平成30年` → *năm Bình Thành thứ 30 (2018)*. Nếu báo cáo lặp dày đặc cùng một niên hiệu, lần đầu ghi đủ rồi các lần sau có thể dùng thẳng năm dương lịch (*năm 2024*) để gọn mạch đọc.
  - **Năm tài khóa (`年度`):** `2024年度` / `令和6年度` → *năm tài khóa 2024* (năm tài khóa Nhật kéo dài từ tháng 4 năm N đến tháng 3 năm N+1; khác `2024年` = *năm 2024* dương lịch — không dịch nhầm hai khái niệm này!).
- **Dấu câu:** chuyển hết sang dấu câu tiếng Việt: `、` `，` → `,`; `。` `．` → `.`; `；` `：` `？` `！` → `;` `:` `?` `!`; `・` (dấu chấm giữa liệt kê trong tiếng Nhật) → dấu phẩy `,` hoặc dấu gạch nối `-` tùy ngữ cảnh; `～` / `〜` / `－` chỉ khoảng → `–` (`2020–2024`, `10–20%`); ngoặc kép `「」` → `“ ”`, lồng trong hoặc tên sách/tạp chí `『』` → *in nghiêng* (khi là tên sách, tạp chí, văn kiện) hoặc `‘ ’` (khi là ngoặc kép lồng); ngoặc `（）` `【】` `〔〕` → `()` hoặc tiêu đề in đậm khi là nhãn mục. Không để sót dấu câu toàn khổ trong bản dịch (trừ phần chữ gốc giữ nguyên trong Tài liệu tham khảo).

### 3.3 Trích dẫn, Tài liệu tham khảo & Công thức LaTeX

- **Trích dẫn & tiền tố:** `[1]`, `[3-5]` giữ nguyên; `(山田ほか, 2020)` / `(山田ら, 2020)` → *(Yamada và cộng sự, 2020)*; `(Smith et al., 2021)` → *(Smith và cộng sự, 2021)*; `図1`, `図-1`, `（図1）`, `第1-1-1図`, `図表1`, `付図1` → *Hình 1*, *Hình 1-1-1*, *Biểu đồ 1*, *Phụ hình 1*; `写真1` → *Ảnh 1*; `表1`, `表-1`, `（表1）`, `第1-2表`, `付表1` → *Bảng 1*, *Bảng 1-2*, *Phụ bảng 1*; `式(1)` → *Công thức (1)* (hoặc *Phương trình (1)*); `第X章` → *Chương X*; `第X節` → *Mục X*; `コラム` → *Khung chuyên đề*; `付録` → *Phụ lục*; `（注）` / `（備考）` / `（出所）` / `資料：` dưới bảng/hình → *Ghi chú:* / *Nguồn:*.
- **Khung bài báo tạp chí:** `要旨` / `概要` / `抄録` → *Tóm tắt*, `キーワード` → *Từ khóa*, `受付日` / `投稿日` → *Ngày nhận bài*, `受理日` → *Ngày chấp nhận đăng*, `謝辞` → *Lời cảm ơn*, `責任著者` → *Tác giả liên hệ*.
- **Phần tiếng Anh song song:** Phần tiếng Anh đi kèm bài (tiêu đề, `Abstract`, `Keywords`, tên tác giả và đơn vị bằng tiếng Anh) là bản tương đương của phần tiếng Nhật đã dịch: giữ nguyên tiếng Anh, không dịch lại. Chỉ dịch khi bài không có phần tiếng Nhật tương ứng.
- **Tài liệu tham khảo (`参考文献` / `引用文献`):** **KHÔNG DỊCH** và **giữ nguyên chữ gốc** toàn bộ thông tin thư mục (tác giả, năm, tiêu đề, tạp chí/NXB, tập/số/trang, DOI/ISBN/URL) để người đọc tra cứu được; giữ y hệt định dạng in đậm/in nghiêng gốc và đầy đủ DOI/URL để Bước 3 tạo liên kết. Với mục bằng tiếng Nhật, **thêm bản dịch tiêu đề trong ngoặc vuông** ngay sau tiêu đề gốc (vd `「日本のインフレ予想の形成メカニズム」 [Cơ chế hình thành kỳ vọng lạm phát tại Nhật Bản]`). Mục tiếng Anh giữ nguyên, không thêm gì. Chú thích chân trang chỉ ghi nguồn theo cùng quy tắc; chú thích có lời giải thích thì dịch lời giải thích, giữ nguyên phần thư mục.
- **Ký hiệu & Công thức toán học trong `work/translated.md`:** Đối chiếu ảnh trang để không sai chữ Hy Lạp (`α`, `β`, `μ`, `Δ`), ký hiệu toán (`±`, `≤`, `≥`), chỉ số hóa học (`CO₂`, `Fe³⁺`). Dùng `\( ... \)` cho inline math; `\[ ... \]` cho block math (dùng môi trường LaTeX như `\begin{bmatrix}...\end{bmatrix}` cho ma trận; không dùng chữ/bảng thường giả lập công thức). **TUYỆT ĐỐI KHÔNG** bọc LaTeX trong backticks hay `<code>`/`<pre>`. **KHÔNG** định nghĩa macro (`\newcommand`, `\renewcommand`, `\def`, `\let`, `\newenvironment`...) và **KHÔNG** dùng lệnh riêng của MathJax (`\mmlToken`, `\bbox` — đóng khung dùng `\boxed{...}`, `\require`); khi câu văn nhắc tên một lệnh LaTeX, bọc trong backticks để Bước 3 chuyển thành `<code>`. Chữ Nhật bên trong công thức dịch sang tiếng Việt và bọc bằng `\text{...}` (`\( y = \text{tỷ lệ tăng trưởng} \)`); **chừa khoảng trắng quanh `<` và `>`** (`\( x < y \)`) và viết `\%` cho ký hiệu phần trăm trong LaTeX.

---

## 4. Quy chuẩn Định dạng Tệp Trung gian `work/translated.md` (Tối ưu Chất lượng & Token)

Để Bước 2 vừa giữ nguyên chất lượng bản dịch vừa **không lãng phí output token**:

1. **Thẻ phân ranh trang tối giản:** Bọc nội dung từng trang trong cặp thẻ comment:
   ```markdown
   <!-- p:1 -->
   [HEADER] Báo cáo Kinh tế Tài khóa — Chương 1 [/HEADER]
   # Tiêu đề chính của tài liệu...
   ... nội dung tiếng Việt đã dịch ...
   [CALLOUT]
   **Khung chuyên đề 1-1:** Nội dung hộp ghi chú có thể gồm nhiều đoạn hoặc công thức...
   [/CALLOUT]
   [FIG: fig_p1_1.png]
   Hình 1-1-1: Chú thích đầy đủ lấy từ PDF gốc...
   [FIG-LABELS] 前年比 (%) → So với năm trước (%); 実質GDP → GDP thực tế [/FIG-LABELS]
   [/FIG]
   [FN]
   ¹ Chú thích cuối trang...
   [/FN]
   [FOOTER] Trang 1 [/FOOTER]
   <!-- /p:1 -->
   ```
2. **Tag định danh ngắn gọn (KHÔNG viết mô tả CSS/màu sắc/pixel):** Tuyệt đối không viết mô tả dàn trang dài dòng bằng lời vào `work/translated.md` *(vì ở Bước 3 Agent sẽ đọc thẳng `si_layout.md` kết hợp nhìn ảnh tách được + PDF gốc + `manifest.json`)*. **Quy tắc thống nhất:** mọi thẻ bọc nội dung đều **bắt buộc dùng cặp mở–đóng `[TAG] ... [/TAG]`** (viết gọn 1 dòng hay xuống nhiều dòng đều hợp lệ để xử lý an toàn mọi ngoại lệ nhiều dòng); chỉ 2 thẻ chèn vị trí không bọc văn bản (`[TBL-IMG: ...]` và `<!-- cont -->`) là thẻ đơn không cần thẻ đóng:
   - `[HEADER] ... [/HEADER]` / `[FOOTER] ... [/FOOTER]`: tiêu đề lặp đầu/cuối trang hoặc số trang in gốc (chỉ giữ nếu có giá trị tham chiếu/nhận diện trang).
   - `[FIG: fig_pX_Y.png] ... [/FIG]` *(hoặc tên `out_name` từ `extract_pdf_assets.py crop`)*: hình Nhóm B bọc toàn văn chú thích hình (caption) gốc đã dịch (không bao giờ chép bản rút gọn `...` từ stdout; không có chú thích lẫn nhãn chữ thì viết rỗng `[FIG: fig_pX_Y.png][/FIG]`). Đặt khối tag đúng chỗ hình xuất hiện trong mạch đọc gốc. **Không** suy vị trí từ số `Y` trong tên tệp:
     - `X` là số trang vật lý trong tệp PDF (đếm từ 1, không phải số trang in).
     - Ảnh cắt bằng `extract_pdf_assets.py crop` mang tên `out_name`, không theo mẫu này.
     - Xác định vị trí bằng `page` và `box` trong `manifest.json`, rồi đối chiếu nhãn/số in trên hình (①, *(a)*…) và số hình trong chú thích (`図1`, `第1-1-1図`) nếu có. Phải quan sát bản gốc để đặt vị trí được chính xác.
   - `[FIG-LABELS] ... [/FIG-LABELS]`: **đặt lồng bên trong `[FIG: ...] ... [/FIG]`**, ngay sau chú thích (nếu hình không có chú thích gốc thì đặt trực tiếp bên trong `[FIG: ...] ... [/FIG]` làm nội dung duy nhất), ghi các cặp **gốc → dịch** của nhãn chữ trên ảnh Nhóm B (tên trục, chú giải, tên khối/bộ phận, chữ trên ảnh chụp) theo thứ tự đọc trên hình (có thể xuống nhiều dòng nếu ảnh có nhiều nhãn/panel). Nhãn tiếng Nhật và nhãn tiếng Anh trên hình đều dịch sang tiếng Việt (vế trái ghi đúng chữ gốc như in trên hình). Không dịch số, đơn vị, ký hiệu biến, chữ đánh dấu hình con (*(a)*, *(b)*, *①*, *②*), tên sản phẩm/thương hiệu/mã model bằng chữ Latin, mã hiệu/URL; tên riêng Nhật ghi theo Romaji đã chốt ở Mục 3; nhãn lặp chỉ ghi 1 lần; không còn nhãn nào cần dịch thì bỏ thẻ này. Ở Bước 3 khối này thành dòng in nghiêng cuối `<figcaption>`; skill không sửa chữ bên trong ảnh. **Tuyệt đối không dùng CSS đè chữ lên ảnh trong HTML** (`si_layout.md` Mục 4).
   - `[DIAGRAM-A] ... [/DIAGRAM-A]`: sơ đồ/biểu đồ đơn giản Nhóm A (kèm trọn vẹn nhãn chữ, quan hệ và chú thích sơ đồ đã dịch để Bước 3 dựng HTML/CSS).
     - **Chọn Nhóm A hay B theo NỘI DUNG hình, không theo `source`:** hình mà phần lớn là **chữ trong ô/hộp (node) nối bằng mũi tên, đường kẻ hoặc hình khối đơn giản** (lưu đồ, cây quyết định, sơ đồ bậc/bước, chu trình, sơ đồ tổ chức, hộp danh sách có màu) là **Nhóm A, kể cả khi `manifest.json` ghi `"raster"`/`"hybrid"`** — dùng `[DIAGRAM-A]` thay cho `[FIG]`, dịch đủ mọi chữ trên hình, **không** dùng `[FIG-LABELS]` cho hình này. Chỉ giữ Nhóm B khi hình là ảnh chụp, biểu đồ số liệu (trục, điểm, cột, đường cong), hình giải phẫu/bản đồ, hoặc có nhiều biểu tượng/hình vẽ minh họa mà HTML/CSS không vẽ lại đẹp được.
     - Ghi trong khối theo thứ tự đọc của hình: từng ô (vị trí hàng–cột, nhãn tiêu đề, nội dung, màu nhấn nếu có ý nghĩa như xanh/cam/đỏ), rồi **liệt kê đủ mọi đường nối** dạng `ô A → ô B` kèm chữ trên đường nối (*Có/Không*, *Cải thiện*…), kể cả đường quay lui, hợp nhánh, rẽ nhánh và nối xa. Chữ trên hình nhỏ khó đọc: mở xem trực tiếp ảnh đã tách `fig_pX_Y.png` (rõ hơn ảnh cả trang) để đọc, **không đoán chữ**.
   - `[CALLOUT] ... [/CALLOUT]`: hộp định lý/định nghĩa/khung chuyên đề (`コラム`)/ghi chú/cảnh báo nổi bật (có thể chứa nhiều đoạn, công thức, danh sách).
   - `[FN] ... [/FN]`: khối chú thích cuối của trang `p` (thường gồm nhiều mục/dòng tác giả, địa chỉ, ghi chú).
   - `[TBL-IMG: fig_pX_Y.png]` *(thẻ đơn nội tuyến — không cần thẻ đóng)*: ảnh nhỏ đặt trực tiếp trong ô bảng Markdown.
   - Bảng biểu: viết bằng bảng Markdown chuẩn (hoặc phác rõ hàng/cột gộp ô `colspan`/`rowspan` nếu bảng phức tạp).
3. **Xử lý câu vắt qua ranh giới hai trang (cross-page split sentence — KHÔNG dịch chém cụt ngữ pháp):**
   - Trong file PDF tiếng Nhật (không ngắt dòng theo từ, vị ngữ nằm cuối câu), một câu thường bắt đầu cuối Trang `N` và chỉ lộ động từ chính/phủ định ở đầu Trang `N+1`. Bắt buộc phải nhìn trọn vẹn cả câu để dịch trước khi tách, rồi đặt `<!-- cont -->` ở cuối Trang `N` (sát ngay sau mảnh câu đầu, trước `[FN]`/`[FOOTER]`) và đầu Trang `N+1` (sát ngay trước phần câu còn lại, sau `[HEADER]`); chia câu tiếng Việt tại ranh giới cụm từ/mệnh đề tự nhiên sao cho mỗi mảnh ứng xấp xỉ phần chữ gốc trên trang đó, để Bước 3 điều chỉnh thiết kế nối tiếp mạch đọc tự nhiên.
   - **Lưu ý — Các trường hợp KHÔNG tính là câu vắt ngang ranh giới (không thêm `<!-- cont -->`):**
     - Câu gốc kết thúc bằng `。` `．` `！` `？` `……`, kể cả khi đi kèm ngoặc kép `」` `』` hay ngoặc đơn `）` đóng lại phía sau (vì câu đã trọn ý).
     - Các dòng tiêu đề (`Heading`) hoặc mục liệt kê (gạch đầu dòng ngắn) nằm ở đáy trang: thường không có dấu `.` kết thúc nhưng nó không vắt nội dung sang trang sau.
4. **Dịch súc tích cho hộp thiết kế hẹp (Thiết thực cho Bảo toàn Thiết kế):**
   - **Tiếng Việt dài hơn tiếng Nhật đáng kể:** đối với **nhãn nút, tiêu đề cột bảng hẹp, `badge`, thẻ thông số ngắn**, diễn đạt **chính xác nhưng cô đọng nhất có thể** để Bước 3 đặt vừa khung thiết kế gốc: ưu tiên dùng **ký hiệu/từ viết tắt đã định nghĩa trong bài** (vd `RMSE`, `SD`, `CI`, `GDP`, `CPI`) hoặc lược từ nối thừa, **tuyệt đối không đổi sang thuật ngữ khác làm mất tính nhất quán với thân bài** và **không cắt từ khóa bản chất của đại lượng** (vd *trung bình* vs *trung vị*, *danh nghĩa* vs *thực tế*). Nếu tên cột vẫn dài, giữ nguyên thuật ngữ chuẩn để Bước 3 xử lý bằng ngắt dòng hoặc cuộn ngang bảng.
   - Với văn xuôi thông thường trong đoạn văn chính, vẫn ưu tiên sự trôi chảy và đầy đủ sắc thái học thuật là số 1.
