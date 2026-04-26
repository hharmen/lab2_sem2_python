from src.sources.file_source import FileTaskSource
from src.sources.generator_source import GeneratorTaskSource
from src.sources.api_stub_source import ApiStubTaskSource
from src.task_queue import TaskQueue


def main():
    file_source = FileTaskSource("data/tasks.json")
    gen_source = GeneratorTaskSource(10)
    api_source = ApiStubTaskSource()

    file_tasks = file_source.get_tasks()
    gen_tasks = gen_source.get_tasks()
    api_tasks = api_source.get_tasks()

    queue = TaskQueue([file_tasks, gen_tasks, api_tasks])

    print(f"Всего задач: {len(queue)}")

    print("\nЗадачи с приоритетом >= 4:")
    for task in queue.filter_by_priority(4, 5):
        print(f"  {task}")

    print("\nПервые 3 новые задачи:")
    for task in queue.filter_by_status('new').take(3):
        print(f"  {task}")


if __name__ == "__main__":
    main()