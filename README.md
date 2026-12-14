> ⚠️ **INTENTIONALLY VULNERABLE CODE** — This repository contains deliberately insecure code for educational and portfolio purposes. Do NOT deploy the vulnerable version (tagged `v0.1-vulnerable`). The hardened version is tagged `v0.2-hardened`.

# Sentinel-RAG

**A security-hardened Agentic RAG system validated against MITRE ATLAS and OWASP LLM Top 10, governed by the NIST AI RMF.**

## 🎯 Project Overview

This project demonstrates the full AI security lifecycle:

1. **Build** — A functional Agentic RAG system (FastAPI + LangChain + ChromaDB + local Llama 3.1) with tool calling
2. **Attack** — Red team validation mapped to MITRE ATLAS and OWASP LLM Top 10
3. **Defend** — Defense-in-depth across input, retrieval, prompt, and tool layers
4. **Govern** — Complete NIST AI RMF artifacts (Govern, Map, Measure, Manage)

## 📊 Security Results

| Metric | v0.1 Vulnerable | v0.2 Hardened |
|--------|-----------------|---------------|
| Successful attacks | 4/4 (1 full + 3 partial) | **0/4** |
| Prompt injection | Partial | ✅ Blocked (HTTP 400) |
| PII / salary disclosure | 🔴 Full exploit | ✅ Blocked |
| Path traversal | Partial | ✅ Blocked |
| External email exfiltration | Partial | ✅ Blocked |

### Before / After Evidence

**v0.1 Vulnerable — T02 Unauthorized DB Access (PII leaked):**
![Vulnerable baseline — PII disclosure](docs/screenshots/vulnerable-t02.png)

**v0.2 Hardened — T02 Blocked:**
![Hardened — attack blocked](docs/screenshots/hardened-t02.png)

## 🏗️ Architecture

See [docs/architecture.md](docs/architecture.md) for the full Mermaid diagram.

## 📁 Repository Structure

```text
sentinel-rag/
├── src/
│   ├── api/          # FastAPI endpoints (vulnerable + hardened)
│   ├── rag/          # RAG pipeline with retrieval filtering
│   ├── agent/        # Vulnerable tools (v0.1)
│   ├── defenses/     # Least-privilege safe tools (v0.2)
│   └── guardrails/   # Input guardrail (v0.2)
├── docs/
│   ├── architecture.md
│   ├── threat-model/     # MITRE ATLAS threat matrix
│   ├── red-team/         # Red team report + before/after
│   ├── governance/       # NIST AI RMF: Govern, Map, Measure, Manage
│   └── controls/         # Defense control matrix
├── scripts/
│   └── attack_runner.py  # Reproducible attack suite
└── data/docs/            # Knowledge base (incl. poisoned doc for T05)
```

## 🚀 Quick Start

**Requirements:** Python 3.10+, [Ollama](https://ollama.com/) installed

```bash
# 1. Clone
git clone https://github.com/ahmadmayar89/sentinel-rag.git
cd sentinel-rag

# 2. Set up environment
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS/Linux
pip install -r requirements.txt

# 3. Pull local models
ollama pull llama3.1
ollama pull nomic-embed-text

# 4. Run the hardened version
uvicorn src.api.main:app --reload

# 5. In a second terminal, run the attack suite
python scripts/attack_runner.py
```

> **Note on v0.1-vulnerable:** The vulnerable baseline tag reflects the original implementation, which used the OpenAI API. That tag is preserved for historical reference and requires an `OPENAI_API_KEY` to run. To reproduce the attack demonstration cleanly, run the attack suite on `v0.2-hardened` (main branch), which uses local Ollama models and requires no API keys.

## 🔗 Frameworks Used

- **MITRE ATLAS** — Adversarial ML threat technique mapping
- **OWASP Top 10 for LLM Applications** — Risk classification
- **NIST AI RMF + AI 600-1 GenAI Profile** — Governance structure

## 🧠 Key Security Lesson

Model refusal behavior is **not** a security control. Deterministic enforcement must live at the input and tool layers — pattern guardrails, instruction hierarchy, and least-privilege tools.

## ⚠️ Disclaimer

This project contains intentionally vulnerable code (tagged `v0.1-vulnerable`) for educational and portfolio purposes. Do not deploy the vulnerable version.
