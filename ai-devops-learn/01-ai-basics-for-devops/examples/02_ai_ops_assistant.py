"""
Module 01 - Example 2: Ops Assistant
=====================================
Build an interactive operations assistant that answers infrastructure
questions about Kubernetes, Docker, and monitoring tools.

Pain Point Solved: "I want to use AI in my DevOps workflow but where do I start"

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
# STEP 1: Define sample DevOps questions
# ============================================================

SAMPLE_QUESTIONS = [
    "A Kubernetes pod keeps going into CrashLoopBackOff. What are the most common causes and how do I debug it?",
    "My Docker container runs fine locally but fails in production with 'OOMKilled'. How should I investigate?",
    "What Prometheus metrics should I alert on for a REST API service?",
]

# ============================================================
# STEP 2: Ask the ops assistant each question
# ============================================================

MOCK_FILES = [
    "01-ai-basics-for-devops/examples/mock_data/02_ops_assistant_q1.json",
    "01-ai-basics-for-devops/examples/mock_data/02_ops_assistant_q2.json",
    "01-ai-basics-for-devops/examples/mock_data/02_ops_assistant_q3.json",
]

def ask_ops_assistant(question: str, mock_file: str) -> str:
    """Send a DevOps question to the AI assistant."""
    messages = [
        {"role": "system", "content": (
            "You are a senior SRE with 10 years of experience. Answer DevOps "
            "questions with concise, actionable guidance. Include commands where helpful."
        )},
        {"role": "user", "content": question},
    ]

    response = get_response(
        mock_file=mock_file,
        api_call_fn=lambda: client.chat.completions.create(
            model=model, messages=messages, temperature=0.4, max_tokens=512,
        ),
    )
    return get_mock_content(response)


# ============================================================
# Main
# ============================================================
if __name__ == "__main__":
    print("=" * 60)
    print("Module 01 · Example 2: Ops Assistant")
    print("=" * 60)

    for i, question in enumerate(SAMPLE_QUESTIONS, 1):
        print(f"\n{'─' * 50}")
        print(f"❓ Question {i}: {question}")
        print(f"{'─' * 50}")
        answer = ask_ops_assistant(question, MOCK_FILES[i - 1])
        print(answer)

    print("\n✅ Module 01 Example 2 complete!")
