"""
Utility functions for input validation and other helper operations.
"""


def validate_task_title(title: str) -> bool:
    """
    Validate that a task title is not empty.
    
    Args:
        title: The title to validate
        
    Returns:
        True if the title is valid, False otherwise
    """
    return bool(title and title.strip())


def validate_task_id(task_id: str) -> bool:
    """
    Validate that a task ID is a positive integer.
    
    Args:
        task_id: The task ID to validate (as string)
        
    Returns:
        True if the task ID is valid, False otherwise
    """
    try:
        return int(task_id) > 0
    except ValueError:
        return False


def validate_task_status(status: str) -> bool:
    """
    Validate that a task status is either 'complete' or 'incomplete'.
    
    Args:
        status: The status to validate
        
    Returns:
        True if the status is valid, False otherwise
    """
    return status.lower() in ["complete", "incomplete"]


def safe_int_input(input_str: str) -> int:
    """
    Safely convert a string to an integer.
    
    Args:
        input_str: The string to convert
        
    Returns:
        The integer value, or raises ValueError if conversion fails
    """
    try:
        return int(input_str)
    except ValueError:
        raise ValueError(f"'{input_str}' is not a valid integer")