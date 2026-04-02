---
course: ai-automation-learn
module: 08
title: "Pipeline Tự Động Hóa"
duration: 50 min
slides: 16
---

# Module 08: Pipeline Tự Động Hóa — Teaching Script

## Pre-Session Setup
- [ ] Terminal open with `cd ai-automation-learn/08-automation-pipeline/examples`
- [ ] Virtual environment activated
- [ ] Verify: `python 01_etl_pipeline.py` runs successfully
- [ ] Verify: `python 02_batch_processor.py` runs successfully

---

## Slide 1: Pipeline Tự Động Hóa (1 min)
**Show**: Title slide with module name and subtitle
**Say**: "Welcome to this module — Pipeline Tự Động Hóa. Xây dựng một ETL pipeline hoàn chỉnh được hỗ trợ bởi AI"

## Slide 2: Nội Dung Bài Học (1 min)
**Show**: Module overview with 4 agenda items
**Say**: "Here's what we'll cover today: Xây dựng một ETL pipeline hoàn chỉnh được hỗ trợ bởi AI, Triển khai xử lý hàng loạt với cơ chế xử lý lỗi, Thêm logging và monitoring vào các automation pipeline, Kết hợp tất cả các module trước vào một hệ thống production."

## Slide 3: Vấn Đề Cần Giải Quyết (3 min)
**Show**: Two-column comparison: Khi Chưa Có vs Với Module Này
**Say**: "On the left we have the problem — Khi Chưa Có. On the right, the solution — Với Module Này."

## Slide 4: Từ Script đến Pipeline (3 min)
**Show**: Concept slide: "Từ Script đến Pipeline" — icon on right
**Say**: "Xây dựng một ETL pipeline hoàn chỉnh được hỗ trợ bởi AI — and 2 more key points.

## Slide 5: Thành Phần Pipeline (3 min)
**Show**: Concept slide: "Thành Phần Pipeline" — icon on right
**Say**: "Triển khai xử lý hàng loạt với cơ chế xử lý lỗi — and 2 more key points.

## Slide 6: Pipeline ETL (4 min)
**Show**: Code slide showing 01_etl_pipeline.py
**Say**: "Let me walk you through this code. Hàm chính: extract_and_transform()"

## Slide 7: Demo Trực Tiếp — Pipeline ETL (5 min)
**Show**: Demo slide with terminal showing `python 01_etl_pipeline.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 01_etl_pipeline.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 8: Bộ Xử Lý Hàng Loạt (4 min)
**Show**: Code slide showing 02_batch_processor.py
**Say**: "Let me walk you through this code. Hàm chính: process_ticket()"

## Slide 9: Demo Trực Tiếp — Bộ Xử Lý Hàng Loạt (5 min)
**Show**: Demo slide with terminal showing `python 02_batch_processor.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 02_batch_processor.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 10: Ứng Dụng Thực Tế (3 min)
**Show**: Concept slide: "Ứng Dụng Thực Tế" — icon on right
**Say**: "Xây dựng một ETL pipeline hoàn chỉnh được hỗ trợ bởi AI — and 2 more key points.

## Slide 11: Cách Hoạt Động (3 min)
**Show**: Concept slide: "Cách Hoạt Động" — icon on right
**Say**: "Bước 1: Xây dựng một ETL pipeline hoàn chỉnh được hỗ trợ bởi AI — and 2 more key points.

## Slide 12: Các Lỗi Thường Gặp Cần Tránh (3 min)
**Show**: Concept slide: "Các Lỗi Thường Gặp Cần Tránh" — icon on right
**Say**: "Bỏ qua xác thực đầu vào trước khi xử lý — and 3 more key points.

## Slide 13: Mẹo Thực Tế & Phương Pháp Tốt Nhất (3 min)
**Show**: Concept slide: "Mẹo Thực Tế & Phương Pháp Tốt Nhất" — icon on right
**Say**: "Bắt đầu đơn giản, tăng dần độ phức tạp — and 3 more key points.

## Slide 14: Khi Nào Nên Dùng Mẫu Này (3 min)
**Show**: Concept slide: "Khi Nào Nên Dùng Mẫu Này" — icon on right
**Say**: "Khi quy trình thủ công quá chậm hoặc dễ sai — and 2 more key points.

## Slide 15: Nhận Định Quan Trọng (3 min)
**Show**: Concept slide: "Nhận Định Quan Trọng" — icon on right
**Say**: "Pipeline production cần logging, xử lý lỗi và logic retry — and 2 more key points.

## Slide 16: Tóm Tắt Bài Học (2 min)
**Show**: Key takeaways (3 items) and next module teaser
**Say**: "Let's recap the key takeaways: Production pipelines need logging, xử lý lỗi, and re...; Batch processing amortizes API costs and handles failures...; Kết hợp all previous techniques into a unified, reliable ...."
