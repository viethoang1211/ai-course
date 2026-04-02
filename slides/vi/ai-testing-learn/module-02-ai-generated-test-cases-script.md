---
course: ai-testing-learn
module: 02
title: "AI Tạo Test Case Tự Động"
duration: 50 min
slides: 16
---

# Module 02: AI Tạo Test Case Tự Động — Teaching Script

## Pre-Session Setup
- [ ] Terminal open with `cd ai-testing-learn/02-ai-generated-test-cases/examples`
- [ ] Virtual environment activated
- [ ] Verify: `python 01_generate_test_cases.py` runs successfully
- [ ] Verify: `python 02_test_case_from_spec.py` runs successfully

---

## Slide 1: AI Tạo Test Case Tự Động (1 min)
**Show**: Title slide with module name and subtitle
**Say**: "Welcome to this module — AI Tạo Test Case Tự Động. Tạo các test case toàn diện từ mô tả tính năng bằng AI"

## Slide 2: Nội Dung Bài Học (1 min)
**Show**: Module overview with 4 agenda items
**Say**: "Here's what we'll cover today: Tạo các test case toàn diện từ mô tả tính năng ..., Chuyển đổi tài liệu đặc tả thành bộ test có cấu..., Hiểu cách hướng dẫn AI để cải thiện độ phủ test, Tìm hiểu các mẫu prompt tạo ra test case nhất q...."

## Slide 3: Vấn Đề Cần Giải Quyết (3 min)
**Show**: Two-column comparison: Khi Chưa Có vs Với Module Này
**Say**: "On the left we have the problem — Khi Chưa Có. On the right, the solution — Với Module Này."

## Slide 4: So Sánh Cách Thủ Công vs. AI Hỗ Trợ (3 min)
**Show**: Concept slide: "So Sánh Cách Thủ Công vs. AI Hỗ Trợ" — icon on right
**Say**: "Tạo các test case toàn diện từ mô tả tính năng bằng AI — and 2 more key points.

## Slide 5: Kỹ Thuật Chính để Tạo Test Tốt Hơn với AI (3 min)
**Show**: Concept slide: "Kỹ Thuật Chính để Tạo Test Tốt Hơn với AI" — icon on right
**Say**: "Chuyển đổi tài liệu đặc tả thành bộ test có cấu trúc — and 2 more key points.

## Slide 6: Từ Mô Tả Tính Năng đến Test Case (3 min)
**Show**: Concept slide: "Từ Mô Tả Tính Năng đến Test Case" — icon on right
**Say**: "Hiểu cách hướng dẫn AI để cải thiện độ phủ test — and 2 more key points.

## Slide 7: Từ Tài Liệu Spec đến Test Suite (3 min)
**Show**: Concept slide: "Từ Tài Liệu Spec đến Test Suite" — icon on right
**Say**: "Tìm hiểu các mẫu prompt tạo ra test case nhất quán, có thể hành động — and 1 more key points.

## Slide 8: Tạo Test Case từ Mô Tả Tính Năng (4 min)
**Show**: Code slide showing 01_generate_test_cases.py
**Say**: "Let me walk you through this code. Hàm chính: generate_test_cases()"

## Slide 9: Demo Trực Tiếp — Tạo Test Case từ Mô Tả Tính Năng (5 min)
**Show**: Demo slide with terminal showing `python 01_generate_test_cases.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 01_generate_test_cases.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 10: Tạo Test Case từ Tài Liệu Spec (4 min)
**Show**: Code slide showing 02_test_case_from_spec.py
**Say**: "Let me walk you through this code. Hàm chính: generate_test_suite_from_spec()"

## Slide 11: Demo Trực Tiếp — Tạo Test Case từ Tài Liệu Spec (5 min)
**Show**: Demo slide with terminal showing `python 02_test_case_from_spec.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 02_test_case_from_spec.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 12: Thách Thức & Giới Hạn (3 min)
**Show**: Concept slide: "Thách Thức & Giới Hạn" — icon on right
**Say**: "AI không biết kiến trúc thực tế hoặc ràng buộc của hệ thống — and 3 more key points.

## Slide 13: Ứng Dụng Thực Tế (3 min)
**Show**: Concept slide: "Ứng Dụng Thực Tế" — icon on right
**Say**: "Tạo các test case toàn diện từ mô tả tính năng ... — and 2 more key points.

## Slide 14: Cách Hoạt Động (3 min)
**Show**: Concept slide: "Cách Hoạt Động" — icon on right
**Say**: "Bước 1: Tạo comprehensive test cases from feature descript — and 2 more key points.

## Slide 15: Các Lỗi Thường Gặp Cần Tránh (3 min)
**Show**: Concept slide: "Các Lỗi Thường Gặp Cần Tránh" — icon on right
**Say**: "Bỏ qua xác thực đầu vào trước khi xử lý — and 3 more key points.

## Slide 16: Tóm Tắt Bài Học (2 min)
**Show**: Key takeaways (4 items) and next module teaser
**Say**: "Let's recap the key takeaways: AI can generate a first draft of test cases in seconds, n...; Prompt có cấu trúc tạo đầu ra nhất quán, dùng được hơn; Always review AI-generated tests — they're a starting poi...; Including coverage categories (positive, negative, bounda...."
