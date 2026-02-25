
from abc import ABC, abstractmethod
from datetime import datetime, timedelta
import uuid

class BaseMemory(ABC):
    def __init__(self, memory_type):
        self.memory_type = memory_type
        self.entries = []

    @abstractmethod
    def add(self, content, importance=0.5, **kwargs):
        pass

    @abstractmethod
    def retrieve(self, query=None, limit=10):
        pass

    @abstractmethod
    def forget(self, entry_id):
        pass
