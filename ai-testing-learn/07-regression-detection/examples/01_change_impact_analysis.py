"""
Module 07 - Example 1: Change Impact Analysis
==============================================
Demonstrates using AI to analyze code changes (diffs) and predict
which tests might be affected, helping prioritize regression testing.

Pain Point Solved: "Finding what broke and why requires deep investigation"

Requirements:
    pip install openai

Mock Mode:
    Runs with pre-cached responses when no API key is configured.
"""

import sys
import os

# Add project root to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from utils.llm_client import get_client, get_model
from utils.mock_responses import get_response, get_mock_content

client = get_client()
model = get_model()

# ============================================================
# STEP 1: Simulate code changes (git diff)
# ============================================================

CODE_CHANGES = [
    {
        "commit": "a1b2c3d",
        "author": "alice",
        "message": "Fix pagination offset calculation",
        "files_changed": ["src/services/search_service.py"],
        "diff": """
--- a/src/services/search_service.py
+++ b/src/services/search_service.py
@@ -45,7 +45,7 @@ def get_results(query, page, per_page):
-    offset = page * per_page
+    offset = (page - 1) * per_page
     results = db.execute(
         "SELECT * FROM products WHERE name LIKE ? LIMIT ? OFFSET ?",
         (f"%{query}%", per_page, offset)
""",
    },
    {
        "commit": "e4f5g6h",
        "author": "bob",
        "message": "Update payment gateway timeout from 10s to 30s",
        "files_changed": ["src/config/payment.py"],
        "diff": """
--- a/src/config/payment.py
+++ b/src/config/payment.py
@@ -12,7 +12,7 @@ PAYMENT_CONFIG = {
     "gateway_url": os.environ.get("PAYMENT_GATEWAY_URL"),
-    "timeout": 10,
+    "timeout": 30,
     "retries": 3,
""",
    },
    {
        "commit": "i7j8k9l",
        "author": "carol",
        "message": "Refactor user authentication to use JWT tokens",
        "files_changed": [
            "src/auth/authenticator.py",
            "src/auth/token_manager.py",
            "src/middleware/auth_middleware.py",
        ],
        "diff": """
--- a/src/auth/authenticator.py
+++ b/src/auth/authenticator.py
@@ -1,15 +1,25 @@ class Authenticator:
-    def verify_session(self, session_id):
-        return self.session_store.get(session_id)
+    def verify_token(self, token):
+        try:
+            payload = jwt.decode(token, self.secret, algorithms=["HS256"])
+            return payload
+        except jwt.ExpiredSignatureError:
+            return None
+        except jwt.InvalidTokenError:
+            return None

--- a/src/middleware/auth_middleware.py
+++ b/src/middleware/auth_middleware.py
@@ -8,8 +8,8 @@ class AuthMiddleware:
     def process_request(self, request):
-        session_id = request.cookies.get("session_id")
-        user = self.auth.verify_session(session_id)
+        token = request.headers.get("Authorization", "").replace("Bearer ", "")
+        user = self.auth.verify_token(token)
""",
    },
]

# ============================================================
# STEP 2: Ask AI to analyze impact
# ============================================================

IMPACT_PROMPT = """You are a QA engineer analyzing code changes to determine testing impact.
For each commit, assess:

1. **Risk Level**: Low / Medium / High / Critical
2. **Affected Areas**: Which features/modules are impacted
3. **Tests to Run**: Which test suites should be executed
4. **Regression Risk**: What could break

Changes:
{changes}

Provide a structured impact assessment for each commit, then an overall
recommendation for the QA team."""


def analyze_change_impact(changes: list) -> str:
    """Analyze code changes and predict test impact."""
    changes_text = "\n\n".join(
        f"Commit: {c['commit']} by {c['author']}\n"
        f"Message: {c['message']}\n"
        f"Files: {', '.join(c['files_changed'])}\n"
        f"Diff:\n{c['diff']}"
        for c in changes
    )

    messages = [
        {"role": "user", "content": IMPACT_PROMPT.format(changes=changes_text)},
    ]

    response = get_response(
        mock_file="07-regression-detection/examples/mock_data/01_change_impact_analysis_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0.3,
            max_tokens=1500,
        ),
    )
    return get_mock_content(response)


# ============================================================
# DEMO
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("🔍 CHANGE IMPACT ANALYSIS")
    print("=" * 60)

    print(f"\n📝 Analyzing {len(CODE_CHANGES)} commits:")
    for c in CODE_CHANGES:
        files = len(c["files_changed"])
        print(f"  [{c['commit']}] {c['message']} ({files} file{'s' * (files > 1)})")

    print("\n⏳ Analyzing impact with AI...")
    analysis = analyze_change_impact(CODE_CHANGES)

    print("\n📋 Impact Analysis:")
    print("-" * 60)
    print(analysis)

    print("\n" + "=" * 60)
    print("💡 Key Insight: AI identifies the auth refactor as highest risk")
    print("   because it touches authentication middleware — potentially")
    print("   affecting every authenticated endpoint in the system.")
    print("=" * 60)
