"""
Module 05 - Example 2: PR Risk Analysis
========================================
Analyze a PR for potential risks — breaking changes, security
concerns, and areas requiring extra testing.

Pain Point Solved: "Large PRs are hard to review and understand"

Requirements:
    pip install openai

Mock Mode:
    Runs with pre-cached responses when no API key is configured.
"""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from utils.llm_client import get_client, get_model
from utils.mock_responses import get_response, get_mock_content

client = get_client()
model = get_model()

# ============================================================
# STEP 1: PR with potential risks
# ============================================================

PR_DIFF = """
--- a/src/auth/middleware.py
+++ b/src/auth/middleware.py
@@ -15,6 +15,8 @@ class AuthMiddleware:
+    # Skip auth for notification webhooks
+    SKIP_AUTH_PATHS = ["/webhooks/notify", "/webhooks/status"]
+
     def process_request(self, request):
+        if request.path in self.SKIP_AUTH_PATHS:
+            return None  # Skip authentication
         token = request.headers.get("Authorization")

--- a/src/api/notification_routes.py
+++ b/src/api/notification_routes.py
@@ -0,0 +1,25 @@
+@app.route("/webhooks/notify", methods=["POST"])
+def handle_webhook():
+    data = request.json
+    process_notification(data["user_id"], data["message"])
+    return {"status": "ok"}
"""

RISK_PROMPT = """Analyze this PR diff for risks. For each risk found:
- **Risk**: Description
- **Severity**: Critical/High/Medium/Low
- **Category**: Security/Breaking Change/Performance/Data Integrity
- **Recommendation**: What should be done

Diff:
{diff}"""


def analyze_pr_risk(diff: str) -> str:
    messages = [{"role": "user", "content": RISK_PROMPT.format(diff=diff)}]
    response = get_response(
        mock_file="05-pr-analysis/examples/mock_data/02_pr_risk_analysis_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model, messages=messages, temperature=0.2, max_tokens=1000,
        ),
    )
    return get_mock_content(response)


if __name__ == "__main__":
    print("=" * 60)
    print("⚠️ PR RISK ANALYSIS")
    print("=" * 60)
    print("\n📝 Diff to analyze:")
    print(PR_DIFF[:200] + "...")
    print("\n⏳ Analyzing risks...")
    result = analyze_pr_risk(PR_DIFF)
    print("\n📋 Risk Analysis:")
    print("-" * 60)
    print(result)
    print("=" * 60)
