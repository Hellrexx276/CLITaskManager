class Task:
    def __init__(self, title):
        self.title = title
        self.completed = False

    def task_done(self):
        self.completed = True

    def status(self):
        if self.completed:
            return "Completed"
        else:
            return "Pending"