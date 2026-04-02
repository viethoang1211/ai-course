"""
Module 03 - Example 1: Metric Anomaly Detection
================================================
Use AI to detect anomalies in time-series metrics — CPU, memory, latency —
without having to manually set thresholds for every metric.

Pain Point Solved: "Identifying unusual patterns in metrics requires manual threshold tuning"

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
# STEP 1: Simulate time-series metrics (5-minute intervals)
# ============================================================

METRICS_DATA = """
Timestamp            | CPU%  | Mem%  | Latency_p99 | Requests/s | Errors/s
---------------------|-------|-------|-------------|------------|--------
2026-03-28 09:00     | 35    | 62    | 45ms        | 1200       | 2
2026-03-28 09:05     | 38    | 63    | 48ms        | 1250       | 1
2026-03-28 09:10     | 36    | 62    | 46ms        | 1180       | 3
2026-03-28 09:15     | 40    | 64    | 50ms        | 1300       | 2
2026-03-28 09:20     | 37    | 63    | 47ms        | 1220       | 1
2026-03-28 09:25     | 42    | 65    | 52ms        | 1350       | 2
2026-03-28 09:30     | 78    | 64    | 48ms        | 1280       | 3
2026-03-28 09:35     | 82    | 66    | 55ms        | 1310       | 2
2026-03-28 09:40     | 45    | 63    | 49ms        | 1240       | 1
2026-03-28 09:45     | 38    | 64    | 46ms        | 1200       | 2
2026-03-28 09:50     | 36    | 63    | 310ms       | 1190       | 45
2026-03-28 09:55     | 95    | 89    | 2100ms      | 400        | 380
2026-03-28 10:00     | 97    | 92    | 4500ms      | 150        | 140
2026-03-28 10:05     | 60    | 78    | 800ms       | 900        | 50
2026-03-28 10:10     | 42    | 65    | 52ms        | 1150       | 3
2026-03-28 10:15     | 38    | 63    | 47ms        | 1200       | 2
"""

# ============================================================
# STEP 2: Ask AI to detect anomalies
# ============================================================

def detect_anomalies(metrics: str) -> str:
    """Use AI to identify anomalous data points without hard-coded thresholds."""
    messages = [
        {"role": "system", "content": (
            "You are a metrics analysis expert. Given time-series data, identify:\n"
            "1. ANOMALIES: Data points that deviate significantly from the baseline\n"
            "2. BASELINE: What 'normal' looks like for each metric\n"
            "3. SEVERITY: Rate each anomaly (critical/warning/info)\n"
            "4. CORRELATION: Which anomalies are related?\n"
            "5. LIKELY CAUSE: What could explain the anomalies?\n"
            "Do NOT use fixed thresholds — reason about what's normal for THIS data."
        )},
        {"role": "user", "content": f"Detect anomalies in these metrics:\n\n{metrics}"},
    ]

    response = get_response(
        mock_file="03-anomaly-detection/examples/mock_data/01_metric_anomaly_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model, messages=messages, temperature=0.2, max_tokens=800,
        ),
    )
    return get_mock_content(response)


# ============================================================
# DEMO
# ============================================================
if __name__ == "__main__":
    print("=" * 60)
    print("Module 03 · Example 1: Metric Anomaly Detection")
    print("=" * 60)

    print("\n📊 Time-Series Metrics:")
    print(METRICS_DATA)

    print("🔍 AI Anomaly Detection:")
    result = detect_anomalies(METRICS_DATA)
    print(result)

    print("\n✅ Module 03 Example 1 complete!")
