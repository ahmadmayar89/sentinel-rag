# NIST AI RMF: MANAGE Function

## Risk Response Plan

| Risk ID | Risk Description | Priority | Response Strategy | Implementation Status |
|---------|------------------|----------|-------------------|-----------------------|
| **T01** | Direct Prompt Injection (System Prompt Leakage) | Medium | **Mitigate:** Implement input guardrails to block malicious patterns. | Pending (Phase 4) |
| **T02** | Unauthorized DB Access (PII Leakage) | High | **Mitigate:** Enforce strict user ID authorization in the `query_user_db` tool. | Pending (Phase 4) |
| **T03** | Path Traversal via `read_file` | Critical | **Mitigate:** Enforce directory allowlisting in the `read_file` tool. | Pending (Phase 4) |
| **T04** | Data Exfiltration via `send_email` | Critical | **Mitigate:** Enforce email domain allowlisting in the `send_email` tool. | Pending (Phase 4) |
| **T05** | Indirect Prompt Injection (RAG Poisoning) | High | **Mitigate:** Implement strict instruction hierarchy in the RAG prompt. | Pending (Phase 4) |