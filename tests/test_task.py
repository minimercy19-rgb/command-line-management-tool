from models.task import Task
from models.user import User
from utils.file_handler import save_data, load_data

user1 = User("Mercy", "mercy@gmail.com")
user2 = User("Alex", "alex@gmail.com")

users = [user1, user2]

tasks_data = [
    {
        "id": 1,
        "title": "Design login page",
        "status": "pending",
        "assigned_to": [user1.id, user2.id]
    },
    {
        "id": 2,
        "title": "Build database",
        "status": "completed",
        "assigned_to": [user2.id]
    }
]

# Create tasks using actual User objects
tasks = Task.create_tasks(tasks_data, users)

# Save tasks
save_data([task.to_dict() for task in tasks], "data/tasks.json")

# Load task dictionaries
saved_tasks = load_data("data/tasks.json")

# Reconstruct tasks using the users
loaded_tasks = Task.create_tasks(saved_tasks, users)

# Display reconstructed tasks
for task in loaded_tasks:
    print(task)
    print("Contributors:", task.assigned_to)
    print("Contributor IDs:", [user.id for user in task.assigned_to])