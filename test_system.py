import asyncio
import unittest
from agents.core.team_manager import TeamManager, BaseAgent

class MockAgent(BaseAgent):
    async def process_task(self, task):
        return {"name": self.metadata.name, "done": True}

class TestAgentSystem(unittest.IsolatedAsyncioTestCase):
    async def test_team_formation(self):
        manager = TeamManager()
        agent1 = MockAgent("Agent1", "Role1", ["cap1"])
        agent2 = MockAgent("Agent2", "Role2", ["cap2"])

        manager.register_agent(agent1)
        manager.register_agent(agent2)

        team = manager.form_team("TeamA", ["Agent1", "Agent2"])
        self.assertEqual(len(team.members), 2)

        results = await manager.broadcast_task("TeamA", {"cmd": "test"})
        self.assertEqual(len(results), 2)
        self.assertTrue(results[0]["done"])

if __name__ == "__main__":
    unittest.main()
