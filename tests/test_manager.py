from task_manager.manager import TaskManager


def test_add_task():

    manager = TaskManager()

    task = manager.add_task("Learn Python")

    assert task.id == 1
    assert task.title == "Learn Python"
    assert task.completed == False

    assert len(manager.get_tasks()) == 1