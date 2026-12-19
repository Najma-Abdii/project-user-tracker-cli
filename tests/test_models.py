import pytest

from models.project import Project
from models.task import Task
from models.user import User


def test_user_validation():
    with pytest.raises(ValueError):
        User("", "test@example.com")


def test_add_project():
    user = User("Najma", "najma@example.com")
    project = Project("Tracker", "Track projects", user)
    user.add_project(project)

    assert project.owner is user
    assert project in user.projects


def test_add_task_and_complete():
    project = Project("Tracker", "Track projects", None)
    task = Task("Write tests", project)
    project.add_task(task)

    assert task in project.tasks
    assert task.completed is False

    task.complete()
    assert task.completed is True
