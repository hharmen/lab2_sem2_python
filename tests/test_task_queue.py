import pytest
from src.task import Task
from src.task_queue import TaskQueue


def test_iteration():
    tasks = [Task(1, "a", 3, "new"), Task(2, "b", 5, "done")]
    queue = TaskQueue([tasks])
    assert [t.id for t in queue] == [1, 2]


def test_repeated_iteration():
    tasks = [Task(1, "a", 3, "new"), Task(2, "b", 5, "done")]
    queue = TaskQueue([tasks])
    first = list(queue)
    second = list(queue)
    assert first == second


def test_len():
    tasks = [Task(1, "a", 3, "new"), Task(2, "b", 5, "done")]
    queue = TaskQueue([tasks])
    assert len(queue) == 2


def test_filter_by_status():
    tasks = [
        Task(1, "a", 3, "new"),
        Task(2, "b", 5, "done"),
        Task(3, "c", 1, "new"),
    ]
    queue = TaskQueue([tasks])
    filtered = queue.filter_by_status("new")
    assert [t.id for t in filtered] == [1, 3]


def test_filter_by_priority():
    tasks = [
        Task(1, "a", 5, "new"),
        Task(2, "b", 3, "new"),
        Task(3, "c", 1, "new"),
    ]
    queue = TaskQueue([tasks])
    filtered = queue.filter_by_priority(4, 5)
    assert [t.id for t in filtered] == [1]


def test_chained_filters():
    tasks = [
        Task(1, "a", 5, "new"),
        Task(2, "b", 5, "done"),
        Task(3, "c", 1, "new"),
    ]
    queue = TaskQueue([tasks])
    filtered = queue.filter_by_status("new").filter_by_priority(4, 5)
    assert [t.id for t in filtered] == [1]


def test_take():
    tasks = [Task(i, f"t{i}", 1, "new") for i in range(10)]
    queue = TaskQueue([tasks])
    taken = queue.take(3)
    assert [t.id for t in taken] == [0, 1, 2]
    # повторный обход тоже должен работать
    assert [t.id for t in taken] == [0, 1, 2]

def test_multiple_sources():
    src1 = [Task(1, "a", 3, "new")]
    src2 = [Task(2, "b", 5, "done")]
    queue = TaskQueue([src1, src2])
    assert [t.id for t in queue] == [1, 2]