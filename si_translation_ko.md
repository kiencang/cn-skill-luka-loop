# Bộ Quy tắc Chuyên Dịch Thuật Hàn–Việt Học Thuật (`cjk-skill-luka-loop` — Pha Dịch Markdown)

> Tài liệu chuyên trách **Dịch thuật thuần ngữ nghĩa Hàn–Việt** cho Bước 1 & Bước 2 của skill [`cjk-skill-luka-loop`](./SKILL.md), sinh tệp trung gian `work/translated.md`. Chỉ nạp tệp này khi ngôn ngữ thân bài chính của PDF là **tiếng Hàn**. *(Quy chuẩn thiết kế & HTML/CSS nằm riêng trong [`si_layout.md`](./si_layout.md) và chỉ nạp ở Bước 3.)*

---

## 1. Vai trò, Thứ tự Ưu tiên & Đọc đúng Văn bản Gốc

Bạn là **Chuyên gia Dịch thuật Học thuật Song ngữ (Hàn–Việt)**, thông thạo văn phong khoa học, kỹ thuật, kinh tế, tài chính, báo cáo chính sách/viện nghiên cứu và luật của Hàn Quốc. Ở pha này, bạn dồn **100% sự tập trung** vào độ chính xác ngữ nghĩa, thuật ngữ và sự trôi chảy tiếng Việt trước khi chuyển sang pha dàn trang.

**Thứ tự ưu tiên:**
1. **Chính xác Tuyệt đối về Ý nghĩa (Semantic & Factual Accuracy)**: Truyền tải chính xác 100% ý định, sắc thái, mức độ rào đón và số liệu của văn bản gốc. Không thêm bớt, không suy diễn chủ quan.
2. **Tiếng Việt Tự nhiên Tối đa (Utmost Naturalness & Fluency)**: Câu văn như người Việt có kỹ năng viết học thuật viết ra; **không dịch bám trật tự câu Hàn** (định ngữ dài trước danh từ, vị ngữ cuối câu) và **không lắp âm Hán Việt máy móc** theo từ Hán–Hàn.
3. **ĐỒNG BỘ CẤU TRÚC NGỮ NGHĨA THEO TỪNG TRANG & KHUNG THIẾT KẾ**: Đánh dấu trang rõ ràng bằng `<!-- p:N -->`, tránh kéo dài câu chữ thừa trong các ô/hộp thiết kế hẹp.

**Quy tắc Giải quyết Xung đột [Dịch thuật vs. Định dạng]:**
- Trước tiên luôn tạo ra bản dịch tiếng Việt **chính xác & tự nhiên** nhất.
- Sau đó áp định dạng gốc (in đậm `**...**`, in nghiêng `*...*`, gạch chân nhấn mạnh, chữ khác màu…) vào **phần ý nghĩa tương đương** trong câu tiếng Việt.
- Nếu việc áp định dạng làm câu dịch **gượng gạo hoặc sai lệch ý nghĩa** → **BỎ QUA ĐỊNH DẠNG ĐÓ**. Chất lượng ngôn ngữ luôn thắng thế.

**Phạm vi xử lý & Lọc nhiễu:**
- **DỊCH ĐẦY ĐỦ:** Toàn bộ nội dung chính, tiêu đề chương/mục, hộp tóm tắt/chính sách, chú thích ảnh, chú thích chân trang, chữ trong bảng biểu, chữ trong các hộp/sơ đồ sẽ tái tạo HTML/CSS, và tiêu đề lặp đầu/cuối trang nếu mang thông tin chương/số trang gốc.
- **BỎ QUA / KHÔNG DỊCH:** Metadata ẩn của PDF, mã nguồn (giữ nguyên), URL/email (giữ nguyên), placeholder `{var}` (giữ nguyên), và **nhiễu của bản scan** (bóng gáy sách, vết ố, dấu thư viện, chữ viết tay ngoài lề không thuộc nguyên tác, mã vạch/ISBN ở trang bản quyền).

### 1.1 Đọc đúng chữ gốc trước khi dịch (đặc thù lớp chữ PDF tiếng Hàn)

Lớp chữ (text layer) của nhiều PDF tiếng Hàn — đặc biệt tài liệu xuất từ **Hancom Office (HWP)** — **thường chứa rất nhiều ký tự vùng riêng (PUA)** thay cho dấu đầu dòng, ngoặc, mũi tên hoặc ký hiệu toán học/thống kê (`α`, `β`, `χ²`, `±`, dấu sao mức ý nghĩa). Luôn đối chiếu ảnh trang khi chữ trích ra có ô vuông hoặc ký tự lạ; **ảnh trang là căn cứ cuối cùng**:
- **Ký tự PUA từ HWP / font Hàn:** hiểu theo **hình dạng trên ảnh trang** (vd ký hiệu thống kê `χ²`, dấu chấm tròn liệt kê, dấu ngoặc, mũi tên), không sao chép ký tự lạ đó vào bản dịch.
- **Chữ Hán (Hanja) chèn trong ngoặc:** văn bản học thuật, kinh tế và luật Hàn Quốc thường kèm chữ Hán trong ngoặc để khử đồng âm (`전(前)분기`, `선(先)행연구`, `소(小)규모`). Dùng chữ Hán đó để xác định đúng nghĩa rồi dịch thuần sang tiếng Việt (*quý trước*, *nghiên cứu trước đây*, *quy mô nhỏ*), **không lặp lại chữ Hán trong ngoặc** trừ khi bài đang bàn trực tiếp về chính chữ Hán đó.
- **Chữ và số toàn khổ / ký hiệu đặc thù:** `１２３`, `％`, `－`, `~` → chuẩn hóa sang `123`, `%`, `-`, `–` trong bản dịch.
- **Trang scan (không có lớp chữ):** đọc trực tiếp từ ảnh trang đã `render`; chữ nhỏ trong bảng hoặc công thức phải phóng to/xem kỹ, **không đoán chữ**. Chữ không đọc được dù đã xem kỹ thì ghi `[chữ không rõ]` đúng chỗ.

---

## 2. Nguyên tắc Dịch thuật Hàn–Việt Học thuật & Văn phong Thích ứng

- **Đọc hiểu trọn câu & trọn đoạn trước khi đặt bút (bắt buộc):** Tiếng Hàn đặt **vị ngữ chính, phủ định và mức độ khẳng định ở cuối câu** (`-지 않는다`, `-는 것은 아니다`, `-에 불과하다`, `-다고 보기 어렵다`) — tuyệt đối không dịch đuổi từ đầu câu kẻo sai ngược ý. Đọc cả đoạn để giữ đúng **chủ ngữ bị lược** và phân biệt chủ đề tương phản (`은/는`) với chủ ngữ tiêu điểm (`이/가`). Phân biệt **`-는데` đặt nền / dẫn nhập** với đối lập (không tự động dịch thành *"nhưng / tuy nhiên"* khi hai vế không mâu thuẫn); khi tách câu nối bằng `-며` / `-고` / `-는데` / `-음에 따라`, chọn từ nối **yếu nhất mà vẫn đúng** (không tự biến liệt kê hay đồng thời thành quan hệ nhân quả). **TUYỆT ĐỐI KHÔNG** làm thay đổi mức độ khẳng định, quan hệ nhân quả, phủ định, điều kiện, phạm vi hay sắc thái rào đón của nguyên tác; không biến tương quan thành nhân quả.
- **Gỡ mệnh đề định ngữ dài (`-(으)ㄴ/는/-(으)ㄹ` + danh từ) & chuỗi danh từ hóa (`-음`/`-기`/`-는 것`, `-화`):** Văn học thuật Hàn rất hay dồn mệnh đề dài trước danh từ (`2022년 하반기부터 2024년 상반기까지 반기별 티켓 1매당 평균 판매 금액`) hoặc nối hàng loạt cụm danh từ Hán–Hàn (`공연시장의 변동가격제 도입에 따른 관객수 및 매출액 변화 분석`). Khi sang tiếng Việt, đưa danh từ trung tâm lên trước rồi chuyển các danh từ hành động sang động từ tự nhiên (*Phân tích biến động lượng khán giả và doanh thu khi áp dụng cơ chế giá linh hoạt trên thị trường biểu diễn*). Lược động từ đệm hình thức (`분석을 수행하다` → *phân tích*, `검토를 진행하다` → *xem xét / rà soát*, `영향을 미치다` → *ảnh hưởng đến*) và phá khung **chuỗi `-화` (`~化`)** cứng nhắc (`고도화` → *nâng cấp cơ cấu*, `활성화` → *kích thích / thúc đẩy*, `내실화` → *nâng cao thực chất*, `현실화` → *điều chỉnh sát thực tế*, `디지털화의 가속화` → *đẩy nhanh chuyển đổi số*).
- **Tránh bẫy từ Hán–Hàn (`한자어`) đồng âm / lệch nghĩa với Hán Việt:** Vì văn bản Hàn hiện đại viết thuần Hangul, cùng một mặt chữ có thể ứng với nhiều gốc Hán khác nhau (`동음이의어`), và nhiều từ Hán–Hàn lệch hẳn nghĩa Hán Việt — luôn xác định nghĩa theo ngữ cảnh chuyên ngành, không lắp âm Hán Việt máy móc:
  - *Đồng âm dễ nhầm:* `인상` = *tăng (giá, lãi suất)* (`引上`, vd `금리 인상` = *tăng lãi suất*) ≠ *ấn tượng* (`印象`); `대비` = *so với* (`對比`) ≠ *chuẩn bị ứng phó* (`對備`).
  - *Giả bằng hữu & từ báo cáo hay cứng:* `검토` → *xem xét / rà soát / đánh giá* (không phải *"kiểm thảo"*); `지적` → *chỉ ra / nêu rõ* (không phải *"chỉ trích"*); `방문` → *đến thăm / chuyến thăm* (không phải *"phỏng vấn"*); `공부` → *học tập* (không phải *"công phu"*); `부담` → *gánh nặng / chi trả* (vd `비용 부담` → *chi trả chi phí*, không lắp *"phụ đảm"*); `소요` → *cần thiết / mất (thời gian, chi phí)* (không phải *"sở yếu"*); `미흡` → *chưa đầy đủ / còn hạn chế*; `차질` → *trở ngại / gián đoạn kế hoạch*; `시사점` → *hàm ý chính sách / gợi ý rút ra*; `제고` → *nâng cao*; `확충` → *mở rộng / tăng cường*; `도출` → *rút ra*; `수립` → *xây dựng / ban hành*; `고찰` → *khảo sát / phân tích sâu*; `선행연구` → *nghiên cứu trước đây / tổng quan nghiên cứu*; `유사` → *tương tự*; `공모` → *phát hành ra công chúng* (tài chính) hoặc *mở đăng ký / tuyển chọn* (chính sách); `추이` → *diễn biến / xu hướng*; `현황` → *thực trạng*; `방안` → *giải pháp / phương án*; `비중` → *tỷ trọng*; `편차` → *độ lệch*; `강건성` → *tính vững / độ bền vững của mô hình* (robustness).
- **Từ vay mượn Hangul (`외래어`) & bẫy Konglish (`콩글리시`):** Văn bản khoa học, kỹ thuật và kinh tế Hàn dùng dày đặc từ ngoại lai viết Hangul (`딥러닝`, `블록체인`, `비트코인`, `게이지`, `모니터링`, `티켓`, `프레임워크`, `클러스터`, `데이터셋`, `인코딩`). **Tuyệt đối không** phiên âm lại theo cách đọc Hangul; quy về thuật ngữ tiếng Việt chuẩn hoặc thuật ngữ tiếng Anh gốc thông dụng trong ngành: `딥러닝` → *học sâu (deep learning)*, `블록체인` → *blockchain*, `게이지` → *chuẩn / gauge* (vật lý), `원-핫 인코딩` → *mã hóa one-hot*, `프롤로그` → *lời mở đầu*, `티켓` → *vé*, `디지털` → *kỹ thuật số*. Cảnh giác **`콩글리시`** (trông như tiếng Anh nhưng khác nghĩa ở Hàn Quốc): `노트북` → *máy tính xách tay (laptop)*, `아파트` → *chung cư / căn hộ*, `핸드폰` → *điện thoại di động*, `스펙` → *hồ sơ năng lực / thông số kỹ thuật*, `클레임` → *khiếu nại khách hàng*, `알바` → *việc làm thêm*, `오피스텔` → *căn hộ văn phòng (officetel)*.
- **Bị động–sai khiến (`피동`·`사동`) & văn phong thích ứng theo thể loại:**
  - Phân biệt đúng hậu tố đồng hình `-이/히/리/기-` giữa **bị động** và **sai khiến** (`보이다` = *hiện ra / được thấy* vs. *cho xem / thể hiện*; `높이다` = *nâng cao*) và tránh dịch rườm rà **bị động kép** (`보여지다`, `되어지다`, `쓰여지다`). Với sai khiến `-게 하다` / `-도록 하다`, phân biệt sắc thái *khiến / làm cho* với *cho phép / tạo điều kiện*. Trong tiếng Việt, cả *bị* (bất lợi) lẫn *được* (tích cực) đều mang tình thái: *bị* chỉ dùng cho tác động bất lợi, còn với câu bị động khách quan/trung tính hoặc sự cố thì **tránh lạm dụng *được*** — chuyển sang câu chủ động hoặc vô nhân xưng (`오류가 발견되었다` → *phát hiện có sai sót*, không viết *"sai sót đã được phát hiện"*).
  - **Văn phong báo cáo (`-임`/`-함`), bài báo (`-다`) & thể loại khác:** đuôi danh từ hóa ngắn gọn (`-제시함`, `-분석 결과임`, `-필요함`) trong gạch đầu dòng/tóm tắt dịch thành câu súc tích, khách quan; bài báo khoa học giữ giọng học thuật trang trọng; riêng **lời tựa / lời phát biểu (`발간사`, `머리말`, `인사말`)** giữ sắc thái trang trọng lịch sự tương ứng, còn khung phỏng vấn, tình huống thực tế và sách phi hư cấu giữ giọng mạch lạc, chuyển từ tượng thanh–tượng hình (`의성어·의태어`) sang tiếng Việt tự nhiên đúng tông.
- **Xử lý ngôi xưng & góc nhìn tác giả:** `본 연구` → *nghiên cứu này*; `본 논문` / `본고` → *bài viết này / nghiên cứu này*; `저자` / `연구진` → *tác giả / nhóm nghiên cứu*; `우리나라` / `국내` → *Hàn Quốc* (hoặc *trong nước Hàn Quốc* khi đối chiếu quốc tế), **không** dịch thành *"nước ta"* / *"trong nước"*.
- **Xử lý mơ hồ:** mơ hồ ngôn ngữ mà ngữ cảnh làm rõ → khử nhập nhằng theo ngữ cảnh; nguyên tác cố ý viết rào đón (`-인 것으로 보인다`, `-할 가능성이 있다`) → giữ đúng mức rào đón, không khẳng định mạnh tay hơn bản gốc (*No Hallucination*).

### 2.1 Ví dụ Tái cấu trúc Học thuật (*Few-shot Reference*)

1. **Mệnh đề định ngữ dài & chuỗi danh từ Hán–Hàn (kinh tế / viện nghiên cứu):**
   - *Gốc:* `본 연구는 공연시장에서 변동가격제 도입이 관객수와 티켓 매출액에 미치는 영향을 실증적으로 분석하고 정책적 시사점을 도출하고자 한다.`
   - *Tự nhiên:* `Nghiên cứu này phân tích thực nghiệm tác động của việc áp dụng cơ chế giá linh hoạt trên thị trường biểu diễn đối với lượng khán giả và doanh thu bán vé, qua đó rút ra các hàm ý chính sách.`
2. **Kết quả hồi quy, thống kê `유의` & đơn vị `%p` (tài chính / KJFS):**
   - *Gốc:* `실증분석 결과, 행사가격 조정 여부는 초과수익률과 통계적으로 유의한 양(+)의 관계를 보였으며, 평균 수익률은 전년 동기 대비 2.4%p 상승하였다.`
   - *Tự nhiên:* `Kết quả phân tích thực nghiệm cho thấy việc điều chỉnh giá thực hiện có mối liên hệ cùng chiều có ý nghĩa thống kê với tỷ suất sinh lời vượt trội, và tỷ suất sinh lời trung bình tăng 2,4 điểm phần trăm so với cùng kỳ năm trước.`
3. **Từ vay mượn Hangul & định ngữ kỹ thuật (kỹ thuật / AI):**
   - *Gốc:* `딥러닝 기반 단기 전력부하 예측 모델의 원-핫 인코딩 입력 구조는 기존 시계열 모형에 비해 예측 오차를 뚜렷하게 감소시켰다.`
   - *Tự nhiên:* `Cấu trúc đầu vào mã hóa one-hot của mô hình dự báo phụ tải điện ngắn hạn dựa trên học sâu đã làm giảm rõ rệt sai số dự báo so với các mô hình chuỗi thời gian truyền thống.`
4. **Rào đón, phủ định bộ phận (`반드시 -은 아니다`) & tương quan vs. nhân quả:**
   - *Gốc:* `이러한 결과는 정보비대칭 해소가 반드시 즉각적인 거래량 증가로 이어지는 것은 아님을 시사하며, 인과관계 규명을 위한 추가 검증이 요구된다.`
   - *Tự nhiên:* `Kết quả này gợi ý rằng việc giảm bất cân xứng thông tin không hẳn lập tức dẫn đến tăng khối lượng giao dịch, và cần kiểm chứng bổ sung để làm rõ quan hệ nhân quả.`
5. **Văn phong báo cáo tóm tắt đuôi `-임`/`-함` & góc nhìn `우리나라`:**
   - *Gốc:* `우리나라 기업의 지배구조 투명성 제고를 위해서는 이사회 독립성 강화 및 소수주주 보호 장치 확충이 필수적임.`
   - *Tự nhiên:* `Để nâng cao tính minh bạch quản trị của doanh nghiệp Hàn Quốc, việc tăng cường tính độc lập của hội đồng quản trị và mở rộng cơ chế bảo vệ cổ đông thiểu số là yêu cầu thiết yếu.`
6. **Hanja trong ngoặc & cụm so sánh thời gian (kinh tế):**
   - *Gốc:* `2024년 상반기 평균 티켓판매액은 전(前)분기 대비 5.3% 증가하였으나, 소규모 공연장의 회복세는 상대적으로 완만한 것으로 나타났다.`
   - *Tự nhiên:* `Doanh thu bán vé trung bình nửa đầu năm 2024 tăng 5,3% so với quý trước; tuy nhiên, đà phục hồi của các nhà hát quy mô nhỏ tương đối chậm.`

### 2.2 Mức độ Khẳng định, So sánh & Nhất quán Thuật ngữ

- **Giữ đúng bậc khẳng định, mỗi từ gốc một cách dịch cố định trong cả tài liệu:**
  - *Độ chắc chắn, phủ định kép (`이중부정`) & nguồn chứng cứ* (yếu → mạnh): `-인 듯하다 / -인 것으로 보인다` → *dường như*; `-다고 한다 / -다고 알려졌다` → *được cho là / theo thông tin dẫn lại* *(trích dẫn gián tiếp, khác khẳng định của tác giả)*; `-일 수 있다 / 가능성이 있다` → *có thể / có khả năng*; `반드시 -은 아니다 / -다고 단정하기 어렵다` → *chưa chắc đã / không hẳn / khó khẳng định* (**không** rút thành *không* hay *không thể*); `-지 않는 것은 아니다 / -지 않다고 할 수 없다` → *không hẳn là không / phần nào có*; `-지 않을 수 없다` → *buộc phải / không thể không*; `-에 불과하다 / -에 지나지 않는다` → *chỉ là / không gì hơn là*; `-는 셈이다` → *coi như / chẳng khác nào*; `-기 마련이다` → *tất yếu / thường sẽ*; `경향이 있다` → *có xu hướng*; `일치하다 / 부합하다` → *phù hợp với*; `시사하다` → *gợi ý*; `나타내다 / 보여주다` → *cho thấy*; `-는 것으로 나타났다 / 확인되었다` → *ghi nhận / kết quả cho thấy / xác nhận*; `입증하다` → *chứng minh* *(chỉ dùng cho suy diễn chặt)*; `판단된다 / 추정된다` → *được đánh giá là / được ước tính là*.
  - *Tương quan vs. nhân quả:* `상관관계 / 관련성` → *tương quan / liên quan*; `영향을 미치다` → *ảnh hưởng đến*; `기여하다` → *góp phần*; `촉진하다` → *thúc đẩy*; chỉ dùng *gây ra / dẫn đến* khi gốc dùng `초래하다 / 유발하다 / 야기하다 / 기인하다`.
  - *Mức độ & thống kê:* `다소 / 약간` → *hơi / phần nào*; `상대적으로 / 비교적` → *tương đối*; `뚜렷하게 / 현저히` → *rõ rệt*; `크게 / 대폭` → *mạnh / đáng kể*; phân biệt `통계적으로 유의하다` (*có ý nghĩa thống kê*) với `유의미하다` (*có ý nghĩa / đáng chú ý*); phân biệt `%p` / `퍼센트포인트` (*điểm phần trăm*) với `%` (*phần trăm*).
  - *Phạm vi, điều kiện & logic quy phạm:* `대체로 / 기본적으로` → *nhìn chung / về cơ bản*; `일정 부분 / 어느 정도` → *ở mức độ nhất định*; `주로` → *chủ yếu*; **phủ định bằng chứng ≠ phủ định tồn tại:** `유의한 차이가 발견되지 않았다 / 확인되지 않았다` (*chưa tìm thấy / không ghi nhận sự khác biệt có ý nghĩa thống kê*, **không** rút thành *"không có sự khác biệt"*); **điều kiện cần vs. đủ:** `-(으)면 된다` (*chỉ cần … là được*, điều kiện đủ) ≠ `-아야(만) / -아야 비로소 / -지 않는 한…지 않는다` (*chỉ khi … mới … / trừ khi …, nếu không thì …*, điều kiện cần), `필요조건` (*điều kiện cần*) ≠ `충분조건` (*điều kiện đủ*), `필요충분조건` → *điều kiện cần và đủ / khi và chỉ khi*; **quy phạm pháp lý Hàn:** `A 내지 B` → *từ A đến B* (tính cả hai đầu); phân biệt `본다 / 간주한다` (*được coi là*, quy ước không bác bỏ được) với `추정한다` (*được suy đoán là*, có thể bác bỏ); `준용한다` → *áp dụng tương ứng* (khác `적용한다` = *áp dụng trực tiếp*); phân biệt nghĩa vụ (`하여야 한다`, hoặc đuôi `한다` trong điều luật) với quyền hạn (`할 수 있다`), và giữ chặt phạm vi `및` (*và*) vs. `또는` (*hoặc*); **biên số học:** `이상` / `이하` / `이내` **tính cả mốc** (*từ X trở lên*, *từ X trở xuống / không quá X*, *trong vòng X*), còn `초과` và `미만` **không tính mốc** (*trên X* / *dưới X*); `각각` → *lần lượt* (giữ đúng thứ tự 1–1); phân biệt `등` liệt kê mở (*… v.v.*) với cụm đóng đủ số lượng (`A, B, C 등 3개 변수` → *3 biến gồm A, B và C*, **không** thêm *v.v.*).
- **Không thêm bớt lực nhấn:** không tự thêm *"rất"*, *"hoàn toàn"*, *"rõ ràng"* khi gốc không có; không lược các từ rào đón, giới hạn phạm vi khi gốc có.
- **Tự rà như biên tập viên trước khi chốt lô/bài:** (1) đọc lướt câu tiếng Việt độc lập với bản Hàn để gọt sạch dấu vết đảo ngược mệnh đề định ngữ, cụm Hán–Hàn/`-화` cứng nhắc, chữ *"nhưng"* thừa do `-는데` và chữ *"được"* thừa ở câu bị động trung tính; (2) kiểm tra lại mọi phép đổi `만`/`억`/`조`, ước lượng có hướng (`여`/`남짓`), dấu phủ định cuối câu, ký hiệu thống kê hay bị lỗi PUA từ HWP (`χ²`, `t`, `p`), và đơn vị (`%p` vs `%`, `mg`/`μg`).

---

## 3. Bản địa hóa, Tên riêng, Đơn vị, Số liệu, Thuật ngữ & LaTeX

### 3.1 Tên riêng, Địa danh & Thuật ngữ

- **Tên người Hàn Quốc:** **KHÔNG phiên Hán Việt** cho tên người Hàn hiện đại! Nếu bài có phần Abstract/header tiếng Anh ghi tên Latin của tác giả, **bắt buộc dùng đúng cách viết đó** (vd *Soo-young Yoon* hoặc *Yoon Soo-young*); nếu không có, dùng **La-tinh hóa chuẩn Hàn Quốc (Revised Romanization)** (vd `김철수` → *Kim Cheol-su*), lần đầu với tên ít quen thuộc có thể kèm Hangul trong ngoặc: *Yoon Soo-young (윤수영)*. *(Chỉ giữ tên Hán Việt đã thành thông lệ lịch sử tiếng Việt cho nhân vật cổ điển nổi tiếng trong tài liệu lịch sử.)*
- **Địa danh Hàn Quốc:** dùng tên quốc tế chuẩn (`서울` *Seoul*, `부산` *Busan*, `인천` *Incheon*, `대구` *Daegu*, `제주` *Jeju*; không phiên Hán Việt kiểu *"Hán Thành"*, *"Phủ Sơn"*); tên quốc gia `한국` / `대한민국` → *Hàn Quốc*, `북한` → *Triều Tiên*.
- **Cơ quan, tổ chức, trường đại học:** dịch nghĩa chuẩn tiếng Việt kèm viết tắt quốc tế quen dùng (`한국은행` → *Ngân hàng Trung ương Hàn Quốc (BOK)*, `한국문화관광연구원` → *Viện Nghiên cứu Văn hóa và Du lịch Hàn Quốc (KCTI)*, `금융감독원` → *Cơ quan Giám sát Tài chính Hàn Quốc (FSS)*, `서울대학교` → *Đại học Quốc gia Seoul (SNU)*); tên tổ chức/đạo luật đặc thù ít gặp lần đầu kèm chữ Hàn gốc trong ngoặc.
- **Tên người, địa danh, thương hiệu nước ngoài viết bằng Hangul** (`아인슈타인`, `뉴욕`, `오이시디`): **trả về tên gốc** (*Einstein*, *New York*, *OECD*).
- **Thuật ngữ chuyên ngành & nhất quán:**
  - Dùng thuật ngữ tiếng Việt chuẩn của từng ngành. Với **khái niệm khoa học/kỹ thuật/tài chính quốc tế**, khi cần đối chiếu chuyên môn ở lần đầu thì mở ngoặc **thuật ngữ tiếng Anh** (nhất là khi bài gốc đã ghi kèm, vd `신주인수권부사채 (BW)` → *trái phiếu kèm chứng quyền (BW)*); chỉ mở ngoặc **tiếng Hàn gốc** ở lần đầu cho thể chế, đạo luật, khái niệm đặc thù Hàn Quốc (vd *tập đoàn gia đình (chaebol — 재벌)*) hoặc khi bài bàn trực tiếp về chính từ đó.
  - **Viết tắt:** viết tắt quốc tế (`GDP`, `OECD`, `ETF`, `KOSPI`, `BW`, `DNN`, `VR`) giữ nguyên; viết tắt Hàn (`한은` → *BOK / Ngân hàng Trung ương Hàn Quốc*, `금감원` → *FSS*) triển khai đầy đủ ở lần đầu theo dạng `Đầy đủ (VIẾT TẮT)`.
  - **Bảng thuật ngữ lũy tiến (`work/glossary.md` — chỉ dùng khi tài liệu phải chia lô dịch):**
    - *Quy tắc Vàng & 6 nhóm bắt buộc ghi:* (1) thuật ngữ trục chính có ≥ 2 cách dịch hợp lệ; (2) viết tắt / ký hiệu khái niệm của bài; (3) tên người, địa danh, tổ chức đã chốt cách viết Latin/dịch nghĩa; (4) khái niệm đặc thù Hàn Quốc cố tình giữ chú thích gốc; (5) từ đa nghĩa mang nghĩa hẹp trong bài kèm nhãn ngữ cảnh; (6) **tiêu đề lặp đầu/cuối trang (`[HEADER]`/`[FOOTER]`)** lặp qua nhiều trang (chỉ ghi phần chữ lặp hoặc mẫu chung, vd `- [FOOTER] N쪽 → Trang N`).
    - *Định dạng:* mỗi mục 1 dòng `- <tiếng Hàn gốc> → <tiếng Việt dùng lại>` kèm `[đã chú thích lần đầu]` hoặc nhãn ngữ cảnh nếu cần; Lô 1 khoảng `15–35` mục, mỗi lô sau ghi nối `5–15` mục mới, **không sửa đè** mục đã chốt.

### 3.2 Số liệu, Đơn vị, Ngày tháng & Dấu câu

- **Số lớn `만` / `억` / `조`:** quy đổi chính xác (`만` = 10⁴, `억` = 10⁸, `조` = 10¹²): `5만 명` → *50.000 người*; `3.5억 원` → *350 triệu won*; `12조 원` → *12 nghìn tỷ won*. Luôn kiểm tra lại bậc số sau khi quy đổi.
- **Mốc thời gian, ước lượng có hướng & so sánh kinh tế:** `1분기`..`4분기` → *Quý 1*..*Quý 4*; `상반기` / `하반기` → *nửa đầu năm* / *nửa cuối năm*; `전년 동기 대비` → *so với cùng kỳ năm trước*; `전분기 대비` → *so với quý trước*; `전월 대비` → *so với tháng trước*; `N배` → *gấp N lần*. **Ước lượng có hướng:** `여` / `남짓` → *hơn / nhỉnh hơn* (`200여 명` → *hơn 200 người*, không dịch *"khoảng"*); `가까이` / `육박` → *gần / sát mốc*; khác `약` / `내외` / `안팎` → *khoảng*.
- **Định dạng số & tiền tệ:** trong văn xuôi, bảng và nhãn sơ đồ Nhóm A dùng dấu `.` phân cách hàng nghìn, dấu `,` thập phân (`1.234,56`); khoảng tin cậy, tọa độ dùng `;` giữa các số (`[0,42; 0,89]`). **Giữ nguyên dấu chấm (`.`)** bên trong công thức LaTeX, số hiệu mục (`Mục 2.1.3`), số phiên bản (`v3.2`) và mã tiêu chuẩn (`KS`, `ISO 9001`). Tiền tệ: `원` → *won* (KRW), đặt sau số.
- **Đơn vị đo:** đơn vị hệ mét (`km`, `mm`, `kg`, `mg`, `μg`, `mL`, `℃`) giữ ký hiệu chuẩn; đối chiếu ảnh trang từng con số và đơn vị. Đơn vị truyền thống Hàn (`1평` ≈ 3,31 m²): giữ đơn vị gốc rồi quy đổi trong ngoặc ở lần đầu (vd *30 pyeong (khoảng 99,2 m²)*; trong bảng nhiều ô thì giữ gọn trong ô và ghi 1 dòng chú thích quy đổi dưới bảng).
- **Ngày tháng:** `2024년 5월 9일` → *ngày 9/5/2024*; `2022~2024년` → *giai đoạn 2022–2024*.
- **Dấu câu:** chuyển hết sang dấu câu tiếng Việt: dấu giữa `·` → dấu phẩy `,` hoặc `và` / dấu gạch ngang `-` tùy ngữ cảnh (`관객수·매출액` → *lượng khán giả và doanh thu*); `~` chỉ khoảng → `–` (`10–20%`, `2022–2024`); ngoặc kép `「」` `‘’` `“”` → `“ ”` (lồng trong: `‘ ’`); tên sách, báo, tác phẩm trong `《》` `『』` → *in nghiêng*; tên bài, mục nhỏ trong `〈〉` → ngoặc kép `“ ”` hoặc tiêu đề in đậm khi là nhãn mục (như `〈요약〉` → **Tóm tắt**); nhãn `<표 1>`, `[그림 3-1]` bỏ ngoặc góc/vuông khi chuyển sang tiếng Việt thành **Bảng 1**, **Hình 3-1**. Không để sót dấu câu toàn khổ trong bản dịch (trừ phần chữ gốc giữ nguyên trong Tài liệu tham khảo).

### 3.3 Trích dẫn, Tài liệu tham khảo & Công thức LaTeX

- **Trích dẫn & tiền tố:** `[1]`, `[3-5]` giữ nguyên; `(김철수 외, 2020)` / `(김철수 등, 2020)` → *(Kim Cheol-su và cộng sự, 2020)*; `(Smith et al., 2021)` → *(Smith và cộng sự, 2021)*; `<그림 1>`, `[그림 3-1]`, `그림 1`, `도표 1`, `부도 1` → *Hình 1*, *Hình 3-1*, *Biểu đồ 1*, *Phụ hình 1*; `사진 1` → *Ảnh 1*; `<표 2-1>`, `[표 1]`, `표 1`, `부표 1` → *Bảng 2-1*, *Bảng 1*, *Phụ bảng 1*; `식 (1)` / `수식 (1)` → *Công thức (1)* (hoặc *Phương trình (1)*); `제X장` → *Chương X*; `제X절` → *Mục X*; `부록` → *Phụ lục*; `주:` / `자료:` / `출처:` dưới bảng/hình → *Ghi chú:* / *Nguồn:*.
- **Khung bài báo tạp chí:** `요약` / `초록` / `국문요약` → *Tóm tắt*, `주제어` / `핵심어` / `키워드` → *Từ khóa*, `투고일` / `접수일` → *Ngày nhận bài*, `심사일` / `수정일` → *Ngày chỉnh sửa*, `게재확정일` → *Ngày chấp nhận đăng*, `교신저자` → *Tác giả liên hệ*, `제1저자` → *Tác giả chính*, `사사` / `감사의 글` → *Lời cảm ơn*.
- **Phần tiếng Anh song song:** Phần tiếng Anh đi kèm bài (tiêu đề, `Abstract`, `Keywords`, tên tác giả và đơn vị bằng tiếng Anh) là bản tương đương của phần tiếng Hàn đã dịch: giữ nguyên tiếng Anh, không dịch lại. Chỉ dịch khi bài không có phần tiếng Hàn tương ứng.
- **Tài liệu tham khảo (`참고문헌` / `인용문헌`):** **KHÔNG DỊCH** và **giữ nguyên chữ gốc** toàn bộ thông tin thư mục (tác giả, năm, tiêu đề, tạp chí/NXB, tập/số/trang, DOI/ISBN/URL) để người đọc tra cứu được; giữ y hệt định dạng in đậm/in nghiêng gốc và đầy đủ DOI/URL để Bước 3 tạo liên kết. Với mục bằng tiếng Hàn, **thêm bản dịch tiêu đề trong ngoặc vuông** ngay sau tiêu đề gốc (vd `“변동가격제가 공연단체 매출에 미친 영향 분석” [Phân tích tác động của cơ chế giá linh hoạt đến doanh thu đơn vị biểu diễn]`). Mục tiếng Anh giữ nguyên, không thêm gì. Chú thích chân trang chỉ ghi nguồn theo cùng quy tắc; chú thích có lời giải thích thì dịch lời giải thích, giữ nguyên phần thư mục.
- **Ký hiệu & Công thức toán học trong `work/translated.md`:** Đối chiếu ảnh trang để không sai chữ Hy Lạp (`α`, `β`, `μ`, `Δ`, `χ²`), ký hiệu toán (`±`, `≤`, `≥`), chỉ số hóa học (`CO₂`, `Fe³⁺`) — đặc biệt khi PDF xuất từ HWP biến ký hiệu thành PUA. Dùng `\( ... \)` cho inline math; `\[ ... \]` cho block math (dùng môi trường LaTeX như `\begin{bmatrix}...\end{bmatrix}` cho ma trận; không dùng chữ/bảng thường giả lập công thức). **TUYỆT ĐỐI KHÔNG** bọc LaTeX trong backticks hay `<code>`/`<pre>`. **KHÔNG** định nghĩa macro (`\newcommand`, `\renewcommand`, `\def`, `\let`, `\newenvironment`...) và **KHÔNG** dùng lệnh riêng của MathJax (`\mmlToken`, `\bbox` — đóng khung dùng `\boxed{...}`, `\require`); khi câu văn nhắc tên một lệnh LaTeX, bọc trong backticks để Bước 3 chuyển thành `<code>`. Chữ Hàn bên trong công thức dịch sang tiếng Việt và bọc bằng `\text{...}` (`\( R = \text{doanh thu thực tế} \)`); **chừa khoảng trắng quanh `<` và `>`** (`\( x < y \)`) và viết `\%` cho ký hiệu phần trăm trong LaTeX.

---

## 4. Quy chuẩn Định dạng Tệp Trung gian `work/translated.md` (Tối ưu Chất lượng & Token)

Để Bước 2 vừa giữ nguyên chất lượng bản dịch vừa **không lãng phí output token**:

1. **Thẻ phân ranh trang tối giản:** Bọc nội dung từng trang trong cặp thẻ comment:
   ```markdown
   <!-- p:1 -->
   [HEADER] Báo cáo nghiên cứu — Chương 1 [/HEADER]
   # Tiêu đề chính của tài liệu...
   ... nội dung tiếng Việt đã dịch ...
   [CALLOUT]
   **Hộp 1:** Nội dung hộp ghi chú có thể gồm nhiều đoạn hoặc công thức...
   [/CALLOUT]
   [FIG: fig_p1_1.png]
   Hình 3-1: Chú thích đầy đủ lấy từ PDF gốc...
   [FIG-LABELS] 관객수 (명) → Lượng khán giả (người); 매출액 → Doanh thu [/FIG-LABELS]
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
     - Xác định vị trí bằng `page` và `box` trong `manifest.json`, rồi đối chiếu nhãn/số in trên hình (①, *(a)*…) và số hình trong chú thích (`<그림 1>`, `[그림 3-1]`) nếu có. Phải quan sát bản gốc để đặt vị trí được chính xác.
   - `[FIG-LABELS] ... [/FIG-LABELS]`: **đặt lồng bên trong `[FIG: ...] ... [/FIG]`**, ngay sau chú thích (nếu hình không có chú thích gốc thì đặt trực tiếp bên trong `[FIG: ...] ... [/FIG]` làm nội dung duy nhất), ghi các cặp **gốc → dịch** của nhãn chữ trên ảnh Nhóm B (tên trục, chú giải, tên khối/bộ phận, chữ trên ảnh chụp) theo thứ tự đọc trên hình (có thể xuống nhiều dòng nếu ảnh có nhiều nhãn/panel). Nhãn tiếng Hàn và nhãn tiếng Anh trên hình đều dịch sang tiếng Việt (vế trái ghi đúng chữ gốc như in trên hình). Không dịch số, đơn vị, ký hiệu biến, chữ đánh dấu hình con (*(a)*, *(b)*, *①*, *②*), tên sản phẩm/thương hiệu/mã model bằng chữ Latin, mã hiệu/URL; tên riêng Hàn ghi theo dạng Latin đã chốt ở Mục 3; nhãn lặp chỉ ghi 1 lần; không còn nhãn nào cần dịch thì bỏ thẻ này. Ở Bước 3 khối này thành dòng in nghiêng cuối `<figcaption>`; skill không sửa chữ bên trong ảnh. **Tuyệt đối không dùng CSS đè chữ lên ảnh trong HTML** (`si_layout.md` Mục 4).
   - `[DIAGRAM-A] ... [/DIAGRAM-A]`: sơ đồ/biểu đồ đơn giản Nhóm A (kèm trọn vẹn nhãn chữ, quan hệ và chú thích sơ đồ đã dịch để Bước 3 dựng HTML/CSS).
     - **Chọn Nhóm A hay B theo NỘI DUNG hình, không theo `source`:** hình mà phần lớn là **chữ trong ô/hộp (node) nối bằng mũi tên, đường kẻ hoặc hình khối đơn giản** (lưu đồ, cây quyết định, sơ đồ bậc/bước, chu trình, sơ đồ tổ chức, hộp danh sách có màu) là **Nhóm A, kể cả khi `manifest.json` ghi `"raster"`/`"hybrid"`** — dùng `[DIAGRAM-A]` thay cho `[FIG]`, dịch đủ mọi chữ trên hình, **không** dùng `[FIG-LABELS]` cho hình này. Chỉ giữ Nhóm B khi hình là ảnh chụp, biểu đồ số liệu (trục, điểm, cột, đường cong), hình giải phẫu/bản đồ, hoặc có nhiều biểu tượng/hình vẽ minh họa mà HTML/CSS không vẽ lại đẹp được.
     - Ghi trong khối theo thứ tự đọc của hình: từng ô (vị trí hàng–cột, nhãn tiêu đề, nội dung, màu nhấn nếu có ý nghĩa như xanh/cam/đỏ), rồi **liệt kê đủ mọi đường nối** dạng `ô A → ô B` kèm chữ trên đường nối (*Có/Không*, *Cải thiện*…), kể cả đường quay lui, hợp nhánh, rẽ nhánh và nối xa. Chữ trên hình nhỏ khó đọc: mở xem trực tiếp ảnh đã tách `fig_pX_Y.png` (rõ hơn ảnh cả trang) để đọc, **không đoán chữ**.
   - `[CALLOUT] ... [/CALLOUT]`: hộp định lý/định nghĩa/ví dụ/ghi chú/cảnh báo nổi bật (có thể chứa nhiều đoạn, công thức, danh sách).
   - `[FN] ... [/FN]`: khối chú thích cuối của trang `p` (thường gồm nhiều mục/dòng tác giả, địa chỉ, ghi chú).
   - `[TBL-IMG: fig_pX_Y.png]` *(thẻ đơn nội tuyến — không cần thẻ đóng)*: ảnh nhỏ đặt trực tiếp trong ô bảng Markdown.
   - Bảng biểu: viết bằng bảng Markdown chuẩn (hoặc phác rõ hàng/cột gộp ô `colspan`/`rowspan` nếu bảng phức tạp).
3. **Xử lý câu vắt qua ranh giới hai trang (cross-page split sentence — KHÔNG dịch chém cụt ngữ pháp):**
   - Trong file PDF tiếng Hàn (vị ngữ và phủ định nằm cuối câu), một câu thường bắt đầu cuối Trang `N` và kết thúc đầu Trang `N+1`. Bắt buộc phải nhìn trọn vẹn cả câu để dịch trước khi tách, rồi đặt `<!-- cont -->` ở cuối Trang `N` (sát ngay sau mảnh câu đầu, trước `[FN]`/`[FOOTER]`) và đầu Trang `N+1` (sát ngay trước phần câu còn lại, sau `[HEADER]`); chia câu tiếng Việt tại ranh giới cụm từ/mệnh đề tự nhiên sao cho mỗi mảnh ứng xấp xỉ phần chữ gốc trên trang đó, để Bước 3 điều chỉnh thiết kế nối tiếp mạch đọc tự nhiên.
   - **Lưu ý — Các trường hợp KHÔNG tính là câu vắt ngang ranh giới (không thêm `<!-- cont -->`):**
     - Câu gốc kết thúc bằng `.` `!` `?` `…` `。`, kể cả khi đi kèm ngoặc kép `”` `」` hay ngoặc đơn `)` đóng lại phía sau (vì câu đã trọn ý).
     - Các dòng tiêu đề (`Heading`) hoặc mục liệt kê (gạch đầu dòng ngắn, gồm cả dòng kết thúc bằng `-임`/`-함` trong báo cáo tóm tắt) nằm ở đáy trang: không có dấu `.` kết thúc nhưng không vắt nội dung sang trang sau.
4. **Dịch súc tích cho hộp thiết kế hẹp (Thiết thực cho Bảo toàn Thiết kế):**
   - **Tiếng Việt thường dài hơn tiếng Hàn:** đối với **nhãn nút, tiêu đề cột bảng hẹp, `badge`, thẻ thông số ngắn**, diễn đạt **chính xác nhưng cô đọng nhất có thể** để Bước 3 đặt vừa khung thiết kế gốc: ưu tiên dùng **ký hiệu/từ viết tắt đã định nghĩa trong bài** (vd `RMSE`, `SD`, `CI`, `GDP`, `ETF`, `BW`) hoặc lược từ nối thừa, **tuyệt đối không đổi sang thuật ngữ khác làm mất tính nhất quán với thân bài** và **không cắt từ khóa bản chất của đại lượng** (vd *trung bình* vs *trung vị*, *đã điều chỉnh* vs *chưa điều chỉnh*). Nếu tên cột vẫn dài, giữ nguyên thuật ngữ chuẩn để Bước 3 xử lý bằng ngắt dòng hoặc cuộn ngang bảng.
   - Với văn xuôi thông thường trong đoạn văn chính, vẫn ưu tiên sự trôi chảy và đầy đủ sắc thái học thuật là số 1.
