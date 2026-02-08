# Data Model: Console Todo App

## Task Entity

### Attributes
- **id** (int): Unique identifier for the task; auto-generated
- **title** (str): Brief description of the task; required field
- **description** (str): Detailed explanation of the task; optional field, can be empty
- **status** (str): Indicates completion status; values: "incomplete", "complete"; default: "incomplete"

### Relationships
- No relationships with other entities (standalone entity)

### Validation Rules
- Title must not be empty or None
- ID must be unique within the task collection
- Status must be one of the allowed values: "incomplete", "complete"

### State Transitions
- From "incomplete" to "complete" when marked as complete
- From "complete" to "incomplete" when marked as incomplete (re-opening task)

## In-Memory Storage

### Collection
- **tasks** (dict): Dictionary with task ID as key and Task object as value
- **next_id** (int): Counter to generate unique IDs for new tasks

### Operations
- Add task: Insert task with new unique ID
- Get task: Retrieve task by ID
- Update task: Modify existing task by ID
- Delete task: Remove task by ID
- List tasks: Return all tasks in the collection