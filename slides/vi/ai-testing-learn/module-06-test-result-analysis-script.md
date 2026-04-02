---
course: ai-testing-learn
module: 06
title: "Phân Tích Kết Quả Kiểm Thử"
duration: 50 min
slides: 16
---

# Module 06: Phân Tích Kết Quả Kiểm Thử — Teaching Script

## Pre-Session Setup
- [ ] Terminal open with `cd ai-testing-learn/06-test-result-analysis/examples`
- [ ] Virtual environment activated
- [ ] Verify: `python 01_analyze_test_results.py` runs successfully
- [ ] Verify: `python 02_flaky_test_detection.py` runs successfully

---

## Slide 1: Phân Tích Kết Quả Kiểm Thử (1 min)
**Show**: Title slide with module name and subtitle
**Say**: "Welcome to this module — Phân Tích Kết Quả Kiểm Thử. Sử dụng AI để phân tích kết quả chạy test và tìm các mẫu"

## Slide 2: Nội Dung Bài Học (1 min)
**Show**: Module overview with 4 agenda items
**Say**: "Here's what we'll cover today: Sử dụng AI để phân tích kết quả chạy test và tìm các mẫu, Tự động phát hiện flaky test từ kết quả lịch sử, Tạo bản tóm tắt kết quả kiểm thử dễ đọc cho con người, Xác định các cụm lỗi và nguyên nhân gốc phổ biến."

## Slide 3: Vấn Đề Cần Giải Quyết (3 min)
**Show**: Two-column comparison: Khi Chưa Có vs Với Module Này
**Say**: "On the left we have the problem — Khi Chưa Có. On the right, the solution — Với Module Này."

## Slide 4: Pipeline Phân Tích (3 min)
**Show**: Concept slide: "Pipeline Phân Tích" — icon on right
**Say**: "Sử dụng AI để phân tích kết quả chạy test và tìm các mẫu — and 2 more key points.

## Slide 5: AI Có Thể Trích Xuất Gì từ Kết Quả Test (3 min)
**Show**: Concept slide: "AI Có Thể Trích Xuất Gì từ Kết Quả Test" — icon on right
**Say**: "Tự động phát hiện flaky test từ kết quả lịch sử — and 2 more key points.

## Slide 6: Phân Tích Kết Quả Test (4 min)
**Show**: Code slide showing 01_analyze_test_results.py
**Say**: "Let me walk you through this code. Hàm chính: analyze_test_results()"

## Slide 7: Demo Trực Tiếp — Phân Tích Kết Quả Kiểm Thử (5 min)
**Show**: Demo slide with terminal showing `python 01_analyze_test_results.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 01_analyze_test_results.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 8: Phát Hiện Flaky Test (4 min)
**Show**: Code slide showing 02_flaky_test_detection.py
**Say**: "Let me walk you through this code. Hàm chính: calculate_flakiness()"

## Slide 9: Demo Trực Tiếp — Phát Hiện Flaky Test (5 min)
**Show**: Demo slide with terminal showing `python 02_flaky_test_detection.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 02_flaky_test_detection.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 10: Thách Thức & Giới Hạn (3 min)
**Show**: Concept slide: "Thách Thức & Giới Hạn" — icon on right
**Say**: "AI không thể truy cập mã test thực tế để xác minh assertions — and 3 more key points.

## Slide 11: Ứng Dụng Thực Tế (3 min)
**Show**: Concept slide: "Ứng Dụng Thực Tế" — icon on right
**Say**: "Sử dụng AI để phân tích kết quả chạy test và tì... — and 2 more key points.

## Slide 12: Cách Hoạt Động (3 min)
**Show**: Concept slide: "Cách Hoạt Động" — icon on right
**Say**: "Bước 1: Sử dụng AI to analyze test execution results and find patte — and 2 more key points.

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
**Say**: "Let's recap the key takeaways: AI có thể phân loại test failures nhanh hơn phân loại thủ công; Flaky test detection saves hours of false-alarm investiga...; Clustering failures by root cause reveals the 1-2 bugs be...; Automated summaries keep the team informed without manual...."
