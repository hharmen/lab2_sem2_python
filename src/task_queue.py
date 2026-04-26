from typing import Iterator, List, Iterable, Callable, Optional
from src.task import Task


class TaskQueue:
    def __init__(self, sources: List[Iterable[Task]]):
        self._sources = sources

    def __iter__(self) -> Iterator[Task]:
        for src in self._sources:
            yield from src

    def __len__(self) -> int:
        return sum(1 for _ in self)

    def filter(self, predicate: Callable[[Task], bool]) -> "TaskQueue":
        def gen():
            for task in self:
                if predicate(task):
                    yield task
        return TaskQueue([gen()])

    def filter_by_status(self, status: str) -> "TaskQueue":
        return self.filter(lambda t: t.status == status)

    def filter_by_priority(self, min_prio: int = 1, max_prio: int = 5) -> "TaskQueue":
        return self.filter(lambda t: min_prio <= t.priority <= max_prio)

    def take(self, n: int) -> "TaskQueue":
        class TakeIterable:
            def __init__(self, source_queue: TaskQueue, limit: int):
                self._source_queue = source_queue
                self._limit = limit

            def __iter__(self):
                count = 0
                for task in self._source_queue:
                    if count >= self._limit:
                        break
                    yield task
                    count += 1

        return TaskQueue([TakeIterable(self, n)])