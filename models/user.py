class Person:
    def __init__(self, name: str):
        if not isinstance(name, str):
            raise TypeError("name must be a string")
        if not name.strip():
            raise ValueError("name cannot be empty")
        self.name = name.strip()

    def __str__(self) -> str:
        return self.name

    def __repr__(self) -> str:
        return f"Person(name={self.name!r})"


class User(Person):
    next_id = 1
    def __init__(self, name: str, email:str):
        super().__init__(name)
        if not isinstance(email, str):
            raise TypeError("email must be a string")
        if not email.strip():
            raise ValueError("email cannot be empty")
        self._email = email.strip()
        self.id = User.next_id
        self.projects = []
        User.next_id += 1

    @property
    def email(self) -> str:
        return self._email

    @email.setter
    def email(self, value):
        if not isinstance(value, str):
            raise TypeError("email must be a string")
        if not value.strip():
            raise ValueError("email cannot be empty")
        self._email = value.strip()

    def add_project(self, project):
        self.projects.append(project)
        project.owner = self

    def __repr__(self) -> str:
        return f"User(name={self.name!r}, email={self.email!r})"
