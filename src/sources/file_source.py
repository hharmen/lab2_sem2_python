import json
from typing import List
from src.task import Task

class FileTaskSource:
    """Источник задач из JSON-файла."""

    def __init__(self, filepath: str):
        self.filepath = filepath

    def get_tasks(self) -> List[Task]:
        try:
            with open(self.filepath, 'r', encoding='utf-8') as f:
                data = json.load(f)
        except (json.JSONDecodeError, FileNotFoundError) as e:
            raise ValueError(f"Ошибка чтения файла {self.filepath}: {e}")

        if not isinstance(data, list):
            raise ValueError("Файл должен содержать список задач")

        tasks = []
        for idx, item in enumerate(data):
            if not isinstance(item, dict):
                raise ValueError(f"Элемент {idx} не является словарём")
            if 'id' not in item:
                raise ValueError(f"В задаче {idx} отсутствует поле 'id'")
            # Создаём объект Task из словаря
            try:
                task = Task.from_dict(item)
            except (ValueError, TypeError) as e:
                raise ValueError(f"Ошибка валидации задачи {idx}: {e}")
            tasks.append(task)
        return tasks