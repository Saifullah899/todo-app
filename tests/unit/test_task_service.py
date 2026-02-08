"""
Unit tests for the TaskService get_all_tasks method.
"""

import pytest
from src.services.task_service import TaskService
from src.models.task import Task, tasks, next_id


def setup_function(function):
    """Reset the in-memory storage before each test."""
    global tasks, next_id
    tasks.clear()
    next_id = 1


def test_get_all_tasks_empty():
    """Test getting all tasks when the list is empty."""
    all_tasks = TaskService.get_all_tasks()
    
    assert all_tasks == []
    assert len(all_tasks) == 0


def test_get_all_tasks_single():
    """Test getting all tasks when there is one task."""
    # Add a task
    TaskService.add_task("Test Title", "Test Description")
    
    all_tasks = TaskService.get_all_tasks()
    
    assert len(all_tasks) == 1
    assert all_tasks[0].title == "Test Title"
    assert all_tasks[0].description == "Test Description"


def test_get_all_tasks_multiple():
    """Test getting all tasks when there are multiple tasks."""
    # Add multiple tasks
    TaskService.add_task("Task 1", "Description 1")
    TaskService.add_task("Task 2", "Description 2")
    TaskService.add_task("Task 3", "Description 3")
    
    all_tasks = TaskService.get_all_tasks()
    
    assert len(all_tasks) == 3
    
    # Check that all tasks are present
    titles = [task.title for task in all_tasks]
    assert "Task 1" in titles
    assert "Task 2" in titles
    assert "Task 3" in titles


def test_get_all_tasks_after_modifications():
    """Test getting all tasks after adding and deleting some tasks."""
    # Add multiple tasks
    task1 = TaskService.add_task("Task 1", "Description 1")
    task2 = TaskService.add_task("Task 2", "Description 2")
    task3 = TaskService.add_task("Task 3", "Description 3")
    
    # Delete one task
    TaskService.delete_task(task2.id)
    
    all_tasks = TaskService.get_all_tasks()
    
    assert len(all_tasks) == 2
    
    # Check that the remaining tasks are present
    titles = [task.title for task in all_tasks]
    assert "Task 1" in titles
    assert "Task 3" in titles
    assert "Task 2" not in titles


def test_get_all_tasks_returns_list():
    """Test that get_all_tasks always returns a list."""
    all_tasks = TaskService.get_all_tasks()
    assert isinstance(all_tasks, list)
    
    # Add a task and check again
    TaskService.add_task("Test Title", "Test Description")
    all_tasks = TaskService.get_all_tasks()
    assert isinstance(all_tasks, list)


def test_mark_task_status_complete():
    """Test marking a task as complete."""
    # Add a task
    task = TaskService.add_task("Test Title", "Test Description")
    
    # Mark the task as complete
    updated_task = TaskService.mark_task_status(task.id, "complete")
    
    # Verify the task was updated
    assert updated_task is not None
    assert updated_task.status == "complete"
    
    # Also verify it was updated in the storage
    retrieved_task = TaskService.get_task(task.id)
    assert retrieved_task.status == "complete"


def test_mark_task_status_incomplete():
    """Test marking a task as incomplete."""
    # Add a task and initially mark as complete
    task = TaskService.add_task("Test Title", "Test Description")
    TaskService.mark_task_status(task.id, "complete")  # Initially mark as complete
    
    # Mark the task as incomplete
    updated_task = TaskService.mark_task_status(task.id, "incomplete")
    
    # Verify the task was updated
    assert updated_task is not None
    assert updated_task.status == "incomplete"
    
    # Also verify it was updated in the storage
    retrieved_task = TaskService.get_task(task.id)
    assert retrieved_task.status == "incomplete"


def test_mark_task_status_nonexistent():
    """Test marking a non-existent task returns None."""
    # Try to mark a non-existent task
    result = TaskService.mark_task_status(999, "complete")
    
    # Verify the result is None
    assert result is None


def test_mark_task_status_invalid_status():
    """Test marking a task with an invalid status returns None."""
    # Add a task
    task = TaskService.add_task("Test Title", "Test Description")
    
    # Try to mark the task with an invalid status
    result = TaskService.mark_task_status(task.id, "invalid_status")
    
    # Verify the result is None
    assert result is None
    
    # Also verify the original status is unchanged
    retrieved_task = TaskService.get_task(task.id)
    assert retrieved_task.status == "incomplete"


def test_update_task_title_only():
    """Test updating only the title of a task."""
    # Add a task
    task = TaskService.add_task("Original Title", "Original Description")
    
    # Update only the title
    updated_task = TaskService.update_task(task.id, title="Updated Title")
    
    # Verify the task was updated
    assert updated_task is not None
    assert updated_task.title == "Updated Title"
    assert updated_task.description == "Original Description"  # Should remain unchanged
    assert updated_task.status == "incomplete"  # Should remain unchanged
    
    # Also verify it was updated in the storage
    retrieved_task = TaskService.get_task(task.id)
    assert retrieved_task.title == "Updated Title"
    assert retrieved_task.description == "Original Description"
    assert retrieved_task.status == "incomplete"


def test_update_task_description_only():
    """Test updating only the description of a task."""
    # Add a task
    task = TaskService.add_task("Original Title", "Original Description")
    
    # Update only the description
    updated_task = TaskService.update_task(task.id, description="Updated Description")
    
    # Verify the task was updated
    assert updated_task is not None
    assert updated_task.title == "Original Title"  # Should remain unchanged
    assert updated_task.description == "Updated Description"
    assert updated_task.status == "incomplete"  # Should remain unchanged
    
    # Also verify it was updated in the storage
    retrieved_task = TaskService.get_task(task.id)
    assert retrieved_task.title == "Original Title"
    assert retrieved_task.description == "Updated Description"
    assert retrieved_task.status == "incomplete"


def test_update_task_both_fields():
    """Test updating both title and description of a task."""
    # Add a task
    task = TaskService.add_task("Original Title", "Original Description")
    
    # Update both title and description
    updated_task = TaskService.update_task(task.id, title="Updated Title", description="Updated Description")
    
    # Verify the task was updated
    assert updated_task is not None
    assert updated_task.title == "Updated Title"
    assert updated_task.description == "Updated Description"
    assert updated_task.status == "incomplete"  # Should remain unchanged
    
    # Also verify it was updated in the storage
    retrieved_task = TaskService.get_task(task.id)
    assert retrieved_task.title == "Updated Title"
    assert retrieved_task.description == "Updated Description"
    assert retrieved_task.status == "incomplete"


def test_update_task_nonexistent():
    """Test updating a non-existent task returns None."""
    # Try to update a non-existent task
    result = TaskService.update_task(999, title="Updated Title")
    
    # Verify the result is None
    assert result is None


def test_update_task_partial_updates():
    """Test that partial updates work correctly."""
    # Add a task
    task = TaskService.add_task("Original Title", "Original Description")
    
    # Update only the title
    updated_task = TaskService.update_task(task.id, title="Updated Title")
    
    # Verify only the title was updated
    assert updated_task is not None
    assert updated_task.title == "Updated Title"
    assert updated_task.description == "Original Description"
    
    # Update only the description
    updated_task = TaskService.update_task(task.id, description="Updated Description")
    
    # Verify only the description was updated
    assert updated_task is not None
    assert updated_task.title == "Updated Title"  # Still the updated title
    assert updated_task.description == "Updated Description"


def test_delete_task_success():
    """Test successfully deleting a task."""
    # Add a task
    task = TaskService.add_task("Test Title", "Test Description")
    
    # Verify the task exists
    assert TaskService.get_task(task.id) is not None
    assert len(TaskService.get_all_tasks()) == 1
    
    # Delete the task
    result = TaskService.delete_task(task.id)
    
    # Verify the task was deleted
    assert result is True
    assert TaskService.get_task(task.id) is None
    assert len(TaskService.get_all_tasks()) == 0


def test_delete_task_nonexistent():
    """Test deleting a non-existent task."""
    # Try to delete a non-existent task
    result = TaskService.delete_task(999)
    
    # Verify the result is False
    assert result is False


def test_delete_task_multiple_tasks():
    """Test deleting one task among multiple tasks."""
    # Add multiple tasks
    task1 = TaskService.add_task("Task 1", "Description 1")
    task2 = TaskService.add_task("Task 2", "Description 2")
    task3 = TaskService.add_task("Task 3", "Description 3")
    
    # Verify all tasks exist
    assert len(TaskService.get_all_tasks()) == 3
    assert TaskService.get_task(task1.id) is not None
    assert TaskService.get_task(task2.id) is not None
    assert TaskService.get_task(task3.id) is not None
    
    # Delete one task
    result = TaskService.delete_task(task2.id)
    
    # Verify the correct task was deleted
    assert result is True
    assert TaskService.get_task(task2.id) is None
    assert len(TaskService.get_all_tasks()) == 2
    assert TaskService.get_task(task1.id) is not None
    assert TaskService.get_task(task3.id) is not None


def test_delete_task_then_add_new():
    """Test that after deleting a task, new tasks don't reuse the ID."""
    # Add a task
    task1 = TaskService.add_task("Task 1", "Description 1")
    
    # Delete the task
    TaskService.delete_task(task1.id)
    
    # Add a new task
    task2 = TaskService.add_task("Task 2", "Description 2")
    
    # Verify the new task has a different ID
    assert task2.id != task1.id