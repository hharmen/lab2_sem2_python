import pytest
from src.processor import fetch_all_tasks
from src.sources.generator_source import GeneratorTaskSource
from src.contracts import TaskSource

class BadSource:
    """Класс, не имеющий метода get_tasks."""
    pass

def test_fetch_all_tasks_works_with_compliant_source():
    source = GeneratorTaskSource(3)
    tasks = fetch_all_tasks(source)
    assert len(tasks) == 3

def test_fetch_all_tasks_raises_type_error_for_non_compliant_source():
    bad_source = BadSource()
    with pytest.raises(TypeError, match="ТЫ НАРУШИЛ КОНТРАКТ"):
        fetch_all_tasks(bad_source)

def test_fetch_all_tasks_passes_isinstance_check():
    source = GeneratorTaskSource(1)
    tasks = fetch_all_tasks(source)
    assert len(tasks) == 1