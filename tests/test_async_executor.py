import pytest
import asyncio
from src.task import Task
from src.handlers import PrintHandler, FailingHandler
from src.async_executor import AsyncTaskExecutor


@pytest.mark.asyncio
async def test_executor_processes_tasks():
    handler = PrintHandler()
    executor = AsyncTaskExecutor(handler, num_workers=2)
    tasks = [Task(i, f"test{i}", 3, "new") for i in range(5)]

    async with executor.managed_lifecycle():
        for t in tasks:
            await executor.add_task(t)
        await executor.wait_until_empty()

    assert executor.queue_size == 0


@pytest.mark.asyncio
async def test_executor_handles_errors_gracefully():
    """Обработчик с ошибками не должен ломать исполнитель"""
    handler = FailingHandler(fail_every=1)
    executor = AsyncTaskExecutor(handler, num_workers=1)
    tasks = [Task(i, f"test{i}", 3, "new") for i in range(3)]

    async with executor.managed_lifecycle():
        for t in tasks:
            await executor.add_task(t)
        await executor.wait_until_empty()

    assert executor.queue_size == 0


@pytest.mark.asyncio
async def test_add_multiple_tasks():
    handler = PrintHandler()
    executor = AsyncTaskExecutor(handler, num_workers=1)
    tasks = [Task(i, f"test{i}", 3, "new") for i in range(10)]

    async with executor.managed_lifecycle():
        await executor.add_tasks(tasks)
        await executor.wait_until_empty()

    assert executor.queue_size == 0