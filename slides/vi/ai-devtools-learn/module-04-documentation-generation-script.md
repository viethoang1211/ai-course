---
course: ai-devtools-learn
module: 04
title: "Tạo Tài Liệu Tự Động"
duration: 50 min
slides: 16
---

# Module 04: Tạo Tài Liệu Tự Động — Teaching Script

## Pre-Session Setup
- [ ] Terminal open with `cd ai-devtools-learn/04-documentation-generation/examples`
- [ ] Virtual environment activated
- [ ] Verify: `python 01_generate_docstrings.py` runs successfully
- [ ] Verify: `python 02_readme_generator.py` runs successfully
- [ ] Verify: `python 03_changelog_from_commits.py` runs successfully

---

## Slide 1: Tạo Tài Liệu Tự Động (1 min)
**Show**: Title slide with module name and subtitle
**Say**: "Welcome to this module — Tạo Tài Liệu Tự Động. Sử dụng AI để tạo docstring cho các hàm chưa có tài liệu"

## Slide 2: Nội Dung Bài Học (1 min)
**Show**: Module overview with 4 agenda items
**Say**: "Here's what we'll cover today: Sử dụng AI để tạo docstring cho các hàm chưa có tài liệu, Tự động tạo file README từ phân tích mã nguồn, Tạo changelog từ các git commit message, Hiểu khi nào tài liệu AI tạo ra cần chỉnh sửa bởi con người."

## Slide 3: Vấn Đề Cần Giải Quyết (3 min)
**Show**: Two-column comparison: Khi Chưa Có vs Với Module Này
**Say**: "On the left we have the problem — Khi Chưa Có. On the right, the solution — Với Module Này."

## Slide 4: Pipeline Tạo Tài Liệu (3 min)
**Show**: Concept slide: "Pipeline Tạo Tài Liệu" — icon on right
**Say**: "Sử dụng AI để tạo docstring cho các hàm chưa có tài liệu — and 2 more key points.

## Slide 5: AI Tạo Tốt Gì vs. Cần Can Thiệp Thủ Công (3 min)
**Show**: Concept slide: "AI Tạo Tốt Gì vs. Cần Can Thiệp Thủ Công" — icon on right
**Say**: "Tự động tạo file README từ phân tích mã nguồn — and 2 more key points.

## Slide 6: Tạo Docstring (4 min)
**Show**: Code slide showing 01_generate_docstrings.py
**Say**: "Let me walk you through this code. Hàm chính: retry()"

## Slide 7: Demo Trực Tiếp — Tạo Docstring (5 min)
**Show**: Demo slide with terminal showing `python 01_generate_docstrings.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 01_generate_docstrings.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 8: Công Cụ Tạo README (4 min)
**Show**: Code slide showing 02_readme_generator.py
**Say**: "Let me walk you through this code. Hàm chính: generate_readme()"

## Slide 9: Demo Trực Tiếp — Công Cụ Tạo README (5 min)
**Show**: Demo slide with terminal showing `python 02_readme_generator.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 02_readme_generator.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 10: Changelog từ Commits (4 min)
**Show**: Code slide showing 03_changelog_from_commits.py
**Say**: "Let me walk you through this code. Hàm chính: generate_changelog()"

## Slide 11: Demo Trực Tiếp — Changelog từ Commits (5 min)
**Show**: Demo slide with terminal showing `python 03_changelog_from_commits.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 03_changelog_from_commits.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 12: Thách Thức & Giới Hạn (3 min)
**Show**: Concept slide: "Thách Thức & Giới Hạn" — icon on right
**Say**: "AI suy luận ý định từ code, nhưng có thể đoán sai mục đích kinh doanh — and 3 more key points.

## Slide 13: Ứng Dụng Thực Tế (3 min)
**Show**: Concept slide: "Ứng Dụng Thực Tế" — icon on right
**Say**: "Sử dụng AI để tạo docstring cho các hàm chưa có... — and 2 more key points.

## Slide 14: Cách Hoạt Động (3 min)
**Show**: Concept slide: "Cách Hoạt Động" — icon on right
**Say**: "Bước 1: Sử dụng AI to generate docstrings for undocumented function — and 2 more key points.

## Slide 15: Các Lỗi Thường Gặp Cần Tránh (3 min)
**Show**: Concept slide: "Các Lỗi Thường Gặp Cần Tránh" — icon on right
**Say**: "Bỏ qua xác thực đầu vào trước khi xử lý — and 3 more key points.

## Slide 16: Tóm Tắt Bài Học (2 min)
**Show**: Key takeaways (4 items) and next module teaser
**Say**: "Let's recap the key takeaways: Tài liệu AI tạo ra là bản nháp đầu, không phải sản phẩm hoàn chỉnh; Docstring generation works best when function signatures ...; README generation from code gives new team members a star...; Changelog generation turns messy commit histories into re...."
