from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import os
from agents.supervisor import initialize_team
from langchain_core.messages import HumanMessage

app = FastAPI(title="Advanced AI System API")

# Initialize the agent graph
# Note: In a real VPS deployment, ensure OPENAI_API_KEY is set in the environment
try:
    agent_app = initialize_team()
except Exception as e:
    print(f"Warning: Could not initialize AI agents: {e}")
    agent_app = None

class QueryRequest(BaseModel):
    query: str
    user_id: str
    session_id: Optional[str] = None

class QueryResponse(BaseModel):
    response: str
    status: str

@app.get("/")
async def root():
    return {"message": "Welcome to the Advanced AI System API"}

@app.post("/query", response_model=QueryResponse)
async def process_query(request: QueryRequest):
    if not agent_app:
        raise HTTPException(status_code=503, detail="AI Agent system not initialized. Check API keys.")

    try:
        inputs = {"messages": [HumanMessage(content=request.query)]}
        result = agent_app.invoke(inputs)

        # Get the last message from the final state
        final_response = result["messages"][-1].content

        return QueryResponse(
            response=final_response,
            status="completed"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health_check():
    return {"status": "healthy", "agents_ready": agent_app is not None}
