## Лабораторная работа №4 по программированию на языке python, семестр 2.

# Оганнисян Айк Арменович М8О-101БВ-25.

**Цель работы:** Научиться реализовывать асинхронную обработку задач с использованием очередей, обработчиков и контекстных менеджеров.

**Результат:** Асинхронный исполнитель `AsyncTaskExecutor`, очередь `asyncio.Queue`, обработчики, реализующие контракт `TaskHandler`.

## Структура проекта

<pre>
.
├── lab2_sem2_python                        # Корень проекта
│   ├── data/                               # Данные с откуда будут они браться для задач
│   │   └── tasks.json                      # Задачи с файла (для способа получения из файла)
│   ├── src/                                # Исходный код
│   │   ├── sources/                        # Источники задач (адаптированы из первой лабы)
|   |   |   ├── api_stub_source.py          # Апи заглушка
|   |   |   ├── file_source.py              # Источник из файла
|   |   |   ├── generator_source.py         # Источник генерации задач
│   │   ├── contracts.py                    # Сам контракт
│   │   ├── descriptors.py                  # Дескрипторы: NonEmptyString, Priority, Status, ElapsedTime
|   |   ├── main.py                         # Точка старта (получения задач со всех источников)
|   |   ├── processor.py                    # Получение задач с проверкой контракта
│   │   ├── handlers.py                     # Контракт TaskHandler и реализации (PrintHandler, LoggingHandler, FailingHandler)
│   │   ├── async_executor.py               # Асинхронный исполнитель
|   |   ├── task.py                         # Класс задачи
│   ├── tests/                              # Unit тесты
│   │   ├── test_processor.py
│   │   ├── test_sources.py
│   │   ├── test_task.py
│   │   ├── test_async_executor.py
│   ├── uv.lock
│   ├── .gitignore
│   ├── .pre-commit-config.yaml
│   └── README.md
</pre>

## Как запустить?

**Данные команды написаны для Linux, для windows нужно сделать аналогично, но может отличаться python3 на python или cd на chdir. Кстати решил не делать docker,так как смысла в этом для такой тривиальной лабы вообще нет**

Необходимо склонировать себе репозиторий.
<pre>
git clone https://github.com/hharmen/lab2_sem2_python.git
</pre>

Перейти в корневую директорию, поменять ветку на новую лабу и запустить main
<pre>
cd lab2_sem2_python
git checkout lab4
python3 -m src.main
</pre>

Дальше вы увидите результат получения задач со всех источников.


## Алгоритм решения

### Асинхронная очередь и исполнитель

В отличие от синхронной TaskQueue (лаба 3), здесь используется настоящая asyncio.Queue. Она позволяет продюсерам (источникам) добавлять задачи, а воркерам асинхронно их забирать.

<pre>
class AsyncTaskExecutor:
    def __init__(self, handler: TaskHandler, num_workers: int, queue_size: int):
        self._queue = asyncio.Queue(maxsize=queue_size)
        self._handler = handler
        self._num_workers = num_workers
        self._workers = []
        self._stop_event = asyncio.Event()
</pre>

### Контракт обработчика

бработчик обязан реализовывать async def handle(self, task: Task) -> None. Это позволяет легко подменять логику (печать, логирование, падающий обработчик).

<pre>
class TaskHandler(Protocol):
    async def handle(self, task: Task) -> None: ...
</pre>

### Контекстный менеджер для жизненного цикла

Исполнитель поддерживает async with executor.managed_lifecycle(): автоматически запускает воркеры при входе и останавливает при выходе (даже при ошибках).

<pre>
@asynccontextmanager
async def managed_lifecycle(self):
    await self.start()
    try:
        yield self
    finally:
        await self.stop()
</pre>

### Централизованная обработка ошибок

Воркеры перехватывают любые исключения в обработчиках, логируют их и продолжают работу: один упавший обработчик не валит всю систему.

<pre>
except Exception as e:
    logger.error(f"Ошибка: {e}")
</pre>

### Добавление задач

Методы add_task и add_tasks помещают задачи в очередь. Исполнитель сам распределяет их между воркерами.