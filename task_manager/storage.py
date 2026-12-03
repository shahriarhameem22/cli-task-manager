import json
from pathlib import Path

from task_manager.task import Task


DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "tasks.json"


def save_tasks(tasks):
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)

    task_data = []

    for task in tasks:
        task_data.append({
            "id": task.id,
            "title": task.title,
            "completed": task.completed
        })

    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(task_data, file, indent=4)


def load_tasks():
    if not DATA_FILE.exists():
        return []

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            task_data = json.load(file)

        tasks = []

        for item in task_data:
            task = Task(
                id=item["id"],
                title=item["title"],
                completed=item["completed"]
            )

            tasks.append(task)

        return tasks

    except (json.JSONDecodeError, KeyError, TypeError) as error:
        print(f"Could not load saved tasks: {error}")
        return []