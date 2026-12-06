class Task:
    def __init__(self, task_id, name, description, priority, completed=False):
        self.id = task_id
        self.name = name
        self.description = description
        self.priority = priority
        self.completed = completed

    def mark_completed(self):
        self.completed = True

    def __str__(self):
        status = "Completed" if self.completed else "Pending"

        return (
            f"ID: {self.id} | "
            f"Name: {self.name} | "
            f"Description: {self.description} | "
            f"Priority: {self.priority} | "
            f"Status: {status}"
        )
