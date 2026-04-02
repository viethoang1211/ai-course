"""
Module 06 - Example 2: Multi-Tool Assistant
=============================================
Build an assistant that chooses between multiple tools based
on the user's intent.

Pain Point Solved: "Chatbot can only talk — can't take actions"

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
# STEP 1: Define multiple tools
# ============================================================

# Simulated databases
ORDERS = {"ORD-100": {"status": "shipped", "eta": "Friday"}}
PRODUCTS = {
    "laptop": {"name": "ProBook 15", "price": 999, "in_stock": True},
    "mouse": {"name": "ErgoMouse Pro", "price": 49, "in_stock": True},
    "keyboard": {"name": "MechBoard K1", "price": 129, "in_stock": False},
}


def check_order(order_id: str) -> str:
    order = ORDERS.get(order_id, {"error": "Order not found"})
    return json.dumps(order)


def search_products(query: str) -> str:
    results = []
    for key, prod in PRODUCTS.items():
        if query.lower() in key or query.lower() in prod["name"].lower():
            results.append(prod)
    return json.dumps(results if results else [{"message": "No products found"}])


def create_support_ticket(subject: str, description: str) -> str:
    ticket_id = "TKT-" + str(hash(subject))[-4:]
    return json.dumps({"ticket_id": ticket_id, "subject": subject, "status": "created"})


TOOL_FUNCTIONS = {
    "check_order": check_order,
    "search_products": search_products,
    "create_support_ticket": create_support_ticket,
}

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "check_order",
            "description": "Check the status of a customer order",
            "parameters": {
                "type": "object",
                "properties": {"order_id": {"type": "string", "description": "Order ID"}},
                "required": ["order_id"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "search_products",
            "description": "Search for products in the catalog",
            "parameters": {
                "type": "object",
                "properties": {"query": {"type": "string", "description": "Search query"}},
                "required": ["query"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "create_support_ticket",
            "description": "Create a support ticket for a customer issue",
            "parameters": {
                "type": "object",
                "properties": {
                    "subject": {"type": "string", "description": "Ticket subject"},
                    "description": {"type": "string", "description": "Issue description"},
                },
                "required": ["subject", "description"],
            },
        },
    },
]

# ============================================================
# STEP 2: Multi-tool assistant
# ============================================================

SYSTEM_PROMPT = """You are a helpful shopping assistant with access to:
- Order tracking (check_order)
- Product search (search_products)
- Support ticket creation (create_support_ticket)
Choose the appropriate tool based on the customer's needs."""


def multi_tool_chat(user_message: str) -> str:
    """Process a message, automatically selecting the right tool."""
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_message},
    ]

    response = get_response(
        mock_file="06-tool-using-assistants/examples/mock_data/02_multi_tool_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model,
            messages=messages,
            tools=TOOLS,
            temperature=0.3,
            max_tokens=500,
        ),
    )

    if isinstance(response, dict):
        choices = response.get("choices", [])
        if choices and choices[0].get("message", {}).get("tool_calls"):
            tool_call = choices[0]["message"]["tool_calls"][0]
            fn_name = tool_call["function"]["name"]
            args = json.loads(tool_call["function"]["arguments"])
            fn = TOOL_FUNCTIONS.get(fn_name)
            if fn:
                result = fn(**args)
                return f"[Called {fn_name}] → {result}"
        return choices[0]["message"]["content"] if choices else "No response"

    msg = response.choices[0].message
    if msg.tool_calls:
        tool_call = msg.tool_calls[0]
        fn_name = tool_call.function.name
        args = json.loads(tool_call.function.arguments)
        fn = TOOL_FUNCTIONS.get(fn_name)
        result = fn(**args) if fn else '{"error": "Unknown tool"}'
        return f"[Called {fn_name}] → {result}"

    return msg.content


# ============================================================
# Main Demo
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("Multi-Tool Assistant Demo")
    print("=" * 60)

    queries = [
        "Where is my order ORD-100?",
        "Do you have any keyboards in stock?",
        "My laptop screen is flickering, I need help",
    ]

    for q in queries:
        print(f"\n👤 User: {q}")
        answer = multi_tool_chat(q)
        print(f"🤖 Bot:  {answer}")

    print("\n✅ Module 06 Example 2 complete!")
    print("💡 The assistant automatically chose the right tool for each query!")
