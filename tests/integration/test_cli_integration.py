"""
Integration tests for the CLI functionality.
"""

import io
import sys
from unittest.mock import patch
from src.models.task import tasks
from src.cli.main import handle_add_task, handle_view_tasks


def setup_function(function):
    """Reset the in-memory storage before each test."""
    tasks.clear()


def test_handle_add_task_success():
    """Test adding a task through the CLI handler."""
    # Mock user input
    user_inputs = iter(["Test Title", "Test Description"])
    
    def mock_input(prompt):
        return next(user_inputs)
    
    # Capture printed output
    captured_output = io.StringIO()
    
    with patch('builtins.input', side_effect=mock_input), \
         patch('sys.stdout', new=captured_output):
        handle_add_task()
    
    # Verify the task was added to the storage
    assert len(tasks) == 1
    task = list(tasks.values())[0]
    assert task.title == "Test Title"
    assert task.description == "Test Description"
    assert task.status == "incomplete"
    
    # Verify the success message was printed
    output = captured_output.getvalue()
    assert "Task added successfully" in output


def test_handle_add_task_without_description():
    """Test adding a task without description through the CLI handler."""
    # Mock user input
    user_inputs = iter(["Test Title", ""])  # Empty description
    
    def mock_input(prompt):
        return next(user_inputs)
    
    # Capture printed output
    captured_output = io.StringIO()
    
    with patch('builtins.input', side_effect=mock_input), \
         patch('sys.stdout', new=captured_output):
        handle_add_task()
    
    # Verify the task was added to the storage
    assert len(tasks) == 1
    task = list(tasks.values())[0]
    assert task.title == "Test Title"
    assert task.description == ""  # Empty description
    assert task.status == "incomplete"
    
    # Verify the success message was printed
    output = captured_output.getvalue()
    assert "Task added successfully" in output


def test_handle_add_task_empty_title_error():
    """Test that adding a task with empty title shows an error."""
    # Mock user input
    user_inputs = iter(["", "Test Description"])  # Empty title
    
    def mock_input(prompt):
        return next(user_inputs)
    
    # Capture printed output
    captured_output = io.StringIO()
    
    with patch('builtins.input', side_effect=mock_input), \
         patch('sys.stdout', new=captured_output):
        handle_add_task()
    
    # Verify no task was added to the storage
    assert len(tasks) == 0
    
    # Verify the error message was printed
    output = captured_output.getvalue()
    assert "Error: Task title cannot be empty" in output


def test_handle_view_tasks_empty():
    """Test viewing tasks when the list is empty."""
    # Capture printed output
    captured_output = io.StringIO()
    
    with patch('sys.stdout', new=captured_output):
        handle_view_tasks()
    
    # Verify the empty list message was printed
    output = captured_output.getvalue()
    assert "No tasks found" in output


def test_handle_view_tasks_with_tasks():
    """Test viewing tasks when there are tasks in the list."""
    from src.services.task_service import TaskService
    
    # Add some tasks
    TaskService.add_task("Task 1", "Description 1")
    TaskService.add_task("Task 2", "Description 2")
    
    # Capture printed output
    captured_output = io.StringIO()
    
    with patch('sys.stdout', new=captured_output):
        handle_view_tasks()
    
    # Verify the tasks were printed
    output = captured_output.getvalue()
    assert "Task 1" in output
    assert "Task 2" in output
    assert "Description 1" in output
    assert "Description 2" in output
    assert "ID:" in output
    assert "Status:" in output


def test_handle_mark_task_status_complete():
    """Test marking a task as complete through the CLI handler."""
    from src.services.task_service import TaskService
    
    # Add a task
    task = TaskService.add_task("Test Task", "Test Description")
    
    # Mock user input
    user_inputs = iter([str(task.id), "complete"])
    
    def mock_input(prompt):
        return next(user_inputs)
    
    # Capture printed output
    captured_output = io.StringIO()
    
    with patch('builtins.input', side_effect=mock_input), \
         patch('sys.stdout', new=captured_output):
        from src.cli.main import handle_mark_task_status
        handle_mark_task_status()
    
    # Verify the task status was updated
    updated_task = TaskService.get_task(task.id)
    assert updated_task.status == "complete"
    
    # Verify the success message was printed
    output = captured_output.getvalue()
    assert f"Task with ID {task.id} status updated to 'complete'" in output


def test_handle_mark_task_status_incomplete():
    """Test marking a task as incomplete through the CLI handler."""
    from src.services.task_service import TaskService
    
    # Add a task and initially mark as complete
    task = TaskService.add_task("Test Task", "Test Description")
    TaskService.mark_task_status(task.id, "complete")
    
    # Mock user input
    user_inputs = iter([str(task.id), "incomplete"])
    
    def mock_input(prompt):
        return next(user_inputs)
    
    # Capture printed output
    captured_output = io.StringIO()
    
    with patch('builtins.input', side_effect=mock_input), \
         patch('sys.stdout', new=captured_output):
        from src.cli.main import handle_mark_task_status
        handle_mark_task_status()
    
    # Verify the task status was updated
    updated_task = TaskService.get_task(task.id)
    assert updated_task.status == "incomplete"
    
    # Verify the success message was printed
    output = captured_output.getvalue()
    assert f"Task with ID {task.id} status updated to 'incomplete'" in output


def test_handle_mark_task_status_invalid_task():
    """Test marking a non-existent task shows an error."""
    # Mock user input
    user_inputs = iter(["999", "complete"])  # Non-existent task ID
    
    def mock_input(prompt):
        return next(user_inputs)
    
    # Capture printed output
    captured_output = io.StringIO()
    
    with patch('builtins.input', side_effect=mock_input), \
         patch('sys.stdout', new=captured_output):
        from src.cli.main import handle_mark_task_status
        handle_mark_task_status()
    
    # Verify the error message was printed
    output = captured_output.getvalue()
    assert "Error: Task with ID 999 not found" in output


def test_handle_mark_task_status_invalid_status():
    """Test marking a task with an invalid status shows an error."""
    from src.services.task_service import TaskService
    
    # Add a task
    task = TaskService.add_task("Test Task", "Test Description")
    
    # Mock user input
    user_inputs = iter([str(task.id), "invalid_status"])
    
    def mock_input(prompt):
        return next(user_inputs)
    
    # Capture printed output
    captured_output = io.StringIO()
    
    with patch('builtins.input', side_effect=mock_input), \
         patch('sys.stdout', new=captured_output):
        from src.cli.main import handle_mark_task_status
        handle_mark_task_status()
    
    # Verify the error message was printed
    output = captured_output.getvalue()
    assert "Error: Invalid status. Please enter 'complete' or 'incomplete'" in output


def test_handle_update_task_success():
    """Test updating a task through the CLI handler."""
    from src.services.task_service import TaskService
    
    # Add a task
    task = TaskService.add_task("Original Title", "Original Description")
    
    # Mock user input
    user_inputs = iter([str(task.id), "Updated Title", "Updated Description"])
    
    def mock_input(prompt):
        return next(user_inputs)
    
    # Capture printed output
    captured_output = io.StringIO()
    
    with patch('builtins.input', side_effect=mock_input), \
         patch('sys.stdout', new=captured_output):
        from src.cli.main import handle_update_task
        handle_update_task()
    
    # Verify the task was updated
    updated_task = TaskService.get_task(task.id)
    assert updated_task.title == "Updated Title"
    assert updated_task.description == "Updated Description"
    
    # Verify the success message was printed
    output = captured_output.getvalue()
    assert f"Task with ID {task.id} updated successfully" in output


def test_handle_update_task_partial_updates():
    """Test updating only title or description through the CLI handler."""
    from src.services.task_service import TaskService
    
    # Add a task
    task = TaskService.add_task("Original Title", "Original Description")
    
    # Mock user input (only update title, keep description empty to keep current)
    user_inputs = iter([str(task.id), "Updated Title", ""])  # Empty description to keep current
    
    def mock_input(prompt):
        return next(user_inputs)
    
    # Capture printed output
    captured_output = io.StringIO()
    
    with patch('builtins.input', side_effect=mock_input), \
         patch('sys.stdout', new=captured_output):
        from src.cli.main import handle_update_task
        handle_update_task()
    
    # Verify the task was updated (title changed, description kept)
    updated_task = TaskService.get_task(task.id)
    assert updated_task.title == "Updated Title"
    assert updated_task.description == "Original Description"  # Kept original
    
    # Verify the success message was printed
    output = captured_output.getvalue()
    assert f"Task with ID {task.id} updated successfully" in output


def test_handle_update_task_invalid_task():
    """Test updating a non-existent task shows an error."""
    # Mock user input
    user_inputs = iter(["999", "Updated Title", "Updated Description"])  # Non-existent task ID
    
    def mock_input(prompt):
        return next(user_inputs)
    
    # Capture printed output
    captured_output = io.StringIO()
    
    with patch('builtins.input', side_effect=mock_input), \
         patch('sys.stdout', new=captured_output):
        from src.cli.main import handle_update_task
        handle_update_task()
    
    # Verify the error message was printed
    output = captured_output.getvalue()
    assert "Error: Task with ID 999 not found" in output


def test_handle_delete_task_success():
    """Test deleting a task through the CLI handler."""
    from src.services.task_service import TaskService
    
    # Add a task
    task = TaskService.add_task("Test Title", "Test Description")
    
    # Verify the task exists
    assert TaskService.get_task(task.id) is not None
    assert len(TaskService.get_all_tasks()) == 1
    
    # Mock user input
    user_inputs = iter([str(task.id)])
    
    def mock_input(prompt):
        return next(user_inputs)
    
    # Capture printed output
    captured_output = io.StringIO()
    
    with patch('builtins.input', side_effect=mock_input), \
         patch('sys.stdout', new=captured_output):
        from src.cli.main import handle_delete_task
        handle_delete_task()
    
    # Verify the task was deleted
    assert TaskService.get_task(task.id) is None
    assert len(TaskService.get_all_tasks()) == 0
    
    # Verify the success message was printed
    output = captured_output.getvalue()
    assert f"Task with ID {task.id} deleted successfully" in output


def test_handle_delete_task_invalid_task():
    """Test deleting a non-existent task shows an error."""
    # Mock user input
    user_inputs = iter(["999"])  # Non-existent task ID
    
    def mock_input(prompt):
        return next(user_inputs)
    
    # Capture printed output
    captured_output = io.StringIO()
    
    with patch('builtins.input', side_effect=mock_input), \
         patch('sys.stdout', new=captured_output):
        from src.cli.main import handle_delete_task
        handle_delete_task()
    
    # Verify the error message was printed
    output = captured_output.getvalue()
    assert "Error: Task with ID 999 not found" in output