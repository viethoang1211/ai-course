---
course: ai-automation-learn
module: 03
title: "Output Có Cấu Trúc"
duration: 50 min
slides: 16
---

# Module 03: Output Có Cấu Trúc — Teaching Script

## Pre-Session Setup
- [ ] Terminal open with `cd ai-automation-learn/03-structured-output/examples`
- [ ] Virtual environment activated
- [ ] Verify: `python 01_json_output.py` runs successfully
- [ ] Verify: `python 02_schema_validation.py` runs successfully
- [ ] Verify: `python 03_typed_extraction.py` runs successfully

---

## Slide 1: Output Có Cấu Trúc (1 min)
**Show**: Title slide with module name and subtitle
**Say**: "Welcome to this module — Output Có Cấu Trúc. Nhận đầu ra JSON đáng tin cậy từ AI để sử dụng trong lập trình"

## Slide 2: Nội Dung Bài Học (1 min)
**Show**: Module overview with 4 agenda items
**Say**: "Here's what we'll cover today: Nhận đầu ra JSON đáng tin cậy từ AI để sử dụng trong lập trình, Kiểm tra tính hợp lệ đầu ra AI so với schema, Xử lý lỗi parsing một cách uyển chuyển, Xây dựng pipeline trích xuất an toàn về kiểu dữ liệu."

## Slide 3: Vấn Đề Cần Giải Quyết (3 min)
**Show**: Two-column comparison: Khi Chưa Có vs Với Module Này
**Say**: "On the left we have the problem — Khi Chưa Có. On the right, the solution — Với Module Này."

## Slide 4: Mẫu Output Có Cấu Trúc (3 min)
**Show**: Concept slide: "Mẫu Output Có Cấu Trúc" — icon on right
**Say**: "Nhận đầu ra JSON đáng tin cậy từ AI để sử dụng trong lập trình — and 2 more key points.

## Slide 5: Các Kỹ Thuật (3 min)
**Show**: Concept slide: "Các Kỹ Thuật" — icon on right
**Say**: "Kiểm tra tính hợp lệ đầu ra AI so với schema — and 2 more key points.

## Slide 6: Đầu Ra JSON (4 min)
**Show**: Code slide showing 01_json_output.py
**Say**: "Let me walk you through this code. Hàm chính: analyze_review()"

## Slide 7: Demo Trực Tiếp — Đầu Ra JSON (5 min)
**Show**: Demo slide with terminal showing `python 01_json_output.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 01_json_output.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 8: Xác Thực Schema (4 min)
**Show**: Code slide showing 02_schema_validation.py
**Say**: "Let me walk you through this code. Hàm chính: validate_output()"

## Slide 9: Demo Trực Tiếp — Xác Thực Schema (5 min)
**Show**: Demo slide with terminal showing `python 02_schema_validation.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 02_schema_validation.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 10: Trích Xuất Có Kiểu Dữ Liệu (4 min)
**Show**: Code slide showing 03_typed_extraction.py
**Say**: "Let me walk you through this code. Hàm chính: coerce_types()"

## Slide 11: Demo Trực Tiếp — Trích Xuất Có Kiểu Dữ Liệu (5 min)
**Show**: Demo slide with terminal showing `python 03_typed_extraction.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 03_typed_extraction.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 12: Thách Thức & Giới Hạn (3 min)
**Show**: Concept slide: "Thách Thức & Giới Hạn" — icon on right
**Say**: "Structured output is great for single items, but what about categor... — and 2 more key points.

## Slide 13: Ứng Dụng Thực Tế (3 min)
**Show**: Concept slide: "Ứng Dụng Thực Tế" — icon on right
**Say**: "Nhận đầu ra JSON đáng tin cậy từ AI để sử dụng ... — and 2 more key points.

## Slide 14: Cách Hoạt Động (3 min)
**Show**: Concept slide: "Cách Hoạt Động" — icon on right
**Say**: "Bước 1: Nhận đầu ra JSON đáng tin cậy từ AI để sử dụng trong lập trình — and 2 more key points.

## Slide 15: Các Lỗi Thường Gặp Cần Tránh (3 min)
**Show**: Concept slide: "Các Lỗi Thường Gặp Cần Tránh" — icon on right
**Say**: "Bỏ qua xác thực đầu vào trước khi xử lý — and 3 more key points.

## Slide 16: Tóm Tắt Bài Học (2 min)
**Show**: Key takeaways (4 items) and next module teaser
**Say**: "Let's recap the key takeaways: Luôn yêu cầu đầu ra JSON rõ ràng trong prompt của bạn; Sử dụng response_format={"type": "json_object"} for reliable ...; Kiểm tra đầu ra so với schema trước khi sử dụng; Xử lý lỗi parsing uyển chuyển với retry hoặc defaults."
