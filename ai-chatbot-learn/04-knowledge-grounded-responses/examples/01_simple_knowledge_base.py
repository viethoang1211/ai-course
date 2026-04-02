"""
Module 04 - Example 1: Simple Knowledge Base
===============================================
Build a FAQ chatbot grounded in a knowledge dictionary,
demonstrating how knowledge grounding prevents hallucination.

Pain Point Solved: "Chatbot hallucinates or gives outdated information"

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
# STEP 1: Define an in-memory knowledge base
# ============================================================

KNOWLEDGE_BASE = {
    "refund_policy": "Full refund within 14 days of purchase. Store credit within 30 days. No refunds after 30 days. Digital products are non-refundable once downloaded.",
    "pricing": "Starter plan: $9/month. Pro plan: $29/month. Enterprise: custom pricing, contact sales@example.com.",
    "support_hours": "Monday-Friday 9am-6pm EST. Weekend email support with 24h response time.",
    "shipping": "Free shipping on orders over $50. Standard: 5-7 business days. Express: 2-3 business days ($12.99).",
    "account_deletion": "Go to Settings > Account > Delete Account. Data is permanently removed after 30 days. Export your data first from Settings > Export.",
}

# ============================================================
# STEP 2: Find relevant knowledge for a question
# ============================================================


def find_relevant_knowledge(question: str) -> str:
    """Simple keyword matching to find relevant FAQ entries."""
    question_lower = question.lower()
    relevant = []
    keyword_map = {
        "refund_policy": ["refund", "return", "money back"],
        "pricing": ["price", "cost", "plan", "subscription", "how much"],
        "support_hours": ["support", "hours", "contact", "help", "reach"],
        "shipping": ["shipping", "delivery", "ship", "arrive"],
        "account_deletion": ["delete", "account", "remove", "cancel"],
    }
    for key, keywords in keyword_map.items():
        if any(kw in question_lower for kw in keywords):
            relevant.append(f"[{key}]: {KNOWLEDGE_BASE[key]}")

    return "\n".join(relevant) if relevant else ""


# ============================================================
# STEP 3: Generate grounded response
# ============================================================

GROUNDED_PROMPT = """You are a customer support assistant.
Answer the user's question using ONLY the knowledge base provided below.
If the answer is not in the knowledge base, say "I don't have that information in my knowledge base."
Always cite which section you're referencing.

Knowledge Base:
{knowledge}

User question: "{question}"
"""


def grounded_chat(question: str) -> str:
    """Answer a question using only the knowledge base."""
    knowledge = find_relevant_knowledge(question)

    if not knowledge:
        return "I don't have information about that in my knowledge base. Please contact support for help."

    messages = [
        {
            "role": "user",
            "content": GROUNDED_PROMPT.format(knowledge=knowledge, question=question),
        },
    ]

    response = get_response(
        mock_file="04-knowledge-grounded-responses/examples/mock_data/01_knowledge_base_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0.3,
            max_tokens=300,
        ),
    )
    return get_mock_content(response)


# ============================================================
# Main Demo
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("Knowledge-Grounded FAQ Chatbot")
    print("=" * 60)

    questions = [
        "What is your refund policy?",
        "How much does the Pro plan cost?",
        "When can I reach customer support?",
        "What's the best restaurant in Tokyo?",  # Not in KB
    ]

    for q in questions:
        print(f"\n👤 User: {q}")
        knowledge = find_relevant_knowledge(q)
        print(f"   📚 Knowledge found: {'Yes' if knowledge else 'No'}")
        answer = grounded_chat(q)
        print(f"🤖 Bot:  {answer}")

    print("\n✅ Module 04 Example 1 complete!")
    print("💡 Notice how the bot refuses to answer questions outside its knowledge base!")
