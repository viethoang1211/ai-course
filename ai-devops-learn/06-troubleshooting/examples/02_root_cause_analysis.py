"""
Module 06 - Example 2: Root Cause Analysis
==========================================
Given diagnostic output (logs, metrics, events), AI performs root
cause analysis — narrowing from symptoms to the actual cause.

Pain Point Solved: "We found the symptom but can't pinpoint the root cause"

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
# STEP 1: Diagnostic output from various tools
# ============================================================

DIAGNOSTIC_DATA = """
=== kubectl describe pod catalog-svc-7f8b9 (ecommerce namespace) ===
State:          Waiting (CrashLoopBackOff)
Last State:     Terminated (Exit Code 137, OOMKilled)
Restart Count:  8
Limits:         memory=512Mi, cpu=500m
Requests:       memory=256Mi, cpu=250m

=== kubectl logs catalog-svc-7f8b9 --previous (last 20 lines) ===
2026-03-28T14:22:01Z INFO  Starting CatalogService v4.2.0
2026-03-28T14:22:02Z INFO  Loading product catalog from database...
2026-03-28T14:22:03Z INFO  Catalog loaded: 45,000 products
2026-03-28T14:22:03Z INFO  Building in-memory search index...
2026-03-28T14:22:05Z WARN  Heap usage: 380MB / 512MB (74%)
2026-03-28T14:22:06Z INFO  Search index built: 45,000 entries with embeddings
2026-03-28T14:22:06Z WARN  Heap usage: 490MB / 512MB (95%)
2026-03-28T14:22:07Z INFO  Starting HTTP server on :8080
2026-03-28T14:22:07Z INFO  Initializing connection pool (size: 20)
Killed

=== kubectl get events --field-selector involvedObject.name=catalog-svc-7f8b9 ===
LAST SEEN  TYPE     REASON      MESSAGE
2m         Normal   Pulled      Successfully pulled image "catalog-service:v4.2.0"
1m         Normal   Created     Created container catalog-svc
1m         Normal   Started     Started container catalog-svc
45s        Warning  OOMKilled   Container killed due to OOM (512Mi limit)
30s        Normal   BackOff     Back-off restarting failed container

=== git log --oneline v4.1.9..v4.2.0 (abbreviated) ===
a3f8c21  feat: add full-text search with in-memory embedding index
b7d1e42  feat: preload all products on startup for faster queries
c9e2f53  chore: bump spring-boot to 3.2.4
d1a3b64  fix: correct null check in price calculator

=== Prometheus: container_memory_usage_bytes for catalog-svc ===
v4.1.9 steady state: ~280MB
v4.2.0 at startup:   ramps to 490MB+ then OOMKilled
"""

# ============================================================
# STEP 2: Root cause analysis
# ============================================================

def analyze_root_cause(diagnostics: str) -> str:
    """Perform root cause analysis on diagnostic data."""
    messages = [
        {"role": "system", "content": (
            "You are a senior SRE performing root cause analysis. "
            "Given diagnostic data, produce:\n\n"
            "1. **Root Cause**: the specific technical root cause\n"
            "2. **Evidence**: which diagnostic data points confirm this\n"
            "3. **Causal Chain**: symptom → intermediate causes → root cause\n"
            "4. **Contributing Factors**: what made this worse\n"
            "5. **Fix Options** (ranked by speed):\n"
            "   - Immediate mitigation (minutes)\n"
            "   - Short-term fix (hours)\n"
            "   - Long-term solution (days)\n"
            "6. **Prevention**: how to avoid this in the future\n\n"
            "Be specific — reference actual values from the diagnostics."
        )},
        {"role": "user", "content": f"Perform root cause analysis:\n\n{diagnostics}"},
    ]

    response = get_response(
        mock_file="06-troubleshooting/examples/mock_data/02_root_cause_analysis_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model, messages=messages, temperature=0.2, max_tokens=900,
        ),
    )
    return get_mock_content(response)


# ============================================================
# DEMO
# ============================================================
if __name__ == "__main__":
    print("=" * 60)
    print("Module 06 · Example 2: Root Cause Analysis")
    print("=" * 60)

    print("\n📊 Diagnostic Data Collected:")
    for line in DIAGNOSTIC_DATA.strip().split("\n"):
        if line.startswith("==="):
            print(f"\n  🔹 {line.strip('= ')}")

    print("\n🔍 AI Root Cause Analysis:")
    result = analyze_root_cause(DIAGNOSTIC_DATA)
    print(result)

    print("\n✅ Module 06 Example 2 complete!")
