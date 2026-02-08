# Console Todo App

A simple console-based todo application that allows users to manage their tasks through a command-line interface.

## Features

- Add new tasks with title and description
- View all tasks with status indicators
- Update existing task details
- Delete tasks
- Mark tasks as complete/incomplete

## Requirements

- Python 3.13+

## Installation

1. Clone the repository
2. Navigate to the project directory
3. Install dependencies: `pip install -e .` or use `uv` if available

## Usage

Run the application with:

```bash
python -m src.cli.main
```

Or if installed as a package:

```bash
todo-app
```

## Development

- Run tests: `pytest`
- Code follows PEP 8 style guidelines
- All functionality is traceable to spec and plan documents

## Architecture

The application follows a layered architecture:

- **Models** (`src/models/`): Data structures and in-memory storage
- **Services** (`src/services/`): Business logic
- **CLI** (`src/cli/`): User interface
- **Lib** (`src/lib/`): Utility functions