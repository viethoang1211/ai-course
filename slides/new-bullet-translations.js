// Additional Vietnamese translations for bullet strings
// Covers new bullets from build-course-data.js rewrite (filler slides, limitations, insights)

module.exports = {
    // === AI capability/limitation sentences ===
    "A full AI dev assistant is just a well-orchestrated pipeline":
        "Một trợ lý AI dev hoàn chỉnh chỉ là một pipeline được điều phối tốt",
    "A single LLM call has no memory of previous conversations":
        "Một lệnh gọi LLM đơn lẻ không có bộ nhớ về các cuộc hội thoại trước",
    "A/B testing prompts provides data-driven improvement":
        "A/B testing prompt cung cấp cải tiến dựa trên dữ liệu",
    "AI PR summaries save reviewers 30+ minutes on large PRs":
        "Tóm tắt PR bằng AI tiết kiệm 30+ phút cho reviewer trên các PR lớn",
    "AI analysis adds latency to the pipeline":
        "Phân tích bằng AI thêm độ trễ vào pipeline",
    "AI anomaly detection adapts to patterns without manual thresholds":
        "Phát hiện bất thường bằng AI thích ứng với các mẫu mà không cần ngưỡng thủ công",
    "AI augments DevOps — it doesn't replace operational expertise":
        "AI hỗ trợ DevOps — không thay thế kinh nghiệm vận hành",
    "AI can automate the mechanical parts of bug triage":
        "AI có thể tự động hóa các phần máy móc của quy trình phân loại bug",
    "AI can categorize test failures faster than manual triage":
        "AI có thể phân loại test failures nhanh hơn phân loại thủ công",
    "AI can describe logs but can't parse them at scale":
        "AI có thể mô tả log nhưng không thể phân tích chúng ở quy mô lớn",
    "AI can generate a first draft of test cases in seconds, not hours":
        "AI có thể tạo bản nháp đầu tiên của test cases trong vài giây, không phải hàng giờ",
    "AI can parse natural language runbooks into executable steps":
        "AI có thể phân tích runbook ngôn ngữ tự nhiên thành các bước thực thi được",
    "AI can produce incident summaries in seconds from scattered raw data":
        "AI có thể tạo tóm tắt sự cố trong vài giây từ dữ liệu thô rải rác",
    "AI can summarize thousands of log lines into key findings":
        "AI có thể tóm tắt hàng nghìn dòng log thành các phát hiện chính",
    "AI can't access the actual test code to verify assertions":
        "AI không thể truy cập mã test thực tế để xác minh assertions",
    "AI can't reproduce bugs — it can only analyze report text":
        "AI không thể tái tạo bugs — chỉ có thể phân tích văn bản báo cáo",
    "AI can't reproduce the bug or inspect runtime state":
        "AI không thể tái tạo bug hoặc kiểm tra trạng thái runtime",
    "AI can't run the tests itself to verify its hypothesis":
        "AI không thể tự chạy tests để xác minh giả thuyết của nó",
    "AI classification doesn't fix the underlying data quality":
        "Phân loại bằng AI không sửa được chất lượng dữ liệu gốc",
    "AI classification scales to thousands of items per minute":
        "Phân loại bằng AI mở rộng đến hàng nghìn mục mỗi phút",
    "AI classification turns a wall of alerts into a prioritized queue":
        "Phân loại bằng AI biến bức tường cảnh báo thành hàng đợi có ưu tiên",
    "AI code explanation dramatically reduces onboarding time":
        "Giải thích code bằng AI giảm đáng kể thời gian onboarding",
    "AI code review is a first pass, not a replacement for human review":
        "AI code review là lượt rà soát đầu, không thay thế review của con người",
    "AI debugging turns cryptic stack traces into actionable explanations":
        "AI debugging biến stack trace khó hiểu thành giải thích hành động được",
    "AI doesn't have access to your codebase to verify bug validity":
        "AI không có quyền truy cập codebase để xác minh tính hợp lệ của bug",
    "AI doesn't know runtime behavior, only static code":
        "AI không biết hành vi runtime, chỉ biết mã tĩnh",
    "AI doesn't know your deployment pipeline or rollback procedures":
        "AI không biết deployment pipeline hoặc quy trình rollback của bạn",
    "AI doesn't know your runtime environment or deployment context":
        "AI không biết môi trường runtime hoặc context triển khai của bạn",
    "AI doesn't know your system's actual architecture or constraints":
        "AI không biết kiến trúc thực tế hoặc ràng buộc của hệ thống",
    "AI doesn't know your team's documentation style guide":
        "AI không biết hướng dẫn style tài liệu của team bạn",
    "AI explains code structure but may miss business intent":
        "AI giải thích cấu trúc code nhưng có thể bỏ lỡ ý định kinh doanh",
    "AI extraction handles format variations that regex can't":
        "Trích xuất bằng AI xử lý các biến thể định dạng mà regex không thể",
    "AI handles the long tail of data quality issues that rules can't":
        "AI xử lý các vấn đề chất lượng dữ liệu dài hạn mà rules không thể",
    "AI infers intent from code, but can guess wrong on business purpose":
        "AI suy luận ý định từ code, nhưng có thể đoán sai mục đích kinh doanh",
    "AI may flag valid patterns as issues (false positives)":
        "AI có thể đánh dấu các mẫu hợp lệ là vấn đề (false positives)",
    "AI may hallucinate APIs, libraries, or patterns that don't exist":
        "AI có thể bịa ra APIs, libraries, hoặc patterns không tồn tại",
    "AI may hallucinate test scenarios that don't apply to your system":
        "AI có thể bịa ra kịch bản test không áp dụng cho hệ thống của bạn",
    "AI may misclassify environmental failures as code bugs":
        "AI có thể phân loại sai lỗi môi trường thành code bugs",
    "AI may miss regressions caused by configuration changes":
        "AI có thể bỏ sót regression do thay đổi cấu hình",
    "AI may miss subtle breaking changes in dynamic languages":
        "AI có thể bỏ sót breaking changes tinh vi trong ngôn ngữ động",
    "AI may suggest fixes that address symptoms, not root causes":
        "AI có thể gợi ý sửa lỗi chỉ xử lý triệu chứng, không phải nguyên nhân gốc",
    "AI may suggest over-engineering for simple code":
        "AI có thể gợi ý over-engineering cho code đơn giản",
    "AI ranks fixes by likelihood — try the top suggestion first":
        "AI xếp hạng sửa lỗi theo khả năng — thử gợi ý đầu tiên trước",
    "AI recommendations still require human judgment for high-risk actions":
        "Đề xuất của AI vẫn cần phán đoán con người cho hành động rủi ro cao",
    "AI returns free text — hard to use programmatically without parsing":
        "AI trả về text tự do — khó sử dụng lập trình nếu không parsing",
    "AI-as-judge can evaluate conversation quality at scale":
        "AI-as-judge có thể đánh giá chất lượng hội thoại ở quy mô lớn",
    "AI-generated docs are a first draft, not a finished product":
        "Tài liệu AI tạo ra là bản nháp đầu, không phải sản phẩm hoàn chỉnh",
    "Adding project context dramatically improves review quality":
        "Thêm ngữ cảnh dự án cải thiện đáng kể chất lượng review",
    "Alert correlation reduces dozens of alerts to a handful of incidents":
        "Tương quan cảnh báo giảm hàng chục cảnh báo xuống vài sự cố",

    // === Always... advice ===
    "Always cite sources so users can verify answers":
        "Luôn trích dẫn nguồn để người dùng có thể xác minh câu trả lời",
    "Always include dry-run mode and approval gates for safety":
        "Luôn bao gồm chế độ dry-run và cổng phê duyệt để đảm bảo an toàn",
    "Always request JSON output explicitly in your prompts":
        "Luôn yêu cầu đầu ra JSON rõ ràng trong prompt của bạn",
    "Always review AI-generated summaries for accuracy before sharing":
        "Luôn kiểm tra tóm tắt do AI tạo về độ chính xác trước khi chia sẻ",
    "Always review AI-generated tests — they're a starting point, not final":
        "Luôn kiểm tra tests do AI tạo — chúng là điểm khởi đầu, không phải kết quả cuối",
    "Always run tests after applying AI-suggested refactoring":
        "Luôn chạy tests sau khi áp dụng refactoring do AI gợi ý",
    "Always validate cleaned output against expected formats":
        "Luôn kiểm tra đầu ra đã làm sạch so với định dạng mong đợi",
    "Always validate extracted data before using it downstream":
        "Luôn kiểm tra dữ liệu trích xuất trước khi sử dụng ở bước tiếp theo",
    "Always validate tool inputs and handle errors gracefully":
        "Luôn kiểm tra đầu vào tool và xử lý lỗi uyển chuyển",
    "Always verify AI log analysis against the actual log data":
        "Luôn xác minh phân tích log của AI so với dữ liệu log thực tế",
    "An LLM API call is just an HTTP request — nothing magical":
        "Lệnh gọi LLM API chỉ là HTTP request — không có gì kỳ diệu",

    // === Verb-leading bullets (high-quality explicit translations) ===
    "Analyze PR risk: breaking changes, security, complexity":
        "Phân tích rủi ro PR: breaking changes, bảo mật, độ phức tạp",
    "Analyze code changes for potential test impact":
        "Phân tích thay đổi code về tác động test tiềm năng",
    "Analyze error messages and stack traces with AI":
        "Phân tích thông báo lỗi và stack trace bằng AI",
    "Analyze test failures and generate a summary":
        "Phân tích test failures và tạo bản tóm tắt",
    "Ask for explanations at the right level for your audience":
        "Yêu cầu giải thích ở mức phù hợp với đối tượng của bạn",
    "Auto-generate structured incident summaries from raw data":
        "Tự động tạo tóm tắt sự cố có cấu trúc từ dữ liệu thô",
    "Automate a real-world data processing task":
        "Tự động hóa tác vụ xử lý dữ liệu thực tế",
    "Build a FAQ chatbot grounded in a knowledge dictionary":
        "Xây dựng chatbot FAQ dựa trên từ điển kiến thức",
    "Build a basic chatbot with a single system prompt":
        "Xây dựng chatbot cơ bản với một system prompt",
    "Build a chatbot that can call a single external function":
        "Xây dựng chatbot có thể gọi một hàm bên ngoài",
    "Build a chatbot that remembers previous messages":
        "Xây dựng chatbot nhớ các tin nhắn trước đó",
    "Build a chatbot with clean, layered architecture":
        "Xây dựng chatbot với kiến trúc sạch, phân tầng",
    "Build a complete ETL pipeline with AI transformation":
        "Xây dựng pipeline ETL hoàn chỉnh với phép biến đổi AI",
    "Build a full AI dev assistant combining all capabilities":
        "Xây dựng trợ lý AI dev đầy đủ kết hợp tất cả khả năng",
    "Build a multi-stage pipeline: classify → diagnose → recommend":
        "Xây dựng pipeline đa giai đoạn: phân loại → chẩn đoán → đề xuất",
    "Build a multi-step conversation that fills required slots":
        "Xây dựng hội thoại đa bước điền các slot bắt buộc",
    "Build a multi-turn SRE assistant that maintains debugging context":
        "Xây dựng trợ lý SRE multi-turn duy trì context debugging",
    "Build a pipeline with validation between stages":
        "Xây dựng pipeline với kiểm tra giữa các giai đoạn",
    "Build a simple ops assistant for common questions":
        "Xây dựng trợ lý vận hành đơn giản cho câu hỏi thông dụng",
    "Build an AI-powered alert triage pipeline":
        "Xây dựng pipeline phân loại cảnh báo bằng AI",
    "Build an assistant that chooses between multiple tools":
        "Xây dựng trợ lý tự chọn giữa nhiều công cụ",
    "Build an email auto-router with AI classification":
        "Xây dựng bộ định tuyến email tự động với phân loại AI",
    "Build an end-to-end AI testing pipeline":
        "Xây dựng pipeline kiểm thử AI end-to-end",
    "Build causal chains from symptoms to root causes":
        "Xây dựng chuỗi nhân quả từ triệu chứng đến nguyên nhân gốc",
    "Build timelines from heterogeneous sources (alerts, logs, chat)":
        "Xây dựng dòng thời gian từ nhiều nguồn khác nhau (alerts, logs, chat)",
    "Build type-safe extraction with parsing":
        "Xây dựng trích xuất an toàn kiểu với parsing",
    "Build unified timelines from multiple sources with TTD/TTM metrics":
        "Xây dựng dòng thời gian thống nhất từ nhiều nguồn với metrics TTD/TTM",
    "Build/infrastructure regressions may not be visible in code diffs":
        "Regression build/hạ tầng có thể không hiển thị trong code diffs",

    // === B-C general sentences ===
    "Batch cleaning is more cost-effective than per-record cleaning":
        "Làm sạch hàng loạt hiệu quả chi phí hơn làm sạch từng bản ghi",
    "Batch processing amortizes API costs and handles failures gracefully":
        "Xử lý hàng loạt phân bổ chi phí API và xử lý lỗi uyển chuyển",
    "Business impact of changes requires domain knowledge":
        "Tác động kinh doanh của thay đổi đòi hỏi kiến thức chuyên ngành",
    "Calculate key incident metrics (TTD, TTM)":
        "Tính toán các metrics sự cố chính (TTD, TTM)",
    "Can't detect when metrics drift outside normal ranges":
        "Không thể phát hiện khi metrics trôi ra ngoài phạm vi bình thường",
    "Can't extract specific data (dates, names, amounts) from messages":
        "Không thể trích xuất dữ liệu cụ thể (ngày, tên, số tiền) từ tin nhắn",
    "Can't handle multi-page documents well in a single call":
        "Không thể xử lý tốt tài liệu nhiều trang trong một lệnh gọi",
    "Chain AI calls by using one step's output as the next step's input":
        "Nối chuỗi lệnh gọi AI bằng cách dùng đầu ra bước này làm đầu vào bước sau",
    "Chain AI-powered ops tools into an end-to-end pipeline":
        "Nối chuỗi công cụ vận hành AI thành pipeline end-to-end",
    "Chain classify → diagnose → recommend into an end-to-end pipeline":
        "Nối chuỗi phân loại → chẩn đoán → đề xuất thành pipeline end-to-end",
    "Chain code review + refactoring + docs into a pipeline":
        "Nối chuỗi code review + refactoring + docs thành pipeline",
    "Chain multiple AI calls into a pipeline":
        "Nối chuỗi nhiều lệnh gọi AI thành pipeline",
    "Chatbot can still be manipulated with adversarial prompts":
        "Chatbot vẫn có thể bị thao túng bằng adversarial prompts",
    "Classification accuracy depends on clear component definitions":
        "Độ chính xác phân loại phụ thuộc vào định nghĩa component rõ ràng",
    "Classification and routing need their own patterns":
        "Phân loại và định tuyến cần có patterns riêng",
    "Classification works best with well-defined categories":
        "Phân loại hoạt động tốt nhất với danh mục được định nghĩa rõ",
    "Classified data often has quality issues (typos, inconsistent formats)":
        "Dữ liệu đã phân loại thường có vấn đề chất lượng (lỗi chính tả, định dạng không nhất quán)",
    "Classify alerts by priority, category, and ownership":
        "Phân loại cảnh báo theo mức ưu tiên, danh mục, và người phụ trách",
    "Classify bug reports by severity and component":
        "Phân loại báo cáo lỗi theo mức nghiêm trọng và component",
    "Classify documents into predefined categories":
        "Phân loại tài liệu vào các danh mục được định nghĩa trước",
    "Classify user messages into intents with confidence scores":
        "Phân loại tin nhắn người dùng thành intents với điểm tin cậy",
    "Clean data still needs to be summarized for decision-making":
        "Dữ liệu sạch vẫn cần được tóm tắt để ra quyết định",
    "Clean messy data fields using AI":
        "Làm sạch các trường dữ liệu lộn xộn bằng AI",
    "Code change risk scoring helps prioritize investigation":
        "Chấm điểm rủi ro thay đổi code giúp ưu tiên điều tra",
    "Combine all course skills into a unified operations workflow":
        "Kết hợp tất cả kỹ năng khóa học thành quy trình vận hành thống nhất",
    "Combine all modules into a production-ready assistant":
        "Kết hợp tất cả modules thành trợ lý sẵn sàng cho production",
    "Combine all previous techniques into a unified, reliable system":
        "Kết hợp tất cả kỹ thuật trước thành hệ thống thống nhất, đáng tin cậy",
    "Combine classification and correlation for effective on-call triage":
        "Kết hợp phân loại và tương quan để phân loại on-call hiệu quả",
    "Combine statistical baselines with AI reasoning for best results":
        "Kết hợp baseline thống kê với suy luận AI để có kết quả tốt nhất",
    "Combine techniques from all modules for a complete solution":
        "Kết hợp kỹ thuật từ tất cả modules để có giải pháp hoàn chỉnh",
    "Compare how different system prompts create different chatbot personalities":
        "So sánh cách các system prompt khác nhau tạo tính cách chatbot khác nhau",
    "Compare two prompt variants systematically":
        "So sánh hai biến thể prompt một cách có hệ thống",
    "Complex algorithms may get oversimplified explanations":
        "Thuật toán phức tạp có thể nhận giải thích quá đơn giản",
    "Complex business logic review still needs human judgment":
        "Review logic kinh doanh phức tạp vẫn cần phán đoán con người",
    "Complex infrastructure issues may need human investigation":
        "Vấn đề hạ tầng phức tạp có thể cần con người điều tra",
    "Complex refactorings need human oversight for correctness":
        "Refactoring phức tạp cần giám sát con người để đảm bảo đúng",
    "Complex regressions spanning multiple commits are harder to diagnose":
        "Regression phức tạp trải rộng nhiều commits khó chẩn đoán hơn",
    "Complex state machines or side effects can confuse explanations":
        "State machines hoặc side effects phức tạp có thể gây nhầm lẫn giải thích",
    "Confidence scores help decide when to ask for clarification":
        "Điểm tin cậy giúp quyết định khi nào cần hỏi làm rõ",
    "Context matters: the same metric value can be normal or anomalous":
        "Context quan trọng: cùng giá trị metric có thể bình thường hoặc bất thường",
    "Conversations are isolated from real systems":
        "Hội thoại bị cô lập khỏi hệ thống thực",
    "Correlate related alerts into unified incidents":
        "Tương quan các cảnh báo liên quan thành sự cố thống nhất",
    "Create a conversational SRE assistant with session memory":
        "Tạo trợ lý SRE hội thoại với bộ nhớ phiên",
    "Current skills build directly into next module":
        "Kỹ năng hiện tại xây dựng trực tiếp vào module tiếp theo",

    // === D-E sentences ===
    "Defense in depth: validate input, constrain topics, filter output":
        "Phòng thủ nhiều lớp: kiểm tra đầu vào, giới hạn chủ đề, lọc đầu ra",
    "Define tools as JSON schemas — the LLM decides when to call them":
        "Định nghĩa tools bằng JSON schema — LLM quyết định khi nào gọi chúng",
    "Detect anomalies in time-series metrics":
        "Phát hiện bất thường trong metrics chuỗi thời gian",
    "Detect code smells in sample code":
        "Phát hiện code smell trong mã mẫu",
    "Detect duplicate bug reports using AI":
        "Phát hiện báo cáo lỗi trùng lặp bằng AI",
    "Detect flaky tests from historical results":
        "Phát hiện flaky tests từ kết quả lịch sử",
    "Detect recurring error patterns in logs":
        "Phát hiện các mẫu lỗi lặp lại trong logs",
    "Detecting anomalies is only half the battle":
        "Phát hiện bất thường chỉ là nửa trận chiến",
    "Docstring generation works best when function signatures are clear":
        "Tạo docstring hoạt động tốt nhất khi chữ ký hàm rõ ràng",
    "Doesn't classify or prioritize — treats all alerts equally":
        "Không phân loại hoặc ưu tiên — xử lý mọi cảnh báo như nhau",
    "Domain-specific business rules still need human review":
        "Quy tắc kinh doanh chuyên ngành vẫn cần review của con người",
    "Duplicate detection saves significant QA time":
        "Phát hiện trùng lặp tiết kiệm đáng kể thời gian QA",
    "During an actual incident, you need fast summaries, not analysis":
        "Trong sự cố thực tế, bạn cần tóm tắt nhanh, không phải phân tích",
    "Each stage should have clear inputs, outputs, and error handling":
        "Mỗi giai đoạn cần có đầu vào, đầu ra, và xử lý lỗi rõ ràng",
    "Each stage's output feeds the next stage's input":
        "Đầu ra của mỗi giai đoạn cung cấp đầu vào cho giai đoạn tiếp theo",
    "Error handling and graceful degradation are essential":
        "Xử lý lỗi và graceful degradation là thiết yếu",
    "Evaluation prototype works but isn't production-ready":
        "Prototype đánh giá hoạt động nhưng chưa sẵn sàng cho production",
    "Evaluation should be continuous, not one-time":
        "Đánh giá nên liên tục, không phải một lần",
    "Explanations of obfuscated or minified code may be unreliable":
        "Giải thích code bị obfuscate hoặc minify có thể không đáng tin cậy",
    "Extract key fields from unstructured text":
        "Trích xuất các trường chính từ văn bản phi cấu trúc",
    "Extract structured entities from natural language":
        "Trích xuất thực thể có cấu trúc từ ngôn ngữ tự nhiên",

    // === F-G sentences ===
    "False positives at any stage cascade through the pipeline":
        "False positives ở bất kỳ giai đoạn nào lan truyền qua pipeline",
    "Filter chatbot output for safety and topic relevance":
        "Lọc đầu ra chatbot để đảm bảo an toàn và đúng chủ đề",
    "Find the root cause of a regression from git history":
        "Tìm nguyên nhân gốc của regression từ git history",
    "Find unusual patterns in log data":
        "Tìm các mẫu bất thường trong dữ liệu log",
    "Flaky test detection saves hours of false-alarm investigation":
        "Phát hiện flaky test tiết kiệm hàng giờ điều tra nhầm",
    "For very long documents, chunk and summarize iteratively":
        "Với tài liệu rất dài, chia nhỏ và tóm tắt theo từng phần",
    "Function calling lets chatbots take real actions, not just talk":
        "Function calling cho phép chatbot thực hiện hành động thực, không chỉ nói",
    "Generate a README from code analysis":
        "Tạo README từ phân tích mã nguồn",
    "Generate a changelog from git commit messages":
        "Tạo changelog từ các git commit message",
    "Generate a full test suite from a spec document":
        "Tạo bộ test hoàn chỉnh từ tài liệu spec",
    "Generate context-aware troubleshooting guides with copy-pasteable commands":
        "Tạo hướng dẫn khắc phục sự cố dựa trên context với lệnh copy-paste được",
    "Generate docstrings for undocumented functions":
        "Tạo docstring cho các hàm chưa có tài liệu",
    "Generate step-by-step troubleshooting guides with commands":
        "Tạo hướng dẫn khắc phục sự cố từng bước với các lệnh",
    "Generate structured incident summaries from alerts, logs, and chat":
        "Tạo tóm tắt sự cố có cấu trúc từ alerts, logs và chat",
    "Generate test cases from a feature description":
        "Tạo test cases từ mô tả tính năng",
    "Generated docs may describe \"what\" but miss \"why\"":
        "Tài liệu do AI tạo có thể mô tả \"cái gì\" nhưng thiếu \"tại sao\"",
    "Generated test cases may overlap or contradict each other":
        "Test cases do AI tạo có thể chồng chéo hoặc mâu thuẫn nhau",
    "Get plain-language explanations of complex code":
        "Nhận giải thích bằng ngôn ngữ đơn giản cho code phức tạp",
    "Get ranked fix suggestions for bugs":
        "Nhận gợi ý sửa lỗi được xếp hạng cho bugs",
    "Get refactoring suggestions with before/after":
        "Nhận gợi ý refactoring với so sánh trước/sau",
    "Get reliable JSON output from AI":
        "Nhận đầu ra JSON đáng tin cậy từ AI",
    "Get structured code review feedback from AI":
        "Nhận phản hồi code review có cấu trúc từ AI",
    "Group related alerts into incidents to reduce noise":
        "Nhóm cảnh báo liên quan thành sự cố để giảm nhiễu",
    "Guardrails are essential for any production chatbot":
        "Rào chắn là thiết yếu cho mọi chatbot production",

    // === H-K sentences ===
    "Hallucination risk when answering domain-specific questions":
        "Rủi ro hallucination khi trả lời câu hỏi chuyên ngành",
    "Handle long conversations with summarization":
        "Xử lý hội thoại dài bằng tóm tắt",
    "Handle parsing failures gracefully with retries or defaults":
        "Xử lý lỗi parsing uyển chuyển với retry hoặc defaults",
    "Hard to know if the chatbot is actually good without metrics":
        "Khó biết chatbot thực sự tốt hay không nếu không có metrics",
    "Historical analysis requires storing previous results":
        "Phân tích lịch sử yêu cầu lưu trữ kết quả trước đó",
    "Ignoring cost and latency implications":
        "Bỏ qua ảnh hưởng về chi phí và độ trễ",
    "Implement a basic RAG chatbot with document retrieval":
        "Triển khai chatbot RAG cơ bản với truy xuất tài liệu",
    "Improve reviews with project-specific context":
        "Cải thiện review với ngữ cảnh cụ thể dự án",
    "Inconsistent output format across different inputs":
        "Định dạng đầu ra không nhất quán qua các đầu vào khác nhau",
    "Individual AI tools become powerful when composed into a pipeline":
        "Các công cụ AI riêng lẻ trở nên mạnh mẽ khi kết hợp thành pipeline",
    "Individual automation scripts don't compose into a unified system":
        "Các script tự động hóa riêng lẻ không kết hợp thành hệ thống thống nhất",
    "Individual workflows don't compose into a reliable automated system":
        "Các quy trình riêng lẻ không kết hợp thành hệ thống tự động đáng tin cậy",
    "Integration testing across stages requires careful mock design":
        "Kiểm thử tích hợp giữa các giai đoạn cần thiết kế mock cẩn thận",
    "Keep a chatbot focused on its designated topic":
        "Giữ chatbot tập trung vào chủ đề được chỉ định",
    "Knowledge grounding is essential to prevent hallucination":
        "Knowledge grounding là thiết yếu để ngăn hallucination",

    // === L-M sentences ===
    "Log analysis finds known problems but misses subtle anomalies":
        "Phân tích log tìm vấn đề đã biết nhưng bỏ sót bất thường tinh vi",
    "Logging enables debugging and quality improvement":
        "Logging cho phép debugging và cải thiện chất lượng",
    "Long conversations need window management to stay within token limits":
        "Hội thoại dài cần quản lý window để nằm trong giới hạn token",
    "Long conversations will eventually exceed the context window":
        "Hội thoại dài cuối cùng sẽ vượt quá context window",
    "Make your first AI call for DevOps tasks":
        "Thực hiện lệnh gọi AI đầu tiên cho tác vụ DevOps",
    "Make your first AI call for automation":
        "Thực hiện lệnh gọi AI đầu tiên cho tự động hóa",
    "Make your first LLM API call in a QA context":
        "Thực hiện lệnh gọi LLM API đầu tiên trong ngữ cảnh QA",
    "Make your first LLM API call in a developer context":
        "Thực hiện lệnh gọi LLM API đầu tiên trong ngữ cảnh lập trình",
    "Missing logging, error handling, and monitoring for production use":
        "Thiếu logging, xử lý lỗi và monitoring cho sử dụng production",
    "Mock mode lets you explore examples without an API key":
        "Chế độ mock cho phép khám phá ví dụ mà không cần API key",

    // === N sentences ===
    "Navigate an unfamiliar codebase with AI guidance":
        "Khám phá codebase không quen thuộc với sự hướng dẫn của AI",
    "Need a full AI ops pipeline":
        "Cần pipeline AI ops hoàn chỉnh",
    "Need alert triage and correlation to manage alert volume":
        "Cần phân loại và tương quan cảnh báo để quản lý khối lượng cảnh báo",
    "Need automated runbook execution":
        "Cần thực thi runbook tự động",
    "Need chaining and orchestration patterns":
        "Cần các mẫu nối chuỗi và điều phối",
    "Need incident-specific summarization":
        "Cần tóm tắt dành riêng cho sự cố",
    "Need production pipeline patterns":
        "Cần các mẫu pipeline production",
    "Need specialized log analysis techniques":
        "Cần kỹ thuật phân tích log chuyên biệt",
    "Need statistical anomaly detection":
        "Cần phát hiện bất thường bằng thống kê",
    "Need summarization and reporting patterns for bulk data":
        "Cần các mẫu tóm tắt và báo cáo cho dữ liệu lớn",
    "Need to clean and normalize data before downstream processing":
        "Cần làm sạch và chuẩn hóa dữ liệu trước khi xử lý tiếp",
    "Need troubleshooting guidance and root cause analysis":
        "Cần hướng dẫn khắc phục sự cố và phân tích nguyên nhân gốc",
    "No access to your test suite to verify suggestions":
        "Không có quyền truy cập bộ test để xác minh gợi ý",
    "No connection to your test management system yet":
        "Chưa có kết nối đến hệ thống quản lý test",
    "No end-to-end pipeline from detection to remediation":
        "Không có pipeline end-to-end từ phát hiện đến khắc phục",
    "No error recovery, monitoring, or retry logic":
        "Không có khôi phục lỗi, monitoring, hoặc logic retry",
    "No guardrails against harmful or off-topic responses":
        "Không có rào chắn chống phản hồi có hại hoặc lạc đề",
    "No schema validation — extracted data may have wrong types":
        "Không có xác thực schema — dữ liệu trích xuất có thể sai kiểu",
    "No structured architecture for scaling the chatbot":
        "Không có kiến trúc có cấu trúc để mở rộng chatbot",
    "No structured output guarantee — AI returns free text":
        "Không có đảm bảo output có cấu trúc — AI trả về text tự do",
    "No structured understanding of what the user wants":
        "Không hiểu có cấu trúc những gì người dùng muốn",
    "No systematic way to compare prompt variations":
        "Không có cách có hệ thống để so sánh các biến thể prompt",
    "No way to distinguish what the user actually wants (intent)":
        "Không có cách phân biệt người dùng thực sự muốn gì (intent)",
    "No way to ground responses in your actual data or documentation":
        "Không có cách neo phản hồi vào dữ liệu hoặc tài liệu thực tế",
    "No way to integrate with external tools or APIs":
        "Không có cách tích hợp với tools hoặc APIs bên ngoài",
    "No way to route different types of data to different handlers":
        "Không có cách định tuyến các loại dữ liệu khác nhau đến handlers khác nhau",
    "Normalize inconsistent address formats":
        "Chuẩn hóa định dạng địa chỉ không nhất quán",
    "Not handling edge cases and error states":
        "Không xử lý edge cases và trạng thái lỗi",

    // === O-P sentences ===
    "Over-engineering the first iteration":
        "Over-engineering lần lặp đầu tiên",
    "Parse and execute runbook steps with AI":
        "Phân tích và thực thi các bước runbook bằng AI",
    "Parse and summarize application logs":
        "Phân tích và tóm tắt log ứng dụng",
    "Parse invoices from different vendors":
        "Phân tích hóa đơn từ các nhà cung cấp khác nhau",
    "Pattern detection reveals recurring issues humans might miss":
        "Phát hiện mẫu tiết lộ các vấn đề lặp lại mà con người có thể bỏ sót",
    "Perform AI-assisted root cause analysis from diagnostic data":
        "Thực hiện phân tích nguyên nhân gốc hỗ trợ AI từ dữ liệu chẩn đoán",
    "Perform root cause analysis from diagnostic output":
        "Thực hiện phân tích nguyên nhân gốc từ kết quả chẩn đoán",
    "Pipeline is only as good as each individual AI step":
        "Pipeline chỉ tốt bằng mỗi bước AI riêng lẻ",
    "Pipelines beat mega-prompts for complex, multi-step AI workflows":
        "Pipeline hiệu quả hơn mega-prompts cho quy trình AI phức tạp, đa bước",
    "Practice these patterns before moving on":
        "Thực hành các mẫu này trước khi tiếp tục",
    "Process multiple items with error handling and reporting":
        "Xử lý nhiều mục với cơ chế xử lý lỗi và báo cáo",
    "Processing individual records doesn't help with aggregation":
        "Xử lý từng bản ghi riêng lẻ không giúp ích cho tổng hợp",
    "Produce blameless, factual post-incident documentation":
        "Tạo tài liệu post-incident khách quan, dựa trên sự kiện",
    "Produce ranked fix options (immediate, short-term, long-term)":
        "Tạo các tùy chọn sửa lỗi được xếp hạng (ngay lập tức, ngắn hạn, dài hạn)",
    "Production chatbots need layered architecture, not monolithic scripts":
        "Chatbot production cần kiến trúc phân tầng, không phải script nguyên khối",
    "Production pipelines need logging, error handling, and retry logic":
        "Pipeline production cần logging, xử lý lỗi và logic retry",
    "Provide clear category definitions and examples for best accuracy":
        "Cung cấp định nghĩa danh mục rõ ràng và ví dụ để đạt độ chính xác tốt nhất",
    "Provide clear field descriptions for better extraction accuracy":
        "Cung cấp mô tả trường rõ ràng để trích xuất chính xác hơn",

    // === Q-R sentences ===
    "Quality is subjective and inconsistent":
        "Chất lượng mang tính chủ quan và không nhất quán",
    "RAG (Retrieve → Augment → Generate) scales to larger document sets":
        "RAG (Truy Xuất → Tăng Cường → Tạo) mở rộng cho tập tài liệu lớn hơn",
    "Race conditions and timing bugs are hard to diagnose from code alone":
        "Race conditions và timing bugs khó chẩn đoán chỉ từ code",
    "Real CI/CD integration requires additional tooling (webhooks, APIs)":
        "Tích hợp CI/CD thực tế cần công cụ bổ sung (webhooks, APIs)",
    "Reduce alert noise by grouping symptom alerts under root causes":
        "Giảm nhiễu cảnh báo bằng cách nhóm triệu chứng theo nguyên nhân gốc",
    "Refactoring suggestions don't account for runtime behavior":
        "Gợi ý refactoring không tính đến hành vi runtime",
    "Responses can be inconsistent — same prompt, different answers":
        "Phản hồi có thể không nhất quán — cùng prompt, câu trả lời khác nhau",
    "Risk analysis highlights the 3 files that matter in a 47-file PR":
        "Phân tích rủi ro nêu bật 3 file quan trọng trong PR 47 file",
    "Risk scores are heuristic, not deterministic":
        "Điểm rủi ro mang tính heuristic, không xác định",

    // === S sentences ===
    "Score chatbot conversations using AI-as-judge":
        "Chấm điểm hội thoại chatbot sử dụng AI-as-judge",
    "Simple text extraction breaks on complex document formats":
        "Trích xuất text đơn giản gặp lỗi với định dạng tài liệu phức tạp",
    "Simulate continuous AI-assisted testing integration":
        "Mô phỏng tích hợp kiểm thử liên tục có AI hỗ trợ",
    "Single AI calls can't handle complex multi-step processes":
        "Lệnh gọi AI đơn lẻ không thể xử lý quy trình đa bước phức tạp",
    "Single-query analysis doesn't catch patterns across thousands of lines":
        "Phân tích một truy vấn không bắt được mẫu qua hàng nghìn dòng",
    "Skipping input validation before processing":
        "Bỏ qua xác thực đầu vào trước khi xử lý",
    "Slot filling creates natural multi-step conversations":
        "Điền slot tạo hội thoại đa bước tự nhiên",
    "Start simple: in-prompt FAQ works well for small knowledge bases":
        "Bắt đầu đơn giản: FAQ trong prompt hoạt động tốt cho cơ sở kiến thức nhỏ",
    "Start with read-only tasks (analysis, summarization) before automation":
        "Bắt đầu với tác vụ chỉ đọc (phân tích, tóm tắt) trước khi tự động hóa",
    "Start with the highest-impact, lowest-risk suggestions":
        "Bắt đầu với gợi ý có tác động cao nhất, rủi ro thấp nhất",
    "Structured prompts produce more actionable feedback":
        "Prompt có cấu trúc tạo phản hồi dễ hành động hơn",
    "Structured prompts produce more consistent, usable output":
        "Prompt có cấu trúc tạo đầu ra nhất quán, dùng được hơn",
    "Structured templates produce more consistent reports":
        "Template có cấu trúc tạo báo cáo nhất quán hơn",
    "Summarize a large PR diff into a concise overview":
        "Tóm tắt diff PR lớn thành tổng quan ngắn gọn",
    "Summarize long documents into key points":
        "Tóm tắt tài liệu dài thành các điểm chính",
    "Summarizes one incident at a time but can't handle a flood of alerts":
        "Tóm tắt một sự cố mỗi lần nhưng không xử lý được lũ cảnh báo",
    "System prompts are the primary way to control chatbot behavior":
        "System prompt là cách chính để kiểm soát hành vi chatbot",

    // === T-U sentences ===
    "Tells you what's broken, not how to fix it":
        "Cho bạn biết cái gì hỏng, không phải cách sửa",
    "Temperature affects creativity vs. consistency of responses":
        "Temperature ảnh hưởng đến sự sáng tạo vs. nhất quán của phản hồi",
    "Test guardrails with adversarial inputs before deploying":
        "Kiểm thử rào chắn với đầu vào adversarial trước khi triển khai",
    "The AI doesn't know your specific codebase or test history":
        "AI không biết codebase cụ thể hoặc lịch sử test của bạn",
    "The `openai` Python package makes integration straightforward":
        "Package Python `openai` giúp tích hợp đơn giản",
    "The basic pattern: input data + task prompt → AI → output":
        "Mẫu cơ bản: dữ liệu đầu vào + task prompt → AI → đầu ra",
    "The chatbot responds to everything — can't distinguish intent":
        "Chatbot phản hồi mọi thứ — không thể phân biệt intent",
    "Total latency is the sum of all stages (no free parallelism yet)":
        "Tổng độ trễ là tổng tất cả giai đoạn (chưa có parallelism miễn phí)",
    "Troubleshooting steps need a human to copy-paste and execute each one":
        "Các bước khắc phục sự cố cần con người copy-paste và thực thi từng bước",
    "Use AI as a development assistant for code and architecture advice":
        "Sử dụng AI như trợ lý lập trình cho tư vấn code và kiến trúc",
    "Use AI as a test oracle to evaluate system behavior against a spec":
        "Sử dụng AI như test oracle để đánh giá hành vi hệ thống so với spec",
    "Use AI as an interactive testing assistant":
        "Sử dụng AI như trợ lý kiểm thử tương tác",
    "Use AI for the tedious checks, humans for the judgment calls":
        "Dùng AI cho kiểm tra nhàm chán, con người cho phán đoán",
    "Use AI to suggest UI exploration paths, edge cases, and unusual flows":
        "Dùng AI gợi ý đường khám phá UI, edge cases và luồng bất thường",
    "Use response_format={\"type\": \"json_object\"} for reliable JSON":
        "Dùng response_format={\"type\": \"json_object\"} để có JSON đáng tin cậy",
    "Users can jailbreak the personality and instructions":
        "Người dùng có thể jailbreak tính cách và hướng dẫn",
    "Validate AI output against a defined schema":
        "Kiểm tra đầu ra AI so với schema đã định nghĩa",
    "Validate between steps to catch errors early":
        "Kiểm tra giữa các bước để bắt lỗi sớm",
    "Validate output against schemas before using it":
        "Kiểm tra đầu ra so với schema trước khi sử dụng",
    "Validate user input and detect prompt injection":
        "Xác thực đầu vào người dùng và phát hiện prompt injection",

    // === W-Y sentences ===
    "When input data is varied or unstructured":
        "Khi dữ liệu đầu vào đa dạng hoặc phi cấu trúc",
    "When manual processes are too slow or error-prone":
        "Khi quy trình thủ công quá chậm hoặc dễ sai",
    "When you need consistent, repeatable results":
        "Khi bạn cần kết quả nhất quán, có thể lặp lại",
    "You can build a working chatbot in under 30 lines of Python":
        "Bạn có thể xây dựng chatbot hoạt động trong dưới 30 dòng Python",

    // === New pain point paragraphs (ai-devops-learn modules 04-08) ===
    "One pod OOMs in `user-service` and suddenly you have 10 alerts: the pod crash, downstream timeouts, frontend 503s, circuit breakers opening, SLO burn rate critical. Your PagerDuty is on fire. Which alert is the root cause? Which are just symptoms? On-call spends 10 minutes per alert just figuring out what matters. AI can classify and correlate in seconds.":
        "Một pod OOMs trong `user-service` và đột nhiên bạn có 10 cảnh báo: pod crash, downstream timeouts, frontend 503s, circuit breakers mở, SLO burn rate critical. PagerDuty đang cháy. Cảnh báo nào là nguyên nhân gốc? Cảnh báo nào chỉ là triệu chứng? On-call mất 10 phút mỗi cảnh báo chỉ để tìm ra cái gì quan trọng. AI có thể phân loại và tương quan trong vài giây.",
    "Your alert management told you the `catalog-service` has pods in CrashLoopBackOff — classified as P1, assigned to app-team. Now what? The junior on-call engineer stares at the terminal. They know the symptom but not the next command to run. A senior SRE would know to check logs, describe the pod, inspect events, and correlate with recent deploys. AI can act as that senior SRE — generating a step-by-step troubleshooting guide instantly.":
        "Quản lý cảnh báo cho biết `catalog-service` có pods trong CrashLoopBackOff — phân loại P1, giao cho app-team. Giờ làm gì? Kỹ sư on-call junior nhìn chằm chằm vào terminal. Họ biết triệu chứng nhưng không biết lệnh tiếp theo. Senior SRE sẽ biết kiểm tra logs, describe pod, inspect events, và liên hệ với deploys gần đây. AI có thể đóng vai Senior SRE đó — tạo hướng dẫn khắc phục sự cố từng bước ngay lập tức.",
    "Your anomaly detection flagged a spike in error rates at 09:52 UTC. Now you're in the middle of a live incident — alerts are firing, logs are scrolling, Slack is buzzing. After you fix it, your manager asks: \"Can you write up the incident summary for the post-mortem?\" You spend 30 minutes reconstructing what happened, in what order, from three different tools. AI can do this in seconds.":
        "Phát hiện bất thường đánh dấu một đợt tăng tỷ lệ lỗi lúc 09:52 UTC. Giờ bạn đang giữa sự cố trực tiếp — alerts đang bắn, logs đang cuộn, Slack đang rung. Sau khi sửa, quản lý hỏi: \"Bạn có thể viết tóm tắt sự cố cho post-mortem không?\" Bạn mất 30 phút tái dựng chuyện gì đã xảy ra, theo thứ tự gì, từ ba công cụ khác nhau. AI có thể làm điều này trong vài giây.",
    "You have AI that classifies alerts (Module 05), generates troubleshooting guides (Module 06), and executes runbooks (Module 07). But they're separate scripts — someone still has to copy output from one tool and paste it into the next. During a live incident, that glue work costs precious minutes. You need a pipeline that flows from alert to resolution automatically.":
        "Bạn có AI phân loại cảnh báo (Module 05), tạo hướng dẫn khắc phục (Module 06), và thực thi runbooks (Module 07). Nhưng chúng là scripts riêng biệt — ai đó vẫn phải copy đầu ra từ công cụ này và paste vào công cụ khác. Trong sự cố trực tiếp, công việc kết nối đó tốn những phút quý giá. Bạn cần pipeline tự động chạy từ cảnh báo đến giải quyết.",
};
