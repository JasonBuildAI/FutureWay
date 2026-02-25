
from .base_memory import BaseMemory
from datetime import datetime
import uuid

class EpisodicMemory(BaseMemory):
    def __init__(self):
        super().__init__("episodic")

    def add(self, content, importance=0.5, event_type="general", **kwargs):
        entry_id = str(uuid.uuid4())
        entry = {
            "id": entry_id,
            "content": content,
            "importance": importance,
            "event_type": event_type,
            "timestamp": datetime.now(),
            "created_at": datetime.now()
        }
        self.entries.append(entry)
        return entry_id

    def retrieve(self, query=None, limit=10, event_type=None):
        filtered = self.entries
        if event_type:
            filtered = [e for e in filtered if e["event_type"] == event_type]
        if query and "keywords" in query:
            keywords = query["keywords"]
            filtered = [
                e for e in filtered
                if any(kw.lower() in str(e["content"]).lower() for kw in keywords)
            ]
        sorted_entries = sorted(filtered, key=lambda x: (-x["importance"], -x["timestamp"].timestamp()))
        return sorted_entries[:limit]

    def forget(self, entry_id):
        for i, entry in enumerate(self.entries):
            if entry["id"] == entry_id:
                self.entries.pop(i)
                return True
        return False
