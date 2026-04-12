from typing import List
from src.contracts import TaskSource
from src.task import Task

def fetch_all_tasks(source: TaskSource) -> List[Task]:
    """
    Получает задачи из источника, соблюдающего контракт TaskSource.

    Args:
        source: Объект с методом get_tasks(), возвращающим список Task.

    Returns:
        Список задач.

    Raises:
        TypeError: Если источник не соответствует контракту.
    """
    if not isinstance(source, TaskSource):
        raise TypeError(
            f"Объект {type(source).__name__} не соответствует контракту TaskSource ТЫ НАРУШИЛ КОНТРАКТ\n"
            "Ожидается метод get_tasks() -> List[Task]"
        )
    return source.get_tasks()