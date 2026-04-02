---
course: ai-devtools-learn
module: 08
title: "Tích Hợp Quy Trình Phát Triển"
duration: 50 min
slides: 16
---

# Module 08: Tích Hợp Quy Trình Phát Triển — Teaching Script

## Pre-Session Setup
- [ ] Terminal open with `cd ai-devtools-learn/08-dev-workflow-integration/examples`
- [ ] Virtual environment activated
- [ ] Verify: `python 01_review_pipeline.py` runs successfully
- [ ] Verify: `python 02_ai_dev_assistant.py` runs successfully

---

## Slide 1: Tích Hợp Quy Trình Phát Triển (1 min)
**Show**: Title slide with module name and subtitle
**Say**: "Welcome to this module — Tích Hợp Quy Trình Phát Triển. Nối chuỗi nhiều AI dev tool thành một pipeline tích hợp"

## Slide 2: Nội Dung Bài Học (1 min)
**Show**: Module overview with 4 agenda items
**Say**: "Here's what we'll cover today: Nối chuỗi nhiều AI dev tool thành một pipeline tích hợp, Xây dựng a complete AI dev assistant that reviews, refactors..., Tìm hiểu các mẫu điều phối cho quy trình AI đa bước, Hiểu các đánh đổi trong thiết kế pipeline và xử lý lỗi."

## Slide 3: Vấn Đề Cần Giải Quyết (3 min)
**Show**: Two-column comparison: Khi Chưa Có vs Với Module Này
**Say**: "On the left we have the problem — Khi Chưa Có. On the right, the solution — Với Module Này."

## Slide 4: Kiến Trúc Pipeline (3 min)
**Show**: Concept slide: "Kiến Trúc Pipeline" — icon on right
**Say**: "Nối chuỗi nhiều AI dev tool thành một pipeline tích hợp — and 2 more key points.

## Slide 5: Pipeline vs. Monolith (3 min)
**Show**: Concept slide: "Pipeline vs. Monolith" — icon on right
**Say**: "Xây dựng a complete AI dev assistant that reviews, refactors, and docu... — and 2 more key points.

## Slide 6: Pipeline Review (4 min)
**Show**: Code slide showing 01_review_pipeline.py
**Say**: "Let me walk you through this code. Hàm chính: proc()"

## Slide 7: Demo Trực Tiếp — Pipeline Review (5 min)
**Show**: Demo slide with terminal showing `python 01_review_pipeline.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 01_review_pipeline.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 8: Trợ Lý AI cho Lập Trình (4 min)
**Show**: Code slide showing 02_ai_dev_assistant.py
**Say**: "Let me walk you through this code. Hàm chính: ask_assistant()"

## Slide 9: Demo Trực Tiếp — Trợ Lý AI cho Lập Trình (5 min)
**Show**: Demo slide with terminal showing `python 02_ai_dev_assistant.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 02_ai_dev_assistant.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 10: Thách Thức & Giới Hạn (3 min)
**Show**: Concept slide: "Thách Thức & Giới Hạn" — icon on right
**Say**: "Pipeline failures cascade — one bad stage can corrupt downstream re... — and 3 more key points.

## Slide 11: Ứng Dụng Thực Tế (3 min)
**Show**: Concept slide: "Ứng Dụng Thực Tế" — icon on right
**Say**: "Nối chuỗi nhiều AI dev tool thành một pipeline ... — and 2 more key points.

## Slide 12: Cách Hoạt Động (3 min)
**Show**: Concept slide: "Cách Hoạt Động" — icon on right
**Say**: "Bước 1: Nối chuỗi nhiều AI dev tool thành một pipeline tích hợp — and 2 more key points.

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
**Say**: "Let's recap the key takeaways: Pipelines beat mega-prompts for complex, multi-step AI wo...; Each stage should have clear inputs, outputs, and error h...; Một trợ lý AI dev hoàn chỉnh chỉ là một pipeline được điều phối tốt; Bắt đầu with two stages, then add more as you validate each...."
