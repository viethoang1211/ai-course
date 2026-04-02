---
course: ai-chatbot-learn
module: 01
title: "Chatbot Đầu Tiên của Bạn"
duration: 50 min
slides: 16
---

# Module 01: Chatbot Đầu Tiên của Bạn — Teaching Script

## Pre-Session Setup
- [ ] Terminal open with `cd ai-chatbot-learn/01-your-first-chatbot/examples`
- [ ] Virtual environment activated
- [ ] Verify: `python 01_simple_chatbot.py` runs successfully
- [ ] Verify: `python 02_chatbot_with_personality.py` runs successfully

---

## Slide 1: Chatbot Đầu Tiên của Bạn (1 min)
**Show**: Title slide with module name and subtitle
**Say**: "Welcome to this module — Chatbot Đầu Tiên của Bạn. Thực hiện lệnh gọi LLM API đầu tiên để tạo phản hồi chatbot"

## Slide 2: Nội Dung Bài Học (1 min)
**Show**: Module overview with 4 agenda items
**Say**: "Here's what we'll cover today: Thực hiện lệnh gọi LLM API đầu tiên để tạo phản hồi chatbot, Hiểu vai trò của system prompt trong việc định ..., Xây dựng vòng lặp đầu vào → phản hồi cơ bản, So sánh cách các system prompt khác nhau thay đổi hành vi."

## Slide 3: Vấn Đề Cần Giải Quyết (3 min)
**Show**: Two-column comparison: Khi Chưa Có vs Với Module Này
**Say**: "On the left we have the problem — Khi Chưa Có. On the right, the solution — Với Module Này."

## Slide 4: Giải Phẫu Chatbot (3 min)
**Show**: Concept slide: "Giải Phẫu Chatbot" — icon on right
**Say**: "Thực hiện lệnh gọi LLM API đầu tiên để tạo phản hồi chatbot — and 2 more key points.

## Slide 5: Khái Niệm Chính (3 min)
**Show**: Concept slide: "Khái Niệm Chính" — icon on right
**Say**: "Hiểu vai trò của system prompt trong việc định hình tính cách chatbot — and 2 more key points.

## Slide 6: System Prompt Định Hình Mọi Thứ (3 min)
**Show**: Concept slide: "System Prompt Định Hình Mọi Thứ" — icon on right
**Say**: "Xây dựng vòng lặp đầu vào → phản hồi cơ bản — and 2 more key points.

## Slide 7: Chatbot Đơn Giản (4 min)
**Show**: Code slide showing 01_simple_chatbot.py
**Say**: "Let me walk you through this code. Hàm chính: chat()"

## Slide 8: Demo Trực Tiếp — Chatbot Đơn Giản (5 min)
**Show**: Demo slide with terminal showing `python 01_simple_chatbot.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 01_simple_chatbot.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 9: Chatbot với Tính Cách (4 min)
**Show**: Code slide showing 02_chatbot_with_personality.py
**Say**: "Let me walk you through this code. Hàm chính: chat_with_personality()"

## Slide 10: Demo Trực Tiếp — Chatbot với Tính Cách (5 min)
**Show**: Demo slide with terminal showing `python 02_chatbot_with_personality.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 02_chatbot_with_personality.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 11: Thách Thức & Giới Hạn (3 min)
**Show**: Concept slide: "Thách Thức & Giới Hạn" — icon on right
**Say**: "Each message is independent — the chatbot has no memory of previous... — and 2 more key points.

## Slide 12: Ứng Dụng Thực Tế (3 min)
**Show**: Concept slide: "Ứng Dụng Thực Tế" — icon on right
**Say**: "Thực hiện lệnh gọi LLM API đầu tiên để tạo phản... — and 2 more key points.

## Slide 13: Cách Hoạt Động (3 min)
**Show**: Concept slide: "Cách Hoạt Động" — icon on right
**Say**: "Bước 1: Tạo your first LLM API call to create a chatbot respon — and 2 more key points.

## Slide 14: Các Lỗi Thường Gặp Cần Tránh (3 min)
**Show**: Concept slide: "Các Lỗi Thường Gặp Cần Tránh" — icon on right
**Say**: "Bỏ qua xác thực đầu vào trước khi xử lý — and 3 more key points.

## Slide 15: Mẹo Thực Tế & Phương Pháp Tốt Nhất (3 min)
**Show**: Concept slide: "Mẹo Thực Tế & Phương Pháp Tốt Nhất" — icon on right
**Say**: "Bắt đầu đơn giản, tăng dần độ phức tạp — and 3 more key points.

## Slide 16: Tóm Tắt Bài Học (2 min)
**Show**: Key takeaways (4 items) and next module teaser
**Say**: "Let's recap the key takeaways: A chatbot is fundamentally: system prompt + user input → ...; System prompts are the primary way to control chatbot beh...; Bạn có thể xây dựng chatbot hoạt động trong dưới 30 dòng Python; Temperature ảnh hưởng đến sự sáng tạo vs. nhất quán của phản hồi."
