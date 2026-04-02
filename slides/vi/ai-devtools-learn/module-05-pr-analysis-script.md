---
course: ai-devtools-learn
module: 05
title: "Phân Tích & Tóm Tắt PR"
duration: 50 min
slides: 16
---

# Module 05: Phân Tích & Tóm Tắt PR — Teaching Script

## Pre-Session Setup
- [ ] Terminal open with `cd ai-devtools-learn/05-pr-analysis/examples`
- [ ] Virtual environment activated
- [ ] Verify: `python 01_pr_summary.py` runs successfully
- [ ] Verify: `python 02_pr_risk_analysis.py` runs successfully

---

## Slide 1: Phân Tích & Tóm Tắt PR (1 min)
**Show**: Title slide with module name and subtitle
**Say**: "Welcome to this module — Phân Tích & Tóm Tắt PR. Sử dụng AI để tóm tắt pull request lớn thành tổng quan dễ đọc"

## Slide 2: Nội Dung Bài Học (1 min)
**Show**: Module overview with 4 agenda items
**Say**: "Here's what we'll cover today: Sử dụng AI để tóm tắt pull request lớn thành tổ..., Phân tích PR về rủi ro: breaking changes, vấn đ..., Tìm hiểu các mẫu prompt cho đầu ra phân tích PR nhất quán, Hiểu cách AI triage giúp reviewer tập trung vào...."

## Slide 3: Vấn Đề Cần Giải Quyết (3 min)
**Show**: Two-column comparison: Khi Chưa Có vs Với Module Này
**Say**: "On the left we have the problem — Khi Chưa Có. On the right, the solution — Với Module Này."

## Slide 4: Pipeline Review PR (3 min)
**Show**: Concept slide: "Pipeline Review PR" — icon on right
**Say**: "Sử dụng AI để tóm tắt pull request lớn thành tổng quan dễ đọc — and 2 more key points.

## Slide 5: AI Phát Hiện Gì trong PR vs. Con Người (3 min)
**Show**: Concept slide: "AI Phát Hiện Gì trong PR vs. Con Người" — icon on right
**Say**: "Phân tích PR về rủi ro: breaking changes, vấn đề bảo mật, độ phức tạp — and 2 more key points.

## Slide 6: Tóm Tắt PR (4 min)
**Show**: Code slide showing 01_pr_summary.py
**Say**: "Let me walk you through this code. Hàm chính: summarize_pr()"

## Slide 7: Demo Trực Tiếp — Tóm Tắt PR (5 min)
**Show**: Demo slide with terminal showing `python 01_pr_summary.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 01_pr_summary.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 8: Phân Tích Rủi Ro PR (4 min)
**Show**: Code slide showing 02_pr_risk_analysis.py
**Say**: "Let me walk you through this code. Hàm chính: analyze_pr_risk()"

## Slide 9: Demo Trực Tiếp — Phân Tích Rủi Ro PR (5 min)
**Show**: Demo slide with terminal showing `python 02_pr_risk_analysis.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 02_pr_risk_analysis.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 10: Thách Thức & Giới Hạn (3 min)
**Show**: Concept slide: "Thách Thức & Giới Hạn" — icon on right
**Say**: "AI không biết deployment pipeline hoặc quy trình rollback của bạn — and 3 more key points.

## Slide 11: Ứng Dụng Thực Tế (3 min)
**Show**: Concept slide: "Ứng Dụng Thực Tế" — icon on right
**Say**: "Sử dụng AI để tóm tắt pull request lớn thành tổ... — and 2 more key points.

## Slide 12: Cách Hoạt Động (3 min)
**Show**: Concept slide: "Cách Hoạt Động" — icon on right
**Say**: "Bước 1: Sử dụng AI to summarize large pull requests into digestible — and 2 more key points.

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
**Say**: "Let's recap the key takeaways: Tóm tắt PR bằng AI tiết kiệm 30+ phút cho reviewer trên các PR lớn; Risk analysis highlights the 3 files that matter in a 47-...; Structured prompts produce consistent, actionable PR anal...; AI triage is a force multiplier — not a replacement for h...."
