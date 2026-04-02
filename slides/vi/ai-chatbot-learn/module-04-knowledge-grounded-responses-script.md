---
course: ai-chatbot-learn
module: 04
title: "Phản Hồi Dựa Trên Kiến Thức"
duration: 50 min
slides: 16
---

# Module 04: Phản Hồi Dựa Trên Kiến Thức — Teaching Script

## Pre-Session Setup
- [ ] Terminal open with `cd ai-chatbot-learn/04-knowledge-grounded-responses/examples`
- [ ] Virtual environment activated
- [ ] Verify: `python 01_simple_knowledge_base.py` runs successfully
- [ ] Verify: `python 02_rag_chatbot.py` runs successfully

---

## Slide 1: Phản Hồi Dựa Trên Kiến Thức (1 min)
**Show**: Title slide with module name and subtitle
**Say**: "Welcome to this module — Phản Hồi Dựa Trên Kiến Thức. Neo phản hồi chatbot vào dữ liệu của bạn để ngăn hallucination"

## Slide 2: Nội Dung Bài Học (1 min)
**Show**: Module overview with 4 agenda items
**Say**: "Here's what we'll cover today: Neo phản hồi chatbot vào dữ liệu của bạn để ngă..., Xây dựng cơ sở kiến thức FAQ đơn giản với khả năng truy xuất, Triển khai chatbot RAG (Retrieval-Augmented Gen..., Hiểu khi nào dùng knowledge grounding so với ph...."

## Slide 3: Vấn Đề Cần Giải Quyết (3 min)
**Show**: Two-column comparison: Khi Chưa Có vs Với Module Này
**Say**: "On the left we have the problem — Khi Chưa Có. On the right, the solution — Với Module Này."

## Slide 4: Không vs. Có Knowledge Grounding (3 min)
**Show**: Concept slide: "Không vs. Có Knowledge Grounding" — icon on right
**Say**: "Neo phản hồi chatbot vào dữ liệu của bạn để ngăn hallucination — and 2 more key points.

## Slide 5: Các Cách Tiếp Cận Knowledge Grounding (3 min)
**Show**: Concept slide: "Các Cách Tiếp Cận Knowledge Grounding" — icon on right
**Say**: "Xây dựng cơ sở kiến thức FAQ đơn giản với khả năng truy xuất — and 2 more key points.

## Slide 6: Mẫu RAG (3 min)
**Show**: Concept slide: "Mẫu RAG" — icon on right
**Say**: "Triển khai chatbot RAG (Retrieval-Augmented Generation) cơ bản — and 2 more key points.

## Slide 7: Cơ Sở Kiến Thức Đơn Giản (4 min)
**Show**: Code slide showing 01_simple_knowledge_base.py
**Say**: "Let me walk you through this code. Hàm chính: find_relevant_knowledge()"

## Slide 8: Demo Trực Tiếp — Cơ Sở Kiến Thức Đơn Giản (5 min)
**Show**: Demo slide with terminal showing `python 01_simple_knowledge_base.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 01_simple_knowledge_base.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 9: RAG Chatbot (4 min)
**Show**: Code slide showing 02_rag_chatbot.py
**Say**: "Let me walk you through this code. Hàm chính: retrieve_relevant_docs()"

## Slide 10: Demo Trực Tiếp — RAG Chatbot (5 min)
**Show**: Demo slide with terminal showing `python 02_rag_chatbot.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 02_rag_chatbot.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 11: Thách Thức & Giới Hạn (3 min)
**Show**: Concept slide: "Thách Thức & Giới Hạn" — icon on right
**Say**: "Chatbot vẫn có thể bị thao túng bằng adversarial prompts — and 2 more key points.

## Slide 12: Ứng Dụng Thực Tế (3 min)
**Show**: Concept slide: "Ứng Dụng Thực Tế" — icon on right
**Say**: "Neo phản hồi chatbot vào dữ liệu của bạn để ngă... — and 2 more key points.

## Slide 13: Cách Hoạt Động (3 min)
**Show**: Concept slide: "Cách Hoạt Động" — icon on right
**Say**: "Bước 1: Ground chatbot responses in your own data to prevent ha — and 2 more key points.

## Slide 14: Các Lỗi Thường Gặp Cần Tránh (3 min)
**Show**: Concept slide: "Các Lỗi Thường Gặp Cần Tránh" — icon on right
**Say**: "Bỏ qua xác thực đầu vào trước khi xử lý — and 3 more key points.

## Slide 15: Mẹo Thực Tế & Phương Pháp Tốt Nhất (3 min)
**Show**: Concept slide: "Mẹo Thực Tế & Phương Pháp Tốt Nhất" — icon on right
**Say**: "Bắt đầu đơn giản, tăng dần độ phức tạp — and 3 more key points.

## Slide 16: Tóm Tắt Bài Học (2 min)
**Show**: Key takeaways (4 items) and next module teaser
**Say**: "Let's recap the key takeaways: Knowledge grounding là thiết yếu để ngăn hallucination; Bắt đầu simple: in-prompt FAQ works well for small knowledg...; RAG (Retrieve → Augment → Generate) scales to larger docu...; Luôn trích dẫn nguồn để người dùng có thể xác minh câu trả lời."
