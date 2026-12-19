class Task:
    def __init__(self, title: str, project=None):
        if not isinstance(title, str):
            raise TypeError("title must be a string")
        if not title.strip():
            raise ValueError("title cannot be empty")

        self.title = title.strip()
        self.project = project
        self.completed = False

    def complete(self) -> None:
        """Mark this task as complete."""
        self.completed = True

    def __repr__(self) -> str:
        status = "completed" if self.completed else "incomplete"
        return f"Task(title={self.title!r}, status={status!r})"
