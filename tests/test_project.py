import pytest
from datetime import date
from models.project import Project
from models.task import Task


def test_project_creation():
    project = Project(
        "Website",
        "Build a company website",
        "2027-01-20"
    )

    assert project.title == "Website"
    assert project.description == "Build a company website"
    assert project.due_date == date(2027, 1, 20)
    assert project.tasks == []


def test_project_rejects_empty_title():
    with pytest.raises(ValueError):
        Project("", "Website description", "2027-01-20")


def test_project_rejects_invalid_date():
    with pytest.raises(ValueError):
        Project("Website", "Description", "20-01-2027")


def test_project_add_task():
    project = Project("Website", "Build a website", "2027-01-20")
    task = Task("Design homepage")

    project.add_task(task)

    assert task in project.tasks


def test_project_to_dict():
    project = Project(
        "Website",
        "Build a company website",
        "2027-01-20"
    )

    project_data = project.to_dict()

    assert project_data["title"] == "Website"
    assert project_data["description"] == "Build a company website"
    assert project_data["due_date"] == "2027-01-20"
    assert project_data["tasks"] == []