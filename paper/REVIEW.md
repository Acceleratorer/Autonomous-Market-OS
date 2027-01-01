# Claude đã làm gì trong paper (để nhóm review)

Toàn bộ bản thảo (chữ, bảng, hình) và cả 8 script trong `analysis/` do Claude viết.
Bảng khai báo AI (đã dùng / không dùng cho phần nào) nằm ở mục "Use of AI tools" trong `sections/body.tex`.
Code hệ thống, mô hình B2/B3 và 40 câu hỏi: ghi theo lời xác nhận của nhóm ngày 31/12.

## Nguồn của số liệu

| Phần | Số có từ trước (của nhóm) | Số do script Claude viết tính ra |
|---|---|---|
| Bảng 1, Hình 2 (tr. 3) | B3 và B2: số lần đúng, Brier | logistic, đảo chiều, luôn đoán giảm, đổi λ, bootstrap, hiệu chỉnh, bỏ đặc trưng |
| Bảng 2, Hình 3, mục 5.2–5.3 (tr. 4) | — | tất cả (`horizons.py`) |
| Bảng 3, Hình 4 (tr. 5) | cách tính dải cố định | tất cả số (`intervals.py`) |
| Mục 5.5 (tr. 5) | lãi lỗ phiên 21/12, log truy hồi 40 câu | McNemar, thống kê theo nhóm câu |

## Cần tự kiểm

- [ ] Mở nguồn gốc các câu dẫn kết quả của người khác: FinanceBench 81% (tr. 1), Jaquart và cộng sự (tr. 2). Lướt lại cả danh mục tham khảo.
- [ ] Bảng khai báo AI: từng dòng đúng thực tế chưa (cả hai người còn lại cũng xác nhận); muốn thì ghi thêm tên công cụ (ví dụ Codex).
- [ ] Mô tả hệ thống (mục 3) có khớp bản demo đang chạy không?
- [ ] Đọc `analysis/common.py` và `horizons.py`: chia tập có khoảng đệm, lợi nhuận so với luôn SHORT.
- [ ] Giải thích được bằng lời của mình vì sao đúng hướng hơn mà không lời hơn.
- [ ] Đọc hết 6 trang chính, sửa chỗ không đúng ý nhóm, rồi cập nhật câu khai báo cho khớp.

## Đã kiểm lại

Chạy lại 5 script tính số trên bản sao: 5 tệp kết quả trùng với bản đã lưu; `check_numbers.py` khớp 30/30.
Việc này chỉ cho thấy số tái lập được, không chứng minh cách làm đúng.
