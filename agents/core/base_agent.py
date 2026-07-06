from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field
import abc

class AgentMetadata(BaseModel):
    name: str
    role: str
    capabilities: List[str]
    status: str = "idle"

class BaseAgent(abc.ABC):
    def __init__(self, name: str, role: str, capabilities: List[str]):
        self.metadata = AgentMetadata(name=name, role=role, capabilities=capabilities)

    @abc.abstractmethod
    async def process_task(self, task: Dict[str, Any]) -> Dict[str, Any]:
        pass

    def get_info(self) -> AgentMetadata:
        return self.metadata
