from datetime import datetime

class Project:
    project_count = 0
    def __init__(self, title, description, due_date):
        self.title = title
        self.description = description
        self.due_date = due_date
        self.tasks = []

        Project.project_count += 1
        self.id = Project.project_count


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
    def description(self):
        return self._description 


    @description.setter
    def description(self, value):
        if not isinstance(value, str):
            raise TypeError("Description must be a string!")

        if not value.strip():
            raise ValueError("Description cannot be empty!")

        self._description = value


    @property
    def due_date(self):
        return self._due_date


    @due_date.setter
    def due_date(self, value):
        if not isinstance(value, str):
            raise TypeError("Due date must be string!")

        try:
            self._due_date = datetime.strptime(value, "%Y-%m-%d").date() 

        except ValueError:
            raise ValueError("Date must follow YYYY-MM-DD format!")     


    def add_task(self, task):
        '''Adding a task'''
        return self.tasks.append(task)    


    def list_tasks(self):
        '''List of all the tasks in the project'''
        return self.tasks


    def __str__(self):
        return f"Project ID: {self.id}, Project: {self.title}, Description: {self.description}, Due: {self.due_date}"

    def __repr__(self):
        return f"Project(id={self.id!r}, title={self.title!r}, due_date={self.due_date!r})"


    @classmethod
    def create_project(cls, data):
        return cls(data["title"], data["description"], data["due_date"])  


    @classmethod
    def create_projects(cls, projects_data):
        projects = [] 

        for project_data in projects_data:
            projects.append(cls.create_project(project_data))

        return projects    