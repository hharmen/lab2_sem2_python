import pytest
from datetime import datetime
from src.task import Task

def test_valid_task_creation():
    """Проверка успешного создания задачи"""
    t = Task(1, "Тест", 3, "new")
    assert t.id == 1
    assert t.description == "Тест"
    assert t.priority == 3
    assert t.status == "new"
    assert isinstance(t.created_at, datetime)

def test_is_ready_property():
    """Проверка готовности задачи к выполнению"""
    t = Task(2, "Высокий приоритет", 4, "new")
    assert t.is_ready is True
    t.status = "in_progress"
    assert t.is_ready is False
    t2 = Task(3, "Низкий приоритет", 2, "new")
    assert t2.is_ready is False

def test_description_cannot_be_empty():
    with pytest.raises(ValueError, match="Не должен быть пустым"):
        Task(4, "   ", 3)

def test_priority_must_be_in_range():
    with pytest.raises(ValueError, match="Приоритет должен быть 1-5"):
        Task(5, "Неправильный приоритет", 0)

def test_status_must_be_valid():
    """Недопустимый статус вызывает ValueError"""
    t = Task(6, "Нормально", 3)
    with pytest.raises(ValueError, match="должен быть одним из"):
        t.status = "invalid_status"

def test_non_data_descriptor_elapsed_time():
    """Проверка поведения non-data дескриптора elapsed_time"""
    t = Task(7, "Демо", 2)
    assert isinstance(t.elapsed_time, type(datetime.now() - datetime.now()))
    t.elapsed_time = "кастомное значение"
    assert t.elapsed_time == "кастомное значение"
    del t.elapsed_time
    assert isinstance(t.elapsed_time, type(datetime.now() - datetime.now()))