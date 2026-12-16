from models.task import Task
from models.user import User

user1 = User("Mercy", "mercy@gmail.com")
user2 = User("Alex", "alex@gmail.com")
tasks_data = [
    {
        "title": "Design login page",
        "status": "pending",
        "assigned_to": []
    },
    {
        "title": "Build database",
        "status": "completed",
        "assigned_to": []
    }
]

tasks = Task.create_tasks(tasks_data)

for task in tasks:
    print(task)

tasks[0].assigned_to = [user1, user2]

print(tasks[0].assigned_to) 