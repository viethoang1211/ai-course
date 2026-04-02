---
course: ai-testing-learn
module: 01
title: "Kiến Thức AI Cơ Bản cho Tester"
duration: 50 min
slides: 16
---

# Module 01: Kiến Thức AI Cơ Bản cho Tester — Teaching Script

## Pre-Session Setup
- [ ] Terminal open with `cd ai-testing-learn/01-ai-basics-for-testers/examples`
- [ ] Virtual environment activated
- [ ] Verify: `python 01_first_ai_call.py` runs successfully
- [ ] Verify: `python 02_ai_as_testing_assistant.py` runs successfully

---

## Slide 1: Kiến Thức AI Cơ Bản cho Tester (1 min)
**Show**: Title slide with module name and subtitle
**Say**: "Welcome to this module — Kiến Thức AI Cơ Bản cho Tester. Hiểu cách thực hiện lệnh gọi LLM API cơ bản từ Python"

## Slide 2: Nội Dung Bài Học (1 min)
**Show**: Module overview with 4 agenda items
**Say**: "Here's what we'll cover today: Hiểu cách thực hiện lệnh gọi LLM API cơ bản từ Python, Tìm hiểu cách AI hỗ trợ quy trình QA ngay lập tức, Thấy sự khác biệt giữa hỏi đồng nghiệp và hỏi AI, Thiết lập môi trường phát triển cho phần còn lạ...."

## Slide 3: Vấn Đề Cần Giải Quyết (3 min)
**Show**: Two-column comparison: Khi Chưa Có vs Với Module Này
**Say**: "On the left we have the problem — Khi Chưa Có. On the right, the solution — Với Module Này."

## Slide 4: Bạn Thực Sự Đang Làm Gì Khi "Dùng AI" (3 min)
**Show**: Concept slide: "Bạn Thực Sự Đang Làm Gì Khi "Dùng AI"" — icon on right
**Say**: "Hiểu cách thực hiện lệnh gọi LLM API cơ bản từ Python — and 2 more key points.

## Slide 5: Mẫu Cơ Bản (3 min)
**Show**: Concept slide: "Mẫu Cơ Bản" — icon on right
**Say**: "Tìm hiểu cách AI hỗ trợ quy trình QA ngay lập tức — and 2 more key points.

## Slide 6: Tại Sao Điều Này Quan Trọng cho QA (3 min)
**Show**: Concept slide: "Tại Sao Điều Này Quan Trọng cho QA" — icon on right
**Say**: "Thấy sự khác biệt giữa hỏi đồng nghiệp và hỏi AI — and 2 more key points.

## Slide 7: Lệnh Gọi AI Đầu Tiên cho QA (4 min)
**Show**: Code slide showing 01_first_ai_call.py
**Say**: "Let me walk you through this code. Hàm chính: ask_ai_for_test_ideas()"

## Slide 8: Demo Trực Tiếp — Lệnh Gọi AI Đầu Tiên cho QA (5 min)
**Show**: Demo slide with terminal showing `python 01_first_ai_call.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 01_first_ai_call.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 9: AI như Trợ Lý Kiểm Thử (4 min)
**Show**: Code slide showing 02_ai_as_testing_assistant.py
**Say**: "Let me walk you through this code. Hàm chính: ask_qa_assistant()"

## Slide 10: Demo Trực Tiếp — AI như Trợ Lý Kiểm Thử (5 min)
**Show**: Demo slide with terminal showing `python 02_ai_as_testing_assistant.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 02_ai_as_testing_assistant.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 11: Thách Thức & Giới Hạn (3 min)
**Show**: Concept slide: "Thách Thức & Giới Hạn" — icon on right
**Say**: "Một lệnh gọi LLM đơn lẻ không có bộ nhớ về các cuộc hội thoại trước — and 3 more key points.

## Slide 12: Ứng Dụng Thực Tế (3 min)
**Show**: Concept slide: "Ứng Dụng Thực Tế" — icon on right
**Say**: "Hiểu cách thực hiện lệnh gọi LLM API cơ bản từ ... — and 2 more key points.

## Slide 13: Cách Hoạt Động (3 min)
**Show**: Concept slide: "Cách Hoạt Động" — icon on right
**Say**: "Bước 1: Hiểu cách thực hiện lệnh gọi LLM API cơ bản từ Python — and 2 more key points.

## Slide 14: Các Lỗi Thường Gặp Cần Tránh (3 min)
**Show**: Concept slide: "Các Lỗi Thường Gặp Cần Tránh" — icon on right
**Say**: "Bỏ qua xác thực đầu vào trước khi xử lý — and 3 more key points.

## Slide 15: Mẹo Thực Tế & Phương Pháp Tốt Nhất (3 min)
**Show**: Concept slide: "Mẹo Thực Tế & Phương Pháp Tốt Nhất" — icon on right
**Say**: "Bắt đầu đơn giản, tăng dần độ phức tạp — and 3 more key points.

## Slide 16: Tóm Tắt Bài Học (2 min)
**Show**: Key takeaways (4 items) and next module teaser
**Say**: "Let's recap the key takeaways: Lệnh gọi LLM API chỉ là HTTP request — không có gì kỳ diệu; AI can assist with test case generation, bug analysis, an...; The `openai` Python package makes integration straightfor...; Chế độ mock cho phép khám phá ví dụ mà không cần API key."
