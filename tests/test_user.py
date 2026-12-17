
from models.user import User
from models.person import Person
from models.project import Project
from utils.file_handler import save_data, load_data

# Sample user data
users_data = [
    {"id": 1, "name": "Mercy", "email": "mercy@gmail.com"},
    {"id": 2, "name": "Moses", "email": "moses@gmail.com"},
    {"id": 3, "name": "Alex", "email": "alex@gmail.com"},
    {"id": 4, "name": "Jane", "email": "jane@gmail.com"}
]

# Sample project data
projects_data = [
    {
        "id": 1,
        "title": "Library Management System",
        "description": "Develop a library application",
        "due_date": "2026-12-20",
        "tasks": []
    },
    {
        "id": 2,
        "title": "Student Management System",
        "description": "Manage student records",
        "due_date": "2026-12-25",
        "tasks": []
    }
]

# Create projects
projects = Project.create_projects(projects_data, [])

# Create users
users = User.create_users(users_data, projects)

# Assign projects to users
users[0].add_project(projects[0])
users[1].add_project(projects[1])
users[2].add_project(projects[0])

# Display users
print("USERS BEFORE SAVING")

for user in users:
    print(user)
    print("Projects:", user.projects)

# Save users
save_data([user.to_dict() for user in users], "data/users.json")

# Load saved user dictionaries
saved_users = load_data("data/users.json")

# Reconstruct users with projects
loaded_users = User.create_users(saved_users, projects)

# Display reconstructed users
print("\nUSERS AFTER LOADING")

for user in loaded_users:
    print(user)
    print("Projects:", user.projects)
    print("Project IDs:", [project.id for project in user.projects])

print("\nRestored user count:", User.user_count)
print("First user's type:", type(loaded_users[0]))
