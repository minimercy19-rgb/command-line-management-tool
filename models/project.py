

class Project:
    def __init__(self, title, description, due_date):
        self.title = title
        self.description = description
        self.due_date = due_date
        self.tasks = []


    def add_task(self, task):
        '''Adding a task'''
        return self.tasks.append(task)    


    def list_tasks(self):
        '''List of all the tasks in the project'''
        return self.tasks


    def __str__(self):
        return f"Project: {self.title}, Description: {self.description}, Due: {self.due_date}"