# Nhật ký thay đổi

Phiên bản hiện tại của Skill ghi trong tệp [version.txt](./version.txt). Bản phát hành đầy đủ xem tại [GitHub Releases](https://github.com/kiencang/cn-skill-luka-loop/releases).

## [0.1.0] - 2026-12-15
- Bản đầu tiên của `cn-skill-luka-loop`: dịch PDF **tiếng Trung (giản thể và phồn thể) sang HTML tiếng Việt** giữ bố cục từng trang, kế thừa toàn bộ quy trình, bố cục và kiểm định của `skill-luka-loop` 1.0.36.
- Chỉ dẫn dịch viết lại cho tiếng Trung học thuật: đọc đúng chữ khi lớp chữ của PDF bị lỗi mã (dấu câu, bộ thủ, chữ toàn khổ), đọc trang scan và chữ dọc, phiên tên người và địa danh theo Hán Việt, trả tên nước ngoài về dạng gốc, quy đổi đúng `万`/`亿` và đơn vị đo truyền thống, dùng thuật ngữ Hán Việt chuẩn cho y học cổ truyền.
- Tách hình nhận ra chú thích hình và bảng tiếng Trung (`图1`, `圖 2-3`, `图一`, `表1`, `续表2`…), nên ảnh được ghép đúng chú thích và cắt gọn hơn; đoạn văn tiếng Trung cạnh hình không còn bị cắt lẫn vào ảnh.
- Không có tính năng dịch chữ trực tiếp trên ảnh: nhãn chữ trên hình được dịch và ghi dưới hình.
