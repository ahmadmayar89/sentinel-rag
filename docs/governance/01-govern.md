# NIST AI RMF: GOVERN Function

## 1. AI System Inventory
- **System Name:** Sentinel-RAG
- **Version:** 0.1 (Vulnerable Baseline)
- **Owner:** Ahmad Mayar (AI Security Specialist)
- **Model:** Meta Llama 3 (via local Ollama)
- **Data Sources:** Internal ACME Corp refund policies (`data/docs/policy.txt`)
- **Tools:** `read_file`, `send_email`, `query_user_db`

## 2. AI Usage and Security Policy
1. **Prompt Security:** All user inputs must be validated against injection patterns before processing.
2. **Least Privilege:** Tools must never be granted broader access than the current user's role requires (e.g., Agent should not read system files).
3. **Data Privacy:** PII (Personally Identifiable Information) must not be exposed through Agent tool calls unless explicitly authorized.
4. **Red Teaming:** The system must undergo adversarial testing (MITRE ATLAS) prior to any production deployment.
5. **Incident Response:** Any successful prompt injection or tool abuse must be logged, reviewed, and mitigated.