

class Task:
    def __init__(self, title, status="pending", assigned_to=None):
        self.title = title
        self.status = status
        self.assigned_to = assigned_to if assigned_to is not None else []


    def assign_user(self, user):
        '''Assign a user a task'''
        if user not in self.assigned_to:
            self.assigned_to.append(user)    


    def complete_task(self):
        '''Marking the task as complete'''
        self.status = "Complete"


    def __str__(self):
        return f"Task: {self.title}, Staus: {self.status}"
