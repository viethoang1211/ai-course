---
course: ai-automation-learn
module: 05
title: "Làm Sạch & Chuẩn Hóa Dữ Liệu"
duration: 50 min
slides: 16
---

# Module 05: Làm Sạch & Chuẩn Hóa Dữ Liệu — Teaching Script

## Pre-Session Setup
- [ ] Terminal open with `cd ai-automation-learn/05-data-cleaning/examples`
- [ ] Virtual environment activated
- [ ] Verify: `python 01_data_cleaner.py` runs successfully
- [ ] Verify: `python 02_address_normalizer.py` runs successfully

---

## Slide 1: Làm Sạch & Chuẩn Hóa Dữ Liệu (1 min)
**Show**: Title slide with module name and subtitle
**Say**: "Welcome to this module — Làm Sạch & Chuẩn Hóa Dữ Liệu. Sử dụng AI để làm sạch dữ liệu lộn xộn, không nhất quán"

## Slide 2: Nội Dung Bài Học (1 min)
**Show**: Module overview with 4 agenda items
**Say**: "Here's what we'll cover today: Sử dụng AI để làm sạch dữ liệu lộn xộn, không nhất quán, Chuẩn hóa địa chỉ, tên và các trường dữ liệu khác, Xử lý các trường hợp biên mà bộ làm sạch dựa trên luật bỏ sót, Xây dựng pipeline làm sạch dữ liệu."

## Slide 3: Vấn Đề Cần Giải Quyết (3 min)
**Show**: Two-column comparison: Khi Chưa Có vs Với Module Này
**Say**: "On the left we have the problem — Khi Chưa Có. On the right, the solution — Với Module Này."

## Slide 4: Trước vs. Sau (3 min)
**Show**: Concept slide: "Trước vs. Sau" — icon on right
**Say**: "Sử dụng AI để làm sạch dữ liệu lộn xộn, không nhất quán — and 2 more key points.

## Slide 5: Công Cụ Làm Sạch Dữ Liệu (4 min)
**Show**: Code slide showing 01_data_cleaner.py
**Say**: "Let me walk you through this code. Hàm chính: clean_record()"

## Slide 6: Demo Trực Tiếp — Công Cụ Làm Sạch Dữ Liệu (5 min)
**Show**: Demo slide with terminal showing `python 01_data_cleaner.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 01_data_cleaner.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 7: Công Cụ Chuẩn Hóa Địa Chỉ (4 min)
**Show**: Code slide showing 02_address_normalizer.py
**Say**: "Let me walk you through this code. Hàm chính: normalize_address()"

## Slide 8: Demo Trực Tiếp — Công Cụ Chuẩn Hóa Địa Chỉ (5 min)
**Show**: Demo slide with terminal showing `python 02_address_normalizer.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 02_address_normalizer.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 9: Thách Thức & Giới Hạn (3 min)
**Show**: Concept slide: "Thách Thức & Giới Hạn" — icon on right
**Say**: "Dữ liệu sạch vẫn cần được tóm tắt để ra quyết định — and 2 more key points.

## Slide 10: Ứng Dụng Thực Tế (3 min)
**Show**: Concept slide: "Ứng Dụng Thực Tế" — icon on right
**Say**: "Sử dụng AI để làm sạch dữ liệu lộn xộn, không nhất quán — and 2 more key points.

## Slide 11: Cách Hoạt Động (3 min)
**Show**: Concept slide: "Cách Hoạt Động" — icon on right
**Say**: "Bước 1: Sử dụng AI để làm sạch dữ liệu lộn xộn, không nhất quán — and 2 more key points.

## Slide 12: Các Lỗi Thường Gặp Cần Tránh (3 min)
**Show**: Concept slide: "Các Lỗi Thường Gặp Cần Tránh" — icon on right
**Say**: "Bỏ qua xác thực đầu vào trước khi xử lý — and 3 more key points.

## Slide 13: Mẹo Thực Tế & Phương Pháp Tốt Nhất (3 min)
**Show**: Concept slide: "Mẹo Thực Tế & Phương Pháp Tốt Nhất" — icon on right
**Say**: "Bắt đầu đơn giản, tăng dần độ phức tạp — and 3 more key points.

## Slide 14: Khi Nào Nên Dùng Mẫu Này (3 min)
**Show**: Concept slide: "Khi Nào Nên Dùng Mẫu Này" — icon on right
**Say**: "Khi quy trình thủ công quá chậm hoặc dễ sai — and 2 more key points.

## Slide 15: Nhận Định Quan Trọng (3 min)
**Show**: Concept slide: "Nhận Định Quan Trọng" — icon on right
**Say**: "AI xử lý các vấn đề chất lượng dữ liệu dài hạn mà rules không thể — and 2 more key points.

## Slide 16: Tóm Tắt Bài Học (2 min)
**Show**: Key takeaways (3 items) and next module teaser
**Say**: "Let's recap the key takeaways: AI handles the long tail of data quality issues that rule...; Batch cleaning is more cost-effective than per-record cle...; Luôn kiểm tra đầu ra đã làm sạch so với định dạng mong đợi."
