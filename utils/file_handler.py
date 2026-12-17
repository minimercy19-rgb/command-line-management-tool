
import json


def save_data(data, filename):
    """Save data to a JSON file."""
    try:
        with open(filename, "w") as file:
            json.dump(data, file, indent=4)

    except (OSError, TypeError) as error:
        print(f"Error saving data: {error}")


def load_data(filename):
    """Load data from a JSON file."""
    try:
        with open(filename, "r") as file:
            return json.load(file)

    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        print("Error: The JSON file is invalid or corrupted!")
        return []

    except OSError as error:
        print(f"Error loading data: {error}")
        return []


def save_all_data(users, projects, tasks):
    """Save all users, projects and tasks."""
    save_data(
        [user.to_dict() for user in users],
        "data/users.json"
    )

    save_data(
        [project.to_dict() for project in projects],
        "data/projects.json"
    )

    save_data(
        [task.to_dict() for task in tasks],
        "data/tasks.json"
    )


def load_all_data():
    """Load all data and restore object relationships."""

    from models.user import User
    from models.task import Task
    from models.project import Project

    # Load saved dictionaries
    users_data = load_data("data/users.json")
    tasks_data = load_data("data/tasks.json")
    projects_data = load_data("data/projects.json")

    # Reconstructing users first
    users = User.create_users(users_data, [])

    # Reconstructing tasks using actual User objects
    tasks = Task.create_tasks(tasks_data, users)

    # Reconstructing projects using actual Task objects
    projects = Project.create_projects(projects_data, tasks)

    # Projects relationships
    for user_data in users_data:
        for user in users:
            if user.id == user_data["id"]:
                for project_id in user_data.get("projects", []):
                    for project in projects:
                        if project.id == project_id:
                            user.add_project(project)
                            break
                break

    return users, projects, tasks
