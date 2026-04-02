---
course: ai-evolution-learn
module: 01
title: "Nền Tảng — Mô Hình Ngôn Ngữ Lớn (LLMs)"
duration: 50 min
slides: 18
---

# Module 01: Nền Tảng — Mô Hình Ngôn Ngữ Lớn (LLMs) — Teaching Script

## Pre-Session Setup
- [ ] Terminal open with `cd ai-evolution-learn/01-foundation-llms/examples`
- [ ] Virtual environment activated
- [ ] Verify: `python 01_basic_llm_call.py` runs successfully
- [ ] Verify: `python 02_stateless_demo.py` runs successfully
- [ ] Verify: `python 03_hallucination_demo.py` runs successfully

---

## Slide 1: Nền Tảng — Mô Hình Ngôn Ngữ Lớn (LLMs) (1 min)
**Show**: Title slide with module name and subtitle
**Say**: "Welcome to this module — Nền Tảng — Mô Hình Ngôn Ngữ Lớn (LLMs). Những điểm yếu này đã thúc đẩy mọi đổi mới tiếp theo trong khóa học này:"

## Slide 2: Nội Dung Bài Học (1 min)
**Show**: Module overview with 3 agenda items
**Say**: "Here's what we'll cover today: Hiểu LLM là gì và cách chúng hoạt động ở mức tổng quan, Biết the key milestones: GPT-2 → GPT-3 → ChatGPT → GPT-4 ..., Hiểu the core limitation: LLMs are stateless text c...."

## Slide 3: Vấn Đề Cần Giải Quyết (3 min)
**Show**: Two-column comparison: Khi Chưa Có vs Với Module Này
**Say**: "On the left we have the problem — Khi Chưa Có. On the right, the solution — Với Module Này."

## Slide 4: LLM là gì? (3 min)
**Show**: Concept slide: "LLM là gì?" — icon on right
**Say**: "Hiểu LLM là gì và cách chúng hoạt động ở mức tổng quan — and 1 more key points.

## Slide 5: Lịch Sử Phát Triển (3 min)
**Show**: Concept slide: "Lịch Sử Phát Triển" — icon on right
**Say**: "Biết the key milestones: GPT-2 → GPT-3 → ChatGPT → GPT-4 → Claude/G... — and 1 more key points.

## Slide 6: Kiến Trúc Cốt Lõi: Transformer (3 min)
**Show**: Concept slide: "Kiến Trúc Cốt Lõi: Transformer" — icon on right
**Say**: "Hiểu the core limitation: LLMs are stateless text completion ... — and 2 more key points.

## Slide 7: Khám Phá Quan Trọng: Khả Năng Nổi Trội (3 min)
**Show**: Concept slide: "Khám Phá Quan Trọng: Khả Năng Nổi Trội" — icon on right
**Say**: "Khám Phá Quan Trọng: Khả Năng Nổi Trội — and 2 more key points.

## Slide 8: 1. Không Có Bộ Nhớ — Thiết Kế Không Trạng Thái (3 min)
**Show**: Concept slide: "1. Không Có Bộ Nhớ — Thiết Kế Không Trạng Thái" — icon on right
**Say**: "1. Không Có Bộ Nhớ — Thiết Kế Không Trạng Thái — and 2 more key points.

## Slide 9: 2. Giới Hạn Kiến Thức — Đóng Băng Theo Thời Gian (3 min)
**Show**: Concept slide: "2. Giới Hạn Kiến Thức — Đóng Băng Theo Thời Gian" — icon on right
**Say**: "2. Giới Hạn Kiến Thức — Đóng Băng Theo Thời Gian — and 2 more key points.

## Slide 10: 3. Hallucination — Tự Tin Nhưng Sai (3 min)
**Show**: Concept slide: "3. Hallucination — Tự Tin Nhưng Sai" — icon on right
**Say**: "3. Hallucination — Tự Tin Nhưng Sai — and 2 more key points.

## Slide 11: 4. Không Hành Động — Chỉ Có Thể Tạo Văn Bản (3 min)
**Show**: Concept slide: "4. Không Hành Động — Chỉ Có Thể Tạo Văn Bản" — icon on right
**Say**: "4. Không Hành Động — Chỉ Có Thể Tạo Văn Bản — and 2 more key points.

## Slide 12: Gọi LLM API Cơ Bản (4 min)
**Show**: Code slide showing 01_basic_llm_call.py
**Say**: "Let me walk you through this code. Hàm chính: basic_completion()"

## Slide 13: Demo Trực Tiếp — Gọi LLM API Cơ Bản (5 min)
**Show**: Demo slide with terminal showing `python 01_basic_llm_call.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 01_basic_llm_call.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 14: Demo Tính Không Trạng Thái của LLM (4 min)
**Show**: Code slide showing 02_stateless_demo.py
**Say**: "Let me walk you through this code. Hàm chính: single_call()"

## Slide 15: Demo Trực Tiếp — Demo Tính Không Trạng Thái của LLM (5 min)
**Show**: Demo slide with terminal showing `python 02_stateless_demo.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 02_stateless_demo.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 16: Demo Hallucination (4 min)
**Show**: Code slide showing 03_hallucination_demo.py
**Say**: "Let me walk you through this code. Hàm chính: ask_llm()"

## Slide 17: Demo Trực Tiếp — Demo Hallucination (5 min)
**Show**: Demo slide with terminal showing `python 03_hallucination_demo.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 03_hallucination_demo.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 18: Tóm Tắt Bài Học (2 min)
**Show**: Key takeaways (3 items) and next module teaser
**Say**: "Let's recap the key takeaways: Hiểu LLM là gì và cách chúng hoạt động ở mức tổng quan; Biết the key milestones: GPT-2 → GPT-3 → ChatGPT → GPT-4 ...; Hiểu the core limitation: LLMs are stateless text c...."
