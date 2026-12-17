from models.project import Project
from models.task import Task
from utils.file_handler import save_data, load_data

# Sample project data
projects_data = [
    {
        "id": 1,
        "title": "Library Management System",
        "description": "Develop a library application",
        "due_date": "2026-12-20"
    },
    {
        "id": 2,
        "title": "Student Management System",
        "description": "Manage student records",
        "due_date": "2026-12-25"
    }
]

# Sample task data
tasks_data = [
    {
        "id": 1,
        "title": "Design login page",
        "status": "pending",
        "assigned_to": []
    },
    {
        "id": 2,
        "title": "Build database",
        "status": "completed",
        "assigned_to": []
    }
]

# Create Task objects
tasks = Task.create_tasks(tasks_data, [])

# Create Project objects
projects = Project.create_projects(projects_data, tasks)

# Attach tasks to projects
projects[0].add_task(tasks[0])
projects[0].add_task(tasks[1])

# Display projects before saving
print("PROJECTS BEFORE SAVING")

for project in projects:
    print(project)
    print("Tasks:", project.tasks)

# Save projects to JSON
save_data(
    [project.to_dict() for project in projects],
    "data/projects.json"
)

# Load project dictionaries
saved_projects = load_data("data/projects.json")

# Reconstruct projects with their tasks
loaded_projects = Project.create_projects(saved_projects, tasks)

# Display reconstructed projects
print("\nPROJECTS AFTER LOADING")

for project in loaded_projects:
    print(project)
    print("Tasks:", project.tasks)
    print("Task IDs:", [task.id for task in project.tasks])
