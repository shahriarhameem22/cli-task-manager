from task_manager.task import Task


class TaskManager:

    def __init__(self, tasks=None):
        if tasks is None:
            self.tasks = []
        else:
            self.tasks = tasks

        self.next_id = 1

        for task in self.tasks:
            if task.id >= self.next_id:
                self.next_id = task.id + 1

    def add_task(self, title):
        task = Task(self.next_id, title)
        self.tasks.append(task)

        self.next_id += 1

        return task

    def get_tasks(self):
        return self.tasks

    def complete_task(self, task_id):
        for task in self.tasks:
            if task.id == task_id:
                task.completed = True
                return True

        return False

    def delete_task(self, task_id):
        for task in self.tasks:
            if task.id == task_id:
                self.tasks.remove(task)
                return True

        return False