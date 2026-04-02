---
course: ai-evolution-learn
module: 05
title: "ReAct Pattern — Suy Luận + Hành Động"
duration: 50 min
slides: 16
---

# Module 05: ReAct Pattern — Suy Luận + Hành Động — Teaching Script

## Pre-Session Setup
- [ ] Terminal open with `cd ai-evolution-learn/05-react-pattern/examples`
- [ ] Virtual environment activated
- [ ] Verify: `python 01_react_agent.py` runs successfully
- [ ] Verify: `python 02_react_error_recovery.py` runs successfully

---

## Slide 1: ReAct Pattern — Suy Luận + Hành Động (1 min)
**Show**: Title slide with module name and subtitle
**Say**: "Welcome to this module — ReAct Pattern — Suy Luận + Hành Động. Từ Module 04, function calling cho phép LLMs sử dụng tools. Nhưng có một vấn đề:"

## Slide 2: Nội Dung Bài Học (1 min)
**Show**: Module overview with 4 agenda items
**Say**: "Here's what we'll cover today: Hiểu bài báo ReAct và tại sao nó mang tính cách mạng, Triển khai một ReAct agent từ đầu, Xem cách vòng lặp Thought → Action → Observation..., Hiểu tại sao ReAct là nền tảng của tất cả các A...."

## Slide 3: Vấn Đề Cần Giải Quyết (3 min)
**Show**: Two-column comparison: Khi Chưa Có vs Với Module Này
**Say**: "On the left we have the problem — Khi Chưa Có. On the right, the solution — Với Module Này."

## Slide 4: Tại Sao Điều Này Quan Trọng (3 min)
**Show**: Concept slide: "Tại Sao Điều Này Quan Trọng" — icon on right
**Say**: "Hiểu bài báo ReAct và tại sao nó mang tính cách mạng — and 1 more key points.

## Slide 5: 1. Một Agent — Không Có Hợp Tác (3 min)
**Show**: Concept slide: "1. Một Agent — Không Có Hợp Tác" — icon on right
**Say**: "Triển khai một ReAct agent từ đầu — and 1 more key points.

## Slide 6: 2. Context Tăng Nhanh (3 min)
**Show**: Concept slide: "2. Context Tăng Nhanh" — icon on right
**Say**: "Xem cách vòng lặp Thought → Action → Observation giải quyết vấn đề phức tạp... — and 1 more key points.

## Slide 7: 3. Khám Phá Công Cụ (3 min)
**Show**: Concept slide: "3. Khám Phá Công Cụ" — icon on right
**Say**: "Hiểu tại sao ReAct là nền tảng của tất cả các AI agent hiện đại — and 2 more key points.

## Slide 8: Ví Dụ 1: ReAct Agent từ Đầu (3 min)
**Show**: Concept slide: "Ví Dụ 1: ReAct Agent từ Đầu" — icon on right
**Say**: "Ví Dụ 1: ReAct Agent từ Đầu — and 2 more key points.

## Slide 9: Ví Dụ 2: ReAct với Khôi Phục Lỗi (3 min)
**Show**: Concept slide: "Ví Dụ 2: ReAct với Khôi Phục Lỗi" — icon on right
**Say**: "Ví Dụ 2: ReAct với Khôi Phục Lỗi — and 2 more key points.

## Slide 10: ReAct Agent từ Đầu (4 min)
**Show**: Code slide showing 01_react_agent.py
**Say**: "Let me walk you through this code. Hàm chính: search_web()"

## Slide 11: Demo Trực Tiếp — ReAct Agent từ Đầu (5 min)
**Show**: Demo slide with terminal showing `python 01_react_agent.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 01_react_agent.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 12: ReAct với Khôi Phục Lỗi (4 min)
**Show**: Code slide showing 02_react_error_recovery.py
**Say**: "Let me walk you through this code. Hàm chính: unreliable_api()"

## Slide 13: Demo Trực Tiếp — ReAct với Khôi Phục Lỗi (5 min)
**Show**: Demo slide with terminal showing `python 02_react_error_recovery.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 02_react_error_recovery.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 14: Ứng Dụng Thực Tế (3 min)
**Show**: Concept slide: "Ứng Dụng Thực Tế" — icon on right
**Say**: "Hiểu bài báo ReAct và tại sao nó mang tính cách... — and 2 more key points.

## Slide 15: Cách Hoạt Động (3 min)
**Show**: Concept slide: "Cách Hoạt Động" — icon on right
**Say**: "Bước 1: Hiểu bài báo ReAct và tại sao nó mang tính cách mạng — and 2 more key points.

## Slide 16: Tóm Tắt Bài Học (2 min)
**Show**: Key takeaways (4 items) and next module teaser
**Say**: "Let's recap the key takeaways: Hiểu bài báo ReAct và tại sao nó mang tính cách mạng; Triển khai một ReAct agent từ đầu; Xem cách vòng lặp Thought → Action → Observation...; Hiểu tại sao ReAct là nền tảng của tất cả các A...."
