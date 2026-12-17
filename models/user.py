from models.person import Person
 

class User(Person):
    user_count = 0
    def __init__(self, name, email, user_id=None):
        super().__init__(name)
        self.email = email
        self.projects = []

        if user_id is None:
            User.user_count += 1
            self.id = User.user_count
        else:
            self.id = user_id  
            User.user_count = max(User.user_count, user_id)  
    

    @property
    def email(self):
        return self._email


    @email.setter
    def email(self, value):
        if not isinstance(value, str):
            raise TypeError("Email must be a string!")

        if not value.strip():
            raise ValueError("Email must not be empty!") 

        if "@" not in value:
            raise ValueError("Invalid email address!")

        self._email = value
 

    def add_project(self, project):
        '''Adding a project'''
        self.projects.append(project)  


    def list_projects(self):
        '''A list of all the projects'''
        return self.projects


    def __str__(self):
        return f"User ID :{self.id},\n User: {self.name},\n Email: {self.email}\n"

    def __repr__(self):
        return f"User(id={self.id!r},\n name={self.name!r},\n email={self.email!r}\n)"

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "projects": [project.id for project in self.projects]
        }


    @classmethod
    def create_user(cls, data, projects):
        user_projects = []

        for project_id in data.get("projects", []):
            for project in projects:
                if project.id == project_id:
                    user_projects.append(project)
                    break
        
        user = cls(data["name"], data["email"], user_id=data.get("id"))

        user.projects = user_projects  

        return user


    @classmethod
    def create_users(cls, users_data, projects):
        users = []

        for user_data in users_data:
            users.append(cls.create_user(user_data, projects))

        return users

