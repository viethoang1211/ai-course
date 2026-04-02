---
course: ai-chatbot-learn
module: 05
title: "Rào Chắn & An Toàn"
duration: 50 min
slides: 16
---

# Module 05: Rào Chắn & An Toàn — Teaching Script

## Pre-Session Setup
- [ ] Terminal open with `cd ai-chatbot-learn/05-guardrails-safety/examples`
- [ ] Virtual environment activated
- [ ] Verify: `python 01_input_validation.py` runs successfully
- [ ] Verify: `python 02_output_guardrails.py` runs successfully
- [ ] Verify: `python 03_topic_boundaries.py` runs successfully

---

## Slide 1: Rào Chắn & An Toàn (1 min)
**Show**: Title slide with module name and subtitle
**Say**: "Welcome to this module — Rào Chắn & An Toàn. Kiểm tra và làm sạch đầu vào người dùng trước khi xử lý"

## Slide 2: Nội Dung Bài Học (1 min)
**Show**: Module overview with 4 agenda items
**Say**: "Here's what we'll cover today: Kiểm tra và làm sạch đầu vào người dùng trước khi xử lý, Triển khai guardrails đầu ra để lọc nội dung có hại, Đặt ranh giới chủ đề để giữ chatbot đúng nhiệm vụ, Phòng thủ trước các cuộc tấn công prompt injection phổ biến."

## Slide 3: Vấn Đề Cần Giải Quyết (3 min)
**Show**: Two-column comparison: Khi Chưa Có vs Với Module Này
**Say**: "On the left we have the problem — Khi Chưa Có. On the right, the solution — Với Module Này."

## Slide 4: Phòng Thủ Nhiều Lớp (3 min)
**Show**: Concept slide: "Phòng Thủ Nhiều Lớp" — icon on right
**Say**: "Kiểm tra và làm sạch đầu vào người dùng trước khi xử lý — and 2 more key points.

## Slide 5: Các Lớp Rào Chắn (3 min)
**Show**: Concept slide: "Các Lớp Rào Chắn" — icon on right
**Say**: "Triển khai guardrails đầu ra để lọc nội dung có hại — and 2 more key points.

## Slide 6: Xác Thực Đầu Vào (4 min)
**Show**: Code slide showing 01_input_validation.py
**Say**: "Let me walk you through this code. Hàm chính: basic_input_check()"

## Slide 7: Demo Trực Tiếp — Xác Thực Đầu Vào (5 min)
**Show**: Demo slide with terminal showing `python 01_input_validation.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 01_input_validation.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 8: Guardrails Đầu Ra (4 min)
**Show**: Code slide showing 02_output_guardrails.py
**Say**: "Let me walk you through this code. Hàm chính: check_output_safety()"

## Slide 9: Demo Trực Tiếp — Guardrails Đầu Ra (5 min)
**Show**: Demo slide with terminal showing `python 02_output_guardrails.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 02_output_guardrails.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 10: Ranh Giới Chủ Đề (4 min)
**Show**: Code slide showing 03_topic_boundaries.py
**Say**: "Let me walk you through this code. Hàm chính: check_topic()"

## Slide 11: Demo Trực Tiếp — Ranh Giới Chủ Đề (5 min)
**Show**: Demo slide with terminal showing `python 03_topic_boundaries.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 03_topic_boundaries.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 12: Thách Thức & Giới Hạn (3 min)
**Show**: Concept slide: "Thách Thức & Giới Hạn" — icon on right
**Say**: "Chatbot can only talk — it can't take actions like booking or query... — and 2 more key points.

## Slide 13: Ứng Dụng Thực Tế (3 min)
**Show**: Concept slide: "Ứng Dụng Thực Tế" — icon on right
**Say**: "Kiểm tra và làm sạch đầu vào người dùng trước k... — and 2 more key points.

## Slide 14: Cách Hoạt Động (3 min)
**Show**: Concept slide: "Cách Hoạt Động" — icon on right
**Say**: "Bước 1: Kiểm tra và làm sạch đầu vào người dùng trước khi xử lý — and 2 more key points.

## Slide 15: Các Lỗi Thường Gặp Cần Tránh (3 min)
**Show**: Concept slide: "Các Lỗi Thường Gặp Cần Tránh" — icon on right
**Say**: "Bỏ qua xác thực đầu vào trước khi xử lý — and 3 more key points.

## Slide 16: Tóm Tắt Bài Học (2 min)
**Show**: Key takeaways (4 items) and next module teaser
**Say**: "Let's recap the key takeaways: Rào chắn là thiết yếu cho mọi chatbot production; Defense in depth: validate input, constrain topics, filte...; AI-based classification is more robust than keyword filte...; Kiểm thử rào chắn với đầu vào adversarial trước khi triển khai."
