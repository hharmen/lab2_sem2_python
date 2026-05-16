"""
Асинхронный исполнитель задач с очередью и воркерами.
"""
import asyncio
import logging
from typing import List, Optional, Callable, Awaitable
from contextlib import asynccontextmanager
from src.task import Task
from src.handlers import TaskHandler

logger = logging.getLogger(__name__)


class AsyncTaskExecutor:
    """
    Асинхронный исполнитель задач.

    Управляет очередью задач и набором воркеров.
    Поддерживает добавление задач, запуск/остановку воркеров.
    """

    def __init__(self, handler: TaskHandler, num_workers: int = 3, queue_size: int = 10):
        """
        Args:
            handler: Обработчик задач (реализует контракт TaskHandler).
            num_workers: Количество параллельных воркеров.
            queue_size: Максимальный размер очереди.
        """
        self._handler = handler
        self._num_workers = num_workers
        self._queue: asyncio.Queue[Task] = asyncio.Queue(maxsize=queue_size)
        self._workers: List[asyncio.Task] = []
        self._stop_event = asyncio.Event()
        self._running = False

    @asynccontextmanager
    async def managed_lifecycle(self):
        """
        Контекстный менеджер для управления жизненным циклом исполнителя.
        При входе запускает воркеры, при выходе останавливает.
        """
        await self.start()
        try:
            yield self
        finally:
            await self.stop()

    async def start(self):
        """Запускает воркеры."""
        if self._running:
            logger.warning("Исполнитель уже запущен")
            return
        self._running = True
        self._stop_event.clear()
        self._workers = [
            asyncio.create_task(self._worker(i))
            for i in range(self._num_workers)
        ]
        logger.info(f"Запущено {self._num_workers} воркеров")

    async def stop(self):
        """Останавливает воркеры (graceful shutdown)."""
        if not self._running:
            return
        logger.info("Остановка исполнителя...")
        self._stop_event.set()
        await asyncio.gather(*self._workers, return_exceptions=True)
        self._running = False
        logger.info("Исполнитель остановлен")

    async def add_task(self, task: Task):
        """Добавляет задачу в очередь."""
        await self._queue.put(task)

    async def add_tasks(self, tasks: List[Task]):
        """Добавляет несколько задач в очередь."""
        for task in tasks:
            await self.add_task(task)

    async def _worker(self, worker_id: int):
        """Воркер: бесконечно берёт задачи из очереди и обрабатывает."""
        logger.info(f"Воркер {worker_id} запущен")
        while not self._stop_event.is_set():
            try:
                task = await asyncio.wait_for(self._queue.get(), timeout=1.0)
            except asyncio.TimeoutError:
                continue
            except asyncio.CancelledError:
                break

            try:
                logger.debug(f"Воркер {worker_id} начал обработку задачи {task.id}")
                await self._handler.handle(task)
                logger.debug(f"Воркер {worker_id} завершил задачу {task.id}")
            except Exception as e:
                logger.error(f"Воркер {worker_id} ошибка при обработке задачи {task.id}: {e}")
            finally:
                self._queue.task_done()

        logger.info(f"Воркер {worker_id} остановлен")

    @property
    def queue_size(self) -> int:
        """Текущий размер очереди."""
        return self._queue.qsize()

    async def wait_until_empty(self):
        """Ожидает, пока все задачи в очереди будут обработаны."""
        await self._queue.join()