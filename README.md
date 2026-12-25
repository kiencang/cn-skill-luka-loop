# cjk-skill-luka-loop

Skill cho **Gemini Task**: dịch tài liệu PDF **tiếng Trung (giản thể và phồn thể), tiếng Nhật và tiếng Hàn (CJK)** sang trang HTML tiếng Việt, giữ nguyên bố cục, hình ảnh và công thức. Đây là bản CJK (Trung–Nhật–Hàn) của [skill-luka-loop](https://github.com/kiencang/skill-luka-loop) (bản dịch Anh–Việt).

> [!WARNING]
> **Phiên bản thử nghiệm.** Skill đang trong giai đoạn thử nghiệm, có thể còn lỗi và sẽ thay đổi trong các bản sau. Hãy đối chiếu bản dịch với tài liệu gốc trước khi sử dụng.

> [!TIP]
> ### ⬇️ Tải Skill CJK Luka Loop: [cjk-skill-luka-loop.zip](https://github.com/kiencang/cjk-skill-luka-loop/releases/latest/download/cjk-skill-luka-loop.zip)
> ![Tổng lượt tải](https://img.shields.io/github/downloads/kiencang/cjk-skill-luka-loop/total?label=L%C6%B0%E1%BB%A3t%20t%E1%BA%A3i&color=brightgreen)<br>
> Luôn là bản mới nhất. Tải tệp này về máy, **không cần giải nén**, rồi tải lên Gemini Task theo [hướng dẫn cài đặt](#cài-đặt-skill) bên dưới.

> [!IMPORTANT]
> Người dùng không nên tải lên nội dung vi phạm bản quyền hoặc các chính sách khác của Google. Xem thêm chính sách của Google tại đây: [https://policies.google.com/terms/generative-ai/use-policy](https://policies.google.com/terms/generative-ai/use-policy)

## Ưu điểm chính
- Hỗ trợ **3 ngôn ngữ Đông Á (CJK)**: **tiếng Trung** (giản thể 简体 & phồn thể 繁體), **tiếng Nhật** (日本語) và **tiếng Hàn** (한국어), kể cả bản scan và sách in chữ dọc;
- **Bộ chỉ dẫn dịch học thuật tách riêng cho từng ngôn ngữ** (tự động nạp đúng 1 bộ quy tắc theo ngôn ngữ tài liệu): tiếng Trung (phiên Hán Việt, Đông y, `万`/`亿`, đơn vị truyền thống), tiếng Nhật (lọc Furigana, tên riêng Romaji, niên hiệu & năm tài khóa `年度`, `万`/`億`/`兆`, từ vay mượn Katakana), tiếng Hàn (xử lý ký tự lỗi từ HWP, tên riêng La-tinh hóa chuẩn, `만`/`억`/`조`, từ vay mượn Hangul);
- Rất **nhỏ gọn**, chỉ khoảng 300 KB, dễ dùng với cả người không rành về công nghệ;
- Tận dụng được **ngưỡng miễn phí cao** của Gemini, tài khoản trả phí hay miễn phí đều dùng được;
- Bảo toàn **định dạng tốt**, bao gồm bố cục, hình ảnh & công thức toán học phức tạp;
- Có thể **dịch liền mạch** nguyên một cuốn lên đến 500 trang(*), giữ thuật ngữ thống nhất xuyên suốt trong quá trình dịch;
- Có thể **chia cuốn sách lớn thành các chương** nhỏ hơn khi được yêu cầu (xem thêm [Câu lệnh cần biết](#câu-lệnh-cần-biết) bên dưới);
- **Xuất file PDF** giữ nguyên cấu trúc như file HTML (nên xuất bằng trình duyệt Chrome để cho chất lượng tốt nhất).

> [!NOTE]
> (*) Việc dịch dài trong một lượt cả 500 trang không được khuyến nghị trên tài khoản miễn phí do giới hạn về tài nguyên. Với kiểu tài khoản này bạn chỉ nên dịch dài liên tục trong một lượt tối đa **100 trang** & tổng số trang dịch trong một ngày cũng không nên quá **300 trang**. Ngoài ra nếu muốn sớm có tài liệu để đọc, bạn nên chia cuốn sách thành các chương để dịch dần.

## Thông tin thêm
- Skill **không sửa chữ nằm bên trong ảnh** chụp hoặc biểu đồ phức tạp: nhãn chữ trên hình được dịch và ghi ngay dưới hình *(các sơ đồ đơn giản dạng ô và mũi tên vẫn được dựng lại hoàn chỉnh bằng tiếng Việt)*;
- Bản scan, nhất là sách cũ in chữ dọc, khó đọc hơn PDF có sẵn lớp chữ, nên chất lượng có thể thấp hơn và cần đối chiếu kỹ hơn;
- Tốc độ dịch dao động trong khoảng 20 - 40s / trang, con số thực tế còn tùy thuộc mức độ phức tạp của nội dung;
- Với cuốn sách dài, người dùng có thể giao nhiệm vụ cho Gemini Task sau đó tắt máy làm việc khác, vài tiếng sau vào lại nhận kết quả;
- Ở thời điểm hiện tại, dịch 100 trang hết khoảng 5% ngưỡng tuần trên tài khoản miễn phí. Con số có thể thay đổi tùy theo chính sách của Gemini;
- Khi dịch các file ngắn, bản dịch thường xuất hiện ngay trong luồng làm việc để bạn đọc được ngay. Đối với các file dài, ví dụ trên 40 trang, Gemini có thể trả về luôn file tải về, khi click vào sẽ thấy mã HTML, mọi người cần tải file về ở góc bên phải & mở bằng bất kỳ trình duyệt nào (Chrome, FireFox, v.v..) đều được để đọc nó;
- Ảnh hưởng của model có tác động đáng kể đến chất lượng đầu ra của bản dịch, đặc biệt là trên các tài liệu khó, nhiều hình & hình phức tạp. Hãy sử dụng model tốt nhất trong khả năng của bạn.

## Câu lệnh cần biết
Bấm nút sao chép ở góc mỗi khung rồi dán vào ô nhập của Gemini Task.

### Dịch giữ nguyên định dạng
Chọn câu lệnh tương ứng với ngôn ngữ tài liệu của bạn:

**Tiếng Trung:**
```text
Dịch tài liệu tiếng Trung này sang tiếng Việt.
```

**Tiếng Nhật:**
```text
Dịch tài liệu tiếng Nhật này sang tiếng Việt.
```

**Tiếng Hàn:**
```text
Dịch tài liệu tiếng Hàn này sang tiếng Việt.
```

Mặc định công cụ sẽ dịch giữ định dạng như bản gốc. Bạn vẫn có thể chỉ gõ ngắn gọn `Dịch sang tiếng Việt.` (skill có sẵn cơ chế tự nhận diện ngôn ngữ), nhưng **nên ghi rõ ngôn ngữ nguồn** như trên để Gemini kích hoạt đúng `cjk-skill-luka-loop` (nhất là khi cài cùng bản Anh–Việt `skill-luka-loop`) và nạp đúng bộ quy tắc ngay từ đầu, đặc biệt với tài liệu scan.

### Chia sách thành các chương
```text
Chia cuốn sách này thành các chương.
```
Để chia tài liệu lớn thành các phần nhỏ hơn, và dịch dần thay vì dịch luôn cả cuốn (xem thêm [Cách chia một cuốn sách lớn thành các chương](#cách-chia-một-cuốn-sách-lớn-thành-các-chương)).

## Task là cái gì vậy?
Ngày 04/12/2026, Gemini Task mở rộng quy mô cho tất cả các kiểu tài khoản (bao gồm cả miễn phí), mà trước đây chỉ gói từ Gemini Pro (20$/tháng) trở lên mới có.

Và một việc mà bạn có thể làm với Task (Nhiệm vụ) đó là dịch.

Task cung cấp một máy tính ảo để người dùng có thể thực thi các công việc phức tạp gần tương tự trên chính máy cá nhân, do vậy chúng ta được cung cấp **sức mạnh lớn hơn** & **an toàn hơn**.

Một khác biệt đáng kể nữa giữa Gemini Task và khung chat thông thường đó là khả năng hoàn thành nhiệm vụ ngay cả khi bạn tắt máy, vì nhiệm vụ được thực hiện riêng trên máy ảo của Gemini cho đến khi hoàn thành, không phụ thuộc vào việc chờ đợi câu trả lời như khung chat thông thường.

Tiếp theo là các bước cần thao tác để nhập Skill cho Gemini, giúp bạn dịch các tài liệu khoa học từ tiếng Trung, tiếng Nhật hoặc tiếng Hàn sang tiếng Việt dễ dàng hơn.

## Cài đặt Skill

### Video hướng dẫn
Video dưới đây làm mẫu với bản Anh–Việt `skill-luka-loop`; các bước cài và dùng bản CJK giống hệt, chỉ khác tên tệp. Bạn có thể xem video ngắn này hoặc đọc hướng dẫn từng bước bên dưới.

<p align="center">
  <a href="https://www.youtube.com/watch?v=Wzdwne1zf5I">
    <img src="https://img.youtube.com/vi/Wzdwne1zf5I/maxresdefault.jpg" alt="Video hướng dẫn cài và dùng skill-luka-loop (bản Anh–Việt)" width="640">
  </a>
   <br><em>Bấm vào ảnh để xem video hướng dẫn trên YouTube.</em>
</p>

### Bước 1: Truy cập trang chính thức
Địa chỉ: [https://gemini.google.com/](https://gemini.google.com/)

Bấm chọn **Tùy chỉnh** > **Kỹ năng** > **Tạo**.

<p align="center">
  <img src="images/01.png" alt="Bước 1: Tùy chỉnh > Kỹ năng > Tạo">
</p>

### Bước 2: Bấm Tải lên > Chọn tệp
Ở bước này bạn chọn tệp `cjk-skill-luka-loop.zip` vừa tải xuống khi nãy.

<p align="center">
  <img src="images/02.png" alt="Bước 2: Tải lên > Chọn tệp">
</p>

### Bước 3: Cuối cùng bấm `Tạo` để nhập Skill vào Gemini

<p align="center">
  <img src="images/03-02.png" alt="Bước 3: bấm Tạo">
</p>

Bạn thấy thông báo: `Đã tạo kỹ năng` là OK. F5 lại trang bạn sẽ thấy Skill đã được cài đặt.

## Dịch tài liệu

<p align="center">
  <img src="images/04-01.png" alt="Dịch với Skill đã nạp">
</p>

Bây giờ bạn vào mục `Nhiệm vụ` (Task) trên Gemini, tải lên một file PDF và nhập câu lệnh theo ngôn ngữ tài liệu (ví dụ: `Dịch tài liệu tiếng Nhật này sang tiếng Việt.`, hoặc ngắn gọn `Dịch sang tiếng Việt.`) là nó sẽ tạo trang HTML bản dịch cho bạn. HTML là định dạng web, mở được bằng bất kỳ trình duyệt nào (Chrome, Safari, Cốc Cốc, Firefox, v.v..).

Khi xong, bạn có thể đọc bản dịch ngay trong luồng làm việc của Gemini Task, hoặc tải file `.html` về và mở bằng trình duyệt. Nếu cần bản PDF, mở file bằng Chrome hoặc Edge, nhấn Ctrl+P rồi chọn **Lưu dưới dạng PDF**: mỗi trang của bản dịch thành đúng một trang PDF, cùng kích thước như trên màn hình.

> [!TIP]
> Để Skill nạp nhanh hơn bạn có thể chỉ đích danh Skill cần dùng (vì một tài khoản có thể có nhiều Skill) bằng cách gõ `@` rồi chọn `cjk-skill-luka-loop`.

<details>
<summary><b>Dùng tài khoản Gemini trả phí?</b></summary>
<br>

- Đối với tài khoản Gemini trả phí, ở **giao diện mới nhất**, Google gộp chung cả tính năng Chat và Task nên bạn không cần thực hiện việc chuyển, cứ thế dùng luôn. Chỉ việc tải file lên, gõ `@` để gọi Skill, và nhập câu lệnh.
- Ở một số tài khoản trả phí vẫn còn giao diện cũ, cách gọi Skill lại hơi khác, bạn có khu vực Task (hoặc tên cũ là Spark) riêng, phải bấm vào đó mới vào được (tài khoản miễn phí thì nút Chat (Trò chuyện) và Task (Nhiệm vụ) nằm ngay giao diện chính). Sau khi vào Task, Skill được gọi bằng dấu `/` chứ không phải `@`.

<p align="center">
  <img src="images/08.png" alt="Cách vào Task ở Gemini trả phí">
   <br><em>Cách vào Task ở Gemini trả phí.</em>
</p>

</details>

## Cách chia một cuốn sách lớn thành các chương
Nếu muốn chia một cuốn sách lớn thành các phần nhỏ hơn, bạn hãy gửi yêu cầu: `Chia cuốn sách này thành các chương.`

<p align="center">
  <img src="images/05-01.png" alt="Ví dụ chia một cuốn sách tiếng Trung thành các chương">
   <br><em>Ví dụ chia một cuốn sách tiếng Trung thành các chương.</em>
</p>

Tính năng này đặc biệt hữu ích nếu bạn chỉ muốn dịch một hoặc vài chương cụ thể trong cuốn sách.

Giới hạn dung lượng file PDF tải lên qua giao diện của Gemini Task ở thời điểm hiện tại là **45MB** (đây là giới hạn của bản thân Gemini Task không phải giới hạn của `cjk-skill-luka-loop`). Nếu sách của mọi người lớn hơn dung lượng này, cách tốt nhất là chia nó ra, cách chia đơn giản nhất là bật file PDF bằng trình duyệt, nhấn Ctrl + P, rồi chọn khoảng trang muốn lấy.

> [!NOTE]
> Lượt đầu tiên xử lý, máy ảo của Gemini sẽ phải tải file Skill về nên sẽ hơi chậm, các lượt sau cùng phiên đó sẽ nhanh hơn.

## Ngưỡng hay hạn mức sử dụng là gì?
Mỗi tài khoản Gemini đều có ngưỡng sử dụng nhất định, bất kể là miễn phí hay trả phí. Mọi người có thể vào mục này để biết mình đã sử dụng bao nhiêu, và còn lại bao nhiêu:

<p align="center">
  <img src="images/07.png" alt="Ngưỡng hay hạn mức sử dụng là gì?">
   <br><em>Xem hạn mức sử dụng của bạn.</em>
</p>

Có 2 thông tin:
- **Hạn mức sử dụng hiện tại**: mỗi 5h nó lại làm mới, con số % cho biết bạn đang dùng bao nhiêu, và thời điểm nào thì được cấp lại;
- **Hạn mức hàng tuần**: cái này thì phải một tuần Gemini mới reset lại, con số cho biết bạn đã dùng bao nhiêu so với hạn mức tuần của bạn & có cả thông tin ngày cấp mới;

Để dễ hiểu thì hạn mức sử dụng giống như kiểu hồi sinh viên mọi người được bố mẹ cho bao nhiêu tiền để dùng vậy, và trong khoảng thời gian nhất định chỉ được phép dùng ngần ấy thôi.

## Quản lý Skill

### Xóa Skill
Nếu muốn xóa Skill, bạn vào mục `Tùy chỉnh` > `Kỹ năng` và xóa nó đi. Khi xóa Skill các tính năng của cjk-skill-luka-loop sẽ không áp dụng cho tài khoản của bạn nữa. Nôm na thì nó giống như mình gỡ một phần mềm khỏi máy tính vậy.

<p align="center">
  <img src="images/06-01.png" alt="Xóa Skill">
   <br><em>Xóa Skill.</em>
</p>

### Cập nhật Skill
> [!TIP]
> Skill không tự động cập nhật, nếu bạn muốn cập nhật lên phiên bản mới nhất của `cjk-skill-luka-loop`, đầu tiên bạn hãy xóa phiên bản cũ trước, rồi [tải](https://github.com/kiencang/cjk-skill-luka-loop/releases/latest/download/cjk-skill-luka-loop.zip) và tải lên phiên bản mới là được.

### Phiên bản
Phiên bản của Skill ghi trong tệp `version.txt` nằm ngay trong gói tải về; các thay đổi của từng phiên bản xem ở [CHANGELOG.md trên GitHub](https://github.com/kiencang/cjk-skill-luka-loop/blob/main/CHANGELOG.md).

## Nguồn gốc
`cjk-skill-luka-loop` là bản dịch Trung–Nhật–Hàn (CJK) của [skill-luka-loop](https://github.com/kiencang/skill-luka-loop), vốn là bản chuyển sang Gemini Task của [Luka-Loop](https://github.com/kiencang/Luka-Loop); các dự án dùng chung bộ tách hình và quy trình dịch. Bộ tách hình và bộ chia sách ở đây được bổ sung để nhận chú thích hình, bảng, mục lục và tên tệp tiếng Trung (`图1`, `表1`…), tiếng Nhật (`図1`, `第1-1-1図`, `（図1）`…) và tiếng Hàn (`<그림 1>`, `[그림 3-1]`, `<표 2-1>`…).

## Tuyên bố từ chối trách nhiệm
Công cụ này có thể được sử dụng cho mục đích nghiên cứu và học tập cá nhân.

> [!CAUTION]
> Bản dịch do AI tạo nên có thể có sai sót; với tài liệu y khoa, pháp lý hoặc có số liệu quan trọng, hãy đối chiếu với bản gốc trước khi sử dụng.

`cjk-skill-luka-loop` cũng như người phát triển nó không đưa ra bất kỳ bảo đảm rõ ràng hay ngụ ý nào, cũng như không tuyên bố rằng công cụ sẽ vận hành hoàn hảo, chính xác hoặc cập nhật. Người phát triển sẽ không chịu trách nhiệm cho bất kỳ tổn thất hay thiệt hại nào phát sinh trực tiếp hoặc gián tiếp liên quan đến hoặc phát sinh từ việc sử dụng công cụ này.

Nếu tài liệu gốc của bạn đã có bản dịch tiếng Việt, hãy luôn ưu tiên tìm mua bản dịch do con người thực hiện thay vì sử dụng bản dịch của AI.

---

## Thông tin kỹ thuật & giấy phép

<details>
<summary><b>Về bộ tách hình</b></summary>
<br>

Công cụ dùng PyMuPDF trước, vì đó là thư viện gốc bên Luka-Loop và đã được tối ưu để tách hình chính xác. Nếu máy ảo không cài được PyMuPDF, công cụ tự chuyển sang **bộ dự phòng** (pypdf + pdfplumber + Pillow + pdftoppm) mà bạn không phải làm gì thêm.

Hai bộ dùng chung một mã tách hình. Số liệu dưới đây đo ở bản Anh–Việt trên 4.236 trang bài báo khoa học của bộ dữ liệu DocLayNet (1.702 hình có nhãn), bộ dự phòng **không kém** PyMuPDF, nhưng **chậm hơn khoảng 5 lần** (tuy nhiên việc chậm hơn này KHÔNG gây chờ đợi lâu thêm đáng kể về mặt giá trị tuyệt đối, với 30 hình trong tài liệu, bạn chỉ phải chờ thêm khoảng 15 giây):

| | PyMuPDF | Bộ dự phòng |
|---|---|---|
| Hình tách đúng | 89,1% | 91,0% |
| Trang có lỗi nặng | 3,5% | 3,4% |
| Thời gian trung vị mỗi trang | ~0,1 giây | ~0,6 giây |

*Trang có lỗi nặng*: trang có ít nhất một hình bị cắt mất nhiều, bị bỏ sót, dính chữ ngoài hình hoặc bị gộp sai với hình khác.

Bảng trên đo riêng bước tách hình tự động. Trong quá trình dịch, Agent còn mở xem từng hình đã tách và đối chiếu với trang gốc; nếu thấy hình bị sót hoặc cắt hỏng rõ ràng (thiếu một phần hình, mất nhãn trục, dính chữ ngoài hình), Agent tự cắt lại từ ảnh trang. Vì vậy lỗi trong bản dịch cuối thường ít hơn con số trong bảng.

Với những trang có biểu đồ cực dày nét vẽ, bộ dự phòng không tự tách mà để Agent chụp trang rồi tự cắt hình, nên không bị treo. Chi tiết theo từng tập dữ liệu xem ở [báo cáo chất lượng](https://github.com/kiencang/skill-luka-loop/blob/main/dev/quality.md) của bản Anh–Việt.

</details>

<details>
<summary><b>Giấy phép & Thành phần bên thứ ba</b></summary>
<br>

Mã nguồn của `cjk-skill-luka-loop` phát hành theo [Giấy phép MIT](LICENSE). Kho này không chứa mã của thư viện bên thứ ba nào; các thư viện chỉ được cài hoặc gọi khi chạy và thuộc giấy phép riêng của chúng:

- **PyMuPDF** (bộ xử lý PDF chính): **GNU AGPL-3.0** hoặc giấy phép thương mại của Artifex. Khi chạy cùng PyMuPDF, việc sử dụng tuân theo điều khoản AGPL-3.0.
- Bộ dự phòng: pypdf (BSD-3-Clause), pdfplumber và pdfminer.six (MIT), Pillow (MIT-CMU), Poppler `pdftoppm` và `pdfimages` (GPL, gọi như chương trình độc lập).
- Trang HTML bản dịch tải MathJax (Apache-2.0) từ jsDelivr và phông chữ từ Google Fonts.

Chi tiết xem tại [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

</details>
