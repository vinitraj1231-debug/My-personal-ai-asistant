import asyncio
import os
from contextlib import asynccontextmanager
from typing import List, Optional
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from agents.core.team_manager import TeamManager, BaseAgent
from brain.local_brain import LocalBrain
from data.connectors.redis_broker import MessageBroker

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Initializing Advanced AI System...")
    # Register Agents with shared brain
    agent1 = GeneralAgent("Alpha", "Coordinator", ["planning", "execution"], brain)
    agent2 = GeneralAgent("Beta", "Analyst", ["data-mining", "reporting"], brain)

    manager.register_agent(agent1)
    manager.register_agent(agent2)

    # Form a Team
    manager.form_team("StrikeTeam-01", ["Alpha", "Beta"])
    print("System Ready.")
    yield

app = FastAPI(title="Advanced AI System API", lifespan=lifespan)
brain = LocalBrain()
manager = TeamManager()
broker = MessageBroker()

class TaskRequest(BaseModel):
    description: str
    team_id: Optional[str] = "StrikeTeam-01"

class GeneralAgent(BaseAgent):
    def __init__(self, name: str, role: str, capabilities: list, brain: LocalBrain):
        super().__init__(name, role, capabilities)
        self.brain = brain

    async def process_task(self, task: dict) -> dict:
        print(f"Agent {self.metadata.name} ({self.metadata.role}) processing task: {task['description']}")

        # Use LocalBrain to process the task description
        response = self.brain.generate(f"Role: {self.metadata.role}. Task: {task['description']}")

        return {
            "agent": self.metadata.name,
            "role": self.metadata.role,
            "response": response,
            "status": "completed"
        }


@app.post("/execute")
async def execute_task(task: TaskRequest):
    results = await manager.broadcast_task(task.team_id, {"description": task.description})
    return {"results": results}

@app.get("/health")
async def health_check():
    return {"status": "online", "agents": len(manager.agents)}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
