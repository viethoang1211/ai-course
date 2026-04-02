---
course: ai-testing-learn
module: 08
title: "Pipeline Kiểm Thử AI"
duration: 50 min
slides: 16
---

# Module 08: Pipeline Kiểm Thử AI — Teaching Script

## Pre-Session Setup
- [ ] Terminal open with `cd ai-testing-learn/08-ai-testing-pipeline/examples`
- [ ] Virtual environment activated
- [ ] Verify: `python 01_testing_pipeline.py` runs successfully
- [ ] Verify: `python 02_continuous_ai_testing.py` runs successfully

---

## Slide 1: Pipeline Kiểm Thử AI (1 min)
**Show**: Title slide with module name and subtitle
**Say**: "Welcome to this module — Pipeline Kiểm Thử AI. Kết hợp các công cụ kiểm thử AI riêng lẻ thành pipeline end-to-end"

## Slide 2: Nội Dung Bài Học (1 min)
**Show**: Module overview with 4 agenda items
**Say**: "Here's what we'll cover today: Kết hợp các công cụ kiểm thử AI riêng lẻ thành ..., Xây dựng quy trình kiểm thử liên tục có AI hỗ trợ, Hiểu cách nối chuỗi các bước phân tích AI để đạt giá trị tối đa, Thiết kế pipeline tích hợp với quy trình CI/CD ...."

## Slide 3: Vấn Đề Cần Giải Quyết (3 min)
**Show**: Two-column comparison: Khi Chưa Có vs Với Module Này
**Say**: "On the left we have the problem — Khi Chưa Có. On the right, the solution — Với Module Này."

## Slide 4: Từ Công Cụ Riêng Lẻ đến Pipeline Tích Hợp (3 min)
**Show**: Concept slide: "Từ Công Cụ Riêng Lẻ đến Pipeline Tích Hợp" — icon on right
**Say**: "Kết hợp các công cụ kiểm thử AI riêng lẻ thành pipeline end-to-end — and 2 more key points.

## Slide 5: Các Giai Đoạn Pipeline (3 min)
**Show**: Concept slide: "Các Giai Đoạn Pipeline" — icon on right
**Say**: "Xây dựng quy trình kiểm thử liên tục có AI hỗ trợ — and 2 more key points.

## Slide 6: Pipeline Kiểm Thử AI End-to-End (4 min)
**Show**: Code slide showing 01_testing_pipeline.py
**Say**: "Let me walk you through this code. Hàm chính: stage_impact_analysis()"

## Slide 7: Demo Trực Tiếp — Pipeline Kiểm Thử AI End-to-End (5 min)
**Show**: Demo slide with terminal showing `python 01_testing_pipeline.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 01_testing_pipeline.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 8: Kiểm Thử AI Liên Tục (4 min)
**Show**: Code slide showing 02_continuous_ai_testing.py
**Say**: "Let me walk you through this code. Hàm chính: generate_daily_report()"

## Slide 9: Demo Trực Tiếp — Kiểm Thử AI Liên Tục (5 min)
**Show**: Demo slide with terminal showing `python 02_continuous_ai_testing.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 02_continuous_ai_testing.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 10: Thách Thức & Giới Hạn (3 min)
**Show**: Concept slide: "Thách Thức & Giới Hạn" — icon on right
**Say**: "Pipeline chỉ tốt bằng mỗi bước AI riêng lẻ — and 3 more key points.

## Slide 11: Ứng Dụng Thực Tế (3 min)
**Show**: Concept slide: "Ứng Dụng Thực Tế" — icon on right
**Say**: "Kết hợp các công cụ kiểm thử AI riêng lẻ thành ... — and 2 more key points.

## Slide 12: Cách Hoạt Động (3 min)
**Show**: Concept slide: "Cách Hoạt Động" — icon on right
**Say**: "Bước 1: Compose individual AI testing tools into an end-to-end  — and 2 more key points.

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
**Say**: "Let's recap the key takeaways: Individual AI tools become powerful when composed into a ...; Đầu ra của mỗi giai đoạn cung cấp đầu vào cho giai đoạn tiếp theo; The pipeline transforms raw test data into actionable int...; Bắt đầu simple (2-3 stages) and add complexity as you valid...."
