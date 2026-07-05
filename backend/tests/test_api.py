import unittest
from backend.app.main import app
from fastapi.testclient import TestClient

client = TestClient(app)

class TestAISystem(unittest.TestCase):
    def test_root(self):
        response = client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn("Welcome", response.json()["message"])

    def test_health(self):
        response = client.get("/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["status"], "healthy")

    def test_query_placeholder(self):
        # We test that the endpoint exists. It might return 503 if API keys are missing,
        # which is an expected behavior for this test environment.
        response = client.post("/query", json={
            "query": "Hello",
            "user_id": "test_user"
        })
        self.assertIn(response.status_code, [200, 503])

if __name__ == "__main__":
    unittest.main()
