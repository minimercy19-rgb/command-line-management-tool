
from models.user import User
from models.project import Project
from models.task import Task
from utils.file_handler import save_all_data, load_all_data


# Create users
user1 = User("Mercy", "mercy@gmail.com")
user2 = User("Alex", "alex@gmail.com")

users = [user1, user2]


# Create tasks
task1 = Task("Design login page", assigned_to=[user1, user2])
task2 = Task("Build database", status="completed", assigned_to=[user2])

tasks = [task1, task2]


# Create projects
project1 = Project(
    "Library Management System",
    "Develop a library application",
    "2026-12-20"
)

project2 = Project(
    "Student Management System",
    "Manage student records",
    "2026-12-25"
)

projects = [project1, project2]


# Connecting tasks to projects
project1.add_task(task1)
project1.add_task(task2)


# Connecting projects to users
user1.add_project(project1)
user2.add_project(project2)


# Save all data
save_all_data(users, projects, tasks)


# Load all data
loaded_users, loaded_projects, loaded_tasks = load_all_data()


# loaded users
print("\nLOADED USERS")

for user in loaded_users:
    print(user)
    print("Projects:", user.projects)


# loaded projects
print("\nLOADED PROJECTS")

for project in loaded_projects:
    print(project)
    print("Tasks:", project.tasks)


# loaded tasks
print("\nLOADED TASKS")

for task in loaded_tasks:
    print(task)
    print("Contributors:", task.assigned_to)


# Verify relationships
print("\nRELATIONSHIP CHECKS")

print(
    "Mercy's project IDs:",
    [project.id for project in loaded_users[0].projects]
)

print(
    "First project's task IDs:",
    [task.id for task in loaded_projects[0].tasks]
)

print(
    "First task's contributor IDs:",
    [user.id for user in loaded_tasks[0].assigned_to]
)

print(
    "Same User object:",
    loaded_tasks[0].assigned_to[0] is loaded_users[0]
)
