from models.person import Person

class User(Person):
    user_count = 0
    def __init__(self, name, email):
        super().__init__(name)
        self.email = email
        self.projects = []

        User.user_count += 1
        self.id = User.user_count
    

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
        return f"User ID :{self.id}, User: {self.name}, Email: {self.email}"

    def __repr__(self):
        return f"User(id={self.id!r}, name={self.name!r}, email={self.email!r})"


    @classmethod
    def create_user(cls, data):
        return cls(data["name"], data["email"])


    @classmethod
    def create_users(cls, users_data):
        users = []

        for user_data in users_data:
            users.append(cls.create_user(user_data))

        return users

