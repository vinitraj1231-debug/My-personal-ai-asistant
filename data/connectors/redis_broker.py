import redis
import json
import os

class MessageBroker:
    def __init__(self, host='localhost', port=6379, db=0):
        self.redis_client = redis.Redis(
            host=os.getenv('REDIS_HOST', host),
            port=int(os.getenv('REDIS_PORT', port)),
            db=db
        )

    def publish(self, channel: str, message: dict):
        self.redis_client.publish(channel, json.dumps(message))

    def subscribe(self, channel: str):
        pubsub = self.redis_client.pubsub()
        pubsub.subscribe(channel)
        return pubsub

    def set_agent_state(self, agent_name: str, state: dict):
        self.redis_client.set(f"agent:{agent_name}", json.dumps(state))

    def get_agent_state(self, agent_name: str):
        state = self.redis_client.get(f"agent:{agent_name}")
        return json.loads(state) if state else None
