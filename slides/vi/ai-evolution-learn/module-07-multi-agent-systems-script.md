---
course: ai-evolution-learn
module: 07
title: "Hệ Thống Đa Agent — Chuyên Môn Hóa & Hợp Tác"
duration: 50 min
slides: 16
---

# Module 07: Hệ Thống Đa Agent — Chuyên Môn Hóa & Hợp Tác — Teaching Script

## Pre-Session Setup
- [ ] Terminal open with `cd ai-evolution-learn/07-multi-agent-systems/examples`
- [ ] Virtual environment activated
- [ ] Verify: `python 01_orchestrator_agents.py` runs successfully
- [ ] Verify: `python 02_code_review_pipeline.py` runs successfully

---

## Slide 1: Hệ Thống Đa Agent — Chuyên Môn Hóa & Hợp Tác (1 min)
**Show**: Title slide with module name and subtitle
**Say**: "Welcome to this module — Hệ Thống Đa Agent — Chuyên Môn Hóa & Hợp Tác. Từ Module 06, ta có agents tự chủ. Nhưng khi tác vụ phức tạp hơn:"

## Slide 2: Nội Dung Bài Học (1 min)
**Show**: Module overview with 4 agenda items
**Say**: "Here's what we'll cover today: Hiểu tại sao single agent gặp giới hạn với các tác vụ phức tạp, Tìm hiểu các mẫu multi-agent: orchestrator, pip..., Xây dựng hệ thống multi-agent từ đầu, Nắm các framework chính: CrewAI, AutoGen, LangG...."

## Slide 3: Vấn Đề Cần Giải Quyết (3 min)
**Show**: Two-column comparison: Khi Chưa Có vs Với Module Này
**Say**: "On the left we have the problem — Khi Chưa Có. On the right, the solution — Với Module Này."

## Slide 4: Mẫu 1: Orchestrator (Agent Quản Lý) (3 min)
**Show**: Concept slide: "Mẫu 1: Orchestrator (Agent Quản Lý)" — icon on right
**Say**: "Hiểu tại sao single agent gặp giới hạn với các tác vụ phức tạp — and 1 more key points.

## Slide 5: Mẫu 2: Pipeline (Chuyển Giao Tuần Tự) (3 min)
**Show**: Concept slide: "Mẫu 2: Pipeline (Chuyển Giao Tuần Tự)" — icon on right
**Say**: "Tìm hiểu các mẫu multi-agent: orchestrator, pipeline, debate, swarm — and 1 more key points.

## Slide 6: Mẫu 3: Debate (Hợp Tác Đối Kháng) (3 min)
**Show**: Concept slide: "Mẫu 3: Debate (Hợp Tác Đối Kháng)" — icon on right
**Say**: "Xây dựng hệ thống multi-agent từ đầu — and 1 more key points.

## Slide 7: Mẫu 4: Swarm (Định Tuyến Động) (3 min)
**Show**: Concept slide: "Mẫu 4: Swarm (Định Tuyến Động)" — icon on right
**Say**: "Nắm các framework chính: CrewAI, AutoGen, LangGraph, OpenAI Swarm — and 2 more key points.

## Slide 8: Ví Dụ 1: Hệ Thống Multi-Agent Orchestrator (3 min)
**Show**: Concept slide: "Ví Dụ 1: Hệ Thống Multi-Agent Orchestrator" — icon on right
**Say**: "Ví Dụ 1: Hệ Thống Multi-Agent Orchestrator — and 2 more key points.

## Slide 9: Ví Dụ 2: Pipeline Review Code (3 min)
**Show**: Concept slide: "Ví Dụ 2: Pipeline Review Code" — icon on right
**Say**: "Ví Dụ 2: Pipeline Review Code — and 2 more key points.

## Slide 10: Hệ Thống Multi-Agent Orchestrator (4 min)
**Show**: Code slide showing 01_orchestrator_agents.py
**Say**: "Let me walk you through this code. Hàm chính: call_agent()"

## Slide 11: Demo Trực Tiếp — Hệ Thống Multi-Agent Orchestrator (5 min)
**Show**: Demo slide with terminal showing `python 01_orchestrator_agents.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 01_orchestrator_agents.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 12: Pipeline Code Review (Chuyển Giao Agent) (4 min)
**Show**: Code slide showing 02_code_review_pipeline.py
**Say**: "Let me walk you through this code. Hàm chính: agent_call()"

## Slide 13: Demo Trực Tiếp — Pipeline Code Review (Chuyển Giao Agent) (5 min)
**Show**: Demo slide with terminal showing `python 02_code_review_pipeline.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 02_code_review_pipeline.py`
**Expected Output**: Xem terminal để xem kết quả...

## Slide 14: Ứng Dụng Thực Tế (3 min)
**Show**: Concept slide: "Ứng Dụng Thực Tế" — icon on right
**Say**: "Hiểu tại sao single agent gặp giới hạn với các ... — and 2 more key points.

## Slide 15: Cách Hoạt Động (3 min)
**Show**: Concept slide: "Cách Hoạt Động" — icon on right
**Say**: "Bước 1: Hiểu why single agents hit limits on complex task — and 2 more key points.

## Slide 16: Tóm Tắt Bài Học (2 min)
**Show**: Key takeaways (4 items) and next module teaser
**Say**: "Let's recap the key takeaways: Hiểu tại sao single agent gặp giới hạn với các tác vụ phức tạp; Tìm hiểu các mẫu multi-agent: orchestrator, pip...; Xây dựng hệ thống multi-agent từ đầu; Nắm các framework chính: CrewAI, AutoGen, LangG...."
