---
course: ai-chatbot-learn
module: 02
title: "Hội Thoại Nhiều Lượt"
duration: 50 min
slides: 16
---

# Module 02: Hội Thoại Nhiều Lượt — Teaching Script

## Pre-Session Setup
- [ ] Terminal open with `cd ai-chatbot-learn/02-multi-turn-conversations/examples`
- [ ] Virtual environment activated
- [ ] Verify: `python 01_conversation_history.py` runs successfully
- [ ] Verify: `python 02_context_window_management.py` runs successfully

---

## Slide 1: Hội Thoại Nhiều Lượt (1 min)
**Show**: Title slide with module name and subtitle
**Say**: "Welcome to this module — Hội Thoại Nhiều Lượt. Duy trì lịch sử hội thoại qua nhiều lượt tương tác"

## Slide 2: Nội Dung Bài Học (1 min)
**Show**: Module overview with 4 agenda items
**Say**: "Here's what we'll cover today: Duy trì lịch sử hội thoại qua nhiều lượt tương tác, Hiểu mẫu messages array để truyền ngữ cảnh, Xử lý giới hạn context window bằng tóm tắt, Triển khai phương pháp sliding window cho hội thoại dài."

## Slide 3: Vấn Đề Cần Giải Quyết (3 min)
**Show**: Two-column comparison: Khi Chưa Có vs Với Module Này
**Say**: "On the left we have the problem — Khi Chưa Có. On the right, the solution — Với Module Này."

## Slide 4: Một Lượt vs. Nhiều Lượt (3 min)
**Show**: Concept slide: "Một Lượt vs. Nhiều Lượt" — icon on right
**Say**: "Duy trì lịch sử hội thoại qua nhiều lượt tương tác — and 2 more key points.

## Slide 5: Mẫu Messages Array (3 min)
**Show**: Concept slide: "Mẫu Messages Array" — icon on right
**Say**: "Hiểu mẫu messages array để truyền ngữ cảnh — and 2 more key points.

## Slide 6: Quản Lý Hội Thoại Dài (3 min)
**Show**: Concept slide: "Quản Lý Hội Thoại Dài" — icon on right
**Say**: "Xử lý giới hạn context window bằng tóm tắt — and 2 more key points.

## Slide 7: Lịch Sử Hội Thoại (4 min)
**Show**: Code slide showing 01_conversation_history.py
**Say**: "Let me walk you through this code. Hàm chính: ConversationBot()"

## Slide 8: Demo Trực Tiếp — Lịch Sử Hội Thoại (5 min)
**Show**: Demo slide with terminal showing `python 01_conversation_history.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 01_conversation_history.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 9: Quản Lý Context Window (4 min)
**Show**: Code slide showing 02_context_window_management.py
**Say**: "Let me walk you through this code. Hàm chính: estimate_tokens()"

## Slide 10: Demo Trực Tiếp — Quản Lý Context Window (5 min)
**Show**: Demo slide with terminal showing `python 02_context_window_management.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 02_context_window_management.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 11: Thách Thức & Giới Hạn (3 min)
**Show**: Concept slide: "Thách Thức & Giới Hạn" — icon on right
**Say**: "Chatbot phản hồi mọi thứ — không thể phân biệt intent — and 2 more key points.

## Slide 12: Ứng Dụng Thực Tế (3 min)
**Show**: Concept slide: "Ứng Dụng Thực Tế" — icon on right
**Say**: "Duy trì lịch sử hội thoại qua nhiều lượt tương tác — and 2 more key points.

## Slide 13: Cách Hoạt Động (3 min)
**Show**: Concept slide: "Cách Hoạt Động" — icon on right
**Say**: "Bước 1: Duy trì lịch sử hội thoại qua nhiều lượt tương tác — and 2 more key points.

## Slide 14: Các Lỗi Thường Gặp Cần Tránh (3 min)
**Show**: Concept slide: "Các Lỗi Thường Gặp Cần Tránh" — icon on right
**Say**: "Bỏ qua xác thực đầu vào trước khi xử lý — and 3 more key points.

## Slide 15: Mẹo Thực Tế & Phương Pháp Tốt Nhất (3 min)
**Show**: Concept slide: "Mẹo Thực Tế & Phương Pháp Tốt Nhất" — icon on right
**Say**: "Bắt đầu đơn giản, tăng dần độ phức tạp — and 3 more key points.

## Slide 16: Tóm Tắt Bài Học (2 min)
**Show**: Key takeaways (4 items) and next module teaser
**Say**: "Let's recap the key takeaways: Multi-turn context is achieved by passing the full messag...; The messages array (system + user + assistant turns) is t...; Long conversations need window management to stay within ...; Summarization preserves important context while reducing ...."
