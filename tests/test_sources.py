import json
import pytest
from pathlib import Path
from src.sources.file_source import FileTaskSource
from src.sources.generator_source import GeneratorTaskSource
from src.sources.api_stub_source import ApiStubTaskSource
from src.task import Task

def test_file_source_returns_task_objects(tmp_path):
    data = [
        {"id": 1, "description": "Задача 1", "priority": 4},
        {"id": 2, "description": "Задача 2", "priority": 2}
    ]
    file = tmp_path / "tasks.json"
    file.write_text(json.dumps(data))
    source = FileTaskSource(str(file))
    tasks = source.get_tasks()
    assert len(tasks) == 2
    for task in tasks:
        assert isinstance(task, Task)
        assert task.id in (1, 2)

def test_generator_source_returns_task_objects():
    source = GeneratorTaskSource(3)
    tasks = source.get_tasks()
    assert len(tasks) == 3
    for i, task in enumerate(tasks):
        assert isinstance(task, Task)
        assert task.id == i
        assert task.priority in range(1, 6)

def test_api_stub_source_returns_task_objects():
    source = ApiStubTaskSource()
    tasks = source.get_tasks()
    assert len(tasks) == 3
    for task in tasks:
        assert isinstance(task, Task)