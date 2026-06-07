import json
from Task import Task, get_priority 

class TaskManager:
    def __init__(self):
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)
        self.save_tasks()
        print(f"{task.title} successfully added!")

        
    def view_task(self):
        print("Tasks: ")
        found = False
        sorted_tasks = sorted(self.tasks, key=get_priority)
        for i, task in enumerate(sorted_tasks, start = 1):
            print(f"{i}. {task.title} | Status: {task.status()} | Priority: {task.priority}")
            found = True
        if not found:
            print("No tasks to view")

    def delete_task(self, index):
        try:
            removed_task = self.tasks.pop( index - 1)
            print(f"{removed_task.title} removed successfully!")
            self.save_tasks()
        except IndexError:
            print("Invalid Task Number")

    def task_completed(self, title):
        found = False
        for task in self.tasks:
            if task.title == title:
                print(f"{task.title} Successfully Done")
                task.task_done()
                found = True
        if not found:
            print(f"No Task such as {title} exists!")
        self.save_tasks()

    def save_tasks(self):
        data = []

        for task in self.tasks:
            data.append({
                "title" : task.title,
                "completed" : task.completed,
                "priority" : task.priority
            })

        with open("tasks.json", "w") as file:
            json.dump(data, file, indent=4)

    def load_tasks(self):
        try:
            with open("tasks.json", "r") as file:
                data = json.load(file)

            for item in data:
                task = Task(item["title"], item["priority"])

                if item["completed"]:
                    task.task_done()

                self.tasks.append(task)

        except FileNotFoundError:
            pass
