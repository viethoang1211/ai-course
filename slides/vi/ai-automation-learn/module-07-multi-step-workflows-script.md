---
course: ai-automation-learn
module: 07
title: "Quy Trình Làm Việc Nhiều Bước"
duration: 50 min
slides: 16
---

# Module 07: Quy Trình Làm Việc Nhiều Bước — Teaching Script

## Pre-Session Setup
- [ ] Terminal open with `cd ai-automation-learn/07-multi-step-workflows/examples`
- [ ] Virtual environment activated
- [ ] Verify: `python 01_chained_processing.py` runs successfully
- [ ] Verify: `python 02_validation_pipeline.py` runs successfully

---

## Slide 1: Quy Trình Làm Việc Nhiều Bước (1 min)
**Show**: Title slide with module name and subtitle
**Say**: "Welcome to this module — Quy Trình Làm Việc Nhiều Bước. Nối chuỗi nhiều lệnh gọi AI thành một pipeline xử lý"

## Slide 2: Nội Dung Bài Học (1 min)
**Show**: Module overview with 4 agenda items
**Say**: "Here's what we'll cover today: Nối chuỗi nhiều lệnh gọi AI thành một pipeline xử lý, Truyền đầu ra của bước này làm đầu vào cho bước tiếp theo, Triển khai kiểm tra tính hợp lệ giữa các giai đoạn pipeline, Xử lý lỗi một cách uyển chuyển trong luồng đa bước."

## Slide 3: Vấn Đề Cần Giải Quyết (3 min)
**Show**: Two-column comparison: Khi Chưa Có vs Với Module Này
**Say**: "On the left we have the problem — Khi Chưa Có. On the right, the solution — Với Module Này."

## Slide 4: Mẫu Pipeline (3 min)
**Show**: Concept slide: "Mẫu Pipeline" — icon on right
**Say**: "Nối chuỗi nhiều lệnh gọi AI thành một pipeline xử lý — and 2 more key points.

## Slide 5: Chiến Lược Nối Chuỗi (3 min)
**Show**: Concept slide: "Chiến Lược Nối Chuỗi" — icon on right
**Say**: "Truyền đầu ra của bước này làm đầu vào cho bước tiếp theo — and 2 more key points.

## Slide 6: Xử Lý Nối Chuỗi (4 min)
**Show**: Code slide showing 01_chained_processing.py
**Say**: "Let me walk you through this code. Hàm chính: step_classify()"

## Slide 7: Demo Trực Tiếp — Xử Lý Nối Chuỗi (5 min)
**Show**: Demo slide with terminal showing `python 01_chained_processing.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 01_chained_processing.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 8: Pipeline Xác Thực (4 min)
**Show**: Code slide showing 02_validation_pipeline.py
**Say**: "Let me walk you through this code. Hàm chính: step_parse()"

## Slide 9: Demo Trực Tiếp — Pipeline Xác Thực (5 min)
**Show**: Demo slide with terminal showing `python 02_validation_pipeline.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 02_validation_pipeline.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 10: Thách Thức & Giới Hạn (3 min)
**Show**: Concept slide: "Thách Thức & Giới Hạn" — icon on right
**Say**: "Các quy trình riêng lẻ không kết hợp thành hệ thống tự động đáng tin cậy — and 2 more key points.

## Slide 11: Ứng Dụng Thực Tế (3 min)
**Show**: Concept slide: "Ứng Dụng Thực Tế" — icon on right
**Say**: "Nối chuỗi nhiều lệnh gọi AI thành một pipeline xử lý — and 2 more key points.

## Slide 12: Cách Hoạt Động (3 min)
**Show**: Concept slide: "Cách Hoạt Động" — icon on right
**Say**: "Bước 1: Nối chuỗi nhiều lệnh gọi AI thành một pipeline xử lý — and 2 more key points.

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
**Show**: Key takeaways (3 items) and next module teaser
**Say**: "Let's recap the key takeaways: Nối chuỗi AI calls by using one step's output as the next ste...; Kiểm tra giữa các bước để bắt lỗi sớm; Conditional branching lets you handle different data type...."
