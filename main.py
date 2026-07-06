import asyncio
from agents.core.team_manager import TeamManager, BaseAgent
from brain.local_brain import LocalBrain
from data.connectors.redis_broker import MessageBroker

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

async def main():
    print("Initializing Advanced AI System...")

    # Initialize Core Components
    brain = LocalBrain()
    manager = TeamManager()
    broker = MessageBroker()

    # Register Agents with shared brain
    agent1 = GeneralAgent("Alpha", "Coordinator", ["planning", "execution"], brain)
    agent2 = GeneralAgent("Beta", "Analyst", ["data-mining", "reporting"], brain)

    manager.register_agent(agent1)
    manager.register_agent(agent2)

    # Form a Team
    team = manager.form_team("StrikeTeam-01", ["Alpha", "Beta"])
    print(f"Team Formed: {team}")

    # Execute a collaborative task
    task = {"description": "Perform comprehensive system audit and provide optimization strategy"}
    results = await manager.broadcast_task("StrikeTeam-01", task)

    print("\n--- Task Results ---")
    for res in results:
        print(f"Agent: {res['agent']} | Response: {res['response']}")

if __name__ == "__main__":
    asyncio.run(main())
