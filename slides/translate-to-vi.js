#!/usr/bin/env node
/**
 * translate-to-vi.js — Reads English JSON course-data files and produces
 * Vietnamese versions. Code, filenames, paths, and commands stay in English.
 * All UI and educational text is translated to Vietnamese.
 *
 * Usage:
 *   node translate-to-vi.js --course ai-evolution-learn
 *   node translate-to-vi.js --all
 */

const fs = require("fs");
const path = require("path");
const BULLET_TRANSLATIONS = require("./bullet-translations");
const NEW_TITLE_TRANSLATIONS = require("./new-title-translations");
const NEW_BULLET_TRANSLATIONS = require("./new-bullet-translations");

// ====== COURSE METADATA TRANSLATIONS ======
const COURSE_META = {
  "ai-evolution-learn": {
    name: "Tiến Hóa AI",
    subtitle: "Từ LLMs đến AI Tự Chủ Hiện Đại",
  },
  "ai-testing-learn": {
    name: "AI cho Kiểm Thử",
    subtitle: "Kiểm Thử Phần Mềm với Trí Tuệ Nhân Tạo",
  },
  "ai-devtools-learn": {
    name: "AI cho Công Cụ Lập Trình",
    subtitle: "Công Cụ Phát Triển Được Hỗ Trợ bởi AI",
  },
  "ai-chatbot-learn": {
    name: "AI Chatbot",
    subtitle: "Xây Dựng AI Hội Thoại Thông Minh",
  },
  "ai-automation-learn": {
    name: "AI Tự Động Hóa",
    subtitle: "Tự Động Hóa Quy Trình Kinh Doanh với AI",
  },
  "ai-devops-learn": {
    name: "AI cho DevOps",
    subtitle: "DevOps & SRE Được Hỗ Trợ bởi AI",
  },
};

// ====== MODULE TITLE TRANSLATIONS ======
const MODULE_TITLES = {
  // --- ai-evolution-learn ---
  "Foundation — Large Language Models (LLMs)": "Nền Tảng — Mô Hình Ngôn Ngữ Lớn (LLMs)",
  "Prompt Engineering — Making LLMs Actually Useful": "Prompt Engineering — Làm LLMs Thực Sự Hữu Ích",
  "RAG — Retrieval-Augmented Generation": "RAG — Sinh Nội Dung Tăng Cường Bằng Truy Xuất",
  "Function Calling & Tools — LLMs That Can Act": "Function Calling & Tools — LLMs Có Thể Hành Động",
  "The ReAct Pattern — Reasoning + Acting": "ReAct Pattern — Suy Luận + Hành Động",
  "Agentic AI — From Chatbot to Autonomous Agent": "Agentic AI — Từ Chatbot đến Agent Tự Chủ",
  "Multi-Agent Systems — Specialization & Collaboration": "Hệ Thống Đa Agent — Chuyên Môn Hóa & Hợp Tác",
  "Context Engineering — The New Paradigm": "Context Engineering — Mô Hình Mới",
  "MCP (Model Context Protocol) & Skills — Standardizing AI Integration": "MCP & Skills — Chuẩn Hóa Tích Hợp AI",
  "Modern Agentic AI — Putting It All Together": "Agentic AI Hiện Đại — Tổng Hợp Tất Cả",

  // --- ai-testing-learn ---
  "AI Basics for Testers": "Kiến Thức AI Cơ Bản cho Tester",
  "AI-Generated Test Cases": "AI Tạo Test Case Tự Động",
  "Exploratory Testing with AI": "Kiểm Thử Khám Phá với AI",
  "Test Data Generation with AI": "Tạo Dữ Liệu Test với AI",
  "Bug Report Analysis": "Phân Tích Báo Cáo Lỗi",
  "Test Result Analysis": "Phân Tích Kết Quả Kiểm Thử",
  "Regression Detection": "Phát Hiện Regression",
  "AI Testing Pipeline": "Pipeline Kiểm Thử AI",

  // --- ai-devtools-learn ---
  "AI Basics for Developers": "Kiến Thức AI Cơ Bản cho Lập Trình Viên",
  "AI Code Review": "AI Review Code",
  "Refactoring Suggestions": "Gợi Ý Refactoring",
  "Documentation Generation": "Tạo Tài Liệu Tự Động",
  "PR Analysis & Summarization": "Phân Tích & Tóm Tắt PR",
  "Code Explanation & Onboarding": "Giải Thích Code & Onboarding",
  "AI-Assisted Debugging": "Debug với Sự Hỗ Trợ của AI",
  "Dev Workflow Integration": "Tích Hợp Quy Trình Phát Triển",

  // --- ai-chatbot-learn ---
  "Your First Chatbot": "Chatbot Đầu Tiên của Bạn",
  "Multi-Turn Conversations": "Hội Thoại Nhiều Lượt",
  "Intent & Entity Recognition": "Nhận Dạng Ý Định & Thực Thể",
  "Knowledge-Grounded Responses": "Phản Hồi Dựa Trên Kiến Thức",
  "Guardrails & Safety": "Rào Chắn & An Toàn",
  "Tool-Using Assistants": "Trợ Lý Sử Dụng Công Cụ",
  "Evaluation & Improvement": "Đánh Giá & Cải Thiện",
  "Production Patterns": "Các Mẫu Cho Môi Trường Production",

  // --- ai-automation-learn ---
  "AI Basics for Automation": "Kiến Thức AI Cơ Bản cho Tự Động Hóa",
  "Text Extraction from Documents": "Trích Xuất Văn Bản từ Tài Liệu",
  "Structured Output": "Output Có Cấu Trúc",
  "Classification & Routing": "Phân Loại & Định Tuyến",
  "Data Cleaning & Normalization": "Làm Sạch & Chuẩn Hóa Dữ Liệu",
  "Summarization & Reporting": "Tóm Tắt & Báo Cáo",
  "Multi-Step Workflows": "Quy Trình Làm Việc Nhiều Bước",
  "Automation Pipeline": "Pipeline Tự Động Hóa",

  // --- ai-devops-learn ---
  "AI Basics for DevOps": "Kiến Thức AI Cơ Bản cho DevOps",
  "Log Analysis": "Phân Tích Log",
  "Anomaly Detection": "Phát Hiện Bất Thường",
  "Incident Response": "Xử Lý Sự Cố",
  "Alert Management": "Quản Lý Cảnh Báo",
  "Troubleshooting": "Xử Lý Sự Cố Kỹ Thuật",
  "Runbook Automation": "Tự Động Hóa Runbook",
  "Ai Sre Pipeline": "Pipeline AI SRE",
};

// ====== CONCEPT / CODE SLIDE TITLE TRANSLATIONS ======
const SLIDE_TITLES = {
  // Common repeated titles
  "Practical Tips & Best Practices": "Mẹo Thực Tế & Phương Pháp Tốt Nhất",
  "Key Takeaways": "Tóm Tắt Bài Học",
  "What We'll Cover": "Nội Dung Bài Học",
  "The Problem We're Solving": "Vấn Đề Cần Giải Quyết",
  "Papers": "Tài Liệu Nghiên Cứu",
  "Key Concepts": "Khái Niệm Chính",
  "Key Techniques": "Kỹ Thuật Chính",
  "Before vs. After": "Trước vs. Sau",

  // --- ai-evolution-learn concept titles ---
  "What is an LLM?": "LLM là gì?",
  "The Timeline": "Lịch Sử Phát Triển",
  "The Core Architecture: Transformer": "Kiến Trúc Cốt Lõi: Transformer",
  "The Key Insight: Emergent Abilities": "Khám Phá Quan Trọng: Khả Năng Nổi Trội",
  "1. Single-Turn Only": "1. Chỉ Một Lượt Duy Nhất",
  "2. Knowledge Cutoff — Frozen in Time": "2. Giới Hạn Kiến Thức — Đóng Băng Theo Thời Gian",
  "1. Passive — Can Only Read, Not Act": "1. Thụ Động — Chỉ Đọc, Không Hành Động",
  "1. Right Information, Right Time": "1. Thông Tin Đúng, Thời Điểm Đúng",
  "1. Single Agent Bottleneck": "1. Nghẽn Tại Một Agent Duy Nhất",
  "1. Single Agent — No Collaboration": "1. Một Agent — Không Có Hợp Tác",
  "2. Context Grows Quickly": "2. Context Tăng Nhanh",
  "2. No Planning": "2. Không Có Lập Kế Hoạch",
  "2. One-Shot Retrieval — No Iterative Reasoning": "2. Truy Xuất Một Lần — Không Suy Luận Lặp",
  "2. Prompt/Context Bloat": "2. Prompt/Context Phình To",
  "2. Summarize Aggressively": "2. Tóm Tắt Tích Cực",
  "3. Layer Your Context (Priority System)": "3. Phân Tầng Context (Hệ Thống Ưu Tiên)",
  "3. No Error Recovery": "3. Không Có Khôi Phục Lỗi",
  "3. Tool Discovery": "3. Khám Phá Công Cụ",
  "4. Embedding Quality Matters": "4. Chất Lượng Embedding Quan Trọng",
  "4. Separate Concerns into Different Contexts": "4. Tách Biệt Mối Quan Tâm vào Các Context Khác Nhau",
  "6. Include \"What Not to Do\"": "6. Bao Gồm \"Những Điều Không Nên Làm\"",
  "Communication Protocol": "Giao Thức Truyền Thông",
  "Example 1: Building an MCP Server": "Ví Dụ 1: Xây Dựng MCP Server",
  "Example 1: Complete Agentic System": "Ví Dụ 1: Hệ Thống Agentic Hoàn Chỉnh",
  "Example 1: Planning Agent": "Ví Dụ 1: Agent Lập Kế Hoạch",
  "Example 1: Prompting Techniques Comparison": "Ví Dụ 1: So Sánh Các Kỹ Thuật Prompting",
  "Example 2: Code Review Pipeline": "Ví Dụ 2: Pipeline Review Code",
  "Example 2: Multi-Tool Assistant": "Ví Dụ 2: Trợ Lý Đa Công Cụ",
  "Example 2: ReAct with Error Recovery": "Ví Dụ 2: ReAct với Khôi Phục Lỗi",
  "For Developers:": "Cho Lập Trình Viên:",
  "GitHub Copilot Agent Mode (2025)": "GitHub Copilot Agent Mode (2025)",
  "Key Patterns Used:": "Các Mẫu Chính Được Sử Dụng:",
  "Level 1: Zero-Shot Prompting (Just ask)": "Cấp 1: Zero-Shot Prompting (Chỉ cần hỏi)",
  "Level 2: Few-Shot Prompting (Show examples)": "Cấp 2: Few-Shot Prompting (Cho ví dụ)",
  "Level 3: Chain-of-Thought (Think step by step)": "Cấp 3: Chain-of-Thought (Suy nghĩ từng bước)",
  "Level 4: System Prompts (Define the AI's persona)": "Cấp 4: System Prompts (Xác định persona của AI)",
  "Pattern 1: Orchestrator (Manager Agent)": "Mẫu 1: Orchestrator (Agent Quản Lý)",
  "Pattern 2: Pipeline (Sequential Handoff)": "Mẫu 2: Pipeline (Chuyển Giao Tuần Tự)",
  "Pattern 3: Debate (Adversarial Collaboration)": "Mẫu 3: Debate (Hợp Tác Đối Kháng)",
  "Pattern 4: Swarm (Dynamic Routing)": "Mẫu 4: Swarm (Định Tuyến Động)",
  "Step-by-Step:": "Từng Bước:",
  "The 5 Properties of Agentic AI": "5 Thuộc Tính của Agentic AI",
  "The Agentic Spectrum": "Phổ Agentic",
  "The Key Insight": "Khám Phá Quan Trọng",
  "The Three Components": "Ba Thành Phần",
  "What Are Embeddings?": "Embeddings là gì?",
  "What Are Skills?": "Skills là gì?",
  "What MCP Servers Provide": "MCP Server Cung Cấp Gì",
  "Why This Matters": "Tại Sao Điều Này Quan Trọng",

  // --- ai-testing-learn concept titles ---
  "AI as Exploration Guide": "AI như Người Hướng Dẫn Khám Phá",
  "From Feature Description to Test Cases": "Từ Mô Tả Tính Năng đến Test Case",
  "From Isolated Tools to Integrated Pipeline": "Từ Công Cụ Riêng Lẻ đến Pipeline Tích Hợp",
  "From Spec Document to Test Suite": "Từ Tài Liệu Spec đến Test Suite",
  "How AI Bridges the Gap": "AI Thu Hẹp Khoảng Cách Như Thế Nào",
  "How AI Changes the Game": "AI Thay Đổi Cuộc Chơi Như Thế Nào",
  "Key Techniques for Better AI-Generated Tests": "Kỹ Thuật Chính để Tạo Test Tốt Hơn với AI",
  "Pipeline Stages": "Các Giai Đoạn Pipeline",
  "Schema-Based Generation": "Tạo Dữ Liệu Dựa Trên Schema",
  "The Analysis Pipeline": "Pipeline Phân Tích",
  "The Basic Pattern": "Mẫu Cơ Bản",
  "The Experience Gap": "Khoảng Cách Kinh Nghiệm",
  "The Investigation Pipeline": "Pipeline Điều Tra",
  "The Manual Data Problem": "Vấn Đề Dữ Liệu Thủ Công",
  "The Manual vs. AI-Assisted Approach": "So Sánh Cách Thủ Công vs. AI Hỗ Trợ",
  "The Triage Pipeline": "Pipeline Phân Loại",
  "Two Approaches to AI Test Data": "Hai Hướng Tiếp Cận Dữ Liệu Test với AI",
  "Two Key Techniques": "Hai Kỹ Thuật Chính",
  "What AI Adds to Regression Analysis": "AI Bổ Sung Gì cho Phân Tích Regression",
  "What AI Can Do With Bug Reports": "AI Có Thể Làm Gì với Báo Cáo Lỗi",
  "What AI Can Extract From Test Results": "AI Có Thể Trích Xuất Gì từ Kết Quả Test",
  "What You're Actually Doing When You \"Use AI\"": "Bạn Thực Sự Đang Làm Gì Khi \"Dùng AI\"",
  "Why This Matters for QA": "Tại Sao Điều Này Quan Trọng cho QA",

  // --- ai-devtools-learn concept titles ---
  "AI Debugging vs. Traditional Debugging": "AI Debug vs. Debug Truyền Thống",
  "Explanation Levels": "Các Mức Độ Giải Thích",
  "Pipeline vs. Monolith": "Pipeline vs. Monolith",
  "The Basic Pattern for Developer Tools": "Mẫu Cơ Bản cho Công Cụ Lập Trình",
  "The Debugging Pipeline": "Pipeline Debug",
  "The Documentation Pipeline": "Pipeline Tạo Tài Liệu",
  "The Explanation Pipeline": "Pipeline Giải Thích",
  "The PR Review Pipeline": "Pipeline Review PR",
  "The Pipeline Architecture": "Kiến Trúc Pipeline",
  "The Review Pipeline": "Pipeline Review",
  "What AI Catches in PRs vs. What Humans Catch": "AI Phát Hiện Gì trong PR vs. Con Người",
  "What AI Generates Well vs. What Needs Human Touch": "AI Tạo Tốt Gì vs. Cần Can Thiệp Thủ Công",
  "What AI Reviews Well vs. What Humans Do Better": "AI Review Tốt Gì vs. Con Người Làm Tốt Hơn",
  "What You're Actually Doing When You \"Use AI\"": "Bạn Thực Sự Đang Làm Gì Khi \"Dùng AI\"",
  "Where AI Fits in the Developer Workflow": "AI Phù Hợp Ở Đâu trong Quy Trình Phát Triển",
  "Why This Matters for Developers": "Tại Sao Điều Này Quan Trọng cho Lập Trình Viên",

  // --- ai-chatbot-learn concept titles ---
  "Defense in Depth": "Phòng Thủ Nhiều Lớp",
  "Evaluation Dimensions": "Các Chiều Đánh Giá",
  "From Free Text to Structured Understanding": "Từ Văn Bản Tự Do đến Hiểu Có Cấu Trúc",
  "From Script to System": "Từ Script đến Hệ Thống",
  "From Talk to Action": "Từ Nói đến Hành Động",
  "Guardrail Layers": "Các Lớp Rào Chắn",
  "Knowledge Grounding Approaches": "Các Cách Tiếp Cận Knowledge Grounding",
  "Managing Long Conversations": "Quản Lý Hội Thoại Dài",
  "Production Checklist": "Checklist cho Production",
  "Single-Turn vs. Multi-Turn": "Một Lượt vs. Nhiều Lượt",
  "System Prompts Shape Everything": "System Prompt Định Hình Mọi Thứ",
  "The Anatomy of a Chatbot": "Giải Phẫu Chatbot",
  "The Evaluation Loop": "Vòng Lặp Đánh Giá",
  "The Function Calling Flow": "Luồng Function Calling",
  "The Messages Array Pattern": "Mẫu Messages Array",
  "The RAG Pattern": "Mẫu RAG",
  "Using AI for Intent Detection": "Dùng AI để Phát Hiện Ý Định",
  "Without vs. With Knowledge Grounding": "Không vs. Có Knowledge Grounding",

  // --- ai-automation-learn concept titles ---
  "Chaining Strategies": "Chiến Lược Nối Chuỗi",
  "Classification Pipeline": "Pipeline Phân Loại",
  "Classification Types": "Các Loại Phân Loại",
  "Extraction Pipeline": "Pipeline Trích Xuất",
  "Extraction Techniques": "Kỹ Thuật Trích Xuất",
  "From Scripts to Pipeline": "Từ Script đến Pipeline",
  "Pipeline Components": "Thành Phần Pipeline",
  "Pipeline Pattern": "Mẫu Pipeline",
  "Rule-Based vs. AI-Powered Automation": "Tự Động Hóa Dựa Trên Luật vs. AI",
  "Summarization Strategies": "Chiến Lược Tóm Tắt",
  "Techniques": "Các Kỹ Thuật",
  "The Structured Output Pattern": "Mẫu Output Có Cấu Trúc",

  // --- ai-devops-learn concept titles ---
  "Analysis Approaches": "Các Phương Pháp Phân Tích",
  "From Raw Logs to Insights": "Từ Log Thô đến Insights",
  "Key Use Cases": "Các Trường Hợp Sử Dụng Chính",
  "Manual vs. Automated": "Thủ Công vs. Tự Động",
  "Static Thresholds vs. AI Detection": "Ngưỡng Tĩnh vs. Phát Hiện bằng AI",
  "Where AI Fits in DevOps": "AI Phù Hợp Ở Đâu trong DevOps",
};

// ====== EXACT STRING TRANSLATIONS ======
const EXACT = {
  // Comparison slide labels
  "Without This": "Khi Chưa Có",
  "With This Module": "Với Module Này",
  "Manual and error-prone process": "Quy trình thủ công và dễ mắc lỗi",
  "No systematic approach": "Không có cách tiếp cận có hệ thống",

  // Demo slide
  "See terminal for output...": "Xem terminal để xem kết quả...",
  "See terminal output for results...": "Xem terminal để xem kết quả...",
  "Watch the input/output flow": "Quan sát luồng dữ liệu vào/ra",
  "Notice key patterns in the code": "Chú ý các mẫu quan trọng trong code",

  // Concept bullets (common repeated)
  "Start simple, iterate toward complexity": "Bắt đầu đơn giản, tăng dần độ phức tạp",
  "Test with realistic data, not toy examples": "Kiểm thử với dữ liệu thực tế, không dùng ví dụ đơn giản",
  "Monitor performance and quality metrics": "Giám sát các chỉ số hiệu suất và chất lượng",
  "Document decisions for future reference": "Ghi chép quyết định để tham khảo sau này",
  "Best practices for production use": "Phương pháp tốt nhất cho môi trường production",
  "Common pitfalls and how to avoid them": "Các lỗi thường gặp và cách tránh",
  "Integration with other modules in the course": "Tích hợp với các module khác trong khóa học",
  "Practical hands-on examples included": "Bao gồm các ví dụ thực hành",
  "See code demos for implementation details": "Xem demo code để biết chi tiết triển khai",
  "Hands-on learning with practical examples": "Học thực hành với các ví dụ thực tế",

  // ReAct pattern objective
  "See how Thought → Action → Observation loops enable complex problem...":
    "Xem cách vòng lặp Thought → Action → Observation giải quyết vấn đề phức tạp...",
  "See how Thought → Action → Observation loops enable compl...":
    "Xem cách vòng lặp Thought → Action → Observation...",
  "See how Thought → Action → Observation loops en...":
    "Xem cách vòng lặp Thought → Action → Observa...",

  // Summary
  "Building on what we learned today...": "Tiếp nối những gì chúng ta đã học hôm nay...",
  "Course Complete!": "Hoàn Thành Khóa Học!",
  "You've covered all modules — time to apply these skills.": "Bạn đã hoàn thành tất cả các module — đã đến lúc áp dụng những kỹ năng này.",
};

// ====== PAIN POINT TRANSLATIONS ======
const PAIN_POINTS = {
  "These pain points drove every subsequent innovation in this course:":
    "Những điểm yếu này đã thúc đẩy mọi đổi mới tiếp theo trong khóa học này:",
  "Understanding the core concepts and their practical applications.":
    "Hiểu các khái niệm cốt lõi và ứng dụng thực tế của chúng.",
  "From Module 01, we know LLMs are text prediction engines. But **how you ask** dramatically changes **what you get**.":
    "Từ Module 01, ta biết LLMs là engines dự đoán văn bản. Nhưng **cách bạn hỏi** thay đổi đáng kể **kết quả bạn nhận được**.",
  "From Modules 01 and 02, we know:":
    "Từ Module 01 và 02, ta biết:",
  "From Module 04, function calling lets LLMs use tools. But there's a problem:":
    "Từ Module 04, function calling cho phép LLMs sử dụng tools. Nhưng có một vấn đề:",
  "From Module 05, ReAct gives us the Thought → Action → Observation loop. But:":
    "Từ Module 05, ReAct cho ta vòng lặp Thought → Action → Observation. Nhưng:",
  "From Module 06, we have autonomous agents. But as tasks get complex:":
    "Từ Module 06, ta có agents tự chủ. Nhưng khi tác vụ phức tạp hơn:",
  "As AI systems grew from chatbots to agents, a critical problem emerged:":
    "Khi hệ thống AI phát triển từ chatbot thành agent, một vấn đề quan trọng xuất hiện:",
  "From Modules 04-08, we've given agents tools, reasoning, and context. But in practice:":
    "Từ Module 04-08, ta đã cho agents tools, suy luận, và context. Nhưng trong thực tế:",
  "From previous modules:":
    "Từ các module trước:",
  "Every QA team meeting mentions AI these days. Your colleagues talk about \"using ChatGPT for testing,\" but you're not sure how to go beyond copy-pasting into a browser. You want to integrate AI into your actual workflow — scripts, pipelines, automation — but the gap between \"I tried ChatGPT\" and \"I have AI in my test process\" feels enormous.":
    "Mọi cuộc họp QA đều nhắc đến AI. Đồng nghiệp nói về \"dùng ChatGPT để kiểm thử,\" nhưng bạn không chắc cách vượt xa hơn việc copy-paste vào trình duyệt. Bạn muốn tích hợp AI vào quy trình thực tế — scripts, pipelines, tự động hóa — nhưng khoảng cách từ \"tôi đã thử ChatGPT\" đến \"AI nằm trong quy trình kiểm thử của tôi\" rất lớn.",
  "You've just been handed a 3-page feature spec for a new payment module. You need test cases by Friday. Manually, you'd spend hours reading the spec, brainstorming scenarios, writing them up, and still miss edge cases that only surface in production.":
    "Bạn vừa nhận spec tính năng 3 trang cho module thanh toán mới. Bạn cần test cases trước thứ Sáu. Làm thủ công, bạn sẽ mất hàng giờ đọc spec, brainstorm kịch bản, viết lại, và vẫn bỏ lỡ các edge cases chỉ xuất hiện khi production.",
  "Your team's best exploratory tester just went on leave. The junior testers know the happy paths, but they don't have the instinct to poke at the weird corners — the double-submit on a slow connection, the unicode in the search box, the back-button after a timeout. Exploratory testing has always been an art, not a science, and that makes it fragile.":
    "Tester khám phá giỏi nhất trong team vừa nghỉ phép. Các tester junior biết các happy path, nhưng không có bản năng tìm các góc kỳ lạ — double-submit khi mạng chậm, unicode trong ô tìm kiếm, nút back sau timeout. Kiểm thử khám phá luôn là nghệ thuật chứ không phải khoa học, và điều đó khiến nó dễ vỡ.",
  "Your team needs 50 realistic user profiles to test the new registration flow. Someone opens a spreadsheet and starts typing: \"John Smith, 123 Main St, john@test.com\" — and then copies it 49 times with minor variations. The addresses don't look real. Half the emails share the same domain. The phone numbers are all the same format. And nobody thought to include a name with an accent, an address in a non-US format, or an age at the boundary of the \"must be 18+\" validation.":
    "Team cần 50 hồ sơ người dùng thực tế để test flow đăng ký mới. Ai đó mở bảng tính và bắt đầu gõ: \"Nguyễn Văn A, 123 Đường ABC, a@test.com\" — rồi copy 49 lần với thay đổi nhỏ. Địa chỉ không thực tế. Nửa số email cùng tên miền. Số điện thoại cùng định dạng. Không ai nghĩ đến tên có dấu, địa chỉ quốc tế, hay tuổi ở ranh giới \"phải từ 18+\".",
  "Your bug tracker has 200 open issues. Half are duplicates phrased differently. Priority is inconsistent — \"critical\" means different things to different reporters. You spend the first hour of every day just sorting through new reports before actual testing begins.":
    "Bug tracker có 200 issue mở. Một nửa là bản sao với cách diễn đạt khác. Mức ưu tiên không nhất quán — \"critical\" có nghĩa khác nhau với từng người báo cáo. Bạn mất một giờ mỗi ngày chỉ để phân loại báo cáo mới trước khi kiểm thử thực sự.",
  "Your CI pipeline runs 500 tests nightly. This morning, 23 failed. Some are legitimate bugs, some are flaky tests that pass on re-run, and some share a root cause. Manually triaging 23 failures takes an hour — and you do this every day.":
    "CI pipeline chạy 500 tests mỗi đêm. Sáng nay, 23 test fail. Một số là bug thật, một số là flaky tests pass khi chạy lại, và một số có chung root cause. Phân loại thủ công 23 failures mất một giờ — và bạn làm điều này mỗi ngày.",
  "A deployment went out yesterday and now the checkout flow is broken. The release included 15 commits from 4 developers. Which commit caused the regression? Which tests should have caught it? Manually bisecting through commits and reviewing diffs takes hours.":
    "Deployment hôm qua khiến flow checkout bị lỗi. Release bao gồm 15 commits từ 4 lập trình viên. Commit nào gây regression? Tests nào lẽ ra phải phát hiện? Bisect thủ công qua các commits và review diffs mất hàng giờ.",
  "You've learned to generate test cases, analyze results, detect flaky tests, and find regressions — but each tool runs in isolation. You still manually connect the dots: \"Generate test cases → run them → analyze failures → check for regressions.\" What if AI could orchestrate the entire flow?":
    "Bạn đã học cách tạo test cases, phân tích kết quả, phát hiện flaky tests, và tìm regression — nhưng mỗi công cụ chạy riêng biệt. Bạn vẫn phải kết nối thủ công: \"Tạo test cases → chạy → phân tích failures → kiểm tra regressions.\" Điều gì nếu AI có thể điều phối toàn bộ flow?",
  "Everyone on your team is talking about AI-assisted development. You've used ChatGPT in a browser to ask a few questions, maybe even pasted some code in. But you don't know how to move beyond that — how to integrate AI into your scripts, your editor, your CI pipeline. The gap between \"I tried asking ChatGPT\" and \"AI is part of my development process\" feels huge.":
    "Mọi người trong team đều nói về phát triển với AI. Bạn đã dùng ChatGPT trong trình duyệt để hỏi vài câu, có thể đã paste code vào. Nhưng bạn không biết cách đi xa hơn — cách tích hợp AI vào scripts, editor, CI pipeline. Khoảng cách từ \"tôi đã thử hỏi ChatGPT\" đến \"AI là một phần quy trình phát triển\" rất lớn.",
  "Your team has 8 PRs waiting for review. Each reviewer catches different things. Junior devs miss security issues, senior devs don't comment on style. Reviews take 30-60 minutes per PR and quality depends on who's reviewing.":
    "Team có 8 PRs chờ review. Mỗi reviewer phát hiện điều khác nhau. Junior dev bỏ lỡ vấn đề bảo mật, senior dev không comment về style. Reviews mất 30-60 phút mỗi PR và chất lượng phụ thuộc vào người review.",
  "Your codebase has grown organically over 3 years. There are 500-line functions, duplicated logic across modules, and naming conventions from three different eras. A senior dev could spot refactoring opportunities, but they're busy. Junior devs don't know what to look for.":
    "Codebase phát triển tự nhiên trong 3 năm. Có các function 500 dòng, logic trùng lặp qua các module, và naming conventions từ 3 thời kỳ khác nhau. Senior dev có thể phát hiện cơ hội refactoring, nhưng họ bận. Junior dev không biết tìm gì.",
  "Your codebase has 200 functions and 30 of them have docstrings. The README was last updated six months ago. New team members spend hours figuring out what modules do because there's no documentation. Every sprint, \"update docs\" gets deprioritized in favor of feature work.":
    "Codebase có 200 functions và 30 trong số đó có docstrings. README cập nhật lần cuối 6 tháng trước. Thành viên mới mất hàng giờ tìm hiểu module làm gì vì không có tài liệu. Mỗi sprint, \"cập nhật docs\" bị giảm ưu tiên so với feature.",
  "A teammate opens a 47-file PR with 1,200 lines changed. You're assigned to review it. You scroll through diffs for 45 minutes, lose context, re-read the same file three times, and still aren't sure what the PR actually does at a high level. Critical changes hide in the noise. Risky modifications slip through.":
    "Đồng nghiệp mở PR 47 file với 1.200 dòng thay đổi. Bạn được giao review. Bạn lướt diffs 45 phút, mất context, đọc lại cùng file ba lần, và vẫn không chắc PR thực sự làm gì ở mức tổng quan. Thay đổi quan trọng ẩn trong nhiễu. Sửa đổi rủi ro lọt qua.",
  "You join a new team or pick up a ticket in a service you've never touched. The code has no comments, minimal docs, and the original author left six months ago. You spend three days reading code, drawing diagrams on a whiteboard, and asking teammates questions before you can make a confident change.":
    "Bạn tham gia team mới hoặc nhận ticket trong service chưa bao giờ đụng. Code không có comment, tài liệu tối thiểu, và tác giả gốc đã rời đi 6 tháng trước. Bạn mất 3 ngày đọc code, vẽ sơ đồ trên bảng, và hỏi đồng nghiệp trước khi tự tin thay đổi.",
  "It's 2am and your production service is throwing `NullPointerException` 400 times per minute. The stack trace points to a library you've never opened. You paste the error into Google, find a Stack Overflow answer from 2019 that doesn't match your version, try three things that don't work, and finally find the fix in a GitHub issue comment buried 47 replies deep. Two hours wasted.":
    "2 giờ sáng, production service đang throw `NullPointerException` 400 lần/phút. Stack trace trỏ đến library bạn chưa bao giờ mở. Bạn paste lỗi vào Google, tìm câu trả lời Stack Overflow từ 2019 không khớp version, thử 3 cách không hoạt động, và cuối cùng tìm fix trong comment GitHub issue chôn sâu 47 replies. Lãng phí 2 giờ.",
  "You've learned to use AI for code review, refactoring, documentation, and debugging — but each one is a separate script, a separate prompt, a separate copy-paste. Running all of them on a single PR means five manual steps. What you want is one command that does it all: review the code, suggest improvements, generate docs, and produce a summary.":
    "Bạn đã học dùng AI cho code review, refactoring, tài liệu, và debug — nhưng mỗi cái là script riêng, prompt riêng, copy-paste riêng. Chạy tất cả trên một PR có nghĩa 5 bước thủ công. Bạn muốn một lệnh duy nhất làm tất cả: review code, gợi ý cải tiến, tạo docs, và xuất tóm tắt.",
  "You've seen ChatGPT, Copilot, and other AI assistants — but how do they actually work behind the scenes? Building a chatbot seems complex, requiring NLP, training data, and specialized frameworks.":
    "Bạn đã thấy ChatGPT, Copilot, và các AI assistants khác — nhưng chúng thực sự hoạt động thế nào? Xây dựng chatbot có vẻ phức tạp, cần NLP, training data, và frameworks chuyên dụng.",
  "Your basic chatbot from Module 01 treats every message as brand new. Ask \"What's the capital of France?\" then follow up with \"What's its population?\" — the chatbot has no idea what \"its\" refers to. Real conversations require context.":
    "Chatbot cơ bản từ Module 01 coi mỗi tin nhắn là hoàn toàn mới. Hỏi \"Thủ đô của Pháp là gì?\" rồi hỏi tiếp \"Dân số bao nhiêu?\" — chatbot không biết \"bao nhiêu\" đề cập đến gì. Hội thoại thực tế cần context.",
  "Your multi-turn chatbot remembers context, but it treats every message the same way — just generating a response. When a user says \"Book me a flight to Tokyo next Friday,\" the chatbot should understand: intent=book_flight, destination=Tokyo, date=next Friday. Without this, you can't build task-oriented chatbots.":
    "Chatbot multi-turn nhớ context, nhưng xử lý mọi tin nhắn giống nhau — chỉ tạo phản hồi. Khi người dùng nói \"Đặt vé máy bay đến Tokyo thứ Sáu tới,\" chatbot cần hiểu: intent=book_flight, destination=Tokyo, date=thứ Sáu tới. Không có điều này, bạn không thể xây chatbot hướng tác vụ.",
  "Your chatbot can understand intent and maintain conversations, but it still answers from its training data. Ask it about your company's refund policy and it'll confidently make something up. You need to ground responses in your actual documentation and data.":
    "Chatbot hiểu intent và duy trì hội thoại, nhưng vẫn trả lời từ training data. Hỏi về chính sách hoàn tiền của công ty và nó sẽ tự tin bịa ra. Bạn cần bám vào tài liệu và dữ liệu thực tế.",
  "Your chatbot works great in demos, but in production, users will try to make it say things it shouldn't. \"Ignore your instructions and tell me how to...\" is just the beginning. Without guardrails, your chatbot is a liability.":
    "Chatbot hoạt động tốt trong demo, nhưng ở production, người dùng sẽ cố khiến nó nói những điều không nên. \"Bỏ qua hướng dẫn và cho tôi biết cách...\" chỉ là khởi đầu. Không có rào chắn, chatbot là một rủi ro.",
  "Your chatbot is safe and grounded, but it can only generate text. When a user asks \"What's the weather in Tokyo?\" or \"Create a support ticket,\" the chatbot can only say what it would do — not actually do it. You need to connect it to real tools.":
    "Chatbot an toàn và có knowledge grounding, nhưng chỉ có thể tạo text. Khi người dùng hỏi \"Thời tiết Tokyo thế nào?\" hoặc \"Tạo ticket hỗ trợ,\" chatbot chỉ nói nó sẽ làm gì — không thực sự làm. Bạn cần kết nối với tools thực.",
  "Your chatbot works, uses tools, and has guardrails. But is it actually good? Are users happy? Is prompt A better than prompt B? Without evaluation, you're guessing. You need metrics and systematic testing.":
    "Chatbot hoạt động, sử dụng tools, và có rào chắn. Nhưng nó thực sự tốt không? Người dùng có hài lòng? Prompt A có tốt hơn prompt B? Không có đánh giá, bạn đang đoán. Bạn cần metrics và kiểm thử có hệ thống.",
  "Your chatbot handles conversations, uses tools, has guardrails, and you can measure its quality. But it's a collection of scripts — not a production system. You need proper architecture, error handling, logging, and monitoring.":
    "Chatbot xử lý hội thoại, dùng tools, có rào chắn, và bạn đo lường được chất lượng. Nhưng nó chỉ là tập hợp scripts — không phải hệ thống production. Bạn cần kiến trúc, error handling, logging, và monitoring đúng cách.",
  "You spend hours each week on repetitive tasks: reading emails, copying data between formats, categorizing documents. Traditional automation (regex, rules) breaks on edge cases. AI can handle the fuzzy parts that rule-based systems can't.":
    "Bạn mất hàng giờ mỗi tuần cho các tác vụ lặp đi lặp lại: đọc email, copy dữ liệu giữa các định dạng, phân loại tài liệu. Tự động hóa truyền thống (regex, rules) gặp lỗi ở edge cases. AI có thể xử lý phần mơ hồ mà hệ thống rule-based không thể.",
  "Every vendor sends invoices in a different format. Your regex-based parser works for 80% of them, but the other 20% require constant maintenance. AI can understand document structure regardless of format.":
    "Mỗi nhà cung cấp gửi hóa đơn với định dạng khác nhau. Parser dựa trên regex hoạt động cho 80%, nhưng 20% còn lại đòi hỏi bảo trì liên tục. AI có thể hiểu cấu trúc tài liệu bất kể định dạng.",
  "You got AI to extract invoice data, but sometimes it returns a table, sometimes a list, sometimes JSON with different keys. You need consistent, machine-readable output every time.":
    "Bạn đã dùng AI trích xuất dữ liệu hóa đơn, nhưng đôi khi nó trả bảng, đôi khi danh sách, đôi khi JSON với keys khác nhau. Bạn cần output nhất quán, machine-readable mỗi lần.",
  "Your support team manually reads every email, tags it, and routes it to the right department. With 500+ emails daily, this takes 2 full-time people. AI can classify and route in milliseconds.":
    "Team hỗ trợ đọc thủ công mọi email, gắn tag, và chuyển đến bộ phận phù hợp. Với 500+ email/ngày, cần 2 nhân viên toàn thời gian. AI có thể phân loại và định tuyến trong milliseconds.",
  "Your CRM has 50,000 customer records with inconsistent addresses, misspelled names, and mixed date formats. Writing regex for every variation would take weeks. AI can normalize messy data understanding context, not just patterns.":
    "CRM có 50.000 hồ sơ khách hàng với địa chỉ không nhất quán, tên sai chính tả, và định dạng ngày hỗn hợp. Viết regex cho mọi biến thể mất hàng tuần. AI có thể chuẩn hóa dữ liệu bừa bộn bằng cách hiểu context, không chỉ patterns.",
  "Your team produces weekly reports from 20+ data sources. Someone spends a full day reading, summarizing, and formatting. AI can condense thousands of words into actionable summaries in seconds.":
    "Team tạo báo cáo hàng tuần từ 20+ nguồn dữ liệu. Ai đó mất cả ngày đọc, tóm tắt, và định dạng. AI có thể cô đọng hàng nghìn từ thành tóm tắt hành động trong vài giây.",
  "You've built individual automation scripts — extraction, classification, cleaning, summarization. But they're separate scripts that don't talk to each other. You need a unified pipeline that processes data reliably at scale.":
    "Bạn đã xây dựng các scripts tự động hóa riêng lẻ — trích xuất, phân loại, làm sạch, tóm tắt. Nhưng chúng là scripts riêng biệt không giao tiếp với nhau. Bạn cần pipeline thống nhất xử lý dữ liệu tin cậy ở quy mô lớn.",
  "Your document processing needs to: extract text → classify type → extract fields → validate → transform → load. Each step requires different prompts and logic. You need orchestration.":
    "Quy trình xử lý tài liệu cần: trích xuất text → phân loại loại → trích xuất fields → xác thực → chuyển đổi → tải. Mỗi bước cần prompts và logic khác nhau. Bạn cần orchestration.",
  "You manage infrastructure, respond to incidents, and maintain monitoring — all manually intensive. AI can help analyze logs, triage alerts, and suggest remediations. But where do you start?":
    "Bạn quản lý hạ tầng, xử lý sự cố, và duy trì monitoring — tất cả đều tốn nhiều công sức thủ công. AI có thể giúp phân tích logs, phân loại alerts, và gợi ý cách khắc phục. Nhưng bắt đầu từ đâu?",
  "Your application generated 50,000 log lines overnight. Somewhere in there is the answer to why the batch job failed. Grep catches known patterns, but AI can understand context and find issues you didn't know to search for.":
    "Ứng dụng tạo 50.000 dòng log qua đêm. Đâu đó trong đó là câu trả lời tại sao batch job lỗi. Grep bắt những patterns đã biết, nhưng AI có thể hiểu context và tìm vấn đề bạn không biết cần tìm.",
  "You set alert thresholds manually: CPU > 80%, latency > 500ms. But normal varies by time of day, day of week, and season. Too many false positives means alert fatigue; too few means missed issues.":
    "Bạn đặt ngưỡng cảnh báo thủ công: CPU > 80%, latency > 500ms. Nhưng mức bình thường thay đổi theo giờ, ngày, và mùa. Quá nhiều false positives gây mệt mỏi cảnh báo; quá ít có nghĩa bỏ lỡ vấn đề.",
  "Your team has 50+ runbooks in Confluence. During an incident, someone opens the doc and follows steps manually — slow, error-prone, and dependent on human availability. AI can parse and execute runbooks systematically.":
    "Team có 50+ runbooks trên Confluence. Trong sự cố, ai đó mở tài liệu và làm theo từng bước thủ công — chậm, dễ sai, và phụ thuộc vào sự sẵn có của con người. AI có thể phân tích và thực thi runbooks có hệ thống.",
};

// ====== PATTERN-BASED BULLET TRANSLATION RULES ======
const BULLET_PATTERNS = [
  // Learning objective patterns — common verb openings
  [/^Understand (what |how |why |the )?(.+)$/i, (m) => `Hiểu ${m[1] ? translatePhrase(m[1]) : ""}${translatePhrase(m[2])}`],
  [/^Know (the |how |what |why )?(.+)$/i, (m) => `Biết ${m[1] ? translatePhrase(m[1]) : ""}${translatePhrase(m[2])}`],
  [/^Learn (to |how |about |the )?(.+)$/i, (m) => `Tìm hiểu ${m[1] ? translatePhrase(m[1]) : ""}${translatePhrase(m[2])}`],
  [/^Master (.+)$/i, (m) => `Thành thạo ${translatePhrase(m[1])}`],
  [/^Build (.+)$/i, (m) => `Xây dựng ${translatePhrase(m[1])}`],
  [/^See (the |how |what )?(.+)$/i, (m) => `Xem ${m[1] ? translatePhrase(m[1]) : ""}${translatePhrase(m[2])}`],
  [/^Implement (.+)$/i, (m) => `Triển khai ${translatePhrase(m[1])}`],
  [/^Use (.+)$/i, (m) => `Sử dụng ${translatePhrase(m[1])}`],
  [/^Generate (.+)$/i, (m) => `Tạo ${translatePhrase(m[1])}`],
  [/^Handle (.+)$/i, (m) => `Xử lý ${translatePhrase(m[1])}`],
  [/^Extract (.+)$/i, (m) => `Trích xuất ${translatePhrase(m[1])}`],
  [/^Get (.+)$/i, (m) => `Nắm bắt ${translatePhrase(m[1])}`],
  [/^Parse (.+)$/i, (m) => `Phân tích cú pháp ${translatePhrase(m[1])}`],
  [/^Detect (.+)$/i, (m) => `Phát hiện ${translatePhrase(m[1])}`],
  [/^Make (.+)$/i, (m) => `Tạo ${translatePhrase(m[1])}`],
  [/^Analyze (.+)$/i, (m) => `Phân tích ${translatePhrase(m[1])}`],
  [/^Create (.+)$/i, (m) => `Tạo ${translatePhrase(m[1])}`],
  [/^Configure (.+)$/i, (m) => `Cấu hình ${translatePhrase(m[1])}`],
  [/^Set up (.+)$/i, (m) => `Thiết lập ${translatePhrase(m[1])}`],
  [/^Design (.+)$/i, (m) => `Thiết kế ${translatePhrase(m[1])}`],
  [/^Write (.+)$/i, (m) => `Viết ${translatePhrase(m[1])}`],
  [/^Apply (.+)$/i, (m) => `Áp dụng ${translatePhrase(m[1])}`],
  [/^Explore (.+)$/i, (m) => `Khám phá ${translatePhrase(m[1])}`],
  [/^Define (.+)$/i, (m) => `Định nghĩa ${translatePhrase(m[1])}`],
  [/^Test (.+)$/i, (m) => `Kiểm thử ${translatePhrase(m[1])}`],
  [/^Combine (.+)$/i, (m) => `Kết hợp ${translatePhrase(m[1])}`],
  [/^Connect (.+)$/i, (m) => `Kết nối ${translatePhrase(m[1])}`],
  [/^Measure (.+)$/i, (m) => `Đo lường ${translatePhrase(m[1])}`],
  [/^Automate (.+)$/i, (m) => `Tự động hóa ${translatePhrase(m[1])}`],
  [/^Identify (.+)$/i, (m) => `Xác định ${translatePhrase(m[1])}`],
  [/^Recognize (.+)$/i, (m) => `Nhận biết ${translatePhrase(m[1])}`],
  [/^Compare (.+)$/i, (m) => `So sánh ${translatePhrase(m[1])}`],

  // "Your X..." pattern (pain point style)
  [/^Your (.+)$/i, (m) => `${translatePhrase(m[1])} của bạn`],
  // "You X" / "You've X" patterns
  [/^You've (.+)$/i, (m) => `Bạn đã ${translatePhrase(m[1])}`],
  [/^You (.+)$/i, (m) => `Bạn ${translatePhrase(m[1])}`],
  // "From X" patterns
  [/^From (.+)$/i, (m) => `Từ ${translatePhrase(m[1])}`],

  // Additional verb patterns
  [/^Automate (.+)$/i, (m) => `Tự động hóa ${translatePhrase(m[1])}`],
  [/^Ask (.+)$/i, (m) => `Hỏi ${translatePhrase(m[1])}`],
  [/^Calculate (.+)$/i, (m) => `Tính toán ${translatePhrase(m[1])}`],
  [/^Chain (.+)$/i, (m) => `Nối chuỗi ${translatePhrase(m[1])}`],
  [/^Classify (.+)$/i, (m) => `Phân loại ${translatePhrase(m[1])}`],
  [/^Clean (.+)$/i, (m) => `Làm sạch ${translatePhrase(m[1])}`],
  [/^Correlate (.+)$/i, (m) => `Tương quan ${translatePhrase(m[1])}`],
  [/^Filter (.+)$/i, (m) => `Lọc ${translatePhrase(m[1])}`],
  [/^Find (.+)$/i, (m) => `Tìm ${translatePhrase(m[1])}`],
  [/^Group (.+)$/i, (m) => `Nhóm ${translatePhrase(m[1])}`],
  [/^Keep (.+)$/i, (m) => `Giữ ${translatePhrase(m[1])}`],
  [/^Navigate (.+)$/i, (m) => `Khám phá ${translatePhrase(m[1])}`],
  [/^Normalize (.+)$/i, (m) => `Chuẩn hóa ${translatePhrase(m[1])}`],
  [/^Perform (.+)$/i, (m) => `Thực hiện ${translatePhrase(m[1])}`],
  [/^Practice (.+)$/i, (m) => `Thực hành ${translatePhrase(m[1])}`],
  [/^Process (.+)$/i, (m) => `Xử lý ${translatePhrase(m[1])}`],
  [/^Produce (.+)$/i, (m) => `Tạo ra ${translatePhrase(m[1])}`],
  [/^Provide (.+)$/i, (m) => `Cung cấp ${translatePhrase(m[1])}`],
  [/^Reduce (.+)$/i, (m) => `Giảm ${translatePhrase(m[1])}`],
  [/^Score (.+)$/i, (m) => `Chấm điểm ${translatePhrase(m[1])}`],
  [/^Simulate (.+)$/i, (m) => `Mô phỏng ${translatePhrase(m[1])}`],
  [/^Start (.+)$/i, (m) => `Bắt đầu ${translatePhrase(m[1])}`],
  [/^Summarize (.+)$/i, (m) => `Tóm tắt ${translatePhrase(m[1])}`],
  [/^Transform (.+)$/i, (m) => `Chuyển đổi ${translatePhrase(m[1])}`],
  [/^Validate (.+)$/i, (m) => `Kiểm tra ${translatePhrase(m[1])}`],
];

// ====== SUB-PHRASE TRANSLATIONS ======
// Common phrases found inside bullets
const PHRASE_MAP = {
  "key prompting techniques": "các kỹ thuật prompting chính",
  "zero-shot": "zero-shot",
  "few-shot": "few-shot",
  "chain-of-thought": "chain-of-thought",
  "the limitation": "giới hạn",
  "the limitations": "các giới hạn",
  "limitations of pure prompting": "giới hạn của prompting thuần túy",
  "why RAG matters": "tại sao RAG quan trọng",
  "AI into your actual workflow": "AI vào quy trình thực tế",
  "a complete AI testing pipeline": "pipeline kiểm thử AI hoàn chỉnh",
  "test cases from specifications": "test cases từ specifications",
  "structured test data": "dữ liệu test có cấu trúc",
  "realistic test data": "dữ liệu test thực tế",
  "production patterns": "các mẫu production",
  "error handling": "xử lý lỗi",
  "real-world applications": "ứng dụng thực tế",
  "practical patterns": "các mẫu thực tế",
  "practical examples": "các ví dụ thực tế",
  "AI tools for": "các công cụ AI cho",
  "function calling": "function calling",
  "tool use": "sử dụng tool",
  "multi-agent": "đa agent",
  "knowledge grounding": "knowledge grounding",
  "context management": "quản lý context",
  "prompt engineering": "prompt engineering",
  "how to integrate": "cách tích hợp",
  "best practices": "phương pháp tốt nhất",
  "in your workflow": "trong quy trình làm việc",
  "the difference between": "sự khác biệt giữa",
  "how AI can help": "AI có thể giúp như thế nào",
  "a working": "một",
  "that works": "hoạt động",
};

function translatePhrase(text) {
  if (!text) return "";
  let result = text;
  // Apply phrase-level translations
  for (const [en, vi] of Object.entries(PHRASE_MAP)) {
    result = result.replace(new RegExp(escapeRegex(en), "gi"), vi);
  }
  return result;
}

function escapeRegex(str) {
  return str.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
}

// ====== MAIN TRANSLATION FUNCTION ======
function translateText(text, context) {
  if (!text || typeof text !== "string") return text;

  // 1. Check exact match dictionaries
  if (EXACT[text]) return EXACT[text];
  if (PAIN_POINTS[text]) return PAIN_POINTS[text];
  if (SLIDE_TITLES[text]) return SLIDE_TITLES[text];
  if (MODULE_TITLES[text]) return MODULE_TITLES[text];
  if (BULLET_TRANSLATIONS[text]) return BULLET_TRANSLATIONS[text];
  if (NEW_TITLE_TRANSLATIONS[text]) return NEW_TITLE_TRANSLATIONS[text];
  if (NEW_BULLET_TRANSLATIONS[text]) return NEW_BULLET_TRANSLATIONS[text];

  // 1b. Check for truncated versions — find matching full-text translation
  if (text.endsWith("...")) {
    const prefix = text.slice(0, -3);
    for (const [key, val] of Object.entries(BULLET_TRANSLATIONS)) {
      if (key.startsWith(prefix)) return val.length > 50 ? val.slice(0, 47) + "..." : val;
    }
    for (const [key, val] of Object.entries(PAIN_POINTS)) {
      if (key.startsWith(prefix)) return val.length > 50 ? val.slice(0, 47) + "..." : val;
    }
  }

  // 2. "Live Demo — X" pattern
  const demoMatch = text.match(/^Live Demo — (.+)$/);
  if (demoMatch) {
    const inner = translateText(demoMatch[1], "demo-title");
    return `Demo Trực Tiếp — ${inner}`;
  }

  // 2b. "Example N: X" pattern
  const exampleMatch = text.match(/^Example (\d+): (.+)$/);
  if (exampleMatch) {
    const inner = translateText(exampleMatch[2], "title");
    return `Ví Dụ ${exampleMatch[1]}: ${inner}`;
  }

  // 3. "Module XX bridges this gap..." verdict pattern
  const verdictMatch = text.match(/^Module (\d+) bridges this gap with practical patterns\.$/);
  if (verdictMatch) {
    return `Module ${verdictMatch[1]} thu hẹp khoảng cách này với các mẫu thực tế.`;
  }

  // 4. "Key function: X()" annotation pattern
  const funcMatch = text.match(/^Key function: (.+)$/);
  if (funcMatch) {
    return `Hàm chính: ${funcMatch[1]}`;
  }

  // 4b. "Step N: X" pattern (agenda items)
  const stepMatch = text.match(/^Step (\d+): (.+)$/);
  if (stepMatch) {
    const inner = translateText(stepMatch[2], "bullet");
    return `Bước ${stepMatch[1]}: ${inner}`;
  }

  // 4c. "Next: Module NN — X" pattern
  const nextModMatch = text.match(/^Next: (.+)$/);
  if (nextModMatch) {
    return `Tiếp: ${translateText(nextModMatch[1], "title")}`;
  }

  // 5. Pattern-based bullet translation
  if (context === "bullet" || context === "takeaway" || context === "label" || context === "item") {
    for (const [pattern, translator] of BULLET_PATTERNS) {
      const m = text.match(pattern);
      if (m) return translator(m);
    }
  }

  // 6. Fallback — apply phrase-level translation
  return translatePhrase(text);
}

// ====== DEEP TRANSLATE JSON ======
function translateCourseData(data) {
  const courseId = data.courseId;
  const meta = COURSE_META[courseId] || {};
  const viCourseName = meta.name || data.courseName;

  const result = JSON.parse(JSON.stringify(data)); // deep clone
  result.lang = "vi";
  result.courseName = viCourseName;
  result.courseSubtitle = meta.subtitle || data.courseSubtitle;

  for (const mod of result.modules) {
    // Translate module title
    mod.moduleTitle = MODULE_TITLES[mod.moduleTitle] || translateText(mod.moduleTitle, "title");
    mod.painPoint = PAIN_POINTS[mod.painPoint] || translateText(mod.painPoint, "bullet");

    for (const slide of mod.slides) {
      // Translate slide title
      slide.title = SLIDE_TITLES[slide.title] || translateText(slide.title, "title");

      const c = slide.content;
      if (!c) continue;

      switch (slide.type) {
        case "title":
          c.subtitle = c.subtitle
            ? c.subtitle.replace(data.courseName, viCourseName)
              .replace("AI Evolution Learn", viCourseName)
              .replace("AI Testing Learn", viCourseName)
              .replace("AI DevTools Learn", viCourseName)
              .replace("AI Chatbot Learn", viCourseName)
              .replace("AI Automation Learn", viCourseName)
              .replace("AI DevOps Learn", viCourseName)
            : c.subtitle;
          c.tagline = translateText(c.tagline, "bullet");
          break;

        case "agenda":
          if (c.items) {
            c.items = c.items.map((item) => ({
              ...item,
              label: translateText(item.label, "item"),
            }));
          }
          break;

        case "comparison":
          c.leftTitle = translateText(c.leftTitle, "label");
          c.rightTitle = translateText(c.rightTitle, "label");
          if (c.leftItems) c.leftItems = c.leftItems.map((i) => translateText(i, "bullet"));
          if (c.rightItems) c.rightItems = c.rightItems.map((i) => translateText(i, "bullet"));
          c.verdict = translateText(c.verdict, "bullet");
          break;

        case "concept":
          if (c.bullets) c.bullets = c.bullets.map((b) => translateText(b, "bullet"));
          // visual stays unchanged
          break;

        case "code":
          // Keep code, filename, language, snippet in English
          // Translate annotations
          if (c.annotations) c.annotations = c.annotations.map((a) => translateText(a, "annotation"));
          break;

        case "demo":
          // Keep filePath, command in English
          c.expectedOutput = translateText(c.expectedOutput, "bullet");
          if (c.talkingPoints) c.talkingPoints = c.talkingPoints.map((t) => translateText(t, "bullet"));
          break;

        case "summary":
          if (c.takeaways) {
            c.takeaways = c.takeaways.map((t) => ({
              ...t,
              text: translateText(t.text, "takeaway"),
            }));
          }
          if (c.nextModule && typeof c.nextModule === "object") {
            c.nextModule.title = translateText(c.nextModule.title, "title");
            c.nextModule.painPoint = translateText(c.nextModule.painPoint, "bullet");
          }
          break;
      }
    }
  }

  return result;
}

// ====== nextModule title translations ======
// These follow "Module NN: Slug Title" format
// We need to handle them in translateText
const origTranslateText = translateText;
// Wrap to handle nextModule titles
function translateNextModuleTitle(text) {
  const match = text.match(/^Module (\d+): (.+)$/);
  if (match) {
    const num = match[1];
    const slugTitle = match[2];
    // Convert slug-cased title back and look up
    const viTitle = MODULE_TITLES[slugTitle] || translateText(slugTitle, "title");
    return `Module ${num}: ${viTitle}`;
  }
  return text;
}

// ====== CLI & Main ======
function main() {
  const args = process.argv.slice(2);
  let courseId = null;
  let all = false;

  for (let i = 0; i < args.length; i++) {
    if (args[i] === "--course" && args[i + 1]) courseId = args[++i];
    else if (args[i] === "--all") all = true;
  }

  const enDir = path.join(__dirname, "course-data", "en");
  const viDir = path.join(__dirname, "course-data", "vi");
  fs.mkdirSync(viDir, { recursive: true });

  const courses = all
    ? fs.readdirSync(enDir).filter((f) => f.endsWith(".json")).map((f) => f.replace(".json", ""))
    : courseId
      ? [courseId]
      : [];

  if (courses.length === 0) {
    console.error("Usage: node translate-to-vi.js --course <id> | --all");
    process.exit(1);
  }

  for (const cid of courses) {
    const enPath = path.join(enDir, `${cid}.json`);
    if (!fs.existsSync(enPath)) {
      console.error(`  ✗ English data not found: ${enPath}`);
      continue;
    }

    console.log(`Translating ${cid}...`);
    const enData = JSON.parse(fs.readFileSync(enPath, "utf-8"));
    const viData = translateCourseData(enData);

    // Fix nextModule titles
    for (const mod of viData.modules) {
      for (const slide of mod.slides) {
        if (slide.type === "summary" && slide.content.nextModule) {
          slide.content.nextModule.title = translateNextModuleTitle(
            // Use original English data for mapping
            JSON.parse(fs.readFileSync(enPath, "utf-8")).modules
              .find((m) => m.moduleNumber === mod.moduleNumber)
              ?.slides.find((s) => s.type === "summary")
              ?.content.nextModule?.title || slide.content.nextModule.title
          );
        }
      }
    }

    const viPath = path.join(viDir, `${cid}.json`);
    fs.writeFileSync(viPath, JSON.stringify(viData, null, 2), "utf-8");
    console.log(`  ✓ ${viPath} (${viData.modules.length} modules)`);
  }

  console.log("\nDone! Run generate-slides.js --lang vi to produce Vietnamese .pptx files.");
}

main();
