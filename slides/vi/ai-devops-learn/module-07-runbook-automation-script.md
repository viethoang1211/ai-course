---
course: ai-devops-learn
module: 07
title: "Tự Động Hóa Runbook"
duration: 50 min
slides: 16
---

# Module 07: Tự Động Hóa Runbook — Teaching Script

## Pre-Session Setup
- [ ] Terminal open with `cd ai-devops-learn/07-runbook-automation/examples`
- [ ] Virtual environment activated
- [ ] Verify: `python 01_runbook_executor.py` runs successfully
- [ ] Verify: `python 02_automated_remediation.py` runs successfully

---

## Slide 1: Tự Động Hóa Runbook (1 min)
**Show**: Title slide with module name and subtitle
**Say**: "Welcome to this module — Tự Động Hóa Runbook. Chuyển đổi runbook thủ công thành các bước AI có thể thực thi"

## Slide 2: Nội Dung Bài Học (1 min)
**Show**: Module overview with 4 agenda items
**Say**: "Here's what we'll cover today: Chuyển đổi runbook thủ công thành các bước AI có thể thực thi, Xây dựng quy trình khắc phục tự động với kiểm tra an toàn, Triển khai chế độ dry-run và cổng phê duyệt, Tạo các mẫu tự động hóa tự phục hồi."

## Slide 3: Vấn Đề Cần Giải Quyết (3 min)
**Show**: Two-column comparison: Khi Chưa Có vs Với Module Này
**Say**: "On the left we have the problem — Khi Chưa Có. On the right, the solution — Với Module Này."

## Slide 4: Thủ Công vs. Tự Động (3 min)
**Show**: Concept slide: "Thủ Công vs. Tự Động" — icon on right
**Say**: "Chuyển đổi runbook thủ công thành các bước AI có thể thực thi — and 2 more key points.

## Slide 5: Bộ Thực Thi Runbook (4 min)
**Show**: Code slide showing 01_runbook_executor.py
**Say**: "Let me walk you through this code. Hàm chính: generate_runbook_commands()"

## Slide 6: Demo Trực Tiếp — Bộ Thực Thi Runbook (5 min)
**Show**: Demo slide with terminal showing `python 01_runbook_executor.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 01_runbook_executor.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 7: Khắc Phục Tự Động (4 min)
**Show**: Code slide showing 02_automated_remediation.py
**Say**: "Let me walk you through this code. Hàm chính: decide_remediation()"

## Slide 8: Demo Trực Tiếp — Khắc Phục Tự Động (5 min)
**Show**: Demo slide with terminal showing `python 02_automated_remediation.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 02_automated_remediation.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 9: Thách Thức & Giới Hạn (3 min)
**Show**: Concept slide: "Thách Thức & Giới Hạn" — icon on right
**Say**: "Các script tự động hóa riêng lẻ không kết hợp thành hệ thống thống nhất — and 2 more key points.

## Slide 10: Ứng Dụng Thực Tế (3 min)
**Show**: Concept slide: "Ứng Dụng Thực Tế" — icon on right
**Say**: "Chuyển đổi runbook thủ công thành các bước AI có thể thực thi — and 2 more key points.

## Slide 11: Cách Hoạt Động (3 min)
**Show**: Concept slide: "Cách Hoạt Động" — icon on right
**Say**: "Bước 1: Chuyển đổi runbook thủ công thành các bước AI có thể thực thi — and 2 more key points.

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
**Say**: "AI có thể phân tích runbook ngôn ngữ tự nhiên thành các bước thực thi được — and 2 more key points.

## Slide 16: Tóm Tắt Bài Học (2 min)
**Show**: Key takeaways (3 items) and next module teaser
**Say**: "Let's recap the key takeaways: AI có thể phân tích runbook ngôn ngữ tự nhiên thành các bước thực thi được; Luôn bao gồm chế độ dry-run và cổng phê duyệt để đảm bảo an toàn; Automated remediation should be incremental — start with ...."
