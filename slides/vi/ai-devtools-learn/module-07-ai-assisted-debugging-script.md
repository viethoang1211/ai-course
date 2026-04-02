---
course: ai-devtools-learn
module: 07
title: "Debug với Sự Hỗ Trợ của AI"
duration: 50 min
slides: 16
---

# Module 07: Debug với Sự Hỗ Trợ của AI — Teaching Script

## Pre-Session Setup
- [ ] Terminal open with `cd ai-devtools-learn/07-ai-assisted-debugging/examples`
- [ ] Virtual environment activated
- [ ] Verify: `python 01_error_analysis.py` runs successfully
- [ ] Verify: `python 02_fix_suggestions.py` runs successfully

---

## Slide 1: Debug với Sự Hỗ Trợ của AI (1 min)
**Show**: Title slide with module name and subtitle
**Say**: "Welcome to this module — Debug với Sự Hỗ Trợ của AI. Sử dụng AI để phân tích thông báo lỗi và stack trace"

## Slide 2: Nội Dung Bài Học (1 min)
**Show**: Module overview with 4 agenda items
**Say**: "Here's what we'll cover today: Sử dụng AI để phân tích thông báo lỗi và stack trace, Nhận gợi ý sửa lỗi có thể áp dụng cho các bug phổ biến và khó tìm, Tìm hiểu các mẫu prompt để hỗ trợ debugging hiệu quả, Hiểu khi nào AI debugging hữu ích và khi nào cầ...."

## Slide 3: Vấn Đề Cần Giải Quyết (3 min)
**Show**: Two-column comparison: Khi Chưa Có vs Với Module Này
**Say**: "On the left we have the problem — Khi Chưa Có. On the right, the solution — Với Module Này."

## Slide 4: Pipeline Debug (3 min)
**Show**: Concept slide: "Pipeline Debug" — icon on right
**Say**: "Sử dụng AI để phân tích thông báo lỗi và stack trace — and 2 more key points.

## Slide 5: AI Debug vs. Debug Truyền Thống (3 min)
**Show**: Concept slide: "AI Debug vs. Debug Truyền Thống" — icon on right
**Say**: "Nhận gợi ý sửa lỗi có thể áp dụng cho các bug phổ biến và khó tìm — and 2 more key points.

## Slide 6: Phân Tích Lỗi (4 min)
**Show**: Code slide showing 01_error_analysis.py
**Say**: "Let me walk you through this code. Hàm chính: analyze_error()"

## Slide 7: Demo Trực Tiếp — Phân Tích Lỗi (5 min)
**Show**: Demo slide with terminal showing `python 01_error_analysis.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 01_error_analysis.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 8: Gợi Ý Sửa Lỗi (4 min)
**Show**: Code slide showing 02_fix_suggestions.py
**Say**: "Let me walk you through this code. Hàm chính: calculate_discount()"

## Slide 9: Demo Trực Tiếp — Gợi Ý Sửa Lỗi (5 min)
**Show**: Demo slide with terminal showing `python 02_fix_suggestions.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 02_fix_suggestions.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 10: Thách Thức & Giới Hạn (3 min)
**Show**: Concept slide: "Thách Thức & Giới Hạn" — icon on right
**Say**: "AI không thể tái tạo bug hoặc kiểm tra trạng thái runtime — and 3 more key points.

## Slide 11: Ứng Dụng Thực Tế (3 min)
**Show**: Concept slide: "Ứng Dụng Thực Tế" — icon on right
**Say**: "Sử dụng AI để phân tích thông báo lỗi và stack trace — and 2 more key points.

## Slide 12: Cách Hoạt Động (3 min)
**Show**: Concept slide: "Cách Hoạt Động" — icon on right
**Say**: "Bước 1: Sử dụng AI để phân tích thông báo lỗi và stack trace — and 2 more key points.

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
**Say**: "Let's recap the key takeaways: AI debugging turns cryptic stack traces into actionable e...; Providing code context alongside errors dramatically impr...; AI xếp hạng sửa lỗi theo khả năng — thử gợi ý đầu tiên trước; Kết hợp AI analysis with traditional debugging for best r...."
