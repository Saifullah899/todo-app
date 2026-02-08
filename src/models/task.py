"""
Task model representing a single todo item.
"""

from dataclasses import dataclass
from typing import Dict, Optional


@dataclass
class Task:
    """
    Represents a single todo item with ID, title, description, and completion status.
    
    Attributes:
        id (int): Unique identifier for the task
        title (str): Brief description of the task
        description (str): Detailed explanation of the task
        status (str): Indicates whether the task is complete or incomplete
    """
    
    id: int
    title: str
    description: str
    status: str = "incomplete"
    
    def __post_init__(self):
        """Validate task attributes after initialization."""
        if not self.title.strip():
            raise ValueError("Task title cannot be empty")
        
        if self.status not in ["complete", "incomplete"]:
            raise ValueError(f"Invalid status: {self.status}. Must be 'complete' or 'incomplete'")


# In-memory storage
tasks: Dict[int, Task] = {}
next_id: int = 1