# API Contract: Console Todo App

## Task Management Operations

### Add Task
- **Operation**: Create a new task
- **Input**: title (string, required), description (string, optional)
- **Output**: task object with id, title, description, status
- **Success**: Task is added to the collection with unique ID and "incomplete" status
- **Errors**: Invalid input (title is empty)

### Get Task by ID
- **Operation**: Retrieve a specific task
- **Input**: taskId (integer, required)
- **Output**: task object with id, title, description, status
- **Success**: Task details returned
- **Errors**: Task not found

### Update Task
- **Operation**: Modify an existing task
- **Input**: taskId (integer, required), title (string, optional), description (string, optional)
- **Output**: updated task object
- **Success**: Task details updated
- **Errors**: Task not found, invalid input

### Delete Task
- **Operation**: Remove a task from collection
- **Input**: taskId (integer, required)
- **Output**: boolean indicating success
- **Success**: Task removed from collection
- **Errors**: Task not found

### List Tasks
- **Operation**: Retrieve all tasks
- **Input**: none
- **Output**: array of task objects
- **Success**: Array of all tasks returned

### Mark Task Complete/Incomplete
- **Operation**: Toggle task completion status
- **Input**: taskId (integer, required), status (string, required - "complete" or "incomplete")
- **Output**: updated task object
- **Success**: Task status updated
- **Errors**: Task not found, invalid status value