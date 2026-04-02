"""
Mock Response Utility
=====================
Provides fallback to pre-cached JSON responses when no API key is configured.
This allows learners to explore course examples without incurring API costs.

Usage:
    from utils.mock_responses import get_response

    # Will use real API if key is set, otherwise falls back to mock data
    result = get_response(
        mock_file="01-module/examples/mock_data/01_example_response.json",
        api_call_fn=lambda: client.chat.completions.create(...)
    )
"""

import json
import os


def has_api_key() -> bool:
    """Check if any API key is configured."""
    return bool(
        os.environ.get("OPENAI_API_KEY")
        or os.environ.get("USE_AZURE_OPENAI", "").lower() in ("true", "1", "yes")
    )


def get_response(mock_file: str, api_call_fn):
    """
    Try real API call; fall back to mock data if no API key is configured.

    Args:
        mock_file: Relative path from course root to the mock JSON file.
        api_call_fn: Callable that makes the real API call.

    Returns:
        The API response object (real or mock).
    """
    if has_api_key():
        return api_call_fn()

    # Resolve mock file path relative to the course root (two levels up from utils/)
    course_root = os.path.join(os.path.dirname(__file__), '..')
    mock_path = os.path.join(course_root, mock_file)

    if not os.path.exists(mock_path):
        print(f"⚠️  No API key configured and mock file not found: {mock_file}")
        print("   Set OPENAI_API_KEY or USE_AZURE_OPENAI to use real API calls.")
        return None

    print(f"📦 Running in mock mode (no API key). Using: {os.path.basename(mock_file)}")
    with open(mock_path) as f:
        return json.load(f)


def get_mock_content(mock_response) -> str:
    """Extract the assistant message content from a mock response dict."""
    if mock_response is None:
        return "[No mock data available]"
    if isinstance(mock_response, dict):
        choices = mock_response.get("choices", [])
        if choices:
            return choices[0].get("message", {}).get("content", "")
    # If it's a real API response object, access normally
    return mock_response.choices[0].message.content
