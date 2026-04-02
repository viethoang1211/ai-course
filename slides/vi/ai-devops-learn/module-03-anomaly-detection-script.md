---
course: ai-devops-learn
module: 03
title: "Phát Hiện Bất Thường"
duration: 50 min
slides: 16
---

# Module 03: Phát Hiện Bất Thường — Teaching Script

## Pre-Session Setup
- [ ] Terminal open with `cd ai-devops-learn/03-anomaly-detection/examples`
- [ ] Virtual environment activated
- [ ] Verify: `python 01_metric_anomaly.py` runs successfully
- [ ] Verify: `python 02_log_anomaly.py` runs successfully

---

## Slide 1: Phát Hiện Bất Thường (1 min)
**Show**: Title slide with module name and subtitle
**Say**: "Welcome to this module — Phát Hiện Bất Thường. Phát hiện bất thường trong metrics và dữ liệu log bằng AI"

## Slide 2: Nội Dung Bài Học (1 min)
**Show**: Module overview with 4 agenda items
**Say**: "Here's what we'll cover today: Phát hiện bất thường trong metrics và dữ liệu log bằng AI, Phân biệt biến động bình thường với sự cố thực sự, Xây dựng phát hiện bất thường không cần ngưỡng, Kết hợp phương pháp thống kê và phương pháp dựa trên AI."

## Slide 3: Vấn Đề Cần Giải Quyết (3 min)
**Show**: Two-column comparison: Khi Chưa Có vs Với Module Này
**Say**: "On the left we have the problem — Khi Chưa Có. On the right, the solution — Với Module Này."

## Slide 4: Ngưỡng Tĩnh vs. Phát Hiện bằng AI (3 min)
**Show**: Concept slide: "Ngưỡng Tĩnh vs. Phát Hiện bằng AI" — icon on right
**Say**: "Phát hiện bất thường trong metrics và dữ liệu log bằng AI — and 2 more key points.

## Slide 5: Phát Hiện Bất Thường Metric (4 min)
**Show**: Code slide showing 01_metric_anomaly.py
**Say**: "Let me walk you through this code. Hàm chính: detect_anomalies()"

## Slide 6: Demo Trực Tiếp — Phát Hiện Bất Thường Metric (5 min)
**Show**: Demo slide with terminal showing `python 01_metric_anomaly.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 01_metric_anomaly.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 7: Phát Hiện Bất Thường Dựa Trên Log (4 min)
**Show**: Code slide showing 02_log_anomaly.py
**Say**: "Let me walk you through this code. Hàm chính: compute_frequency_profile()"

## Slide 8: Demo Trực Tiếp — Phát Hiện Bất Thường Dựa Trên Log (5 min)
**Show**: Demo slide with terminal showing `python 02_log_anomaly.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 02_log_anomaly.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 9: Thách Thức & Giới Hạn (3 min)
**Show**: Concept slide: "Thách Thức & Giới Hạn" — icon on right
**Say**: "Phát hiện bất thường chỉ là nửa trận chiến — and 2 more key points.

## Slide 10: Ứng Dụng Thực Tế (3 min)
**Show**: Concept slide: "Ứng Dụng Thực Tế" — icon on right
**Say**: "Phát hiện bất thường trong metrics và dữ liệu log bằng AI — and 2 more key points.

## Slide 11: Cách Hoạt Động (3 min)
**Show**: Concept slide: "Cách Hoạt Động" — icon on right
**Say**: "Bước 1: Phát hiện bất thường trong metrics và dữ liệu log bằng AI — and 2 more key points.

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
**Say**: "Phát hiện bất thường bằng AI thích ứng với các mẫu mà không cần ngưỡng thủ công — and 2 more key points.

## Slide 16: Tóm Tắt Bài Học (2 min)
**Show**: Key takeaways (3 items) and next module teaser
**Say**: "Let's recap the key takeaways: AI anomaly detection adapts to patterns without manual th...; Context matters: the same metric value can be normal or a...; Kết hợp statistical baselines with AI reasoning for best ...."
