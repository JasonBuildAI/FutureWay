
from .base_memory import BaseMemory
from datetime import datetime, timedelta
import uuid

class ShortTermMemory(BaseMemory):
    def __init__(self, ttl_minutes=30):
        super().__init__("short_term")
        self.ttl = timedelta(minutes=ttl_minutes)

    def add(self, content, importance=0.5, **kwargs):
        entry_id = str(uuid.uuid4())
        entry = {
            "id": entry_id,
            "content": content,
            "importance": importance,
            "created_at": datetime.now(),
            "expires_at": datetime.now() + self.ttl
        }
        self.entries.append(entry)
        return entry_id

    def retrieve(self, query=None, limit=10):
        self._cleanup_expired()
        sorted_entries = sorted(
            self.entries,
            key=lambda x: (-x["importance"], -x["created_at"].timestamp())
        )
        return sorted_entries[:limit]

    def forget(self, entry_id):
        for i, entry in enumerate(self.entries):
            if entry["id"] == entry_id:
                self.entries.pop(i)
                return True
        return False

    def _cleanup_expired(self):
        now = datetime.now()
        self.entries = [entry for entry in self.entries if entry["expires_at"] > now]
