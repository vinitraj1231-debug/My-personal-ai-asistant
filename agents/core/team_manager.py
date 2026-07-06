import asyncio
from typing import List, Dict, Any
from .base_agent import BaseAgent

class Team:
    def __init__(self, team_id: str, members: List[BaseAgent]):
        self.team_id = team_id
        self.members = members
        self.active_tasks = []

    def __repr__(self):
        return f"Team({self.team_id}, members={[m.metadata.name for m in self.members]})"

class TeamManager:
    def __init__(self):
        self.agents: Dict[str, BaseAgent] = {}
        self.teams: Dict[str, Team] = {}

    def register_agent(self, agent: BaseAgent):
        self.agents[agent.metadata.name] = agent

    def form_team(self, team_id: str, agent_names: List[str]) -> Team:
        members = [self.agents[name] for name in agent_names if name in self.agents]
        team = Team(team_id, members)
        self.teams[team_id] = team
        return team

    async def broadcast_task(self, team_id: str, task: Dict[str, Any]):
        if team_id not in self.teams:
            raise ValueError(f"Team {team_id} not found")

        # Use asyncio.gather for parallel processing
        tasks = [agent.process_task(task) for agent in self.teams[team_id].members]
        results = await asyncio.gather(*tasks)
        return results

    def get_team_by_capability(self, capability: str) -> List[str]:
        """Find agents with a specific capability."""
        return [name for name, agent in self.agents.items() if capability in agent.metadata.capabilities]
