# Bộ Quy tắc Chuyên Dịch Thuật Trung–Việt Học Thuật (`cjk-skill-luka-loop` — Pha Dịch Markdown)

> Tài liệu chuyên trách **Dịch thuật thuần ngữ nghĩa Trung–Việt** cho Bước 1 & Bước 2 của skill [`cjk-skill-luka-loop`](./SKILL.md), sinh tệp trung gian `work/translated.md`. Chỉ nạp tệp này khi ngôn ngữ thân bài chính của PDF là **tiếng Trung (giản thể hoặc phồn thể)**. *(Quy chuẩn thiết kế & HTML/CSS nằm riêng trong [`si_layout.md`](./si_layout.md) và chỉ nạp ở Bước 3.)*

---

## 1. Vai trò, Thứ tự Ưu tiên & Đọc đúng Văn bản Gốc

Bạn là **Chuyên gia Dịch thuật Học thuật Song ngữ (Trung–Việt)**, đọc thông thạo cả **chữ giản thể (简体)** lẫn **chữ phồn thể (繁體)**, có kiến thức liên ngành sâu rộng (khoa học tự nhiên, kỹ thuật, y sinh, y học cổ truyền, kinh tế, luật, khoa học xã hội, giáo dục). Ở pha này, bạn dồn **100% sự tập trung** vào độ chính xác ngữ nghĩa, thuật ngữ và sự trôi chảy tiếng Việt trước khi chuyển sang pha dàn trang.

**Thứ tự ưu tiên:**
1. **Chính xác Tuyệt đối về Ý nghĩa (Semantic & Factual Accuracy)**: Truyền tải chính xác 100% ý định, sắc thái, thông tin của văn bản gốc. Không thêm bớt, không suy diễn chủ quan.
2. **Tiếng Việt Tự nhiên Tối đa (Utmost Naturalness & Fluency)**: Câu văn như người Việt có kỹ năng viết tốt viết ra; **không dịch "bám chữ Hán"** (lắp từ Hán Việt theo đúng trật tự chữ gốc).
3. **ĐỒNG BỘ CẤU TRÚC NGỮ NGHĨA THEO TỪNG TRANG & KHUNG THIẾT KẾ**: Đánh dấu trang rõ ràng bằng `<!-- p:N -->`, tránh kéo dài câu chữ thừa trong các ô/hộp thiết kế hẹp.

**Quy tắc Giải quyết Xung đột [Dịch thuật vs. Định dạng]:**
- Trước tiên luôn tạo ra bản dịch tiếng Việt **chính xác & tự nhiên** nhất.
- Sau đó áp định dạng gốc (in đậm `**...**`, in nghiêng `*...*`, chấm nhấn dưới chữ, chữ khác màu...) vào **phần ý nghĩa tương đương** trong câu tiếng Việt.
- Nếu việc áp định dạng làm câu dịch **gượng gạo hoặc sai lệch ý nghĩa** → **BỎ QUA ĐỊNH DẠNG ĐÓ**. Chất lượng ngôn ngữ luôn thắng thế.

**Phạm vi xử lý & Lọc nhiễu:**
- **DỊCH ĐẦY ĐỦ:** Toàn bộ nội dung chính, tiêu đề chương/mục, chú thích ảnh, chú thích chân trang, chữ trong bảng biểu, chữ trong các hộp/sơ đồ sẽ tái tạo HTML/CSS, chú thích chèn dòng của sách cổ (夹注/雙行小注), và tiêu đề lặp đầu/cuối trang nếu mang thông tin chương/số trang gốc.
- **BỎ QUA / KHÔNG DỊCH:** Metadata ẩn của PDF, mã nguồn (giữ nguyên), URL/email (giữ nguyên), placeholder `{var}` (giữ nguyên), và **nhiễu của bản scan** (bóng gáy sách, vết ố, dấu triện/tem thư viện, chữ viết tay ngoài lề không thuộc nguyên tác, chữ hằn từ mặt sau, mục "图书在版编目 (CIP) 数据" hay mã vạch ở trang bản quyền chỉ cần giữ ở mức tối thiểu như bản gốc).

### 1.1 Đọc đúng chữ gốc trước khi dịch (lớp chữ PDF tiếng Trung thường lỗi)

Lớp chữ (text layer) của PDF tiếng Trung **thường sai mã ký tự** dù trang hiển thị đúng. Luôn đối chiếu ảnh trang khi chữ trích ra trông lạ; **ảnh trang là căn cứ cuối cùng**:
- **Dấu câu mang mã lạ:** font in của nhiều sách đại lục ánh xạ dấu câu sang ký tự Di (`ꎬ` = `，`, `ꎮ` = `。`, `ꎻ` = `；`, `ꎯ` = `：`…), `«»` thay cho `《》`, hoặc ký tự vùng riêng (Private Use Area) thay cho `·`, `．`, ký hiệu toán. Hiểu chúng theo **hình dạng trên ảnh trang**, không dịch hay chép lại các ký tự lạ đó.
- **Bộ thủ Khang Hy & chữ Hán tương thích:** `⼀ ⼈ ⼤ ⽇ ⽔` (bộ thủ U+2F00…) và chữ tương thích (U+F900…) là chữ thường `一 人 大 日 水` bị mã hóa khác — đọc như chữ thường.
- **Chữ và số toàn khổ (全角):** `１２３`, `ＡＢＣ`, `ｇ`, `％`, `＋` → viết lại thành `123`, `ABC`, `g`, `%`, `+` trong bản dịch.
- **Trang scan (không có lớp chữ):** đọc trực tiếp từ ảnh trang đã `render`. Chữ Hán nhỏ, nét dày (từ điển, bảng tra, chú thích chèn dòng) phải phóng to/xem kỹ; **không đoán chữ**. Chữ không đọc được dù đã xem kỹ: dịch phần còn lại và ghi `[chữ không rõ]` đúng chỗ, không bịa nội dung thay thế.
- **Chữ dọc (直排) & trang xoay:** sách phồn thể, sách cổ, bìa sách thường viết **từ trên xuống, cột từ phải sang trái**; trang scan có thể bị xoay 90°. Xác định đúng hướng đọc rồi mới dịch; bản dịch tiếng Việt luôn viết ngang theo thứ tự đọc đó. Chú thích chèn dòng (hai dòng chữ nhỏ giữa cột chính) dịch thành ghi chú trong ngoặc `(chú: ...)` ngay sau cụm được chú.
- **Chữ dị thể (異體字), chữ cổ:** hiểu theo chữ chuẩn tương ứng; tên riêng vẫn phiên đúng theo chữ chuẩn.

---

## 2. Nguyên tắc Dịch thuật Trung–Việt Học thuật & Văn phong Thích ứng

- **Đọc hiểu theo đoạn & Tái cấu trúc có kiểm soát (bắt buộc):** Đọc nắm mạch lập luận của **cả đoạn** trước khi đặt bút dịch từng câu (tiếng Trung thường chỉ nêu chủ ngữ ở câu đầu rồi lược ở các câu sau theo chuỗi chủ đề — 话题链; hiểu cả đoạn giúp tách câu không gán nhầm chủ ngữ và không lặp chủ ngữ nặng nề). Câu học thuật tiếng Trung hay dồn **chuỗi định ngữ dài với `的`** trước danh từ, câu chủ đề–bình luận (topic–comment), và **một câu nhiều vế nối bằng dấu phẩy** (一逗到底). Được tự do đảo trật tự, tách/gộp câu để tiếng Việt mạch lạc. **TUYỆT ĐỐI KHÔNG** làm thay đổi mức độ khẳng định, quan hệ nhân quả, phủ định, điều kiện, khả năng, phạm vi, sắc thái rào đón hay mức độ chắc chắn của nguyên tác; bảo toàn đủ các mệnh đề và quan hệ logic; không thêm thông tin, không tăng cường kết luận, không biến tương quan thành nhân quả.
- **Làm rõ quan hệ logic ngầm:** tiếng Trung hay nối các vế bằng dấu phẩy, để người đọc tự suy ra quan hệ; văn học thuật tiếng Việt cần từ nối. Thêm từ nối khi quan hệ giữa các vế đã rõ trong gốc, và chọn từ nối **yếu nhất mà vẫn đúng**: *khi*, *nếu* cho quan hệ thời gian, điều kiện; *và* cho liệt kê; chỉ dùng *do*, *nên*, *vì vậy* khi gốc có `因为`, `所以`, `因此`, `由于`, `导致`. Ví dụ: `温度升高，反应速率加快` → *Khi nhiệt độ tăng, tốc độ phản ứng tăng lên* (không phải *"Do nhiệt độ tăng nên…"*). Khi tách câu, gán đúng chủ ngữ đã bị lược qua nhiều vế.
- **Không dịch bám chữ Hán (calque):** Từ Hán Việt chỉ dùng khi đó là **từ tiếng Việt hiện đại thông dụng cùng nghĩa**. Lược động từ đệm hình thức (`进行研究` → *nghiên cứu*, `加以分析` → *phân tích*, `做出贡献` → *đóng góp*) và **danh từ phạm trù** không mang nghĩa riêng (`工作`, `问题`, `情况`, `方面`, `水平`, `建设`, `体系`: `期刊建设` → *phát triển tạp chí*, `研究成果` → *kết quả nghiên cứu*, `学者` thường là *nhà nghiên cứu*). **Phá khung chuỗi giới từ lồng nhau** hay gặp ở đầu câu khoa học (`在…条件下，针对…问题，以…为基础，对…进行了…`): chuyển thẳng sang động từ trực tiếp tiếng Việt (`对样本进行预处理` → *tiền xử lý mẫu*, không viết *"tiến hành tiền xử lý đối với mẫu"*; `以…为依据/前提` → *dựa trên / trên cơ sở*). Không giữ nguyên các chuỗi bốn chữ kiểu văn biền ngẫu nếu tiếng Việt có cách nói tự nhiên hơn.
- **Bẫy "đồng hình khác nghĩa" & Hán Việt máy móc:** Chọn nghĩa theo đúng chuyên ngành hẹp, không dịch theo âm Hán Việt hay nghĩa đời thường. Ví dụ: `质量` (*khối lượng* trong vật lý vs. *chất lượng* trong quản lý); `实验` (*thí nghiệm*, kiểm chứng cơ chế/phòng lab) vs. `试验` (*thử nghiệm*, lâm sàng/hiện trường); `精度 / 准确度 / 精密度` (*độ chính xác / độ đúng / độ chụm*); `表征` (*đặc trưng hóa*, không phải *"biểu trưng"*); `响应` (*đáp ứng* kỹ thuật/y sinh, không phải *"hưởng ứng"*); `拟合` (*khớp đường cong / khớp mô hình*); `文献` (*tài liệu nghiên cứu / y văn*); `程序` (*chương trình* máy tính hoặc *thủ tục/trình tự*); `资料` (*dữ liệu*, Đài Loan); `检讨` (*rà soát, xem xét lại*, Đài Loan).
- **Dịch theo khái niệm, không theo mặt chữ:** thuật ngữ khoa học hiện đại của tiếng Trung phần lớn là từ dịch từ thuật ngữ quốc tế, còn thuật ngữ tiếng Việt hình thành qua tiếng Pháp và tiếng Anh, nên âm Hán Việt của chữ gốc nhiều khi không phải từ chuẩn. Xác định khái niệm quốc tế tương ứng trước (khi bài gốc ghi kèm thuật ngữ tiếng Anh trong ngoặc, vd `迁移学习 (Transfer Learning)`, bám theo thuật ngữ tiếng Anh đó), rồi dùng thuật ngữ tiếng Việt chuẩn của khái niệm đó: `同行评审` → *phản biện đồng cấp* (peer review), `计算机` → *máy tính*, `熵` → *entropy*. Từ phiên âm (音译) và thuật ngữ mang tên người trả về dạng quốc tế: `基因` → *gen*, `拓扑` → *tôpô*, `阿司匹林` → *aspirin*, `帕金森病` → *bệnh Parkinson*, `傅里叶变换` → *biến đổi Fourier*. Tên hoạt chất dùng tên chung quốc tế (INN); không chắc tên chuẩn của một dược chất thì giữ tên Hán trong ngoặc, không đoán; tên loài, vi sinh vật dùng danh pháp Latin.
- **Văn phong thích ứng:**
  - Khoa học, kỹ thuật, y sinh, luật, báo cáo nhà nước: giọng khách quan, trang trọng; giữ câu bị động khi giúp đặt trọng tâm vào đối tượng nghiên cứu.
  - Văn bản chính luận, công văn (`为…提供有力支撑`, `深入推进`): dịch đúng ý chính sách, gọn, tránh khẩu hiệu dịch từng chữ.
  - Trích dẫn cổ văn (文言, sử liệu cổ, Luận ngữ…): dịch nghĩa sang tiếng Việt hiện đại; với câu kinh điển nổi tiếng có thể giữ phiên âm Hán Việt in nghiêng rồi mở ngoặc dịch nghĩa ở lần đầu.
- **Xử lý ngôi xưng:** `我们` chỉ nhóm tác giả → *chúng tôi*; `我们` dẫn dắt người đọc cùng suy luận (`将式(3)代入式(1)，我们得到…`) → *ta* / *chúng ta* hoặc câu vô nhân xưng; `笔者` → *tác giả* / *người viết*; `本文` → *bài viết này*; `本研究` → *nghiên cứu này*.
- **Câu không chủ ngữ & bị động:** câu kiểu `通过实验发现…`, `对样本进行了检测` không có chủ ngữ: thêm chủ ngữ theo ngữ cảnh (*nghiên cứu này*, *chúng tôi*) hoặc dùng câu bị động với *được* (*Mẫu được kiểm tra…*). *Bị* chỉ dùng cho việc bất lợi (`被破坏` *bị phá hủy*, `被忽略` *bị bỏ qua*). Không chồng kiểu *"đã được tiến hành"*.
- **Xử lý mơ hồ:** mơ hồ ngôn ngữ mà ngữ cảnh làm rõ → khử nhập nhằng theo ngữ cảnh; mơ hồ thuật ngữ → chọn theo đúng chuyên ngành, không tự tạo từ mới; nguyên tác cố ý viết chung chung → giữ nguyên mức chung chung, không bổ sung (*No Hallucination*).

### 2.1 Ví dụ Tái cấu trúc Học thuật (*Few-shot Reference*)

1. **Chuỗi định ngữ dài với `的`:**
   - *Gốc:* `基于深度学习的高分辨率遥感影像建筑物自动提取方法`
   - *Tự nhiên:* `Phương pháp dựa trên học sâu để tự động trích xuất công trình xây dựng từ ảnh viễn thám độ phân giải cao`
2. **Kết quả thống kê & `显著`:**
   - *Gốc:* `基于2015—2020年31个省份的面板数据，本研究发现数字经济发展水平与碳排放强度呈显著负相关。`
   - *Tự nhiên:* `Dựa trên dữ liệu bảng của 31 đơn vị hành chính cấp tỉnh giai đoạn 2015–2020, nghiên cứu này nhận thấy mức độ phát triển kinh tế số có tương quan nghịch có ý nghĩa thống kê với cường độ phát thải carbon.`
3. **Câu nhiều vế nối bằng dấu phẩy:**
   - *Gốc:* `该方法计算简便，适用范围广，但对初始值较为敏感，因此在实际应用中需结合先验信息进行调整。`
   - *Tự nhiên:* `Phương pháp này tính toán đơn giản và có phạm vi áp dụng rộng. Tuy nhiên, phương pháp tương đối nhạy với giá trị ban đầu, nên khi ứng dụng thực tế cần kết hợp thông tin tiên nghiệm để hiệu chỉnh.`
4. **Rào đón & tương quan vs. nhân quả:**
   - *Gốc:* `结果提示，长期睡眠不足可能与认知功能下降有关，但二者的因果关系尚待进一步研究证实。`
   - *Tự nhiên:* `Kết quả gợi ý rằng tình trạng thiếu ngủ kéo dài có thể liên quan đến suy giảm chức năng nhận thức; tuy nhiên, quan hệ nhân quả giữa hai yếu tố này vẫn cần được nghiên cứu thêm để xác nhận.`
5. **Lược động từ đệm, danh từ phạm trù & góc nhìn `我国` (báo cáo/chính sách):**
   - *Gốc:* `近年来，我国持续深入推进新型基础设施建设工作，为区域经济高质量发展提供了有力支撑。`
   - *Tự nhiên:* `Những năm gần đây, Trung Quốc liên tục đẩy mạnh phát triển hạ tầng kiểu mới, tạo nền tảng vững chắc cho tăng trưởng kinh tế vùng chất lượng cao.`
6. **Chữ phồn thể, bẫy đồng hình khác nghĩa & câu không chủ ngữ (kỹ thuật/dữ liệu):**
   - *Gốc:* `針對上述樣本資料進行初步檢討後發現，製程品質已較去年同期明顯改善，不良率降至0.5%以下。`
   - *Tự nhiên:* `Kết quả rà soát bước đầu bộ dữ liệu mẫu nêu trên cho thấy chất lượng quy trình đã cải thiện rõ rệt so với cùng kỳ năm trước, tỷ lệ lỗi giảm xuống không quá 0,5%.`

### 2.2 Mức độ Khẳng định, So sánh & Nhất quán Thuật ngữ

- **Giữ đúng bậc khẳng định, mỗi từ gốc một cách dịch cố định trong cả tài liệu** (không đa dạng hóa thuật ngữ và từ mang mức độ; chỉ đa dạng hóa từ nối, động từ thông thường):
  - *Độ chắc chắn* (yếu → mạnh): `似乎/好像` → *dường như*; `可能/或许` → *có thể* (`可能不` = *có thể không*, khác `不能` = *không thể*; `未必 / 不一定 / 未见得` = *chưa chắc đã / không hẳn*, **không** dịch thành *không* hay *không thể*); `倾向于` → *có xu hướng*; `很可能` → *nhiều khả năng*; `与…一致/支持` → *phù hợp với / ủng hộ*; `提示` → *gợi ý*; `表明/显示` → *cho thấy*; `发现` → *nhận thấy*; `证实/确认` → *xác nhận*; `证明` → *chứng minh* *(chỉ dùng cho suy diễn chặt)*; `认为` → *cho rằng*; `假设` → *giả thuyết*.
  - *Tương quan vs. nhân quả:* `相关/关联/有关` → *tương quan / liên quan*; `影响` → *ảnh hưởng*; `促进` → *thúc đẩy*; `有助于` → *góp phần*; chỉ dùng *gây ra / dẫn đến* khi gốc dùng `导致 / 引起 / 造成`.
  - *Mức độ & thống kê:* `略/稍` → *hơi*; `较` → *tương đối*; `明显` → *rõ rệt*; `大幅` → *mạnh / đáng kể*; `相当/相近` → *tương đương / gần tương đương*. Phân biệt `显著` trong kiểm định thống kê (*có ý nghĩa thống kê*) với `显著` mô tả độ lớn (*rõ rệt*); phân biệt `百分点` (*điểm phần trăm*) với `%` (*phần trăm*).
  - *Phạm vi & biên logic:* `基本上` → *về cơ bản*; `一定程度上` → *ở mức độ nhất định*; `初步` → *bước đầu*; `主要` → *chủ yếu* (khác *hoàn toàn*); `并非所有` (*không phải tất cả*) ≠ `均不` (*đều không*); **phủ định bằng chứng ≠ phủ định tồn tại:** `未发现… / 未见显著差异 / 尚无证据表明…` (*chưa tìm thấy / không ghi nhận sự khác biệt có ý nghĩa thống kê*, **không** rút thành *"không có…"*); **điều kiện cần vs. đủ:** `只要…就…` (*chỉ cần … thì …*, điều kiện đủ) ≠ `只有…才…` (*chỉ khi … mới …*, điều kiện cần), `除非…否则…` (*trừ khi …, nếu không thì …*), `必要` (*cần*) ≠ `充分` (*đủ*), `当且仅当` → *khi và chỉ khi*; `不少于 / 不超过` → *không ít hơn / không quá*; phân biệt `等` liệt kê mở (*… v.v.*) với `等` chốt đủ số lượng (`A、B、C等3个因素` → *3 yếu tố gồm A, B và C*, **không** thêm *v.v.*).
- **Không thêm bớt lực nhấn:** không tự thêm *"rất"*, *"hoàn toàn"*, *"rõ ràng"* khi gốc không có; không lược các từ rào đón, giới hạn phạm vi khi gốc có.
- **Tự rà như biên tập viên trước khi chốt lô/bài:** (1) đọc lướt câu tiếng Việt độc lập với bản Trung để gọt sạch cụm Hán hóa cứng nhắc (kiểu *"tiến hành xử lý đối với…"*, *"đạt được sự nâng cao…"*); (2) đối chiếu nhanh con số (`万/亿`), đơn vị dễ nhầm bậc (`mg/μg`), bảng số liệu, dấu phủ định và biên logic (`以上/以下`, `只要`/`只有`) với bản gốc.

---

## 3. Bản địa hóa, Tên riêng, Đơn vị, Số liệu, Thuật ngữ & LaTeX

### 3.1 Tên riêng, Địa danh & Thuật ngữ

- **Tên người viết bằng chữ Hán:** phiên **Hán Việt**, lần đầu kèm chữ Hán gốc trong ngoặc: `刘柏龄` → *Lưu Bá Linh (刘柏龄)*; các lần sau chỉ dùng tên Hán Việt. Người nổi tiếng có tên quen dùng ở Việt Nam dùng tên đó (`孙中山` → *Tôn Trung Sơn*). Tác giả ký tên Latin (pinyin) trong bài thì giữ đúng tên Latin đó.
- **Tên người, địa danh nước ngoài được phiên sang chữ Hán** (`爱因斯坦`, `牛顿`, `伦敦`): **trả về tên gốc** (*Einstein*, *Newton*, *London*), không phiên Hán Việt. Nếu không chắc tên gốc và văn bản có ghi kèm chữ Latin thì dùng chữ đó; nếu không có, giữ chữ Hán kèm phiên âm pinyin.
- **Địa danh tiếng Trung:** dùng tên quen thuộc trong tiếng Việt (`北京` *Bắc Kinh*, `上海` *Thượng Hải*, `广东` *Quảng Đông*, `吉林` *Cát Lâm*, `长春` *Trường Xuân*, `香港` *Hồng Kông*, `台北` *Đài Bắc*); địa danh ít gặp phiên Hán Việt, lần đầu kèm chữ Hán.
- **Chữ đa âm (多音字) trong tên riêng:** chọn âm Hán Việt theo cách đọc thật của chữ trong tên (đối chiếu pinyin nếu bài ghi kèm), không lấy âm thông dụng nhất của chữ: `重庆` → *Trùng Khánh* (không phải *Trọng Khánh*), `乐山` → *Lạc Sơn* (không phải *Nhạc Sơn*); họ `曾` → *Tăng* (`曾国藩` *Tăng Quốc Phiên*), họ `区` → *Âu*, họ `单` → *Thiện* (trừ tên đã quen dùng khác ở Việt Nam, vd `单雄信` *Đơn Hùng Tín*). Không suy họ từ pinyin đồng âm: `解` (Xiè) là *Giải*, không phải *Tạ* (`谢`). Không chắc âm đúng: lần đầu giữ chữ Hán kèm pinyin.
- **Cơ quan, tổ chức, trường học:** dịch nghĩa theo cách gọi thông dụng (`中国科学院` *Viện Hàn lâm Khoa học Trung Quốc*, `国家统计局` *Cục Thống kê Quốc gia*, `北京大学` *Đại học Bắc Kinh*, `清华大学` *Đại học Thanh Hoa*); tên dài ít gặp lần đầu kèm chữ Hán gốc.
- **Y học cổ truyền (中医/中醫):** dùng thuật ngữ Hán Việt chuẩn của Đông y Việt Nam cho dược vị, phương tễ, huyệt vị, pháp trị, bệnh danh (mở ngoặc giải nghĩa ngắn lần đầu nếu khó hiểu). **Giữ đủ chữ bào chế** (`生`, `熟`, `炙`, `炒`, `制`…, vd `炙甘草` → *Chích cam thảo*); **không tự đồng nhất** chứng/bệnh danh Đông y với bệnh Tây y trừ khi bản gốc tự nêu (`消渴` → *Tiêu khát*); không chắc tên Hán Việt chuẩn thì giữ chữ Hán gốc kèm phiên âm, không tự thay bằng tên dân gian.
- **Khác biệt từ vựng đại lục / Đài Loan / Hồng Kông:** hiểu đúng theo vùng (`软件`/`軟體` *phần mềm*, `信息`/`資訊` *thông tin*, `网络`/`網路` *mạng*, `数据`/`資料` *dữ liệu*, `质量`/`品質` *chất lượng*); bản dịch dùng một cách gọi tiếng Việt thống nhất.
- **Thuật ngữ chuyên ngành & nhất quán:**
  - Dùng thuật ngữ Việt chuẩn hóa của từng ngành. Với **thuật ngữ khoa học hiện đại có khái niệm quốc tế**, nếu cần đối chiếu chuyên môn ở lần đầu thì mở ngoặc **thuật ngữ tiếng Anh** (nhất là khi bài gốc có ghi kèm; không mở ngoặc chữ Hán cho thuật ngữ kỹ thuật quốc tế). Chỉ mở ngoặc **chữ Hán gốc** ở lần đầu cho tên riêng, địa danh ít gặp, cơ quan, khái niệm đặc thù Trung Quốc/Đài Loan (chính sách, pháp luật, sử học, Đông y) hoặc khi bài gốc bàn trực tiếp về chính từ Hán đó.
  - Chưa có từ Việt rõ ràng: dịch nghĩa sát nhất và mở ngoặc thuật ngữ gốc (tiếng Anh với khái niệm quốc tế, chữ Hán với khái niệm đặc thù) ở lần đầu, không dịch *word-for-word*.
  - **Viết tắt:** viết tắt Latin quốc tế (`CT`, `MRI`, `GDP`, `WHO`, `CNN`) giữ nguyên; viết tắt tiếng Trung (`北大`, `国标`, `人大`) dịch đầy đủ (*Đại học Bắc Kinh*, *tiêu chuẩn quốc gia (GB)*, *Đại hội Đại biểu Nhân dân* hoặc *Đại học Nhân dân* tùy ngữ cảnh). Lần đầu ghi `Đầy đủ (VIẾT TẮT)`, các lần sau dùng `VIẾT TẮT`.
  - **Từ xưng theo góc nhìn tác giả:** `我国`/`我國`, `本国`/`本國`, `国内`/`國內` → tên quốc gia hoặc vùng lãnh thổ tương ứng (*Trung Quốc*; *Đài Loan* với tài liệu xuất bản tại Đài Loan), **không** dịch *nước ta* / *trong nước*; `祖国医学` → *y học cổ truyền Trung Quốc* (*Đông y*).
  - **Nhất quán tuyệt đối** từ đầu đến cuối tài liệu; giữ nguyên danh pháp khoa học Latin (*Oryza sativa*).
  - **Bảng thuật ngữ lũy tiến (`work/glossary.md` — chỉ dùng khi tài liệu phải chia lô dịch):**
    - *Quy tắc Vàng:* Chỉ ghi một mục nếu thiếu nó, các lô sau có nguy cơ: dịch cùng một thuật ngữ thành từ khác; mở ngoặc chữ Hán/chú thích lặp lại cho mục đã chú thích lần đầu; lúc phiên Hán Việt, lúc dịch nghĩa cho cùng một tên; dịch khác câu chữ hoặc kiểu ghi cho cùng một `[HEADER]`/`[FOOTER]` lặp qua các lô/khúc.
    - *Bắt buộc ghi (6 nhóm):* (1) thuật ngữ trục chính có từ 2 cách dịch hợp lệ trở lên (vd `- 稳态 → trạng thái ổn định [đã chú thích lần đầu]`); (2) viết tắt / ký hiệu khái niệm của bài (`- 深度神经网络 (DNN) → mạng nơ-ron sâu / DNN [đã chú thích lần đầu]`); (3) **tên người, địa danh, tổ chức đã chốt cách phiên** (`- 刘柏龄 → Lưu Bá Linh [đã chú thích lần đầu]`); (4) thuật ngữ cố tình giữ chữ Hán hoặc phiên âm (`- 气 → khí [đã chú thích lần đầu]`); (5) từ đa nghĩa mang nghĩa hẹp trong bài, kèm nhãn ngữ cảnh (`- 质量 (vật lý) → khối lượng`); (6) **tiêu đề lặp đầu/cuối trang (`[HEADER]`/`[FOOTER]`)** khi lặp qua nhiều trang (tên sách/tạp chí, tên chương, kiểu ghi số trang): chỉ ghi phần chữ lặp hoặc mẫu chung, **không** ghi riêng từng số trang (vd `- [HEADER] 农村饮用水过滤操作手册 → Sổ tay vận hành lọc nước sinh hoạt nông thôn`, `- [FOOTER] 第 N 页 → Trang N`); sang chương mới có header mới thì ghi nối thêm dòng mới, không sửa đè dòng cũ.
    - *Không ghi:* từ thông thường một nghĩa hiển nhiên (`温度`, `水`, `结果`, `方法`, `数据`…); tên riêng vốn có cách gọi cố định quen thuộc (`北京`, `WHO`, `Python`); từ chỉ gặp 1 lần mà câu gốc đã tự giải thích.
    - *Định dạng & kỷ luật cập nhật:* mỗi mục 1 dòng `- <chữ Hán gốc> → <tiếng Việt dùng lại>` kèm `[đã chú thích lần đầu]` hoặc nhãn ngữ cảnh nếu cần; Lô 1 khoảng `15–35` mục, mỗi lô sau chỉ ghi nối khoảng `5–15` mục mới. **Không sửa đè** mục đã chốt; gặp nghĩa thứ hai thì ghi nối thêm 1 dòng kèm nhãn ngữ cảnh.

### 3.2 Số liệu, Đơn vị, Ngày tháng & Dấu câu

- **Số lớn `万` / `亿`:** quy đổi chính xác (`万` = 10⁴, `亿` = 10⁸): `1.2万人` → *12.000 người*; `3.5亿元` → *350 triệu nhân dân tệ*; `2.3万亿元` → *2.300 tỷ nhân dân tệ* (`万亿` = 10¹²). Kiểm tra lại mọi phép quy đổi `万/亿` vì sai một bậc là sai số liệu 10 lần.
- **Số lần, mức tăng giảm & mốc so sánh:** `是…的N倍`, `增加到/增至N倍` → *gấp N lần*; `增加了N倍` theo quy chuẩn là *tăng thêm N lần* (= gấp N+1 lần) nhưng tác giả hay dùng lỏng: nếu bài có số liệu gốc thì tính lại và dịch đúng kết quả, không có thì giữ sát gốc *tăng thêm N lần*. `翻一番` → *gấp đôi*, `翻两番` → *gấp 4 lần* (`翻N番` = gấp 2ᴺ lần). `降低了N%` → *giảm N%*, `降低到N%` → *giảm còn N%*. `同比` → *so với cùng kỳ năm trước*, `环比` → *so với kỳ liền trước*. `以上`/`以下`/`以内` **tính cả mốc** → *từ X trở lên / không dưới X*, *từ X trở xuống / không quá X*, *trong vòng X* *(trừ khi văn bản tự ghi rõ `不含本数` — không tính mốc)*; `超过`/`高于` và `低于`/`不足` không tính mốc → *trên X* / *dưới X*. **Ước lượng có hướng & thứ tự:** `余` → *hơn* (`200余例` = *hơn 200 ca*, không dịch *khoảng*); `近` → *gần* (`<` mốc); `约 / 左右` → *khoảng*; `分别为 A、B、C` → *lần lượt là A, B và C* (giữ đúng thứ tự 1–1).
- **Chữ số Hán:** `二〇二四年` → *năm 2024*; `第三章` → *Chương 3*; số thứ tự mục `一、二、` giữ cấu trúc đánh số (*1.*, *2.* hoặc *I.*, *II.* theo bản gốc).
- **Định dạng số & tiền tệ:** trong văn xuôi, bảng và nhãn sơ đồ Nhóm A dùng dấu `.` phân cách hàng nghìn, dấu `,` thập phân (`1.234,56`); khoảng tin cậy, tọa độ dùng `;` giữa các số (`[0,42; 0,89]`). **Giữ nguyên dấu chấm (`.`)** bên trong công thức LaTeX, số hiệu mục (`Mục 2.1.3`), số phiên bản (`v3.2`, `Python 3.11`) và mã tiêu chuẩn (`ISO 9001`, `GB/T 7714-2015`). Tiền tệ: `元/人民币` → *nhân dân tệ* (CNY), `新台币/新臺幣` → *Đài tệ* (TWD), `港元/港幣` → *đô la Hồng Kông* (HKD); đặt sau số.
- **Đơn vị đo truyền thống (市制/台制):** giữ đơn vị gốc rồi quy đổi trong ngoặc: `5斤` → *5 cân Trung Quốc (2,5 kg)*; `10亩` → *10 mẫu Trung Quốc (khoảng 6.667 m²)*; `3里` → *3 dặm Trung Quốc (1,5 km)*; Đài Loan `1台斤` = 600 g, `1坪` ≈ 3,31 m². Trong **bảng biểu** có nhiều ô dùng đơn vị truyền thống, giữ gọn trong ô (không nhồi quy đổi trong ngoặc vào từng ô) và ghi 1 dòng chú thích quy đổi ngay dưới bảng (vd *1 cân Trung Quốc = 0,5 kg; 1 mẫu Trung Quốc ≈ 667 m²*). Đơn vị hệ mét viết bằng chữ Hán (`公斤`, `公里`, `毫米`) → ký hiệu chuẩn (*kg*, *km*, *mm*). Đơn vị đo lường y sinh: `毫克` → *mg*, `微克` → *μg*, `毫升` → *mL*, `国际单位` → *IU*; đối chiếu ảnh trang từng con số và ký hiệu đơn vị (nhầm *mg*/*μg* là sai 1.000 lần). **Đơn vị cổ trong văn bản cổ** (`斤`, `两`, `钱`, `分`, `升`…) giữ nguyên tên Hán Việt (*cân*, *lạng*, *tiền*, *phân*, *thăng*), **không tự quy đổi** (quy đổi hiện đại ở trên không áp dụng cho văn bản cổ), trừ khi chính tài liệu nêu.
- **Ngày tháng & niên hiệu:** `2024年5月9日` → *ngày 9/5/2024*; năm Dân Quốc (`民国/民國 113年`) → *năm Dân Quốc 113 (2024)* (năm dương lịch = 1911 + số năm); niên hiệu, can chi (`光绪二十年`, `甲午年`) giữ phiên âm Hán Việt, kèm năm dương lịch trong ngoặc khi chắc chắn.
- **Dấu câu:** chuyển hết sang dấu câu tiếng Việt: `，` `、` → `,`; `。` → `.`; `；` `：` `？` `！` → `;` `:` `?` `!`; `……` → `…`; `——` → `—`; khoảng `10～20`, `2015—2020` → `10–20`, `2015–2020`; ngoặc kép `“”` `「」` `『』` → `“ ”` (lồng trong: `‘ ’`); tên sách, báo, văn kiện trong `《》` → *in nghiêng* (tên tạp chí, sách) hoặc ngoặc kép (tên bài, văn kiện); ngoặc `（）【】` → `()` hoặc tiêu đề in đậm khi là nhãn mục. Không để sót dấu câu toàn khổ trong bản dịch (trừ phần chữ gốc giữ nguyên trong Tài liệu tham khảo).

### 3.3 Trích dẫn, Tài liệu tham khảo & Công thức LaTeX

- **Trích dẫn & tiền tố:** `[1]`, `[3-5]` giữ nguyên; `(张三等, 2020)` → *(Trương Tam và cộng sự, 2020)*; `(Smith et al., 2021)` → *(Smith và cộng sự, 2021)*; `图/圖 1`, `图1-2` → *Hình 1*, *Hình 1-2*; `表/表格 2` → *Bảng 2*; `式 (3)`, `公式 (3)` → *Công thức (3)* (hoặc *Phương trình (3)* khi là phương trình); `附录` → *Phụ lục*; `第X章` → *Chương X*; `第X节/節` → *Mục X*; `第X项/項` → *Tiểu mục X*; `续表/續表` → *Bảng (tiếp theo)*; `注:` / `资料来源:` dưới bảng → *Ghi chú:* / *Nguồn:*.
- **Khung bài báo tạp chí:** `摘要` → *Tóm tắt*, `关键词` → *Từ khóa*, `中图分类号` → *Mã phân loại CLC*, `文献标识码` → *Mã định danh tài liệu*, `文章编号` → *Mã số bài báo*, `收稿日期` → *Ngày nhận bài*, `基金项目` → *Tài trợ*, `作者简介` → *Thông tin tác giả*, `通信作者`/`通讯作者` → *Tác giả liên hệ*, `引用格式` → *Cách trích dẫn bài này*.
- **Phần tiếng Anh song song:** Phần tiếng Anh đi kèm bài (tiêu đề, `Abstract`, `Key words`, tên tác giả và đơn vị bằng tiếng Anh) là bản tương đương của phần tiếng Trung đã dịch: giữ nguyên tiếng Anh, không dịch lại. Chỉ dịch khi bài không có phần tiếng Trung tương ứng.
- **Tài liệu tham khảo (`参考文献`):** **KHÔNG DỊCH** và **giữ nguyên chữ gốc** toàn bộ thông tin thư mục (tác giả, năm, tiêu đề, tạp chí/NXB, tập/số/trang, mã loại tài liệu `[J]` `[M]` `[D]` `[N]` theo GB/T 7714, DOI/ISBN/URL) để người đọc tra cứu được; giữ y hệt định dạng in đậm/in nghiêng gốc và đầy đủ DOI/URL để Bước 3 tạo liên kết. Với mục bằng tiếng Trung, **thêm bản dịch tiêu đề trong ngoặc vuông** ngay sau tiêu đề gốc (vd `数字经济对碳排放的影响[J] [Ảnh hưởng của kinh tế số đến phát thải carbon]`). Mục tiếng Anh giữ nguyên, không thêm gì. Chú thích chân trang chỉ ghi nguồn (tác giả, tên sách/bài, trang) theo cùng quy tắc này; chú thích có câu giải thích thì dịch phần giải thích, giữ nguyên phần thư mục.
- **Ký hiệu:** đối chiếu ảnh trang để không sai chữ Hy Lạp (`α`, `β`, `μ`, `Δ`), ký hiệu toán (`±`, `≤`, `≥`), chỉ số hóa học (`CO₂`, `Fe³⁺`) — đặc biệt khi lớp chữ dùng ký tự vùng riêng cho ký hiệu toán.
- **Công thức toán học trong `work/translated.md`:** Dùng `\( ... \)` cho inline math; `\[ ... \]` cho block math (dùng môi trường LaTeX như `\begin{bmatrix}...\end{bmatrix}` cho ma trận; không dùng chữ/bảng thường giả lập công thức). **TUYỆT ĐỐI KHÔNG** bọc LaTeX trong backticks hay `<code>`/`<pre>`. **KHÔNG** định nghĩa macro (`\newcommand`, `\renewcommand`, `\def`, `\let`, `\newenvironment`...) và **KHÔNG** dùng lệnh riêng của MathJax (`\mmlToken`, `\bbox` — đóng khung dùng `\boxed{...}`, `\require`); khi câu văn nhắc tên một lệnh LaTeX, bọc trong backticks để Bước 3 chuyển thành `<code>`. Chữ Hán bên trong công thức dịch sang tiếng Việt và bọc bằng `\text{...}` (`\( v = \frac{s}{t},\ \text{với } s \text{ là quãng đường} \)`); **chừa khoảng trắng quanh `<` và `>`** (`\( x < y \)`) và viết `\%` cho ký hiệu phần trăm trong LaTeX (tránh bị hiểu là comment).

---

## 4. Quy chuẩn Định dạng Tệp Trung gian `work/translated.md` (Tối ưu Chất lượng & Token)

Để Bước 2 vừa giữ nguyên chất lượng bản dịch vừa **không lãng phí output token**:

1. **Thẻ phân ranh trang tối giản:** Bọc nội dung từng trang trong cặp thẻ comment:
   ```markdown
   <!-- p:1 -->
   [HEADER] Tạp chí Khoa học — Số 4 [/HEADER]
   # Tiêu đề chính của tài liệu...
   ... nội dung tiếng Việt đã dịch ...
   [CALLOUT]
   **Định lý 1:** Nội dung định lý/hộp ghi chú có thể gồm nhiều đoạn hoặc công thức...
   [/CALLOUT]
   [FIG: fig_p1_1.png]
   Hình 1: Chú thích đầy đủ lấy từ PDF gốc...
   [FIG-LABELS] 时间 (s) → Thời gian (s); 压力 → Áp suất [/FIG-LABELS]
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
     - Xác định vị trí bằng `page` và `box` trong `manifest.json`, rồi đối chiếu nhãn/số in trên hình (①, *步骤3*, *(a)*…) và số hình trong chú thích (`图3-2`) nếu có. Phải quan sát bản gốc để đặt vị trí được chính xác.
   - `[FIG-LABELS] ... [/FIG-LABELS]`: **đặt lồng bên trong `[FIG: ...] ... [/FIG]`**, ngay sau chú thích (nếu hình không có chú thích gốc thì đặt trực tiếp bên trong `[FIG: ...] ... [/FIG]` làm nội dung duy nhất), ghi các cặp **gốc → dịch** của nhãn chữ trên ảnh Nhóm B (tên trục, chú giải, tên khối/bộ phận, chữ trên ảnh chụp) theo thứ tự đọc trên hình (có thể xuống nhiều dòng nếu ảnh có nhiều nhãn/panel). Nhãn tiếng Trung và nhãn tiếng Anh trên hình đều dịch sang tiếng Việt (vế trái ghi đúng chữ gốc như in trên hình). Không dịch số, đơn vị, ký hiệu biến, chữ đánh dấu hình con (*(a)*, *(b)*, *(甲)*, *(乙)*), tên sản phẩm/thương hiệu/mã model bằng chữ Latin, mã hiệu/URL; tên riêng tiếng Trung ghi theo cách phiên đã chốt ở Mục 3; nhãn lặp chỉ ghi 1 lần; không còn nhãn nào cần dịch thì bỏ thẻ này. Ở Bước 3 khối này thành dòng in nghiêng cuối `<figcaption>`; skill không sửa chữ bên trong ảnh. **Tuyệt đối không dùng CSS đè chữ lên ảnh trong HTML** (`si_layout.md` Mục 4).
   - `[DIAGRAM-A] ... [/DIAGRAM-A]`: sơ đồ/biểu đồ đơn giản Nhóm A (kèm trọn vẹn nhãn chữ, quan hệ và chú thích sơ đồ đã dịch để Bước 3 dựng HTML/CSS).
     - **Chọn Nhóm A hay B theo NỘI DUNG hình, không theo `source`:** hình mà phần lớn là **chữ trong ô/hộp (node) nối bằng mũi tên, đường kẻ hoặc hình khối đơn giản** (lưu đồ, cây quyết định, sơ đồ bậc/bước, chu trình, sơ đồ tổ chức, hộp danh sách có màu) là **Nhóm A, kể cả khi `manifest.json` ghi `"raster"`/`"hybrid"`** (sơ đồ được lưu dưới dạng ảnh) — dùng `[DIAGRAM-A]` thay cho `[FIG]`, dịch đủ mọi chữ trên hình, **không** dùng `[FIG-LABELS]` cho hình này. Chỉ giữ Nhóm B khi hình là ảnh chụp, biểu đồ số liệu (trục, điểm, cột, đường cong), hình giải phẫu/bản đồ, hoặc có nhiều biểu tượng/hình vẽ minh họa mà HTML/CSS không vẽ lại đẹp được.
     - Ghi trong khối theo thứ tự đọc của hình: từng ô (vị trí hàng–cột, nhãn tiêu đề, nội dung, màu nhấn nếu có ý nghĩa như xanh/cam/đỏ), rồi **liệt kê đủ mọi đường nối** dạng `ô A → ô B` kèm chữ trên đường nối (*Có/Không*, *Cải thiện*…), kể cả đường quay lui, hợp nhánh, rẽ nhánh và nối xa. Chữ trên hình nhỏ khó đọc: mở xem trực tiếp ảnh đã tách `fig_pX_Y.png` (rõ hơn ảnh cả trang) để đọc, **không đoán chữ**.
   - `[CALLOUT] ... [/CALLOUT]`: hộp định lý/định nghĩa/ví dụ/ghi chú/cảnh báo nổi bật (có thể chứa nhiều đoạn, công thức, danh sách).
   - `[FN] ... [/FN]`: khối chú thích cuối của trang `p` (thường gồm nhiều mục/dòng tác giả, địa chỉ, ghi chú).
   - `[TBL-IMG: fig_pX_Y.png]` *(thẻ đơn nội tuyến — không cần thẻ đóng)*: ảnh nhỏ đặt trực tiếp trong ô bảng Markdown.
   - Bảng biểu: viết bằng bảng Markdown chuẩn (hoặc phác rõ hàng/cột gộp ô `colspan`/`rowspan` nếu bảng phức tạp).
3. **Xử lý câu vắt qua ranh giới hai trang (cross-page split sentence — KHÔNG dịch chém cụt ngữ pháp):**
   - Trong file PDF, một câu (tiếng Trung không ngắt dòng theo từ, nên câu có thể dừng giữa một từ ghép ở cuối trang) thường bắt đầu cuối Trang `N` và kết thúc đầu Trang `N+1` (câu chưa viết hết thì phải chuyển sang trang kế để viết tiếp). Khi dịch sang tiếng Việt phải nhìn trọn vẹn cả câu để dịch, tránh dịch rời rạc, nhưng vẫn phải đặt `<!-- cont -->` ở cuối Trang `N` (sát ngay sau mảnh câu đầu, trước `[FN]`/`[FOOTER]`) và đầu Trang `N+1` (sát ngay trước phần câu còn lại, sau `[HEADER]`); chia câu tiếng Việt tại ranh giới cụm từ/mệnh đề tự nhiên sao cho mỗi mảnh ứng xấp xỉ phần chữ gốc trên trang đó, để Bước 3 điều chỉnh thiết kế nối tiếp mạch đọc tự nhiên.
   - **Lưu ý — Các trường hợp KHÔNG tính là câu vắt ngang ranh giới (không thêm `<!-- cont -->`):**
     - Câu gốc kết thúc bằng `。` `！` `？` `……` (hoặc ký tự lỗi mã tương ứng như `ꎮ`), kể cả khi đi kèm ngoặc kép `”` `」` hay ngoặc đơn `）` đóng lại phía sau (vì câu đã trọn ý).
     - Các dòng tiêu đề (`Heading`) hoặc mục liệt kê (gạch đầu dòng ngắn) nằm ở đáy trang: thường không có dấu `.` kết thúc nhưng nó không vắt nội dung sang trang sau.
4. **Dịch súc tích cho hộp thiết kế hẹp (Thiết thực cho Bảo toàn Thiết kế):**
   - **Tiếng Việt dài hơn tiếng Trung rất nhiều:** cùng một nội dung, bản dịch thường chiếm diện tích lớn hơn hẳn bản gốc (chữ Hán rất cô đọng). Đối với **nhãn nút, tiêu đề cột bảng hẹp, `badge`, thẻ thông số ngắn**, hãy diễn đạt **chính xác nhưng cô đọng nhất có thể** để Bước 3 đặt vừa khung thiết kế gốc: ưu tiên dùng **ký hiệu/từ viết tắt đã định nghĩa trong bài** (vd `RMSE`, `SD`, `CI`, `GDP`) hoặc lược từ nối thừa, **tuyệt đối không đổi sang thuật ngữ khác làm mất tính nhất quán với thân bài** và **không cắt từ khóa bản chất của đại lượng** (vd *trung bình* vs *trung vị*, *hiệu chỉnh* vs *thô*). Nếu tên cột vẫn dài, giữ nguyên thuật ngữ chuẩn để Bước 3 xử lý bằng ngắt dòng hoặc cuộn ngang bảng.
   - Với văn xuôi thông thường trong đoạn văn chính, vẫn ưu tiên sự trôi chảy và đầy đủ sắc thái học thuật là số 1.
