from typing import List
from src.task import Task

class GeneratorTaskSource:
    """Генератор тестовых задач."""

    def __init__(self, count: int = 10):
        self.count = count

    def get_tasks(self) -> List[Task]:
        tasks = []
        for i in range(self.count):
            task = Task(
                task_id=i,
                description=f"Автоматическая задача {i}",
                priority=(i % 5) + 1,  # приоритет от 1 до 5
                status="new"
            )
            tasks.append(task)
        return tasks