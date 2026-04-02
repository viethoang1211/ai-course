"""
Module 04 - Example 2: README Generator
========================================
Generate a project README from code analysis — detect entry points,
dependencies, and usage patterns.

Pain Point Solved: "Writing and maintaining docs is tedious and always outdated"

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
# STEP 1: Simulate project structure and code
# ============================================================

PROJECT_INFO = {
    "name": "taskflow",
    "structure": "taskflow/\n├── main.py\n├── models.py\n├── api.py\n├── db.py\n├── requirements.txt\n└── tests/",
    "main_py": "from api import app\nif __name__ == '__main__':\n    app.run(host='0.0.0.0', port=8080)",
    "requirements": "flask>=3.0\nsqlalchemy>=2.0\npydantic>=2.0",
    "api_py": "# Flask REST API with endpoints: GET /tasks, POST /tasks, PUT /tasks/<id>, DELETE /tasks/<id>",
}

README_PROMPT = """Generate a professional README.md for this project.

Project: {name}
Structure:
{structure}

Entry point (main.py):
{main_py}

Dependencies (requirements.txt):
{requirements}

API info:
{api_py}

Include: Project title, description, features, installation, usage, API endpoints, and tech stack."""


def generate_readme(project: dict) -> str:
    messages = [{"role": "user", "content": README_PROMPT.format(**project)}]
    response = get_response(
        mock_file="04-documentation-generation/examples/mock_data/02_readme_generator_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model, messages=messages, temperature=0.3, max_tokens=1500,
        ),
    )
    return get_mock_content(response)


if __name__ == "__main__":
    print("=" * 60)
    print("📄 AI README GENERATOR")
    print("=" * 60)
    print(f"\n📁 Project: {PROJECT_INFO['name']}")
    print(PROJECT_INFO["structure"])
    print("⏳ Generating README...")
    result = generate_readme(PROJECT_INFO)
    print("\n📋 Generated README:")
    print("-" * 60)
    print(result)
    print("=" * 60)
