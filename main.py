import argparse
import json

from rich.console import Console
from rich.table import Table

from models.project import Project
from models.task import Task
from models.user import User
from utils.storage import Storage


console = Console()
storage = Storage()


def find_user(users, user_id):
    for user in users:
        if user.id == user_id:
            return user
    raise ValueError(f"User with ID {user_id} was not found")


def find_project(user, title):
    for project in user.projects:
        if project.title.lower() == title.lower():
            return project
    raise ValueError(f"Project '{title}' was not found for {user.name}")


def add_user(args, users):
    user = User(args.name, args.email)
    users.append(user)
    storage.save(users)
    console.print(f"[green]Added user[/green] {user.name} (ID: {user.id})")


def list_users(args, users):
    table = Table(title="Users")
    table.add_column("ID", style="cyan")
    table.add_column("Name", style="bold")
    table.add_column("Email")
    for user in users:
        table.add_row(str(user.id), user.name, user.email)
    console.print(table)


def add_project(args, users):
    user = find_user(users, args.user_id)
    project = Project(args.title, args.description, user)
    user.add_project(project)
    storage.save(users)
    console.print(f"[green]Added project[/green] '{project.title}' for {user.name}")


def list_projects(args, users):
    user = find_user(users, args.user_id)
    table = Table(title=f"Projects for {user.name}")
    table.add_column("Title", style="bold")
    table.add_column("Description")
    table.add_column("Tasks")
    for project in user.projects:
        table.add_row(project.title, project.description, str(len(project.tasks)))
    console.print(table)


def add_task(args, users):
    user = find_user(users, args.user_id)
    project = find_project(user, args.project)
    task = Task(args.title, project)
    project.add_task(task)
    storage.save(users)
    console.print(f"[green]Added task[/green] '{task.title}' to '{project.title}'")


def complete_task(args, users):
    user = find_user(users, args.user_id)
    project = find_project(user, args.project)
    for task in project.tasks:
        if task.title.lower() == args.title.lower():
            task.complete()
            storage.save(users)
            console.print(f"[green]Completed task[/green] '{task.title}'")
            return
    raise ValueError(f"Task '{args.title}' was not found in '{project.title}'")


def list_tasks(args, users):
    user = find_user(users, args.user_id)
    project = find_project(user, args.project)
    table = Table(title=f"Tasks for {project.title}")
    table.add_column("Task", style="bold")
    table.add_column("Status")
    for task in project.tasks:
        status = "[green]Complete[/green]" if task.completed else "[yellow]Incomplete[/yellow]"
        table.add_row(task.title, status)
    console.print(table)


def build_parser():
    parser = argparse.ArgumentParser(description="Track users, projects, and tasks")
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_user_parser = subparsers.add_parser("add-user", help="Add a user")
    add_user_parser.add_argument("name")
    add_user_parser.add_argument("email")

    subparsers.add_parser("list-users", help="List users")

    add_project_parser = subparsers.add_parser("add-project", help="Add a project")
    add_project_parser.add_argument("user_id", type=int)
    add_project_parser.add_argument("title")
    add_project_parser.add_argument("description", nargs="?", default="")

    list_projects_parser = subparsers.add_parser("list-projects", help="List projects")
    list_projects_parser.add_argument("user_id", type=int)

    add_task_parser = subparsers.add_parser("add-task", help="Add a task")
    add_task_parser.add_argument("user_id", type=int)
    add_task_parser.add_argument("project", help="Project title")
    add_task_parser.add_argument("title", help="Task title")

    list_tasks_parser = subparsers.add_parser("list-tasks", help="List tasks")
    list_tasks_parser.add_argument("user_id", type=int)
    list_tasks_parser.add_argument("project", help="Project title")

    complete_parser = subparsers.add_parser("complete-task", help="Mark a task complete")
    complete_parser.add_argument("user_id", type=int)
    complete_parser.add_argument("project", help="Project title")
    complete_parser.add_argument("title", help="Task title")

    return parser


def main():
    args = build_parser().parse_args()
    users = storage.load()

    handlers = {
        "add-user": add_user,
        "list-users": list_users,
        "add-project": add_project,
        "list-projects": list_projects,
        "add-task": add_task,
        "list-tasks": list_tasks,
        "complete-task": complete_task,
    }

    try:
        handlers[args.command](args, users)
    except (ValueError, OSError, json.JSONDecodeError) as error:
        console.print(f"[red]Error:[/red] {error}")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
