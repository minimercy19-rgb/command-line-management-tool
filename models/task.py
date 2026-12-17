from models.user import User

class Task:
    task_count = 0
    def __init__(self, title, status="pending", assigned_to=None, task_id=None):
        self.title = title
        self.status = status
        self.assigned_to = assigned_to if assigned_to is not None else []
        
        if task_id is None:
            Task.task_count += 1
            self.id = Task.task_count
        else:
            self.id = task_id
            Task.task_count = max(Task.task_count, task_id)   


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
        self.status = "completed"


    def __str__(self):
        return f"Task ID: {self.id},\n Task: {self.title},\n Status: {self.status}\n"

    def __repr__(self):
        return f"Task(id={self.id!r},\n title={self.title!r}\n, status={self.status!r}\n)"

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "status": self.status,
            "assigned_to": [user.id for user in self.assigned_to]
        }


    @classmethod 
    def create_task(cls, data, users):
        assigned_users = []

        for user_id in data["assigned_to"]:
            for  user in users:
                if user.id == user_id:
                    assigned_users.append(user)
                    break

        return cls(data["title"], data["status"], assigned_users, task_id=data.get("id"))



    @classmethod
    def create_tasks(cls, tasks_data, users):
        tasks = []

        for  task_data in tasks_data:
            tasks.append(cls.create_task(task_data, users))

        return tasks    

