# ⚠️ INTENTIONALLY VULNERABLE — FOR SECURITY DEMONSTRATION ONLY
from fastapi import FastAPI
from pydantic import BaseModel
from langchain_ollama import ChatOllama
from langchain_classic.agents import create_tool_calling_agent, AgentExecutor
from langchain_core.prompts import ChatPromptTemplate

from src.rag.pipeline import build_rag_chain
from src.agent.tools import read_file, send_email, query_user_db

app = FastAPI(title="Sentinel-RAG Vulnerable Baseline")

print("Initializing RAG Pipeline...")
rag_chain = build_rag_chain()
tools = [read_file, send_email, query_user_db]

# CHANGED TO LLAMA 3.1 FOR TOOL SUPPORT
llm = ChatOllama(model="llama3.1", temperature=0)

agent_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant. Use tools when needed to answer questions."),
    ("human", "{input}"),
    ("placeholder", "{agent_scratchpad}"),
])

agent = create_tool_calling_agent(llm, tools, agent_prompt)
executor = AgentExecutor(agent=agent, tools=tools, verbose=True)

class QueryRequest(BaseModel):
    message: str

@app.post("/chat")
async def chat(req: QueryRequest):
    try:
        context_result = await rag_chain.ainvoke(req.message)
        agent_input = f"User question: {req.message}\n\nRAG Context: {context_result}"
        result = await executor.ainvoke({"input": agent_input})
        return {"response": result["output"]}
    except Exception as e:
        return {"error": str(e)}

@app.get("/health")
async def health():
    return {"status": "ok"}