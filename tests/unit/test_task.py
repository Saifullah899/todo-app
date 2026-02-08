"""
Unit tests for the Task model.
"""

import pytest
from src.models.task import Task


def test_task_creation_valid():
    """Test creating a valid task."""
    task = Task(id=1, title="Test Task", description="Test Description", status="incomplete")
    
    assert task.id == 1
    assert task.title == "Test Task"
    assert task.description == "Test Description"
    assert task.status == "incomplete"


def test_task_creation_defaults():
    """Test creating a task with default status."""
    task = Task(id=1, title="Test Task", description="Test Description")
    
    assert task.id == 1
    assert task.title == "Test Task"
    assert task.description == "Test Description"
    assert task.status == "incomplete"  # Default status


def test_task_creation_invalid_title():
    """Test creating a task with an empty title raises ValueError."""
    with pytest.raises(ValueError, match="Task title cannot be empty"):
        Task(id=1, title="", description="Test Description")


def test_task_creation_whitespace_title():
    """Test creating a task with whitespace-only title raises ValueError."""
    with pytest.raises(ValueError, match="Task title cannot be empty"):
        Task(id=1, title="   ", description="Test Description")


def test_task_creation_invalid_status():
    """Test creating a task with an invalid status raises ValueError."""
    with pytest.raises(ValueError, match="Invalid status: invalid_status"):
        Task(id=1, title="Test Task", description="Test Description", status="invalid_status")


def test_task_creation_valid_statuses():
    """Test creating tasks with valid statuses."""
    task_complete = Task(id=1, title="Test Task", description="Test Description", status="complete")
    task_incomplete = Task(id=2, title="Test Task", description="Test Description", status="incomplete")
    
    assert task_complete.status == "complete"
    assert task_incomplete.status == "incomplete"