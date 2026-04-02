---
course: ai-testing-learn
module: 03
title: "Kiểm Thử Khám Phá với AI"
duration: 50 min
slides: 16
---

# Module 03: Kiểm Thử Khám Phá với AI — Teaching Script

## Pre-Session Setup
- [ ] Terminal open with `cd ai-testing-learn/03-exploratory-testing-with-ai/examples`
- [ ] Virtual environment activated
- [ ] Verify: `python 01_explore_ui_flows.py` runs successfully
- [ ] Verify: `python 02_ai_test_oracle.py` runs successfully

---

## Slide 1: Kiểm Thử Khám Phá với AI (1 min)
**Show**: Title slide with module name and subtitle
**Say**: "Welcome to this module — Kiểm Thử Khám Phá với AI. Sử dụng AI để gợi ý đường khám phá UI và phát hiện điểm mù"

## Slide 2: Nội Dung Bài Học (1 min)
**Show**: Module overview with 4 agenda items
**Say**: "Here's what we'll cover today: Sử dụng AI để gợi ý đường khám phá UI và phát h..., Áp dụng AI as a "test oracle" to evaluate system behavior a..., Bổ trợ trực giác kiểm thử bằng chiến lược khám ..., Xác định edge cases and unusual flows that manual explora...."

## Slide 3: Vấn Đề Cần Giải Quyết (3 min)
**Show**: Two-column comparison: Khi Chưa Có vs Với Module Này
**Say**: "On the left we have the problem — Khi Chưa Có. On the right, the solution — Với Module Này."

## Slide 4: Khoảng Cách Kinh Nghiệm (3 min)
**Show**: Concept slide: "Khoảng Cách Kinh Nghiệm" — icon on right
**Say**: "Sử dụng AI để gợi ý đường khám phá UI và phát hiện điểm mù — and 2 more key points.

## Slide 5: AI Thu Hẹp Khoảng Cách Như Thế Nào (3 min)
**Show**: Concept slide: "AI Thu Hẹp Khoảng Cách Như Thế Nào" — icon on right
**Say**: "Áp dụng AI as a "test oracle" to evaluate system behavior against spe... — and 2 more key points.

## Slide 6: Hai Kỹ Thuật Chính (3 min)
**Show**: Concept slide: "Hai Kỹ Thuật Chính" — icon on right
**Say**: "Bổ trợ trực giác kiểm thử bằng chiến lược khám phá do AI tạo ra — and 2 more key points.

## Slide 7: AI như Người Hướng Dẫn Khám Phá (3 min)
**Show**: Concept slide: "AI như Người Hướng Dẫn Khám Phá" — icon on right
**Say**: "Xác định edge cases and unusual flows that manual exploration often... — and 1 more key points.

## Slide 8: AI như Test Oracle (3 min)
**Show**: Concept slide: "AI như Test Oracle" — icon on right
**Say**: "AI như Test Oracle — and 2 more key points.

## Slide 9: Khám Phá Luồng UI (4 min)
**Show**: Code slide showing 01_explore_ui_flows.py
**Say**: "Let me walk you through this code. Hàm chính: format_app_structure()"

## Slide 10: Demo Trực Tiếp — Khám Phá Luồng UI (5 min)
**Show**: Demo slide with terminal showing `python 01_explore_ui_flows.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 01_explore_ui_flows.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 11: AI Test Oracle (4 min)
**Show**: Code slide showing 02_ai_test_oracle.py
**Say**: "Let me walk you through this code. Hàm chính: format_outputs()"

## Slide 12: Demo Trực Tiếp — AI Test Oracle (5 min)
**Show**: Demo slide with terminal showing `python 02_ai_test_oracle.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 02_ai_test_oracle.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 13: Thách Thức & Giới Hạn (3 min)
**Show**: Concept slide: "Thách Thức & Giới Hạn" — icon on right
**Say**: "AI doesn't interact with the live application — it reasons about st... — and 3 more key points.

## Slide 14: Ứng Dụng Thực Tế (3 min)
**Show**: Concept slide: "Ứng Dụng Thực Tế" — icon on right
**Say**: "Sử dụng AI để gợi ý đường khám phá UI và phát h... — and 2 more key points.

## Slide 15: Cách Hoạt Động (3 min)
**Show**: Concept slide: "Cách Hoạt Động" — icon on right
**Say**: "Bước 1: Sử dụng AI to suggest UI exploration paths and uncover blin — and 2 more key points.

## Slide 16: Tóm Tắt Bài Học (2 min)
**Show**: Key takeaways (4 items) and next module teaser
**Say**: "Let's recap the key takeaways: AI can level up every tester by suggesting exploration pa...; The "AI explorer" pattern turns app structure into priori...; The "AI oracle" pattern lets you verify complex outputs w...; These techniques augment — not replace — human judgment; ...."
