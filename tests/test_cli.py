
import sys
import main as cli

from models.user import User
from models.project import Project
from models.task import Task


def test_add_user_command(monkeypatch, capsys):
    # Simulate an empty application
    monkeypatch.setattr(
        cli,
        "load_all_data",
        lambda: ([], [], [])
    )

    # Capture saved data instead of writing to JSON files
    saved = {}

    def fake_save(users, projects, tasks):
        saved["users"] = users

    monkeypatch.setattr(cli, "save_all_data", fake_save)

    # Simulate the terminal command
    monkeypatch.setattr(
        sys,
        "argv",
        [
            "main.py",
            "add-user",
            "--name", "Mercy",
            "--email", "mercy@gmail.com"
        ]
    )

    cli.main()

    output = capsys.readouterr().out

    assert "created successfully" in output
    assert len(saved["users"]) == 1
    assert saved["users"][0].name == "Mercy"


def test_add_project_command(monkeypatch, capsys):
    user = User("Mercy", "mercy@gmail.com")

    monkeypatch.setattr(
        cli,
        "load_all_data",
        lambda: ([user], [], [])
    )

    saved = {}

    def fake_save(users, projects, tasks):
        saved["projects"] = projects

    monkeypatch.setattr(cli, "save_all_data", fake_save)

    monkeypatch.setattr(
        sys,
        "argv",
        [
            "main.py",
            "add-project",
            "--title", "Website",
            "--description", "Build a website",
            "--due-date", "2027-01-20",
            "--user-id", str(user.id)
        ]
    )

    cli.main()

    output = capsys.readouterr().out

    assert "created successfully" in output
    assert len(saved["projects"]) == 1
    assert saved["projects"][0] in user.projects


def test_complete_task_command(monkeypatch, capsys):
    task = Task("Design login page")

    monkeypatch.setattr(
        cli,
        "load_all_data",
        lambda: ([], [], [task])
    )

    monkeypatch.setattr(
        cli,
        "save_all_data",
        lambda users, projects, tasks: None
    )

    monkeypatch.setattr(
        sys,
        "argv",
        [
            "main.py",
            "complete-task",
            "--task-id", str(task.id)
        ]
    )

    cli.main()

    output = capsys.readouterr().out

    assert task.status == "completed"
    assert "marked as completed" in output
