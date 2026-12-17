
from models.user import User
from models.project import Project
from models.task import Task
from utils.file_handler import save_all_data, load_all_data


def test_save_and_load_all_data(tmp_path, monkeypatch):
    # Use a temporary directory so our real data files remain untouched.
    monkeypatch.chdir(tmp_path)

    # Create the data directory inside the temporary location.
    (tmp_path / "data").mkdir()

    # Create a user
    user = User("Mercy", "mercy@gmail.com")

    # Create a project and connect it to the user
    project = Project(
        "Website",
        "Build a company website",
        "2027-01-20"
    )
    user.add_project(project)

    # Create a task and assign it to the user
    task = Task("Design homepage", assigned_to=[user])
    project.add_task(task)

    # Save everything
    save_all_data([user], [project], [task])

    # Loading everything back
    loaded_users, loaded_projects, loaded_tasks = load_all_data()

    # Check that the objects were reconstructed
    assert len(loaded_users) == 1
    assert len(loaded_projects) == 1
    assert len(loaded_tasks) == 1

    # Check user-project relationship
    assert loaded_projects[0] in loaded_users[0].projects

    # Check project-task relationship
    assert loaded_tasks[0] in loaded_projects[0].tasks

    # Check task-user relationship
    assert loaded_users[0] in loaded_tasks[0].assigned_to

    # Check that the original data was preserved
    assert loaded_users[0].name == "Mercy"
    assert loaded_projects[0].title == "Website"
    assert loaded_tasks[0].title == "Design homepage"
