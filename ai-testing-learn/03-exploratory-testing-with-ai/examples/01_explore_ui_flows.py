"""
Module 03 - Example 1: Explore UI Flows
========================================
Demonstrates using AI to suggest UI exploration paths for a web
application. Given an app structure (pages, buttons, forms, navigation),
AI generates a prioritized exploration plan with edge cases and unusual
flows that a novice tester might miss.

Pain Point Solved: "Exploratory testing depends on tester experience and intuition"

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
# STEP 1: Define the application structure to explore
# ============================================================

APP_STRUCTURE = {
    "name": "ShopEasy E-Commerce",
    "pages": [
        {
            "name": "Home",
            "path": "/",
            "elements": ["search bar", "product carousel", "category nav"],
        },
        {
            "name": "Product List",
            "path": "/products",
            "elements": ["filter sidebar", "sort dropdown", "product cards", "pagination"],
        },
        {
            "name": "Product Detail",
            "path": "/products/:id",
            "elements": ["image gallery", "add to cart button", "quantity selector", "reviews section"],
        },
        {
            "name": "Cart",
            "path": "/cart",
            "elements": ["item list", "quantity updater", "remove button", "coupon input", "checkout button"],
        },
        {
            "name": "Checkout",
            "path": "/checkout",
            "elements": ["shipping form", "payment form", "order summary", "place order button"],
        },
        {
            "name": "Login",
            "path": "/login",
            "elements": ["email input", "password input", "login button", "forgot password link"],
        },
        {
            "name": "Account",
            "path": "/account",
            "elements": ["order history", "profile settings", "change password", "logout button"],
        },
    ],
    "navigation": [
        "Home -> Product List -> Product Detail -> Cart -> Checkout",
        "Any page -> Login -> redirect back",
        "Any page -> Cart (via header icon)",
    ],
}


def format_app_structure(app: dict) -> str:
    """Format the app structure into a readable string for the prompt."""
    lines = [f"Application: {app['name']}\n"]
    lines.append("Pages:")
    for page in app["pages"]:
        lines.append(f"  - {page['name']} ({page['path']})")
        lines.append(f"    Elements: {', '.join(page['elements'])}")
    lines.append("\nNavigation Flows:")
    for flow in app["navigation"]:
        lines.append(f"  - {flow}")
    return "\n".join(lines)


# ============================================================
# STEP 2: Build the exploration prompt
# ============================================================

EXPLORATION_PROMPT = """You are a senior exploratory tester with 15 years of experience
finding bugs in web applications. Given the application structure below, generate a
prioritized exploration plan.

Organize your plan into:
1. **High Priority Flows** — security risks, data integrity, core checkout path
2. **Medium Priority Flows** — UX edge cases, session handling, form validation
3. **Lower Priority (Unusual Flows)** — concurrency, network errors, inventory edge cases

For each exploration item, provide:
- **ID**: EXP-XX
- **Description**: What to explore and how
- **Expected behavior**: What should happen
- **Risk**: What could go wrong

End with a summary table of counts per priority.

Application Structure:
{app_structure}
"""


def suggest_exploration_paths(app: dict) -> str:
    """Ask AI to suggest exploration paths for the given app structure."""
    app_text = format_app_structure(app)
    messages = [
        {
            "role": "user",
            "content": EXPLORATION_PROMPT.format(app_structure=app_text),
        },
    ]

    response = get_response(
        mock_file="03-exploratory-testing-with-ai/examples/mock_data/01_explore_ui_flows_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0.7,
            max_tokens=2000,
        ),
    )
    return get_mock_content(response)


# ============================================================
# STEP 3: Parse and summarize the exploration plan
# ============================================================

def summarize_plan(plan_text: str) -> dict:
    """Extract counts of exploration items by priority."""
    high = plan_text.lower().count("high priority")
    medium = plan_text.lower().count("medium priority")
    low = plan_text.lower().count("lower priority") + plan_text.lower().count("low priority")
    items = plan_text.count("EXP-")
    return {
        "total_items": items,
        "sections": {"High": high or 1, "Medium": medium or 1, "Low": low or 1},
    }


# ============================================================
# DEMO
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("🗺️  AI-GUIDED UI EXPLORATION PLANNER")
    print("=" * 60)

    print(f"\n📱 Application: {APP_STRUCTURE['name']}")
    print(f"   Pages: {len(APP_STRUCTURE['pages'])}")
    for page in APP_STRUCTURE["pages"]:
        print(f"   • {page['name']:20s} ({len(page['elements'])} elements)")

    print(f"\n🔗 Navigation Flows:")
    for flow in APP_STRUCTURE["navigation"]:
        print(f"   → {flow}")

    print("\n⏳ Asking AI for exploration suggestions...")
    plan = suggest_exploration_paths(APP_STRUCTURE)

    print("\n📋 AI-Generated Exploration Plan:")
    print("-" * 60)
    print(plan)

    print("\n" + "=" * 60)
    summary = summarize_plan(plan)
    print(f"📊 Plan Summary: {summary['total_items']} exploration items")
    for priority, count in summary["sections"].items():
        icon = {"High": "🔴", "Medium": "🟡", "Low": "🟢"}[priority]
        print(f"   {icon} {priority} priority: {count} section(s)")

    print("\n💡 Tip: Use this plan as a starting point. Add your own")
    print("   domain knowledge and adjust priorities based on recent changes.")
    print("=" * 60)
