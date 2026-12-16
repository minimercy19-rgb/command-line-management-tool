from models.project import Project

projects_data = [
    {
        "title": "Library Management System",
        "description": "Develop a library application",
        "due_date": "2026-12-20"
    },
    {
        "title": "Student Management System",
        "description": "Manage student records",
        "due_date": "2026-12-25"
    }
]

projects = Project.create_projects(projects_data)

for project in projects:
    print(project)