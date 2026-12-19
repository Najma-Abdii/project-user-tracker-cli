from models.project import Project
from models.task import Task
from models.user import User
from utils.storage import Storage


def test_save_and_load(tmp_path):
    file_path = tmp_path / "users.json"
    storage = Storage(file_path)

    user = User("Najma", "najma@example.com")
    project = Project("CLI", "Build a CLI", user)
    task = Task("Add storage", project)
    task.complete()
    project.add_task(task)
    user.add_project(project)

    storage.save([user])
    loaded = storage.load()

    assert len(loaded) == 1
    assert loaded[0].name == "Najma"
    assert loaded[0].projects[0].title == "CLI"
    assert loaded[0].projects[0].tasks[0].title == "Add storage"
    assert loaded[0].projects[0].tasks[0].completed is True
