class Project:
    def __init__(self, title: str, description: str = "", owner=None):
        if not isinstance(title, str):
            raise TypeError("title must be a string")
        if not title.strip():
            raise ValueError("title cannot be empty")

        self.title = title.strip()
        self.description = description.strip() if isinstance(description, str) else ""
        self.owner = owner
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)
        task.project = self

    def __repr__(self) -> str:
        return f"Project(title={self.title!r}, description={self.description!r})"
