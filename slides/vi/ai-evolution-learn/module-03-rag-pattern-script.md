---
course: ai-evolution-learn
module: 03
title: "RAG — Sinh Nội Dung Tăng Cường Bằng Truy Xuất"
duration: 50 min
slides: 16
---

# Module 03: RAG — Sinh Nội Dung Tăng Cường Bằng Truy Xuất — Teaching Script

## Pre-Session Setup
- [ ] Terminal open with `cd ai-evolution-learn/03-rag-pattern/examples`
- [ ] Virtual environment activated
- [ ] Verify: `python 01_simple_rag.py` runs successfully
- [ ] Verify: `python 02_rag_vs_pure_llm.py` runs successfully

---

## Slide 1: RAG — Sinh Nội Dung Tăng Cường Bằng Truy Xuất (1 min)
**Show**: Title slide with module name and subtitle
**Say**: "Welcome to this module — RAG — Sinh Nội Dung Tăng Cường Bằng Truy Xuất. Từ Module 01 và 02, ta biết:"

## Slide 2: Nội Dung Bài Học (1 min)
**Show**: Module overview with 4 agenda items
**Say**: "Here's what we'll cover today: Hiểu tại sao RAG được phát minh và nó giải quyế..., Xây dựng pipeline RAG hoàn chỉnh từ đầu, Biết the key components: embedding, vector store, retriev..., Hiểu các hạn chế của RAG dẫn đến những đổi mới tiếp theo."

## Slide 3: Vấn Đề Cần Giải Quyết (3 min)
**Show**: Two-column comparison: Khi Chưa Có vs Với Module Này
**Say**: "On the left we have the problem — Khi Chưa Có. On the right, the solution — Với Module Này."

## Slide 4: Từng Bước: (3 min)
**Show**: Concept slide: "Từng Bước:" — icon on right
**Say**: "Hiểu tại sao RAG được phát minh và nó giải quyết những điểm đau nào — and 1 more key points.

## Slide 5: Embeddings là gì? (3 min)
**Show**: Concept slide: "Embeddings là gì?" — icon on right
**Say**: "Xây dựng pipeline RAG hoàn chỉnh từ đầu — and 1 more key points.

## Slide 6: 1. Thụ Động — Chỉ Đọc, Không Hành Động (3 min)
**Show**: Concept slide: "1. Thụ Động — Chỉ Đọc, Không Hành Động" — icon on right
**Say**: "Biết the key components: embedding, vector store, retrieval, genera... — and 1 more key points.

## Slide 7: 2. Truy Xuất Một Lần — Không Suy Luận Lặp (3 min)
**Show**: Concept slide: "2. Truy Xuất Một Lần — Không Suy Luận Lặp" — icon on right
**Say**: "Hiểu các hạn chế của RAG dẫn đến những đổi mới tiếp theo — and 2 more key points.

## Slide 8: 3. Chia Nhỏ Dữ Liệu Là Khó (3 min)
**Show**: Concept slide: "3. Chia Nhỏ Dữ Liệu Là Khó" — icon on right
**Say**: "3. Chia Nhỏ Dữ Liệu Là Khó — and 2 more key points.

## Slide 9: 4. Chất Lượng Embedding Quan Trọng (3 min)
**Show**: Concept slide: "4. Chất Lượng Embedding Quan Trọng" — icon on right
**Say**: "4. Chất Lượng Embedding Quan Trọng — and 2 more key points.

## Slide 10: Ví Dụ 1: RAG Đơn Giản từ Đầu (3 min)
**Show**: Concept slide: "Ví Dụ 1: RAG Đơn Giản từ Đầu" — icon on right
**Say**: "Ví Dụ 1: RAG Đơn Giản từ Đầu — and 2 more key points.

## Slide 11: Ví Dụ 2: So Sánh RAG vs. LLM Thuần (3 min)
**Show**: Concept slide: "Ví Dụ 2: So Sánh RAG vs. LLM Thuần" — icon on right
**Say**: "Ví Dụ 2: So Sánh RAG vs. LLM Thuần — and 2 more key points.

## Slide 12: RAG Đơn Giản từ Đầu (4 min)
**Show**: Code slide showing 01_simple_rag.py
**Say**: "Let me walk you through this code. Hàm chính: get_embedding()"

## Slide 13: Demo Trực Tiếp — RAG Đơn Giản từ Đầu (5 min)
**Show**: Demo slide with terminal showing `python 01_simple_rag.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 01_simple_rag.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 14: So Sánh RAG vs LLM Thuần (4 min)
**Show**: Code slide showing 02_rag_vs_pure_llm.py
**Say**: "Let me walk you through this code. Hàm chính: pure_llm_answer()"

## Slide 15: Demo Trực Tiếp — So Sánh RAG vs LLM Thuần (5 min)
**Show**: Demo slide with terminal showing `python 02_rag_vs_pure_llm.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 02_rag_vs_pure_llm.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 16: Tóm Tắt Bài Học (2 min)
**Show**: Key takeaways (4 items) and next module teaser
**Say**: "Let's recap the key takeaways: Hiểu tại sao RAG được phát minh và nó giải quyế...; Xây dựng pipeline RAG hoàn chỉnh từ đầu; Biết the key components: embedding, vector store, retriev...; Hiểu các hạn chế của RAG dẫn đến những đổi mới tiếp theo."
