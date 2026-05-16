"""
Обработчики задач: контракт и конкретные реализации.
"""
import asyncio
import logging
from typing import Protocol
from src.task import Task

logger = logging.getLogger(__name__)


class TaskHandler(Protocol):
    """Контракт обработчика задачи."""

    async def handle(self, task: Task) -> None:
        """Асинхронно обработать задачу."""
        ...


class PrintHandler:
    """Простой обработчик, печатающий задачу в консоль."""

    async def handle(self, task: Task) -> None:
        print(f"[PrintHandler] Обработка: {task}")


class LoggingHandler:
    """Обработчик с логированием (уровни INFO)."""

    async def handle(self, task: Task) -> None:
        logger.info(f"Обработка задачи {task.id}: {task.description}")
        await asyncio.sleep(0.01)
        logger.info(f"Задача {task.id} завершена")


class FailingHandler:
    """Обработчик, который иногда падает (для проверки обработки ошибок)."""

    def __init__(self, fail_every: int = 3):
        self.counter = 0
        self.fail_every = fail_every

    async def handle(self, task: Task) -> None:
        self.counter += 1
        if self.counter % self.fail_every == 0:
            raise RuntimeError(f"Симуляция ошибки при обработке задачи {task.id}")
        print(f"[FailingHandler] Успешно: {task.id}")