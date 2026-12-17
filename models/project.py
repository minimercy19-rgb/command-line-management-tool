from datetime import datetime

class Project:
    project_count = 0
    def __init__(self, title, description, due_date, project_id=None):
        self.title = title
        self.description = description
        self.due_date = due_date
        self.tasks = []

        if project_id is None:
            Project.project_count += 1
            self.id = Project.project_count
        else:
            self.id = project_id
            Project.project_count = max(Project.project_count, project_id)   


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
        return f"Project ID: {self.id},\n Project: {self.title},\n Description: {self.description},\n Due: {self.due_date}\n"

    def __repr__(self):
        return f"Project(id={self.id!r},\n title={self.title!r},\n due_date={self.due_date!r}\n)"

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "due_date": self.due_date.isoformat(),
            "tasks": [task.id for task in self.tasks]
        }


    @classmethod
    def create_project(cls, data, tasks):
        project_tasks = []

        for task_id in data.get("tasks", []):
            for task in tasks:
                if task.id == task_id:
                    project_tasks.append(task)
                    break
        project = cls(data["title"], data["description"], data["due_date"], project_id=data.get("id")) 

        project.tasks = project_tasks

        return project 


    @classmethod
    def create_projects(cls, projects_data, tasks):
        projects = [] 

        for project_data in projects_data:
            projects.append(cls.create_project(project_data, tasks))

        return projects    