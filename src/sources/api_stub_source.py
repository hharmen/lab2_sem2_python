from typing import List
from src.task import Task

class ApiStubTaskSource:
    """Имитация внешнего API."""

    def __init__(self, base_url: str = "http://fake.api"):
        self.base_url = base_url

    def get_tasks(self) -> List[Task]:
        # Пусть будет имитация какого-то апи (неважно, что он возвращает одно и тоже, сам апи никто не просил писать)
        return [
            Task(101, "НЕ ЗАВАЛИТЬ КР ПО МАТАНУ", 5, "new"),
            Task(102, "Делать лабу", 3, "in_progress"),
            Task(103, "Погулять и пойти в бар", 4, "done"),
        ]