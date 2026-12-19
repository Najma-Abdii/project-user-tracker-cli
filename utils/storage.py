import json
from pathlib import Path

from models.project import Project
from models.task import Task
from models.user import User


class Storage:
    def __init__(self, file_path="data/users.json"):
        self.file_path = Path(file_path)

    def save(self, users):
        """Save users, projects, and tasks to a JSON file."""
        self.file_path.parent.mkdir(parents=True, exist_ok=True)

        data = []
        for user in users:
            projects = []
            for project in user.projects:
                tasks = [
                    {"title": task.title, "completed": task.completed}
                    for task in project.tasks
                ]
                projects.append(
                    {
                        "title": project.title,
                        "description": project.description,
                        "tasks": tasks,
                    }
                )
            data.append(
                {"id": user.id, "name": user.name, "email": user.email, "projects": projects}
            )

        with self.file_path.open("w", encoding="utf-8") as file:
            json.dump(data, file, indent=2)

    def load(self):
        """Load users, projects, and tasks from JSON, or return an empty list."""
        if not self.file_path.exists():
            return []

        with self.file_path.open("r", encoding="utf-8") as file:
            data = json.load(file)

        users = []
        for user_data in data:
            user = User(user_data["name"], user_data["email"])
            user.id = user_data.get("id", user.id)

            for project_data in user_data.get("projects", []):
                project = Project(
                    project_data["title"],
                    project_data.get("description", ""),
                    user,
                )
                for task_data in project_data.get("tasks", []):
                    task = Task(task_data["title"], project)
                    task.completed = bool(task_data.get("completed", False))
                    project.add_task(task)
                user.add_project(project)

            users.append(user)

        if users:
            User.next_id = max(user.id for user in users) + 1
        return users
