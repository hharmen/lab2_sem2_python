from typing import Protocol, runtime_checkable, List
from .task import Task 

@runtime_checkable
class TaskSource(Protocol):
    """Контракт источника задач"""
    def get_tasks(self) -> List[Task]:
        """Возвращает список задач"""
        ...