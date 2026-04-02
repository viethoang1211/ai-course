---
course: ai-chatbot-learn
module: 03
title: "Nhận Dạng Ý Định & Thực Thể"
duration: 50 min
slides: 16
---

# Module 03: Nhận Dạng Ý Định & Thực Thể — Teaching Script

## Pre-Session Setup
- [ ] Terminal open with `cd ai-chatbot-learn/03-intent-entity-recognition/examples`
- [ ] Virtual environment activated
- [ ] Verify: `python 01_intent_detection.py` runs successfully
- [ ] Verify: `python 02_entity_extraction.py` runs successfully
- [ ] Verify: `python 03_slot_filling.py` runs successfully

---

## Slide 1: Nhận Dạng Ý Định & Thực Thể (1 min)
**Show**: Title slide with module name and subtitle
**Say**: "Welcome to this module — Nhận Dạng Ý Định & Thực Thể. Phân loại tin nhắn người dùng thành các intent có thể xử lý"

## Slide 2: Nội Dung Bài Học (1 min)
**Show**: Module overview with 4 agenda items
**Say**: "Here's what we'll cover today: Phân loại tin nhắn người dùng thành các intent có thể xử lý, Trích xuất structured entities (dates, names, amounts) from ..., Triển khai slot filling cho hội thoại đa bước, Xây dựng chatbot hiểu được người dùng thực sự muốn gì."

## Slide 3: Vấn Đề Cần Giải Quyết (3 min)
**Show**: Two-column comparison: Khi Chưa Có vs Với Module Này
**Say**: "On the left we have the problem — Khi Chưa Có. On the right, the solution — Với Module Này."

## Slide 4: Từ Văn Bản Tự Do đến Hiểu Có Cấu Trúc (3 min)
**Show**: Concept slide: "Từ Văn Bản Tự Do đến Hiểu Có Cấu Trúc" — icon on right
**Say**: "Phân loại tin nhắn người dùng thành các intent có thể xử lý — and 2 more key points.

## Slide 5: Kỹ Thuật Chính (3 min)
**Show**: Concept slide: "Kỹ Thuật Chính" — icon on right
**Say**: "Trích xuất structured entities (dates, names, amounts) from natural la... — and 2 more key points.

## Slide 6: Dùng AI để Phát Hiện Ý Định (3 min)
**Show**: Concept slide: "Dùng AI để Phát Hiện Ý Định" — icon on right
**Say**: "Triển khai slot filling cho hội thoại đa bước — and 2 more key points.

## Slide 7: Phát Hiện Ý Định (4 min)
**Show**: Code slide showing 01_intent_detection.py
**Say**: "Let me walk you through this code. Hàm chính: detect_intent()"

## Slide 8: Demo Trực Tiếp — Phát Hiện Ý Định (5 min)
**Show**: Demo slide with terminal showing `python 01_intent_detection.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 01_intent_detection.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 9: Trích Xuất Thực Thể (4 min)
**Show**: Code slide showing 02_entity_extraction.py
**Say**: "Let me walk you through this code. Hàm chính: extract_entities()"

## Slide 10: Demo Trực Tiếp — Trích Xuất Thực Thể (5 min)
**Show**: Demo slide with terminal showing `python 02_entity_extraction.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 02_entity_extraction.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 11: Slot Filling (4 min)
**Show**: Code slide showing 03_slot_filling.py
**Say**: "Let me walk you through this code. Hàm chính: SlotFillingBot()"

## Slide 12: Demo Trực Tiếp — Slot Filling (5 min)
**Show**: Demo slide with terminal showing `python 03_slot_filling.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 03_slot_filling.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 13: Thách Thức & Giới Hạn (3 min)
**Show**: Concept slide: "Thách Thức & Giới Hạn" — icon on right
**Say**: "The chatbot generates responses from its training data, which may b... — and 2 more key points.

## Slide 14: Ứng Dụng Thực Tế (3 min)
**Show**: Concept slide: "Ứng Dụng Thực Tế" — icon on right
**Say**: "Phân loại tin nhắn người dùng thành các intent có thể xử lý — and 2 more key points.

## Slide 15: Cách Hoạt Động (3 min)
**Show**: Concept slide: "Cách Hoạt Động" — icon on right
**Say**: "Bước 1: Phân loại tin nhắn người dùng thành các intent có thể xử lý — and 2 more key points.

## Slide 16: Tóm Tắt Bài Học (2 min)
**Show**: Key takeaways (4 items) and next module teaser
**Say**: "Let's recap the key takeaways: LLMs can classify intent and extract entities in a single...; Điền slot tạo hội thoại đa bước tự nhiên; Điểm tin cậy giúp quyết định khi nào cần hỏi làm rõ; JSON structured output makes intent/entity data easy to p...."
