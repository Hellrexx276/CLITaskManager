priority_names = {
    "High": 1,
    "Medium": 2,
    "Low": 3
}

def get_priority(task):
    return task.priority

class Task:
    def __init__(self, title,priority):
        self.title = title
        self.completed = False
        self.priority = priority

    def task_done(self):
        self.completed = True

    def status(self):
        if self.completed:
            return "Completed"
        else:
            return "Pending"