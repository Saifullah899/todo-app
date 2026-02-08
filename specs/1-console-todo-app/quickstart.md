# Quickstart Guide: Console Todo App

## Prerequisites
- Python 3.13+ installed

## Setup
1. Clone the repository
2. Navigate to the project directory
3. Install the package: `pip install -e .` (or use `uv` if available)

## Running the Application
1. Execute: `python -m src.cli.main`
2. Alternatively, if installed as a package: `todo-app`
3. The application will start with an interactive menu

## Using the Application
1. Select options from the numbered menu
2. Follow the prompts to enter task details
3. Available operations:
   - Add a new task
   - View all tasks
   - Update a task
   - Delete a task
   - Mark a task as complete/incomplete

## Example Usage
```
Welcome to the Console Todo Application!

========================================
         CONSOLE TODO APPLICATION
========================================
1. Add Task
2. View All Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete/Incomplete
6. Exit
----------------------------------------
Enter your choice (1-6): 1

--- ADD NEW TASK ---
Enter task title: Buy groceries
Enter task description (optional): Milk, bread, eggs
Task added successfully with ID: 1

========================================
         CONSOLE TODO APPLICATION
========================================
1. Add Task
2. View All Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete/Incomplete
6. Exit
----------------------------------------
Enter your choice (1-6): 2

--- ALL TASKS ---
○ ID: 1 | Title: Buy groceries | Description: Milk, bread, eggs | Status: incomplete
```

## Development
- Run tests: `pytest`
- Code follows PEP 8 style guidelines
- All functionality is traceable to spec and plan documents