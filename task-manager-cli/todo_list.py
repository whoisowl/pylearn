from task import Task


class ToDoList:

    def __init__(self):
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)
        print("Task added successfully!")

    def remove_task(self, task_id):
        for task in self.tasks:
            if task.id == task_id:
                self.tasks.remove(task)
                print("Task removed successfully!")
                return

        print("Task not found!")

    def show_tasks(self):
        if not self.tasks:
            print("Your task list is empty!")
            return

        for task in self.tasks:
            print(task)

    def complete_task(self, task_id):
        for task in self.tasks:
            if task.id == task_id:
                task.mark_completed()
                print("Task completed!")
                return

        print("Task not found!")

    def get_next_id(self):
        if not self.tasks:
            return 1

        return max(task.id for task in self.tasks) + 1
