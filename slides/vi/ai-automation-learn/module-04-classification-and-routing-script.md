---
course: ai-automation-learn
module: 04
title: "Phân Loại & Định Tuyến"
duration: 50 min
slides: 16
---

# Module 04: Phân Loại & Định Tuyến — Teaching Script

## Pre-Session Setup
- [ ] Terminal open with `cd ai-automation-learn/04-classification-and-routing/examples`
- [ ] Virtual environment activated
- [ ] Verify: `python 01_document_classifier.py` runs successfully
- [ ] Verify: `python 02_email_router.py` runs successfully

---

## Slide 1: Phân Loại & Định Tuyến (1 min)
**Show**: Title slide with module name and subtitle
**Say**: "Welcome to this module — Phân Loại & Định Tuyến. Phân loại tài liệu vào các danh mục sử dụng AI"

## Slide 2: Nội Dung Bài Học (1 min)
**Show**: Module overview with 4 agenda items
**Say**: "Here's what we'll cover today: Phân loại tài liệu vào các danh mục sử dụng AI, Định tuyến các mục đến bộ xử lý phù hợp dựa trên phân loại, Xây dựng bộ định tuyến email tự động phân loại và phân công, Xử lý phân loại đa nhãn."

## Slide 3: Vấn Đề Cần Giải Quyết (3 min)
**Show**: Two-column comparison: Khi Chưa Có vs Với Module Này
**Say**: "On the left we have the problem — Khi Chưa Có. On the right, the solution — Với Module Này."

## Slide 4: Pipeline Phân Loại (3 min)
**Show**: Concept slide: "Pipeline Phân Loại" — icon on right
**Say**: "Phân loại tài liệu vào các danh mục sử dụng AI — and 2 more key points.

## Slide 5: Các Loại Phân Loại (3 min)
**Show**: Concept slide: "Các Loại Phân Loại" — icon on right
**Say**: "Định tuyến các mục đến bộ xử lý phù hợp dựa trên phân loại — and 2 more key points.

## Slide 6: Bộ Phân Loại Tài Liệu (4 min)
**Show**: Code slide showing 01_document_classifier.py
**Say**: "Let me walk you through this code. Hàm chính: classify_document()"

## Slide 7: Demo Trực Tiếp — Bộ Phân Loại Tài Liệu (5 min)
**Show**: Demo slide with terminal showing `python 01_document_classifier.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 01_document_classifier.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 8: Bộ Định Tuyến Email (4 min)
**Show**: Code slide showing 02_email_router.py
**Say**: "Let me walk you through this code. Hàm chính: route_email()"

## Slide 9: Demo Trực Tiếp — Bộ Định Tuyến Email (5 min)
**Show**: Demo slide with terminal showing `python 02_email_router.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 02_email_router.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 10: Thách Thức & Giới Hạn (3 min)
**Show**: Concept slide: "Thách Thức & Giới Hạn" — icon on right
**Say**: "Dữ liệu đã phân loại thường có vấn đề chất lượng (lỗi chính tả, định dạng không nhất quán) — and 2 more key points.

## Slide 11: Ứng Dụng Thực Tế (3 min)
**Show**: Concept slide: "Ứng Dụng Thực Tế" — icon on right
**Say**: "Phân loại tài liệu vào các danh mục sử dụng AI — and 2 more key points.

## Slide 12: Cách Hoạt Động (3 min)
**Show**: Concept slide: "Cách Hoạt Động" — icon on right
**Say**: "Bước 1: Phân loại tài liệu vào các danh mục sử dụng AI — and 2 more key points.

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
**Say**: "Let's recap the key takeaways: Phân loại bằng AI mở rộng đến hàng nghìn mục mỗi phút; Cung cấp clear category definitions and examples for best ...; Multi-label classification handles documents that span ca...; Always include a confidence score to flag uncertain class...."
