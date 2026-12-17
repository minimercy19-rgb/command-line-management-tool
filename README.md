# Project Management CLI Tool

A Python command-line application for managing users, projects, and tasks. The application uses object-oriented programming, JSON file storage, and an interactive terminal interface.

## Features

- Create and manage users.
- Create projects and assign them to users.
- Create tasks and assign multiple users as contributors.
- Mark tasks as completed.
- List all projects or filter projects by user.
- Persist application data using JSON files.
- Display project information using Rich tables.
- Record application events and errors using Python logging.
- Validate user input to prevent invalid data.

## Technologies Used

- Python
- Object-Oriented Programming (OOP)
- Argparse
- JSON
- Rich
- Logging
- Pytest

## Project Structure

```text
command-line-management-tool/
├── data/
│   ├── users.json
│   ├── projects.json
│   └── tasks.json
├── models/
│   ├── person.py
│   ├── user.py
│   ├── project.py
│   └── task.py
├── tests/
│   ├── test_cli.py
│   ├── test_persistence.py
│   ├── test_project.py
│   ├── test_task.py
│   └── test_user.py
├── utils/
│   ├── file_handler.py
│   └── logger.py
├── main.py
├── Pipfile
├── Pipfile.lock
├── pytest.ini
└── README.md
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/minimercy19-rgb/command-line-management-tool.git
```

2. Navigate into the project:

```bash
cd command-line-management-tool
```

3. Install dependencies using Pipenv:

```bash
pipenv install
```

4. Activate the virtual environment:

```bash
pipenv shell
```

## Usage

Run the application using:

```bash
python main.py --help
```

### Add a user

```bash
python main.py add-user --name "Jane" --email "jane@gmail.com"
```

### Add a project

```bash
python main.py add-project --title "Website" --description "Build a company website" --due-date 2027-01-20 --user-id 1
```

### Add a task

```bash
python main.py add-task --title "Design homepage" --project-id 1 --user-ids 1 2
```

### List projects

```bash
python main.py list-projects
```

Filter projects by user:

```bash
python main.py list-projects --user-id 1
```

### Complete a task

```bash
python main.py complete-task --task-id 1
```

## Data Persistence

The application stores users, projects, and tasks in separate JSON files inside the `data/` directory.

Data is loaded when the application starts and saved when changes are made.

Object relationships are reconstructed when loading the stored data.

## Logging

Application events and errors are recorded in `app.log`.

The log records include timestamps, severity levels, and descriptions of application activities.

## Running Tests

Run all tests:

```bash
pytest -v
```

The test suite covers model creation, validation, relationships, persistence, and CLI commands.


## Future Improvements

- Add functionality to update and delete projects and users.
- Improve error handling for file storage.
- Add more advanced project and task filtering.
