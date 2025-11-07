from datetime import datetime

class Task:
    def __init__(self, title: str, priority=2) -> None:
        self.id = str(datetime.now())
        self.title = title
        self.priority = "high" if priority == 1 else "low"
    
    def __str__(self) -> str:
        return f"[id - {self.id}, title - {self.title}, priority - {self.priority}]"