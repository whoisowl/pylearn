from task import Task
from todo_list import ToDoList
from storage import Storage

todo = ToDoList()
storage = Storage()
todo.tasks = storage.load_tasks()


def show_menu():
    print("\n========== TASK MANAGER ==========")
    print("1. Add Task")
    print("2. Remove Task")
    print("3. Show Tasks")
    print("4. Complete Task")
    print("5. Save Tasks")
    print("6. Exit")
    print("==================================")


def add_task():
    name = input("Task name: ")
    description = input("Task description: ")

    print("Priority: High / Medium / Low")
    priority = input("Choose priority: ").capitalize()

    if priority not in ["High", "Medium", "Low"]:
        print("Invalid priority!")
        return

    task_id = todo.get_next_id()

    task = Task(task_id, name, description, priority)

    todo.add_task(task)
    storage.save_tasks(todo.tasks)


def remove_task():
    try:
        task_id = int(input("Enter task ID: "))
        todo.remove_task(task_id)
        storage.save_tasks(todo.tasks)

    except ValueError:
        print("Please enter a valid number!")


def complete_task():
    try:
        task_id = int(input("Enter task ID: "))
        todo.complete_task(task_id)
        storage.save_tasks(todo.tasks)

    except ValueError:
        print("Please enter a valid number!")


def main():

    while True:
        show_menu()

        choice = input("Choose an option: ")

        if choice == "1":
            add_task()

        elif choice == "2":
            remove_task()

        elif choice == "3":
            todo.show_tasks()

        elif choice == "4":
            complete_task()

        elif choice == "5":
            storage.save_tasks(todo.tasks)
            print("Tasks saved successfully!")

        elif choice == "6":
            storage.save_tasks(todo.tasks)
            print("Goodbye!")
            break

        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()
