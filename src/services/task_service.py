"""
Task service providing business logic for task operations.
"""

from typing import Dict, List, Optional
from ..models.task import Task, tasks, next_id


class TaskService:
    """
    Service class that handles all business logic for task operations.
    """
    
    @staticmethod
    def add_task(title: str, description: str = "") -> Task:
        """
        Add a new task to the collection.
        
        Args:
            title: The title of the task
            description: The description of the task (optional)
            
        Returns:
            The newly created Task object
        """
        global next_id
        
        # Create a new task with the next available ID
        task = Task(
            id=next_id,
            title=title,
            description=description,
            status="incomplete"
        )
        
        # Add the task to the in-memory storage
        tasks[next_id] = task
        
        # Increment the next ID for the next task
        next_id += 1
        
        return task
    
    @staticmethod
    def get_task(task_id: int) -> Optional[Task]:
        """
        Retrieve a task by its ID.
        
        Args:
            task_id: The ID of the task to retrieve
            
        Returns:
            The Task object if found, None otherwise
        """
        return tasks.get(task_id)
    
    @staticmethod
    def get_all_tasks() -> List[Task]:
        """
        Retrieve all tasks in the collection.
        
        Returns:
            A list of all Task objects
        """
        return list(tasks.values())
    
    @staticmethod
    def update_task(task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> Optional[Task]:
        """
        Update an existing task.
        
        Args:
            task_id: The ID of the task to update
            title: The new title (optional)
            description: The new description (optional)
            
        Returns:
            The updated Task object if successful, None if task not found
        """
        if task_id not in tasks:
            return None
        
        task = tasks[task_id]
        
        if title is not None:
            task.title = title
        if description is not None:
            task.description = description
            
        return task
    
    @staticmethod
    def delete_task(task_id: int) -> bool:
        """
        Delete a task by its ID.
        
        Args:
            task_id: The ID of the task to delete
            
        Returns:
            True if the task was deleted, False if not found
        """
        if task_id not in tasks:
            return False
        
        del tasks[task_id]
        return True
    
    @staticmethod
    def mark_task_status(task_id: int, status: str) -> Optional[Task]:
        """
        Update the status of a task.
        
        Args:
            task_id: The ID of the task to update
            status: The new status ("complete" or "incomplete")
            
        Returns:
            The updated Task object if successful, None if task not found or invalid status
        """
        if task_id not in tasks:
            return None
        
        if status not in ["complete", "incomplete"]:
            return None
        
        task = tasks[task_id]
        task.status = status
        return task