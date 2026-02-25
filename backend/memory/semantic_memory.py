
from .base_memory import BaseMemory
from datetime import datetime
import uuid

class SemanticMemory(BaseMemory):
    def __init__(self):
        super().__init__("semantic")
        self.knowledge_graph = {}

    def add(self, content, importance=0.5, category="general", tags=None, **kwargs):
        entry_id = str(uuid.uuid4())
        entry = {
            "id": entry_id,
            "content": content,
            "importance": importance,
            "category": category,
            "tags": tags or [],
            "created_at": datetime.now()
        }
        self.entries.append(entry)
        for tag in (tags or []):
            if tag not in self.knowledge_graph:
                self.knowledge_graph[tag] = []
            self.knowledge_graph[tag].append(entry_id)
        return entry_id

    def retrieve(self, query=None, limit=10, category=None, tags=None):
        filtered = self.entries
        if category:
            filtered = [e for e in filtered if e["category"] == category]
        if tags:
            filtered = [
                e for e in filtered
                if any(tag in e["tags"] for tag in tags)
            ]
        sorted_entries = sorted(filtered, key=lambda x: (-x["importance"], -x["created_at"].timestamp()))
        return sorted_entries[:limit]

    def forget(self, entry_id):
        for i, entry in enumerate(self.entries):
            if entry["id"] == entry_id:
                self.entries.pop(i)
                for tag in entry["tags"]:
                    if tag in self.knowledge_graph and entry_id in self.knowledge_graph[tag]:
                        self.knowledge_graph[tag].remove(entry_id)
                return True
        return False
