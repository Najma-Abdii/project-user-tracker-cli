# Project User Tracker CLI

A Python command-line application for tracking users, projects, and tasks. Data is stored in `data/users.json` and displayed in formatted tables with Rich.

## Requirements

- Python 3.9 or newer
- pip

## Installation

```bash
git clone https://github.com/Najma-Abdii/project-user-tracker-cli.git
cd project-user-tracker-cli
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Run

Add a user:

```bash
python main.py add-user "Alex Smith" alex@example.com
```

List users:

```bash
python main.py list-users
```

Add a project:

```bash
python main.py add-project 1 "Portfolio" "Build a personal portfolio"
```

List projects:

```bash
python main.py list-projects 1
```

Add a task:

```bash
python main.py add-task 1 "Portfolio" "Create homepage"
```

List tasks:

```bash
python main.py list-tasks 1 "Portfolio"
```

Mark a task complete:

```bash
python main.py complete-task 1 "Portfolio" "Create homepage"
```

## Tests

```bash
python -m pip install pytest
python -m pytest
```
