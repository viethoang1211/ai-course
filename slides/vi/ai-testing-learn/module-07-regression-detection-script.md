---
course: ai-testing-learn
module: 07
title: "Phát Hiện Regression"
duration: 50 min
slides: 16
---

# Module 07: Phát Hiện Regression — Teaching Script

## Pre-Session Setup
- [ ] Terminal open with `cd ai-testing-learn/07-regression-detection/examples`
- [ ] Virtual environment activated
- [ ] Verify: `python 01_change_impact_analysis.py` runs successfully
- [ ] Verify: `python 02_regression_root_cause.py` runs successfully

---

## Slide 1: Phát Hiện Regression (1 min)
**Show**: Title slide with module name and subtitle
**Say**: "Welcome to this module — Phát Hiện Regression. Sử dụng AI để phân tích thay đổi code và dự đoán tác động đến test"

## Slide 2: Nội Dung Bài Học (1 min)
**Show**: Module overview with 4 agenda items
**Say**: "Here's what we'll cover today: Sử dụng AI để phân tích thay đổi code và dự đoán tác động đến test, Thực hiện phân tích nguyên nhân gốc cho các regression, Hiểu cách liên hệ code diff với các test thất bại, Tìm hiểu các mẫu phân tích tác động thay đổi."

## Slide 3: Vấn Đề Cần Giải Quyết (3 min)
**Show**: Two-column comparison: Khi Chưa Có vs Với Module Này
**Say**: "On the left we have the problem — Khi Chưa Có. On the right, the solution — Với Module Này."

## Slide 4: Pipeline Điều Tra (3 min)
**Show**: Concept slide: "Pipeline Điều Tra" — icon on right
**Say**: "Sử dụng AI để phân tích thay đổi code và dự đoán tác động đến test — and 2 more key points.

## Slide 5: AI Bổ Sung Gì cho Phân Tích Regression (3 min)
**Show**: Concept slide: "AI Bổ Sung Gì cho Phân Tích Regression" — icon on right
**Say**: "Thực hiện phân tích nguyên nhân gốc cho các regression — and 2 more key points.

## Slide 6: Phân Tích Tác Động Thay Đổi (4 min)
**Show**: Code slide showing 01_change_impact_analysis.py
**Say**: "Let me walk you through this code. Hàm chính: analyze_change_impact()"

## Slide 7: Demo Trực Tiếp — Phân Tích Tác Động Thay Đổi (5 min)
**Show**: Demo slide with terminal showing `python 01_change_impact_analysis.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 01_change_impact_analysis.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 8: Phân Tích Nguyên Nhân Gốc Regression (4 min)
**Show**: Code slide showing 02_regression_root_cause.py
**Say**: "Let me walk you through this code. Hàm chính: find_regression_cause()"

## Slide 9: Demo Trực Tiếp — Phân Tích Nguyên Nhân Gốc Regression (5 min)
**Show**: Demo slide with terminal showing `python 02_regression_root_cause.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 02_regression_root_cause.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 10: Thách Thức & Giới Hạn (3 min)
**Show**: Concept slide: "Thách Thức & Giới Hạn" — icon on right
**Say**: "AI không thể tự chạy tests để xác minh giả thuyết của nó — and 3 more key points.

## Slide 11: Ứng Dụng Thực Tế (3 min)
**Show**: Concept slide: "Ứng Dụng Thực Tế" — icon on right
**Say**: "Sử dụng AI để phân tích thay đổi code và dự đoá... — and 2 more key points.

## Slide 12: Cách Hoạt Động (3 min)
**Show**: Concept slide: "Cách Hoạt Động" — icon on right
**Say**: "Bước 1: Sử dụng AI to analyze code changes and predict their test i — and 2 more key points.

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
**Say**: "Let's recap the key takeaways: AI can analyze multiple commits simultaneously for regres...; Chấm điểm rủi ro thay đổi code giúp ưu tiên điều tra; Correlating diffs with test failures narrows down root ca...; Always verify AI's hypothesis by actually running targete...."
