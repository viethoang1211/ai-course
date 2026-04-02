---
course: ai-testing-learn
module: 05
title: "Phân Tích Báo Cáo Lỗi"
duration: 50 min
slides: 16
---

# Module 05: Phân Tích Báo Cáo Lỗi — Teaching Script

## Pre-Session Setup
- [ ] Terminal open with `cd ai-testing-learn/05-bug-report-analysis/examples`
- [ ] Virtual environment activated
- [ ] Verify: `python 01_classify_bugs.py` runs successfully
- [ ] Verify: `python 02_deduplicate_reports.py` runs successfully

---

## Slide 1: Phân Tích Báo Cáo Lỗi (1 min)
**Show**: Title slide with module name and subtitle
**Say**: "Welcome to this module — Phân Tích Báo Cáo Lỗi. Sử dụng AI để phân loại và ưu tiên báo cáo lỗi tự động"

## Slide 2: Nội Dung Bài Học (1 min)
**Show**: Module overview with 4 agenda items
**Say**: "Here's what we'll cover today: Sử dụng AI để phân loại và ưu tiên báo cáo lỗi tự động, Phát hiện báo cáo lỗi trùng lặp bằng độ tương đồng ngữ nghĩa, Hiểu cách AI bổ sung thông tin còn thiếu vào bá..., Tìm hiểu các mẫu tích hợp AI vào quy trình phân loại bug."

## Slide 3: Vấn Đề Cần Giải Quyết (3 min)
**Show**: Two-column comparison: Khi Chưa Có vs Với Module Này
**Say**: "On the left we have the problem — Khi Chưa Có. On the right, the solution — Với Module Này."

## Slide 4: Pipeline Phân Loại (3 min)
**Show**: Concept slide: "Pipeline Phân Loại" — icon on right
**Say**: "Sử dụng AI để phân loại và ưu tiên báo cáo lỗi tự động — and 2 more key points.

## Slide 5: AI Có Thể Làm Gì với Báo Cáo Lỗi (3 min)
**Show**: Concept slide: "AI Có Thể Làm Gì với Báo Cáo Lỗi" — icon on right
**Say**: "Phát hiện báo cáo lỗi trùng lặp bằng độ tương đồng ngữ nghĩa — and 2 more key points.

## Slide 6: Phân Loại Báo Cáo Lỗi (4 min)
**Show**: Code slide showing 01_classify_bugs.py
**Say**: "Let me walk you through this code. Hàm chính: classify_bugs()"

## Slide 7: Demo Trực Tiếp — Phân Loại Báo Cáo Lỗi (5 min)
**Show**: Demo slide with terminal showing `python 01_classify_bugs.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 01_classify_bugs.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 8: Loại Bỏ Báo Cáo Lỗi Trùng Lặp (4 min)
**Show**: Code slide showing 02_deduplicate_reports.py
**Say**: "Let me walk you through this code. Hàm chính: find_duplicates()"

## Slide 9: Demo Trực Tiếp — Loại Bỏ Báo Cáo Lỗi Trùng Lặp (5 min)
**Show**: Demo slide with terminal showing `python 02_deduplicate_reports.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 02_deduplicate_reports.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 10: Thách Thức & Giới Hạn (3 min)
**Show**: Concept slide: "Thách Thức & Giới Hạn" — icon on right
**Say**: "AI không có quyền truy cập codebase để xác minh tính hợp lệ của bug — and 3 more key points.

## Slide 11: Ứng Dụng Thực Tế (3 min)
**Show**: Concept slide: "Ứng Dụng Thực Tế" — icon on right
**Say**: "Sử dụng AI để phân loại và ưu tiên báo cáo lỗi ... — and 2 more key points.

## Slide 12: Cách Hoạt Động (3 min)
**Show**: Concept slide: "Cách Hoạt Động" — icon on right
**Say**: "Bước 1: Sử dụng AI to classify and prioritize bug reports automatic — and 2 more key points.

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
**Say**: "Let's recap the key takeaways: AI có thể tự động hóa các phần máy móc của quy trình phân loại bug; Phân loại hoạt động tốt nhất với danh mục được định nghĩa rõ; Phát hiện trùng lặp tiết kiệm đáng kể thời gian QA; AI triage should assist, not replace, human judgment on e...."
