---
course: ai-devops-learn
module: 08
title: "Pipeline AI SRE"
duration: 50 min
slides: 16
---

# Module 08: Pipeline AI SRE — Teaching Script

## Pre-Session Setup
- [ ] Terminal open with `cd ai-devops-learn/08-ai-sre-pipeline/examples`
- [ ] Virtual environment activated
- [ ] Verify: `python 01_ops_pipeline.py` runs successfully
- [ ] Verify: `python 02_ai_sre_assistant.py` runs successfully

---

## Slide 1: Pipeline AI SRE (1 min)
**Show**: Title slide with module name and subtitle
**Say**: "Welcome to this module — Pipeline AI SRE. Nối chuỗi công cụ vận hành AI thành pipeline end-to-end"

## Slide 2: Nội Dung Bài Học (1 min)
**Show**: Module overview with 4 agenda items
**Say**: "Here's what we'll cover today: Nối chuỗi công cụ vận hành AI thành pipeline end-to-end, Xây dựng a multi-stage pipeline: classify → diagnose → recom..., Tạo trợ lý SRE hội thoại với bộ nhớ phiên, Kết hợp tất cả kỹ năng khóa học thành quy trình vận hành thống nhất."

## Slide 3: Vấn Đề Cần Giải Quyết (3 min)
**Show**: Two-column comparison: Khi Chưa Có vs Với Module Này
**Say**: "On the left we have the problem — Khi Chưa Có. On the right, the solution — Với Module Này."

## Slide 4: Pipeline End-to-End (3 min)
**Show**: Concept slide: "Pipeline End-to-End" — icon on right
**Say**: "Nối chuỗi công cụ vận hành AI thành pipeline end-to-end — and 2 more key points.

## Slide 5: Các Giai Đoạn Pipeline (3 min)
**Show**: Concept slide: "Các Giai Đoạn Pipeline" — icon on right
**Say**: "Xây dựng pipeline đa giai đoạn: phân loại → chẩn đoán → đề xuất — and 2 more key points.

## Slide 6: Trợ Lý SRE Hội Thoại (3 min)
**Show**: Concept slide: "Trợ Lý SRE Hội Thoại" — icon on right
**Say**: "Tạo trợ lý SRE hội thoại với bộ nhớ phiên — and 2 more key points.

## Slide 7: Pipeline Vận Hành (4 min)
**Show**: Code slide showing 01_ops_pipeline.py
**Say**: "Let me walk you through this code. Hàm chính: stage_classify()"

## Slide 8: Demo Trực Tiếp — Pipeline Vận Hành (5 min)
**Show**: Demo slide with terminal showing `python 01_ops_pipeline.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 01_ops_pipeline.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 9: Trợ Lý AI SRE (4 min)
**Show**: Code slide showing 02_ai_sre_assistant.py
**Say**: "Let me walk you through this code. Hàm chính: run_sre_session()"

## Slide 10: Demo Trực Tiếp — Trợ Lý AI SRE (5 min)
**Show**: Demo slide with terminal showing `python 02_ai_sre_assistant.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 02_ai_sre_assistant.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 11: Thách Thức & Giới Hạn (3 min)
**Show**: Concept slide: "Thách Thức & Giới Hạn" — icon on right
**Say**: "Pipeline is a proof-of-concept — production systems need error hand... — and 2 more key points.

## Slide 12: Ứng Dụng Thực Tế (3 min)
**Show**: Concept slide: "Ứng Dụng Thực Tế" — icon on right
**Say**: "Nối chuỗi AI-powered ops tools into an end-to-end p... — and 2 more key points.

## Slide 13: Cách Hoạt Động (3 min)
**Show**: Concept slide: "Cách Hoạt Động" — icon on right
**Say**: "Bước 1: Nối chuỗi công cụ vận hành AI thành pipeline end-to-end — and 2 more key points.

## Slide 14: Các Lỗi Thường Gặp Cần Tránh (3 min)
**Show**: Concept slide: "Các Lỗi Thường Gặp Cần Tránh" — icon on right
**Say**: "Bỏ qua xác thực đầu vào trước khi xử lý — and 3 more key points.

## Slide 15: Mẹo Thực Tế & Phương Pháp Tốt Nhất (3 min)
**Show**: Concept slide: "Mẹo Thực Tế & Phương Pháp Tốt Nhất" — icon on right
**Say**: "Bắt đầu đơn giản, tăng dần độ phức tạp — and 3 more key points.

## Slide 16: Tóm Tắt Bài Học (2 min)
**Show**: Key takeaways (3 items) and next module teaser
**Say**: "Let's recap the key takeaways: Chaining AI stages into a pipeline eliminates manual glue...; A conversational SRE assistant maintains context across a...; The full pipeline combines every skill from the course: l...."
