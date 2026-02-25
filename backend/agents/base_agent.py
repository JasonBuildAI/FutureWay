
from abc import ABC, abstractmethod
from typing import Dict, Any
import uuid

class BaseAgent(ABC):
    def __init__(self, name, role):
        self.agent_id = str(uuid.uuid4())
        self.name = name
        self.role = role
        self.message_bus = None

    def set_message_bus(self, message_bus):
        self.message_bus = message_bus

    @abstractmethod
    async def process(self, input_data):
        pass

    async def send_message(self, to_agent, message_type, content):
        if self.message_bus:
            await self.message_bus.publish(
                from_agent=self.name,
                to_agent=to_agent,
                message_type=message_type,
                content=content
            )

    async def receive_message(self, from_agent, message_type, content):
        pass
