"""
Main CLI entry point for the console todo application.
"""

import sys
from typing import Optional
from ..services.task_service import TaskService
from ..lib.utils import validate_task_title, validate_task_id, validate_task_status


def display_menu():
    """Display the main menu options."""
    print("\n" + "="*40)
    print("         CONSOLE TODO APPLICATION")
    print("="*40)
    print("1. Add Task")
    print("2. View All Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Task Complete/Incomplete")
    print("6. Exit")
    print("-"*40)


def get_user_choice() -> str:
    """Get and validate user's menu choice."""
    try:
        choice = input("Enter your choice (1-6): ").strip()
        if choice in ["1", "2", "3", "4", "5", "6"]:
            return choice
        else:
            print("Invalid choice. Please enter a number between 1 and 6.")
            return ""
    except KeyboardInterrupt:
        print("\n\nExiting application...")
        sys.exit(0)


def handle_add_task():
    """Handle the add task functionality."""
    print("\n--- ADD NEW TASK ---")
    
    title = input("Enter task title: ").strip()
    if not validate_task_title(title):
        print("Error: Task title cannot be empty.")
        return
    
    description = input("Enter task description (optional): ").strip()
    
    try:
        task = TaskService.add_task(title, description)
        print(f"Task added successfully with ID: {task.id}")
    except ValueError as e:
        print(f"Error adding task: {e}")


def handle_view_tasks():
    """Handle the view tasks functionality."""
    print("\n--- ALL TASKS ---")
    
    tasks = TaskService.get_all_tasks()
    
    if not tasks:
        print("No tasks found.")
        return
    
    for task in tasks:
        status_symbol = "✓" if task.status == "complete" else "○"
        print(f"{status_symbol} ID: {task.id} | Title: {task.title} | Description: {task.description or 'No description'} | Status: {task.status}")


def handle_update_task():
    """Handle the update task functionality."""
    print("\n--- UPDATE TASK ---")
    
    task_id_str = input("Enter task ID to update: ").strip()
    if not validate_task_id(task_id_str):
        print("Error: Invalid task ID. Please enter a positive integer.")
        return
    
    task_id = int(task_id_str)
    task = TaskService.get_task(task_id)
    
    if not task:
        print(f"Error: Task with ID {task_id} not found.")
        return
    
    print(f"Current task: {task.title}")
    
    new_title = input(f"Enter new title (current: '{task.title}', press Enter to keep current): ").strip()
    new_description = input(f"Enter new description (current: '{task.description}', press Enter to keep current): ").strip()
    
    # Use current values if user didn't provide new ones
    title_to_update = new_title if new_title else task.title
    description_to_update = new_description if new_description else task.description
    
    updated_task = TaskService.update_task(task_id, title_to_update, description_to_update)
    
    if updated_task:
        print(f"Task with ID {task_id} updated successfully.")
    else:
        print(f"Error updating task with ID {task_id}.")


def handle_delete_task():
    """Handle the delete task functionality."""
    print("\n--- DELETE TASK ---")
    
    task_id_str = input("Enter task ID to delete: ").strip()
    if not validate_task_id(task_id_str):
        print("Error: Invalid task ID. Please enter a positive integer.")
        return
    
    task_id = int(task_id_str)
    success = TaskService.delete_task(task_id)
    
    if success:
        print(f"Task with ID {task_id} deleted successfully.")
    else:
        print(f"Error: Task with ID {task_id} not found.")


def handle_mark_task_status():
    """Handle the mark task status functionality."""
    print("\n--- MARK TASK STATUS ---")
    
    task_id_str = input("Enter task ID to update status: ").strip()
    if not validate_task_id(task_id_str):
        print("Error: Invalid task ID. Please enter a positive integer.")
        return
    
    task_id = int(task_id_str)
    task = TaskService.get_task(task_id)
    
    if not task:
        print(f"Error: Task with ID {task_id} not found.")
        return
    
    print(f"Current status for task '{task.title}': {task.status}")
    
    new_status = input("Enter new status ('complete' or 'incomplete'): ").strip().lower()
    if not validate_task_status(new_status):
        print("Error: Invalid status. Please enter 'complete' or 'incomplete'.")
        return
    
    updated_task = TaskService.mark_task_status(task_id, new_status)
    
    if updated_task:
        print(f"Task with ID {task_id} status updated to '{updated_task.status}'.")
    else:
        print(f"Error updating task status for ID {task_id}.")


def main():
    """Main application loop."""
    print("Welcome to the Console Todo Application!")
    
    while True:
        display_menu()
        choice = get_user_choice()
        
        if choice == "1":
            handle_add_task()
        elif choice == "2":
            handle_view_tasks()
        elif choice == "3":
            handle_update_task()
        elif choice == "4":
            handle_delete_task()
        elif choice == "5":
            handle_mark_task_status()
        elif choice == "6":
            print("\nThank you for using the Console Todo Application. Goodbye!")
            break


if __name__ == "__main__":
    main()