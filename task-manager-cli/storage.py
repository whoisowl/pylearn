import csv
from task import Task


class Storage:

    def __init__(self, filename="tasks.csv"):
        self.filename = filename

    def save_tasks(self, tasks):
        with open(self.filename, "w", newline="", encoding="utf-8") as file:
            fieldnames = ["id", "name", "description", "priority", "completed"]

            writer = csv.DictWriter(file, fieldnames=fieldnames)

            writer.writeheader()

            for task in tasks:
                writer.writerow(
                    {
                        "id": task.id,
                        "name": task.name,
                        "description": task.description,
                        "priority": task.priority,
                        "completed": task.completed,
                    }
                )

    def load_tasks(self):
        tasks = []

        try:
            with open(self.filename, "r", newline="", encoding="utf-8") as file:
                reader = csv.DictReader(file)

                for row in reader:
                    task = Task(
                        int(row["id"]),
                        row["name"],
                        row["description"],
                        row["priority"],
                        row["completed"].lower() == "true",
                    )

                    tasks.append(task)

        except FileNotFoundError:
            return []

        return tasks
