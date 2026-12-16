from models.user import User

class Task:
    task_count = 0
    def __init__(self, title, status="pending", assigned_to=None):
        self.title = title
        self.status = status
        self.assigned_to = assigned_to if assigned_to is not None else []
        
        Task.task_count += 1
        self.id = Task.task_count


    @property
    def title(self):
        return self._title


    @title.setter
    def title(self, value):
        if not isinstance(value, str):
            raise TypeError("Title must be a string!")

        if not value.strip():
            raise ValueError("Title cannot be empty!")

        self._title = value 


    @property
    def status(self):
        return self._status


    @status.setter
    def status(self, value):
        if not isinstance(value, str):
            raise TypeError("Status must be a string!")

        if value not in["pending", "completed"]:
            raise ValueError("Status must be pending or completed!")

        self._status = value  


    @property
    def assigned_to(self):
        return self._assigned_to


    @assigned_to.setter
    def assigned_to(self, value):
        if not isinstance(value, list):
            raise TypeError("Assigned users must be provided as a list!")

        if not all(isinstance(user, User) for user in value):
            raise TypeError("All assigned users must be User objects!")

        self._assigned_to = value           


    def assign_user(self, user):
        '''Assign a user a task'''
        if user not in self.assigned_to:
            self.assigned_to.append(user)    


    def complete_task(self):
        '''Marking the task as complete'''
        self.status = "Complete"


    def __str__(self):
        return f"Task ID: {self.id}, Task: {self.title}, Status: {self.status}"

    def __repr__(self):
        return f"Task(id={self.id!r}, title={self.title!r}, status={self.status!r})"


    @classmethod 
    def create_task(cls, data):
        return cls(data["title"], data["status"], data["assigned_to"])


    @classmethod
    def create_tasks(cls, tasks_data):
        tasks = []

        for  task_data in tasks_data:
            tasks.append(cls.create_task(task_data))

        return tasks    

