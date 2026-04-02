---
course: ai-devtools-learn
module: 03
title: "Gợi Ý Refactoring"
duration: 50 min
slides: 16
---

# Module 03: Gợi Ý Refactoring — Teaching Script

## Pre-Session Setup
- [ ] Terminal open with `cd ai-devtools-learn/03-refactoring-suggestions/examples`
- [ ] Virtual environment activated
- [ ] Verify: `python 01_detect_code_smells.py` runs successfully
- [ ] Verify: `python 02_suggest_refactoring.py` runs successfully

---

## Slide 1: Gợi Ý Refactoring (1 min)
**Show**: Title slide with module name and subtitle
**Say**: "Welcome to this module — Gợi Ý Refactoring. Sử dụng AI để phát hiện code smell trong mã nguồn hiện có"

## Slide 2: Nội Dung Bài Học (1 min)
**Show**: Module overview with 4 agenda items
**Say**: "Here's what we'll cover today: Sử dụng AI để phát hiện code smell trong mã nguồn hiện có, Nắm bắt actionable refactoring suggestions with before/after ..., Hiểu các mẫu refactoring mà AI đề xuất tốt, Học cách ưu tiên refactoring dựa trên đánh giá rủi ro của AI."

## Slide 3: Vấn Đề Cần Giải Quyết (3 min)
**Show**: Two-column comparison: Khi Chưa Có vs Với Module Này
**Say**: "On the left we have the problem — Khi Chưa Có. On the right, the solution — Với Module Này."

## Slide 4: Phát Hiện Code Smell (4 min)
**Show**: Code slide showing 01_detect_code_smells.py
**Say**: "Let me walk you through this code. Hàm chính: process()"

## Slide 5: Demo Trực Tiếp — Phát Hiện Code Smell (5 min)
**Show**: Demo slide with terminal showing `python 01_detect_code_smells.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 01_detect_code_smells.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 6: Gợi Ý Refactoring Code (4 min)
**Show**: Code slide showing 02_suggest_refactoring.py
**Say**: "Let me walk you through this code. Hàm chính: send_notification()"

## Slide 7: Demo Trực Tiếp — Gợi Ý Refactoring (5 min)
**Show**: Demo slide with terminal showing `python 02_suggest_refactoring.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 02_suggest_refactoring.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 8: Thách Thức & Giới Hạn (3 min)
**Show**: Concept slide: "Thách Thức & Giới Hạn" — icon on right
**Say**: "AI có thể gợi ý over-engineering cho code đơn giản — and 2 more key points.

## Slide 9: Ứng Dụng Thực Tế (3 min)
**Show**: Concept slide: "Ứng Dụng Thực Tế" — icon on right
**Say**: "Sử dụng AI để phát hiện code smell trong mã nguồn hiện có — and 2 more key points.

## Slide 10: Cách Hoạt Động (3 min)
**Show**: Concept slide: "Cách Hoạt Động" — icon on right
**Say**: "Bước 1: Sử dụng AI để phát hiện code smell trong mã nguồn hiện có — and 2 more key points.

## Slide 11: Các Lỗi Thường Gặp Cần Tránh (3 min)
**Show**: Concept slide: "Các Lỗi Thường Gặp Cần Tránh" — icon on right
**Say**: "Bỏ qua xác thực đầu vào trước khi xử lý — and 3 more key points.

## Slide 12: Mẹo Thực Tế & Phương Pháp Tốt Nhất (3 min)
**Show**: Concept slide: "Mẹo Thực Tế & Phương Pháp Tốt Nhất" — icon on right
**Say**: "Bắt đầu đơn giản, tăng dần độ phức tạp — and 3 more key points.

## Slide 13: Khi Nào Nên Dùng Mẫu Này (3 min)
**Show**: Concept slide: "Khi Nào Nên Dùng Mẫu Này" — icon on right
**Say**: "Khi quy trình thủ công quá chậm hoặc dễ sai — and 2 more key points.

## Slide 14: Nhận Định Quan Trọng (3 min)
**Show**: Concept slide: "Nhận Định Quan Trọng" — icon on right
**Say**: "AI can identify code smells that become invisible to developers who... — and 3 more key points.

## Slide 15: Nhìn Về Phía Trước (3 min)
**Show**: Concept slide: "Nhìn Về Phía Trước" — icon on right
**Say**: "Tiếp: Module 04 — Documentation Generation — and 2 more key points.

## Slide 16: Tóm Tắt Bài Học (2 min)
**Show**: Key takeaways (4 items) and next module teaser
**Say**: "Let's recap the key takeaways: AI can identify code smells that become invisible to deve...; Structured prompts help AI provide consistent, actionable...; Luôn chạy tests sau khi áp dụng refactoring do AI gợi ý; Bắt đầu với gợi ý có tác động cao nhất, rủi ro thấp nhất."
