---
course: ai-automation-learn
module: 02
title: "Trích Xuất Văn Bản từ Tài Liệu"
duration: 50 min
slides: 16
---

# Module 02: Trích Xuất Văn Bản từ Tài Liệu — Teaching Script

## Pre-Session Setup
- [ ] Terminal open with `cd ai-automation-learn/02-text-extraction/examples`
- [ ] Virtual environment activated
- [ ] Verify: `python 01_extract_from_text.py` runs successfully
- [ ] Verify: `python 02_invoice_parser.py` runs successfully

---

## Slide 1: Trích Xuất Văn Bản từ Tài Liệu (1 min)
**Show**: Title slide with module name and subtitle
**Say**: "Welcome to this module — Trích Xuất Văn Bản từ Tài Liệu. Trích xuất dữ liệu có cấu trúc từ văn bản phi cấu trúc bằng AI"

## Slide 2: Nội Dung Bài Học (1 min)
**Show**: Module overview with 4 agenda items
**Say**: "Here's what we'll cover today: Trích xuất dữ liệu có cấu trúc từ văn bản phi cấu trúc bằng AI, Phân tích cú pháp hóa đơn, email và báo cáo thành dữ liệu sử dụng được, Xử lý nhiều định dạng tài liệu khác nhau mà không cần luật tùy chỉnh, Xây dựng pipeline trích xuất đáng tin cậy."

## Slide 3: Vấn Đề Cần Giải Quyết (3 min)
**Show**: Two-column comparison: Khi Chưa Có vs Với Module Này
**Say**: "On the left we have the problem — Khi Chưa Có. On the right, the solution — Với Module Này."

## Slide 4: Pipeline Trích Xuất (3 min)
**Show**: Concept slide: "Pipeline Trích Xuất" — icon on right
**Say**: "Trích xuất dữ liệu có cấu trúc từ văn bản phi cấu trúc bằng AI — and 2 more key points.

## Slide 5: Kỹ Thuật Trích Xuất (3 min)
**Show**: Concept slide: "Kỹ Thuật Trích Xuất" — icon on right
**Say**: "Phân tích cú pháp hóa đơn, email và báo cáo thành dữ liệu sử dụng được — and 2 more key points.

## Slide 6: Trích Xuất từ Văn Bản (4 min)
**Show**: Code slide showing 01_extract_from_text.py
**Say**: "Let me walk you through this code. Hàm chính: extract_fields()"

## Slide 7: Demo Trực Tiếp — Trích Xuất từ Văn Bản (5 min)
**Show**: Demo slide with terminal showing `python 01_extract_from_text.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 01_extract_from_text.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 8: Bộ Phân Tích Hóa Đơn (4 min)
**Show**: Code slide showing 02_invoice_parser.py
**Say**: "Let me walk you through this code. Hàm chính: parse_invoice()"

## Slide 9: Demo Trực Tiếp — Bộ Phân Tích Hóa Đơn (5 min)
**Show**: Demo slide with terminal showing `python 02_invoice_parser.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 02_invoice_parser.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 10: Thách Thức & Giới Hạn (3 min)
**Show**: Concept slide: "Thách Thức & Giới Hạn" — icon on right
**Say**: "AI trả về text tự do — khó sử dụng lập trình nếu không parsing — and 2 more key points.

## Slide 11: Ứng Dụng Thực Tế (3 min)
**Show**: Concept slide: "Ứng Dụng Thực Tế" — icon on right
**Say**: "Trích xuất dữ liệu có cấu trúc từ văn bản phi c... — and 2 more key points.

## Slide 12: Cách Hoạt Động (3 min)
**Show**: Concept slide: "Cách Hoạt Động" — icon on right
**Say**: "Bước 1: Trích xuất dữ liệu có cấu trúc từ văn bản phi cấu trúc bằng AI — and 2 more key points.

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
**Show**: Key takeaways (3 items) and next module teaser
**Say**: "Let's recap the key takeaways: Trích xuất bằng AI xử lý các biến thể định dạng mà regex không thể; Cung cấp clear field descriptions for better extraction ac...; Luôn kiểm tra dữ liệu trích xuất trước khi sử dụng ở bước tiếp theo."
