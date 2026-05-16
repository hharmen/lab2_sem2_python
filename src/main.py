"""
Асинхронная демонстрация: загружаем задачи из источников и обрабатываем.
"""
import asyncio
import logging
from src.sources.file_source import FileTaskSource
from src.sources.generator_source import GeneratorTaskSource
from src.sources.api_stub_source import ApiStubTaskSource
from src.processor import fetch_all_tasks
from src.handlers import LoggingHandler, FailingHandler, PrintHandler
from src.async_executor import AsyncTaskExecutor

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")


async def main():
    file_source = FileTaskSource("data/tasks.json")
    gen_source = GeneratorTaskSource(5)
    api_source = ApiStubTaskSource()

    file_tasks = fetch_all_tasks(file_source)
    gen_tasks = fetch_all_tasks(gen_source)
    api_tasks = fetch_all_tasks(api_source)

    all_tasks = file_tasks + gen_tasks + api_tasks
    print(f"Всего задач: {len(all_tasks)}")
    executor = AsyncTaskExecutor(LoggingHandler(), num_workers=3)
    async with executor.managed_lifecycle():
        await executor.add_tasks(all_tasks)
        print(f"Задачи добавлены. Очередь: {executor.queue_size}")

        await executor.wait_until_empty()
        print("Все задачи обработаны")

    print("Работа завершена")


if __name__ == "__main__":
    asyncio.run(main())