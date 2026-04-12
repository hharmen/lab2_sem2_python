from src.sources.file_source import FileTaskSource
from src.sources.generator_source import GeneratorTaskSource
from src.sources.api_stub_source import ApiStubTaskSource
from src.processor import fetch_all_tasks

def main():
    file_source = FileTaskSource("data/tasks.json")
    tasks = fetch_all_tasks(file_source)
    print("Задачи из файла:")
    for task in tasks:
        print(f"  {task}")

    gen_source = GeneratorTaskSource(5)
    tasks = fetch_all_tasks(gen_source)
    print("\nСгенерированные задачи:")
    for task in tasks:
        print(f"  {task}")

    api_source = ApiStubTaskSource()
    tasks = fetch_all_tasks(api_source)
    print("\nЗадачи из API-заглушки:")
    for task in tasks:
        print(f"  {task}")

if __name__ == "__main__":
    main()