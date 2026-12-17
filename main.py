
import argparse

from rich.console import Console
from rich.table import Table

from utils.logger import logger
from models.user import User
from models.project import Project
from models.task import Task
from utils.file_handler import load_all_data, save_all_data

console = Console()

def main():
    # Create the main parser
    parser = argparse.ArgumentParser(
        description="Command Line Project Management Tool"
    )

    # Create subparsers
    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    # Add user command
    add_user_parser = subparsers.add_parser(
        "add-user",
        help="Add a new user"
    )
    add_user_parser.add_argument("--name", required=True)
    add_user_parser.add_argument("--email", required=True)

    # Add project command
    add_project_parser = subparsers.add_parser(
        "add-project",
        help="Create a new project"
    )
    add_project_parser.add_argument("--title", required=True)
    add_project_parser.add_argument("--description", required=True)
    add_project_parser.add_argument("--due-date", required=True)
    add_project_parser.add_argument(
        "--user-id",
        type=int,
        required=True
    )

    # Add task command
    add_task_parser = subparsers.add_parser(
        "add-task",
        help="Add a task to a project"
    )
    add_task_parser.add_argument("--title", required=True)
    add_task_parser.add_argument(
        "--project-id",
        type=int,
        required=True
    )
    add_task_parser.add_argument(
        "--user-ids",
        type=int,
        nargs="+",
        required=True
    )

    # List projects command
    list_projects_parser = subparsers.add_parser(
        "list-projects",
        help="Display all projects"
    )
    list_projects_parser.add_argument(
        "--user-id",
        type=int
    )

    # Complete task command
    complete_task_parser = subparsers.add_parser(
        "complete-task",
        help="Mark a task as completed"
    )
    complete_task_parser.add_argument(
        "--task-id",
        type=int,
        required=True
    )

    # Read the user's command
    args = parser.parse_args()

    # Load existing data
    users, projects, tasks = load_all_data()

    # Execute the selected command

    if args.command == "add-user":
        try:
            user = User(args.name, args.email)
            users.append(user)

            save_all_data(users, projects, tasks)

            logger.info("User created: %s (ID: %s)", user.name, user.id)

            print(f"User '{user.name}' created successfully!")
            print(user)

        except (ValueError, TypeError) as error:
            logger.error("User creation failed: %s", error)
            print(f"Error creating user: {error}")

    elif args.command == "add-project":
        user = next(
            (user for user in users if user.id == args.user_id),
            None
        )

        if user is None:
            print(f"User with ID {args.user_id} was not found.")
            return

        try:
            project = Project(
                args.title,
                args.description,
                args.due_date
            )

            projects.append(project)
            user.add_project(project)

            save_all_data(users, projects, tasks)

            logger.info("Project created: %s (ID: %s)", project.title, project.id)

            print(f"Project '{project.title}' created successfully!")
            print(f"Assigned to: {user.name}")

        except (ValueError, TypeError) as error:
            logger.error("Project creation failed: %s", error)
            print(f"Error creating project: {error}")

    elif args.command == "add-task":
        project = next(
            (project for project in projects
             if project.id == args.project_id),
            None
        )

        if project is None:
            print(f"Project with ID {args.project_id} was not found.")
            return

        assigned_users = []

        for user_id in args.user_ids:
            user = next(
                (user for user in users if user.id == user_id),
                None
            )

            if user is None:
                print(f"User with ID {user_id} was not found.")
                return

            assigned_users.append(user)

        try:
            task = Task(
                args.title,
                assigned_to=assigned_users
            )

            tasks.append(task)
            project.add_task(task)

            save_all_data(users, projects, tasks)

            logger.info("Task created: %s (ID: %s)", task.title, task.id)

            print(f"Task '{task.title}' created successfully!")
            print(f"Added to project: {project.title}")

        except (ValueError, TypeError) as error:
            logger.error("Task creation failed: %s", error)
            print(f"Error creating task: {error}")


    elif args.command == "list-projects":
        if args.user_id is not None:
            user = next(
                (user for user in users if user.id == args.user_id),
                None
            )

            if user is None:
                console.print(
                    f"[red]User with ID {args.user_id} was not found.[/red]"
                )
                return

            projects_to_display = user.projects
        else:
            projects_to_display = projects

        if not projects_to_display:
            console.print("[yellow]No projects found.[/yellow]")
            return

        # Create a Rich table
        table = Table(
            title="Project Management Dashboard",
            show_header=True,
            header_style="bold cyan"
        )

        table.add_column("ID", justify="center")
        table.add_column("Project")
        table.add_column("Description")
        table.add_column("Due Date")
        table.add_column("Tasks")

        # Add project information
        for project in projects_to_display:

            if project.tasks:
                task_details = "\n".join(
                    f"{task.title} [{task.status}]"
                    for task in project.tasks
                )
            else:
                task_details = "No tasks yet"

            table.add_row(
                str(project.id),
                project.title,
                project.description,
                str(project.due_date),
                task_details
            )

        console.print(table)

    elif args.command == "complete-task":
        task = next(
            (task for task in tasks if task.id == args.task_id),
            None
        )

        if task is None:
            print(f"Task with ID {args.task_id} was not found.")
            return

        task.complete_task()

        save_all_data(users, projects, tasks)

        logger.info("Task completed: %s (ID: %s)", task.title, task.id)

        print(f"Task '{task.title}' marked as completed!")


if __name__ == "__main__":
    main()
