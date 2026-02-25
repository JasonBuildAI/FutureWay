
from .base_memory import BaseMemory
from datetime import datetime
import uuid

class LongTermMemory(BaseMemory):
    def __init__(self):
        super().__init__("long_term")

    def add(self, content, importance=0.5, **kwargs):
        entry_id = str(uuid.uuid4())
        entry = {
            "id": entry_id,
            "content": content,
            "importance": importance,
            "created_at": datetime.now(),
            "access_count": 0,
            "last_accessed": datetime.now()
        }
        self.entries.append(entry)
        return entry_id

    def retrieve(self, query=None, limit=10):
        for entry in self.entries:
            entry["access_count"] += 1
            entry["last_accessed"] = datetime.now()
        sorted_entries = sorted(
            self.entries,
            key=lambda x: (-x["importance"], -x["access_count"], -x["last_accessed"].timestamp())
        )
        return sorted_entries[:limit]

    def forget(self, entry_id):
        for i, entry in enumerate(self.entries):
            if entry["id"] == entry_id:
                self.entries.pop(i)
                return True
        return False
