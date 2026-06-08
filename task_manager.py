import os

class TaskManager:
    def __init__(self):
        self.tasks = []

        # file always project folder me banegi
        self.file_path = os.path.join(os.path.dirname(__file__), "storage.txt")

    def load_tasks(self):
        try:
            with open(self.file_path, "r") as file:
                self.tasks = [line.strip() for line in file.readlines()]
        except FileNotFoundError:
            self.tasks = []

    def save_tasks(self):
        with open(self.file_path, "w") as file:
            for task in self.tasks:
                file.write(task + "\n")

    def add_task(self, task):
        self.tasks.append(f"[ ] {task}")
        self.save_tasks()

    def view_tasks(self):
        if not self.tasks:
            print("No tasks found!")
            return

        for i, task in enumerate(self.tasks):
            print(f"{i + 1}. {task}")

    def complete_task(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks[index] = self.tasks[index].replace("[ ]", "[✔]")
            self.save_tasks()

    def delete_task(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks.pop(index)
            self.save_tasks()