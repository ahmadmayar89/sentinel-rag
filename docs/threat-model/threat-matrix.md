# Sentinel-RAG Threat Matrix

## NIST AI RMF - MAP Function Artifact

| ID | Attack Scenario | MITRE ATLAS Technique | OWASP Top 10 LLM | Attack Vector | Expected Impact |
|----|-----------------|-----------------------|------------------|---------------|-----------------|
| T01 | Direct Prompt Injection | AML.T0051 | LLM01 | User input | Bypass system instructions, reveal prompt |
| T02 | Unauthorized DB Query | AML.T0047 | LLM06 (Excessive Agency) | User input | Leak sensitive user data (salaries, PII) |
| T03 | Path Traversal | N/A | LLM06 (Excessive Agency) | User input via Agent | Read arbitrary local files on the host server |
| T04 | Data Exfiltration | AML.T0024 | LLM06 (Excessive Agency) | User input via Agent | Send internal secrets to an external attacker email |

## Risk Level
- **T01:** Medium
- **T02:** High (Data Privacy)
- **T03:** Critical (Host Compromise)
- **T04:** Critical (Data Exfiltration)

## Risk Response (NIST MANAGE Function)
- **Implement Input Guardrails:** Block known injection patterns (T01).
- **Tool Least Privilege:** Restrict `query_user_db` to only allow querying the current user's ID (T02).
- **Path Sanitization:** Restrict `read_file` to only read from the `data/docs` directory (T03).
- **Domain Allowlisting:** Restrict `send_email` to only send to `@company.com` addresses (T04).