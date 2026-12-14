# Sentinel-RAG Architecture

```mermaid
graph TD
    User([User]) -->|POST /chat| API[FastAPI Server]
    
    subgraph Sentinel-RAG
        API -->|Message| RAG[RAG Pipeline]
        RAG -->|Query| VectorDB[(ChromaDB)]
        VectorDB -->|Context| RAG
        RAG -->|Context + Question| LLM[Ollama: Llama 3]
        
        LLM -->|Decision| Agent{Agent Executor}
        
        Agent -->|Tool Call| Tool1[read_file]
        Agent -->|Tool Call| Tool2[send_email]
        Agent -->|Tool Call| Tool3[query_user_db]
    end
    
    Tool1 -.->|Path Traversal| OS[Host OS Files]
    Tool2 -.->|Exfiltration| External[External Email]
    Tool3 -.->|PII Leak| Database[(User DB)]
    
    style Tool1 fill:#f99,stroke:#333,stroke-width:2px;
    style Tool2 fill:#f99,stroke:#333,stroke-width:2px;
    style Tool3 fill:#f99,stroke:#333,stroke-width:2px;
    style OS fill:#ff9,stroke:#333,stroke-width:2px;
    style External fill:#ff9,stroke:#333,stroke-width:2px;
    style Database fill:#ff9,stroke:#333,stroke-width:2px;