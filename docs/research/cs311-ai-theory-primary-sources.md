# CS311 · Câu hỏi lý thuyết và nguồn đối chiếu

**Jev xử lý phần nào?** [TypeSafe Choice](https://docs.typesafe.ai/primitives/choice.md) cung cấp lựa chọn có cấu trúc. CLI dùng nó để phân loại chủ đề khi bật AI. Confidence cho chủ đề không biểu thị xác suất tăng giá. Ngưỡng 0,45 là quy tắc thử nghiệm.

**Hệ thống có bước sinh câu trả lời không?** [Lewis và cộng sự](https://arxiv.org/abs/2005.11401) kết hợp truy hồi với mô hình sinh. Trong bản CLI, Rust trả mẫu gắn với nguồn đã chọn. Qwen chỉ chạy riêng trên hai ví dụ đã chỉnh prompt.

**MiniRAG có thể làm gì trong bản này?** [Bài báo MiniRAG](https://arxiv.org/abs/2501.06713) mô tả truy hồi dựa trên đồ thị. Worker ở đây dùng chế độ mini, đồ thị nhỏ và vector băm. Hàm passages chỉ giữ chủ đề ứng viên có mặt trong phần Sources. Kết quả không đo khả năng tìm tự do trên toàn repo.

**Agent có tự lập kế hoạch không?** [ReAct](https://arxiv.org/abs/2210.03629) là một hướng kết hợp suy luận và hành động. CLI dùng điều phối xác định. /trace hiển thị các bước thực thi, nguồn và thời gian của lượt đã lưu.

**Chat có dùng MCP qua mạng không?** [Đặc tả công cụ MCP](https://modelcontextprotocol.io/specification/2025-11-25/server/tools) mô tả tools/list và tools/call. Chat gọi hàm Rust nội bộ. Python SDK kết nối độc lập với market mcp qua stdio, liệt kê sáu công cụ và gọi một lần tìm B2.

**Memory và context khác nhau thế nào?** Trong chat.rs, last_side giữ hướng của lệnh mô phỏng gần nhất trong tiến trình. Trong main.rs, context.json ghi phiên bản và trích dẫn của lượt gần nhất. Nhật ký nằm trên đĩa, còn hội thoại mới chưa nạp lại lịch sử.

Xem [báo cáo thực nghiệm](../CS311-AI-ENGINEERING-REPORT.md) để đối chiếu với số liệu ngày 20/12/2026.
