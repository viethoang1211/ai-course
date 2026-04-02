---
course: ai-chatbot-learn
module: 07
title: "Đánh Giá & Cải Thiện"
duration: 50 min
slides: 16
---

# Module 07: Đánh Giá & Cải Thiện — Teaching Script

## Pre-Session Setup
- [ ] Terminal open with `cd ai-chatbot-learn/07-evaluation-improvement/examples`
- [ ] Virtual environment activated
- [ ] Verify: `python 01_conversation_scoring.py` runs successfully
- [ ] Verify: `python 02_ab_testing_prompts.py` runs successfully

---

## Slide 1: Đánh Giá & Cải Thiện (1 min)
**Show**: Title slide with module name and subtitle
**Say**: "Welcome to this module — Đánh Giá & Cải Thiện. Chấm điểm hội thoại chatbot theo các chỉ số chất lượng"

## Slide 2: Nội Dung Bài Học (1 min)
**Show**: Module overview with 4 agenda items
**Say**: "Here's what we'll cover today: Chấm điểm hội thoại chatbot theo các chỉ số chất lượng, Triển khai mẫu đánh giá AI-as-judge, A/B test các prompt khác nhau một cách có hệ thống, Xây dựng vòng phản hồi để cải tiến liên tục."

## Slide 3: Vấn Đề Cần Giải Quyết (3 min)
**Show**: Two-column comparison: Khi Chưa Có vs Với Module Này
**Say**: "On the left we have the problem — Khi Chưa Có. On the right, the solution — Với Module Này."

## Slide 4: Vòng Lặp Đánh Giá (3 min)
**Show**: Concept slide: "Vòng Lặp Đánh Giá" — icon on right
**Say**: "Chấm điểm hội thoại chatbot theo các chỉ số chất lượng — and 2 more key points.

## Slide 5: Các Chiều Đánh Giá (3 min)
**Show**: Concept slide: "Các Chiều Đánh Giá" — icon on right
**Say**: "Triển khai mẫu đánh giá AI-as-judge — and 2 more key points.

## Slide 6: Chấm Điểm Hội Thoại (4 min)
**Show**: Code slide showing 01_conversation_scoring.py
**Say**: "Let me walk you through this code. Hàm chính: score_conversation()"

## Slide 7: Demo Trực Tiếp — Chấm Điểm Hội Thoại (5 min)
**Show**: Demo slide with terminal showing `python 01_conversation_scoring.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 01_conversation_scoring.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 8: A/B Testing Prompt (4 min)
**Show**: Code slide showing 02_ab_testing_prompts.py
**Say**: "Let me walk you through this code. Hàm chính: generate_response()"

## Slide 9: Demo Trực Tiếp — A/B Testing Prompt (5 min)
**Show**: Demo slide with terminal showing `python 02_ab_testing_prompts.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 02_ab_testing_prompts.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 10: Thách Thức & Giới Hạn (3 min)
**Show**: Concept slide: "Thách Thức & Giới Hạn" — icon on right
**Say**: "Prototype đánh giá hoạt động nhưng chưa sẵn sàng cho production — and 2 more key points.

## Slide 11: Ứng Dụng Thực Tế (3 min)
**Show**: Concept slide: "Ứng Dụng Thực Tế" — icon on right
**Say**: "Chấm điểm hội thoại chatbot theo các chỉ số chất lượng — and 2 more key points.

## Slide 12: Cách Hoạt Động (3 min)
**Show**: Concept slide: "Cách Hoạt Động" — icon on right
**Say**: "Bước 1: Chấm điểm hội thoại chatbot theo các chỉ số chất lượng — and 2 more key points.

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
**Say**: "Let's recap the key takeaways: AI-as-judge có thể đánh giá chất lượng hội thoại ở quy mô lớn; A/B testing prompt cung cấp cải tiến dựa trên dữ liệu; Kết hợp automated metrics with user feedback for best res...; Đánh giá nên liên tục, không phải một lần."
