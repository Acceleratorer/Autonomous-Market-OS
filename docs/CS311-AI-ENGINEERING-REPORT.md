# CS311 · Thực nghiệm tra cứu thông tin tài chính bằng tiếng Việt

## Thiết kế

Câu hỏi nghiên cứu là liệu định tuyến Jev có cải thiện việc chọn nguồn và từ chối câu sai phạm vi so với so khớp cụm từ. BTC là trường hợp nghiên cứu. Rust nhúng sáu đoạn tóm tắt về B2, giao thức B3.1, sổ cái B4 và ba chủ đề B5. MiniRAG dùng đồ thị cục bộ với vector băm token. Chế độ cục bộ kiểm tra những ứng viên do cụm từ gợi ý. Ở chế độ AI, Jev chọn tối đa một ứng viên. Khi không có cơ sở, CLI từ chối. Rust trả lời theo mẫu và ghi trace. Dữ liệu nghiên cứu nằm trên máy.

## Đánh giá ngày 20/12/2026

Bộ phát triển 12 câu có 9 câu có nguồn và 3 câu ngoài phạm vi. Kết quả ngoại tuyến là Top-1 và Top-3 cùng 9/9, từ chối đúng 3/3, quyết định trả lời đúng 12/12. Con số 75% trước đây đã dùng sai mẫu số cho truy hồi.

Bộ mới gồm 40 câu tự soạn tách khỏi bộ phát triển. Có 7 câu cho mỗi chủ đề BASELINE, MARGIN, SESSION, POSITION và 12 câu NONE. Gồm 8 câu không dấu, 16 câu diễn đạt lại, 5 câu mơ hồ và 11 câu gây nhiễu. Các chủ đề B3.1 và B4 chưa được đánh giá bằng bộ này. Bộ câu hỏi tổng hợp có thể gần với câu phát triển về ý nghĩa. Chưa có đánh giá mù từ bên thứ ba.

| Chỉ số | Từ khóa | MiniRAG | Jev + MiniRAG |
|---|---:|---:|---:|
| Đúng nguồn đầu | 21/28 | 22/28 | 23/28 |
| Đúng trong ba nguồn đầu | 23/28 | 22/28 | 23/28 |
| Từ chối đúng | 8/12 | 8/12 | 11/12 |
| Từ chối nhầm | 2/28 | 2/28 | 5/28 |
| Quyết định trả lời đúng | 34/40 | 34/40 | 34/40 |
| Độ trễ trung vị mỗi lượt tra cứu | 0,0475 ms | 1,7425 ms | 784,312 ms |
| Số lần truy vấn MiniRAG | 0 | 30 | 24 |
| Số lượt chuyển sang dự phòng | 0 | 0 | 0 |
| Số lần gọi API | 0 | 0 | 34 |

Lệnh `market eval --holdout --json` ghi cả đường xử lý và thời gian theo micro giây. Thêm `--rag` hoặc `--jev` để đổi chế độ. Kết quả đo một lần trên cùng bộ câu, tính cả khởi động worker và lượt bị chặn, chỉ đo bước tra cứu. Không gồm lưu context hay hiển thị. Chế độ Jev chặn 6 câu trước mạng. Top-3 chỉ kiểm tra các ứng viên thật sự trả về. Lượt fallback giữ trong mẫu số và không nhận điểm. Quyết định trả lời đúng chỉ xét có hay không có nguồn, không yêu cầu đúng chủ đề.

Jev 1.14.0 ghi nhận 17.036 token đầu vào. Theo [đơn giá tiêu chuẩn TypeSafe](https://help.typesafe.ai/articles/5187202169-how-much-does-jev-cost) 0,042 USD mỗi triệu token, ước tính 0,000715512 USD cho benchmark, chưa gồm rehearsal. Đây là chi phí ước tính, chưa đối soát hóa đơn. Hai chế độ cục bộ không phát sinh phí API.

## Giới hạn và kiểm chứng

Kết quả 53,49% là tỷ lệ lớp không tăng trên tập kiểm tra B2. B5 ngày 09/12 có số dư cuối 998,51 USDT, bao gồm 0,78 phí. Đợt thử ngày 19/12 là phép đo riêng. Sổ forward có 29 giao dịch đóng, lỗ xấp xỉ 23 USDT, quan sát hai đợt sau khi mất 52 lượt. Bốn câu Jev cùng ngày chỉ kiểm tra định tuyến. Không gộp hai bộ dữ liệu và không dùng số đo định tuyến để suy ra khả năng sinh lời.

Bản release kiểm tra 7 test trên mỗi binary và smoke chat, GIF, sự kiện paper, trace, MCP. Python MCP SDK 1.30.0 đã gọi search_market_research qua stdio. Qwen3-4B chạy riêng với hai câu mẫu đã chỉnh prompt. Chỉ cho qua dạng câu và nguồn đã duyệt. Cần kiểm thử trên dữ liệu mới trước khi tích hợp sinh câu trả lời. Đánh giá thị trường tiếp theo cần nhiều giai đoạn nối tiếp và chi phí khớp lệnh.