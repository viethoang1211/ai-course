---
course: ai-devops-learn
module: 05
title: "Quản Lý Cảnh Báo"
duration: 50 min
slides: 16
---

# Module 05: Quản Lý Cảnh Báo — Teaching Script

## Pre-Session Setup
- [ ] Terminal open with `cd ai-devops-learn/05-alert-management/examples`
- [ ] Virtual environment activated
- [ ] Verify: `python 01_alert_classifier.py` runs successfully
- [ ] Verify: `python 02_alert_correlation.py` runs successfully

---

## Slide 1: Quản Lý Cảnh Báo (1 min)
**Show**: Title slide with module name and subtitle
**Say**: "Welcome to this module — Quản Lý Cảnh Báo. Phân loại cảnh báo theo mức ưu tiên, danh mục, và người phụ trách"

## Slide 2: Nội Dung Bài Học (1 min)
**Show**: Module overview with 4 agenda items
**Say**: "Here's what we'll cover today: Phân loại cảnh báo theo mức ưu tiên, danh mục, và người phụ trách, Tương quan các cảnh báo liên quan thành sự cố thống nhất, Giảm alert noise by grouping symptom alerts under root ..., Xây dựng pipeline phân loại cảnh báo bằng AI."

## Slide 3: Vấn Đề Cần Giải Quyết (3 min)
**Show**: Two-column comparison: Khi Chưa Có vs Với Module Này
**Say**: "On the left we have the problem — Khi Chưa Có. On the right, the solution — Với Module Này."

## Slide 4: Phân Loại Cảnh Báo (3 min)
**Show**: Concept slide: "Phân Loại Cảnh Báo" — icon on right
**Say**: "Phân loại cảnh báo theo mức ưu tiên, danh mục, và người phụ trách — and 2 more key points.

## Slide 5: Các Chiều Phân Loại (3 min)
**Show**: Concept slide: "Các Chiều Phân Loại" — icon on right
**Say**: "Tương quan các cảnh báo liên quan thành sự cố thống nhất — and 2 more key points.

## Slide 6: Tương Quan Cảnh Báo (3 min)
**Show**: Concept slide: "Tương Quan Cảnh Báo" — icon on right
**Say**: "Giảm nhiễu cảnh báo bằng cách nhóm triệu chứng theo nguyên nhân gốc — and 2 more key points.

## Slide 7: Bộ Phân Loại Cảnh Báo (4 min)
**Show**: Code slide showing 01_alert_classifier.py
**Say**: "Let me walk you through this code. Hàm chính: classify_alerts()"

## Slide 8: Demo Trực Tiếp — Bộ Phân Loại Cảnh Báo (5 min)
**Show**: Demo slide with terminal showing `python 01_alert_classifier.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 01_alert_classifier.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 9: Tương Quan Cảnh Báo — Triển Khai (4 min)
**Show**: Code slide showing 02_alert_correlation.py
**Say**: "Let me walk you through this code. Hàm chính: correlate_alerts()"

## Slide 10: Demo Trực Tiếp — Tương Quan Cảnh Báo (5 min)
**Show**: Demo slide with terminal showing `python 02_alert_correlation.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 02_alert_correlation.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 11: Thách Thức & Giới Hạn (3 min)
**Show**: Concept slide: "Thách Thức & Giới Hạn" — icon on right
**Say**: "Classifies and correlates alerts but doesn't explain *why* the prob... — and 2 more key points.

## Slide 12: Ứng Dụng Thực Tế (3 min)
**Show**: Concept slide: "Ứng Dụng Thực Tế" — icon on right
**Say**: "Phân loại alerts by priority, category, and owne... — and 2 more key points.

## Slide 13: Cách Hoạt Động (3 min)
**Show**: Concept slide: "Cách Hoạt Động" — icon on right
**Say**: "Bước 1: Phân loại cảnh báo theo mức ưu tiên, danh mục, và người phụ trách — and 2 more key points.

## Slide 14: Các Lỗi Thường Gặp Cần Tránh (3 min)
**Show**: Concept slide: "Các Lỗi Thường Gặp Cần Tránh" — icon on right
**Say**: "Bỏ qua xác thực đầu vào trước khi xử lý — and 3 more key points.

## Slide 15: Mẹo Thực Tế & Phương Pháp Tốt Nhất (3 min)
**Show**: Concept slide: "Mẹo Thực Tế & Phương Pháp Tốt Nhất" — icon on right
**Say**: "Bắt đầu đơn giản, tăng dần độ phức tạp — and 3 more key points.

## Slide 16: Tóm Tắt Bài Học (2 min)
**Show**: Key takeaways (3 items) and next module teaser
**Say**: "Let's recap the key takeaways: AI classification turns a wall of alerts into a prioritiz...; Alert correlation reduces dozens of alerts to a handful o...; Kết hợp classification and correlation for effective on-c...."
