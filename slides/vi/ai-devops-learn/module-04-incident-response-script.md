---
course: ai-devops-learn
module: 04
title: "Xử Lý Sự Cố"
duration: 50 min
slides: 16
---

# Module 04: Xử Lý Sự Cố — Teaching Script

## Pre-Session Setup
- [ ] Terminal open with `cd ai-devops-learn/04-incident-response/examples`
- [ ] Virtual environment activated
- [ ] Verify: `python 01_incident_summarizer.py` runs successfully
- [ ] Verify: `python 02_timeline_generator.py` runs successfully

---

## Slide 1: Xử Lý Sự Cố (1 min)
**Show**: Title slide with module name and subtitle
**Say**: "Welcome to this module — Xử Lý Sự Cố. Tự động tạo tóm tắt sự cố có cấu trúc từ dữ liệu thô"

## Slide 2: Nội Dung Bài Học (1 min)
**Show**: Module overview with 4 agenda items
**Say**: "Here's what we'll cover today: Tự động tạo tóm tắt sự cố có cấu trúc từ dữ liệu thô, Xây dựng timelines from heterogeneous sources (alerts, logs,..., Tính toán các metrics sự cố chính (TTD, TTM), Tạo tài liệu post-incident khách quan, dựa trên sự kiện."

## Slide 3: Vấn Đề Cần Giải Quyết (3 min)
**Show**: Two-column comparison: Khi Chưa Có vs Với Module Này
**Say**: "On the left we have the problem — Khi Chưa Có. On the right, the solution — Với Module Này."

## Slide 4: Từ Dữ Liệu Thô đến Tóm Tắt Có Cấu Trúc (3 min)
**Show**: Concept slide: "Từ Dữ Liệu Thô đến Tóm Tắt Có Cấu Trúc" — icon on right
**Say**: "Tự động tạo tóm tắt sự cố có cấu trúc từ dữ liệu thô — and 2 more key points.

## Slide 5: AI Tạo Ra Gì (3 min)
**Show**: Concept slide: "AI Tạo Ra Gì" — icon on right
**Say**: "Xây dựng dòng thời gian từ nhiều nguồn khác nhau (alerts, logs, chat) — and 2 more key points.

## Slide 6: Tương Quan Timeline (3 min)
**Show**: Concept slide: "Tương Quan Timeline" — icon on right
**Say**: "Tính toán các metrics sự cố chính (TTD, TTM) — and 2 more key points.

## Slide 7: Công Cụ Tóm Tắt Sự Cố (4 min)
**Show**: Code slide showing 01_incident_summarizer.py
**Say**: "Let me walk you through this code. Hàm chính: summarize_incident()"

## Slide 8: Demo Trực Tiếp — Công Cụ Tóm Tắt Sự Cố (5 min)
**Show**: Demo slide with terminal showing `python 01_incident_summarizer.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 01_incident_summarizer.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 9: Công Cụ Tạo Timeline Sự Cố (4 min)
**Show**: Code slide showing 02_timeline_generator.py
**Say**: "Let me walk you through this code. Hàm chính: build_timeline()"

## Slide 10: Demo Trực Tiếp — Công Cụ Tạo Timeline Sự Cố (5 min)
**Show**: Demo slide with terminal showing `python 02_timeline_generator.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 02_timeline_generator.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 11: Thách Thức & Giới Hạn (3 min)
**Show**: Concept slide: "Thách Thức & Giới Hạn" — icon on right
**Say**: "Tóm tắt một sự cố mỗi lần nhưng không xử lý được lũ cảnh báo — and 2 more key points.

## Slide 12: Ứng Dụng Thực Tế (3 min)
**Show**: Concept slide: "Ứng Dụng Thực Tế" — icon on right
**Say**: "Auto-generate structured incident summaries fro... — and 2 more key points.

## Slide 13: Cách Hoạt Động (3 min)
**Show**: Concept slide: "Cách Hoạt Động" — icon on right
**Say**: "Bước 1: Auto-generate structured incident summaries from raw da — and 2 more key points.

## Slide 14: Các Lỗi Thường Gặp Cần Tránh (3 min)
**Show**: Concept slide: "Các Lỗi Thường Gặp Cần Tránh" — icon on right
**Say**: "Bỏ qua xác thực đầu vào trước khi xử lý — and 3 more key points.

## Slide 15: Mẹo Thực Tế & Phương Pháp Tốt Nhất (3 min)
**Show**: Concept slide: "Mẹo Thực Tế & Phương Pháp Tốt Nhất" — icon on right
**Say**: "Bắt đầu đơn giản, tăng dần độ phức tạp — and 3 more key points.

## Slide 16: Tóm Tắt Bài Học (2 min)
**Show**: Key takeaways (3 items) and next module teaser
**Say**: "Let's recap the key takeaways: AI can produce incident summaries in seconds from scatter...; Timeline correlation across sources reveals trigger, dete...; Always review AI-generated summaries for accuracy before ...."
