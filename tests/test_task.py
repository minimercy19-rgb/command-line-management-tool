import pytest
from models.task import Task
from models.user import User


def test_task_creation():
    task = Task("Design login page")

    assert task.title == "Design login page"
    assert task.status == "pending"
    assert task.assigned_to == []


def test_task_completion():
    task = Task("Design login page")

    task.complete_task()

    assert task.status == "completed"


def test_task_rejects_invalid_status():
    with pytest.raises(ValueError):
        Task("Design login page", status="in progress")


def test_task_assign_user():
    task = Task("Design login page")
    user = User("Mercy", "mercy@gmail.com")

    task.assign_user(user)

    assert user in task.assigned_to


def test_task_to_dict():
    user = User("Mercy", "mercy@gmail.com")
    task = Task("Design login page", assigned_to=[user])

    task_data = task.to_dict()

    assert task_data["title"] == "Design login page"
    assert task_data["status"] == "pending"
    assert task_data["assigned_to"] == [user.id]