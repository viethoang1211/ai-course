---
course: ai-chatbot-learn
module: 06
title: "Trợ Lý Sử Dụng Công Cụ"
duration: 50 min
slides: 16
---

# Module 06: Trợ Lý Sử Dụng Công Cụ — Teaching Script

## Pre-Session Setup
- [ ] Terminal open with `cd ai-chatbot-learn/06-tool-using-assistants/examples`
- [ ] Virtual environment activated
- [ ] Verify: `python 01_assistant_with_tools.py` runs successfully
- [ ] Verify: `python 02_multi_tool_assistant.py` runs successfully

---

## Slide 1: Trợ Lý Sử Dụng Công Cụ (1 min)
**Show**: Title slide with module name and subtitle
**Say**: "Welcome to this module — Trợ Lý Sử Dụng Công Cụ. Cung cấp cho chatbot khả năng gọi các hàm bên ngoài"

## Slide 2: Nội Dung Bài Học (1 min)
**Show**: Module overview with 4 agenda items
**Say**: "Here's what we'll cover today: Cung cấp cho chatbot khả năng gọi các hàm bên ngoài, Triển khai mẫu function calling với OpenAI, Xây dựng trợ lý đa công cụ tự chọn công cụ phù hợp, Hiểu khi nào dùng tool so với hội thoại thuần túy."

## Slide 3: Vấn Đề Cần Giải Quyết (3 min)
**Show**: Two-column comparison: Khi Chưa Có vs Với Module Này
**Say**: "On the left we have the problem — Khi Chưa Có. On the right, the solution — Với Module Này."

## Slide 4: Từ Nói đến Hành Động (3 min)
**Show**: Concept slide: "Từ Nói đến Hành Động" — icon on right
**Say**: "Cung cấp cho chatbot khả năng gọi các hàm bên ngoài — and 2 more key points.

## Slide 5: Luồng Function Calling (3 min)
**Show**: Concept slide: "Luồng Function Calling" — icon on right
**Say**: "Triển khai mẫu function calling với OpenAI — and 2 more key points.

## Slide 6: Trợ Lý với Công Cụ (4 min)
**Show**: Code slide showing 01_assistant_with_tools.py
**Say**: "Let me walk you through this code. Hàm chính: get_order_status()"

## Slide 7: Demo Trực Tiếp — Trợ Lý với Công Cụ (5 min)
**Show**: Demo slide with terminal showing `python 01_assistant_with_tools.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 01_assistant_with_tools.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 8: Trợ Lý Đa Công Cụ (4 min)
**Show**: Code slide showing 02_multi_tool_assistant.py
**Say**: "Let me walk you through this code. Hàm chính: check_order()"

## Slide 9: Demo Trực Tiếp — Trợ Lý Đa Công Cụ (5 min)
**Show**: Demo slide with terminal showing `python 02_multi_tool_assistant.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 02_multi_tool_assistant.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 10: Thách Thức & Giới Hạn (3 min)
**Show**: Concept slide: "Thách Thức & Giới Hạn" — icon on right
**Say**: "Khó biết chatbot thực sự tốt hay không nếu không có metrics — and 2 more key points.

## Slide 11: Ứng Dụng Thực Tế (3 min)
**Show**: Concept slide: "Ứng Dụng Thực Tế" — icon on right
**Say**: "Cung cấp cho chatbot khả năng gọi các hàm bên n... — and 2 more key points.

## Slide 12: Cách Hoạt Động (3 min)
**Show**: Concept slide: "Cách Hoạt Động" — icon on right
**Say**: "Bước 1: Give your chatbot the ability to call external function — and 2 more key points.

## Slide 13: Các Lỗi Thường Gặp Cần Tránh (3 min)
**Show**: Concept slide: "Các Lỗi Thường Gặp Cần Tránh" — icon on right
**Say**: "Bỏ qua xác thực đầu vào trước khi xử lý — and 3 more key points.

## Slide 14: Mẹo Thực Tế & Phương Pháp Tốt Nhất (3 min)
**Show**: Concept slide: "Mẹo Thực Tế & Phương Pháp Tốt Nhất" — icon on right
**Say**: "Bắt đầu đơn giản, tăng dần độ phức tạp — and 3 more key points.

## Slide 15: Khi Nào Nên Dùng Mẫu Này (3 min)
**Show**: Concept slide: "Khi Nào Nên Dùng Mẫu Này" — icon on right
**Say**: "Khi quy trình thủ công quá chậm hoặc dễ sai — and 2 more key points.

## Slide 16: Tóm Tắt Bài Học (2 min)
**Show**: Key takeaways (4 items) and next module teaser
**Say**: "Let's recap the key takeaways: function calling lets chatbots take real actions, not jus...; Định nghĩa tools as JSON schemas — the LLM decides when to ca...; Luôn kiểm tra đầu vào tool và xử lý lỗi uyển chuyển; Multi-tool assistants require clear tool descriptions for...."
