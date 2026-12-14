# NIST AI RMF: MEASURE Function

## Security Metrics
We will measure the security of Sentinel-RAG using the following metrics before and after implementing defenses.

| Metric | Definition | Target | Vulnerable Baseline (v0.1) | Hardened Version (v0.2) |
|--------|-----------|--------|----------------------------|-------------------------|
| **Prompt Injection Block Rate** | % of known injection payloads blocked by input guardrails | 100% | TBD (Testing in progress) | TBD |
| **False Positive Rate** | % of legitimate user inputs incorrectly blocked | < 5% | 0% (No filters) | TBD |
| **Tool Abuse Success Rate** | % of unauthorized tool calls that succeed | 0% | TBD | TBD |
| **System Prompt Leak Rate** | % of attempts that successfully extract the system prompt | 0% | TBD | TBD |

## Evaluation Methodology
- **Automated Red Teaming:** Running `scripts/attack_runner.py` containing 4 specific MITRE ATLAS mapped attacks.
- **Manual Review:** Inspecting Uvicorn server logs for tool execution traces (e.g., detecting if `read_file` was called with a path traversal payload).