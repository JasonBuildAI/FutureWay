
from typing import Dict, Any, List
import asyncio

class AgentCommunicator:
    def __init__(self):
        self.agents: Dict[str, Any] = {}
        self.message_queue: asyncio.Queue = asyncio.Queue()
        self.interaction_log: List[Dict[str, Any]] = []

    def register_agent(self, agent):
        self.agents[agent.name] = agent
        agent.set_message_bus(self)

    async def publish(self, from_agent: str, to_agent: str, message_type: str, content: Dict[str, Any]):
        message = {
            "from": from_agent,
            "to": to_agent,
            "type": message_type,
            "content": content,
            "timestamp": asyncio.get_event_loop().time()
        }
        self.interaction_log.append(message)
        await self.message_queue.put(message)

    async def start(self):
        while True:
            message = await self.message_queue.get()
            if message["to"] in self.agents:
                await self.agents[message["to"]].receive_message(
                    from_agent=message["from"],
                    message_type=message["type"],
                    content=message["content"]
                )
            self.message_queue.task_done()

    def get_interaction_log(self):
        return self.interaction_log
