from task_manager.manager import TaskManager
from task_manager.storage import save_tasks, load_tasks


def show_menu():
    print("\n========== TASK MANAGER ==========")
    print("1. Add task")
    print("2. View tasks")
    print("3. Complete task")
    print("4. Delete task")
    print("5. Exit")
    print("==================================")


def main():

    tasks = load_tasks()
    manager = TaskManager(tasks)

    print("Welcome to Task Manager!")

    while True:

        show_menu()

        choice = input("Enter your choice: ").strip()

        if choice == "1":

            title = input("Enter task title: ").strip()

            if not title:
                print("Task title cannot be empty.")
                continue

            task = manager.add_task(title)
            save_tasks(manager.get_tasks())

            print(f"Task added successfully! ID: {task.id}")

        elif choice == "2":

            tasks = manager.get_tasks()

            if not tasks:
                print("No tasks found.")

            else:
                print("\nYour Tasks:")

                for task in tasks:
                    status = "Completed" if task.completed else "Pending"

                    print(
                        f"ID: {task.id} | "
                        f"Title: {task.title} | "
                        f"Status: {status}"
                    )

        elif choice == "3":

            try:
                task_id = int(input("Enter task ID to complete: "))

                if manager.complete_task(task_id):
                    save_tasks(manager.get_tasks())
                    print("Task completed successfully!")

                else:
                    print("Task ID not found.")

            except ValueError:
                print("Please enter a valid number.")

        elif choice == "4":

            try:
                task_id = int(input("Enter task ID to delete: "))

                if manager.delete_task(task_id):
                    save_tasks(manager.get_tasks())
                    print("Task deleted successfully!")

                else:
                    print("Task ID not found.")

            except ValueError:
                print("Please enter a valid number.")

        elif choice == "5":

            save_tasks(manager.get_tasks())
            print("Tasks saved. Goodbye!")
            break

        else:
            print("Invalid choice. Please select 1-5.")


if __name__ == "__main__":
    main()