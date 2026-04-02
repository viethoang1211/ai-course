"""
Module 04 - Example 2: Email Router
=====================================
Build an email auto-router that classifies and assigns emails
to the right department.

Pain Point Solved: "Manually categorizing and routing data doesn't scale"

Requirements:
    pip install openai

Mock Mode:
    Runs with pre-cached responses when no API key is configured.
"""

import sys
import os
import json

# Add project root to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from utils.llm_client import get_client, get_model
from utils.mock_responses import get_response, get_mock_content

client = get_client()
model = get_model()

# ============================================================
# STEP 1: Define routing rules
# ============================================================

DEPARTMENTS = {
    "billing": {"handler": "billing_team", "sla": "24h"},
    "technical_support": {"handler": "tech_team", "sla": "4h"},
    "sales": {"handler": "sales_team", "sla": "2h"},
    "hr": {"handler": "hr_team", "sla": "48h"},
    "general": {"handler": "reception", "sla": "48h"},
}

EMAILS = [
    {"from": "client@example.com", "subject": "Invoice discrepancy", "body": "The invoice #1234 shows $5,000 but our PO was for $4,500. Please correct."},
    {"from": "user@example.com", "subject": "Can't access dashboard", "body": "Getting 403 Forbidden when trying to access the analytics dashboard since this morning."},
    {"from": "prospect@bigco.com", "subject": "Enterprise pricing", "body": "We're interested in your Enterprise plan for 500+ users. Can we schedule a demo?"},
]

ROUTE_PROMPT = """Classify this email and determine routing.
Available departments: {departments}

Return JSON:
{{"department": "<dept>", "priority": "low|medium|high|urgent", "summary": "<one line>"}}

From: {sender}
Subject: {subject}
Body: {body}
"""

# ============================================================
# STEP 2: Route emails
# ============================================================


def route_email(email: dict) -> dict:
    """Classify an email and determine its routing."""
    messages = [
        {
            "role": "user",
            "content": ROUTE_PROMPT.format(
                departments=", ".join(DEPARTMENTS.keys()),
                sender=email["from"],
                subject=email["subject"],
                body=email["body"],
            ),
        },
    ]

    response = get_response(
        mock_file="04-classification-and-routing/examples/mock_data/02_email_router_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0.1,
            max_tokens=150,
            response_format={"type": "json_object"},
        ),
    )

    content = get_mock_content(response)
    try:
        routing = json.loads(content)
        dept = routing.get("department", "general")
        routing["handler"] = DEPARTMENTS.get(dept, DEPARTMENTS["general"])["handler"]
        routing["sla"] = DEPARTMENTS.get(dept, DEPARTMENTS["general"])["sla"]
        return routing
    except json.JSONDecodeError:
        return {"department": "general", "handler": "reception", "sla": "48h"}


# ============================================================
# Main Demo
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("Email Router Demo")
    print("=" * 60)

    for i, email in enumerate(EMAILS, 1):
        print(f"\n📧 Email #{i}: \"{email['subject']}\" from {email['from']}")
        routing = route_email(email)
        print(f"   → Department: {routing.get('department')}")
        print(f"   → Handler: {routing.get('handler')}")
        print(f"   → Priority: {routing.get('priority')}")
        print(f"   → SLA: {routing.get('sla')}")
        print(f"   → Summary: {routing.get('summary', '')}")

    print("\n✅ Module 04 Example 2 complete!")
