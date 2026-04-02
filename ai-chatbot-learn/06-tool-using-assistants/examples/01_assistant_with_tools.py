"""
Module 06 - Example 1: Assistant with Tools
=============================================
Build a chatbot that can call a single external function
using the OpenAI function calling pattern.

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
# STEP 1: Define a tool (function) the assistant can call
# ============================================================

# Simulated order database
ORDERS_DB = {
    "ORD-123": {"status": "shipped", "tracking": "1Z999AA10", "eta": "Thursday"},
    "ORD-456": {"status": "processing", "tracking": None, "eta": "Next Monday"},
    "ORD-789": {"status": "delivered", "tracking": "1Z999AA20", "eta": "Delivered yesterday"},
}


def get_order_status(order_id: str) -> str:
    """Look up an order's status (simulated database call)."""
    order = ORDERS_DB.get(order_id)
    if not order:
        return json.dumps({"error": f"Order {order_id} not found"})
    return json.dumps(order)


# Tool definition for the API
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_order_status",
            "description": "Look up the status of a customer order by order ID",
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {
                        "type": "string",
                        "description": "The order ID, e.g. ORD-123",
                    },
                },
                "required": ["order_id"],
            },
        },
    },
]

# ============================================================
# STEP 2: Handle the function calling flow
# ============================================================

SYSTEM_PROMPT = """You are a helpful customer support assistant.
You can look up order status using the get_order_status tool.
Always be friendly and provide clear information."""


def assistant_with_tools(user_message: str) -> str:
    """Process a user message, calling tools if needed."""
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_message},
    ]

    # Step 1: Get AI response (may include tool call)
    response = get_response(
        mock_file="06-tool-using-assistants/examples/mock_data/01_tool_call_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model,
            messages=messages,
            tools=TOOLS,
            temperature=0.3,
            max_tokens=500,
        ),
    )

    # Check if mock or real response
    if isinstance(response, dict):
        # Mock response — simulate the tool call flow
        choices = response.get("choices", [])
        if choices and choices[0].get("message", {}).get("tool_calls"):
            tool_call = choices[0]["message"]["tool_calls"][0]
            args = json.loads(tool_call["function"]["arguments"])
            result = get_order_status(args["order_id"])
            return f"I found your order! {result}"
        return choices[0]["message"]["content"] if choices else "No response"

    # Real API response
    msg = response.choices[0].message
    if msg.tool_calls:
        tool_call = msg.tool_calls[0]
        args = json.loads(tool_call.function.arguments)
        result = get_order_status(args["order_id"])

        # Send tool result back to get natural language response
        messages.append(msg)
        messages.append({
            "role": "tool",
            "tool_call_id": tool_call.id,
            "content": result,
        })
        final = client.chat.completions.create(
            model=model, messages=messages, max_tokens=300
        )
        return final.choices[0].message.content

    return msg.content


# ============================================================
# Main Demo
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("Assistant with Tools Demo")
    print("=" * 60)

    queries = [
        "What's the status of order ORD-123?",
        "Can you check on my order ORD-456?",
        "Hello, how are you?",  # No tool needed
    ]

    for q in queries:
        print(f"\n👤 User: {q}")
        answer = assistant_with_tools(q)
        print(f"🤖 Bot:  {answer}")

    print("\n✅ Module 06 Example 1 complete!")
