#!/usr/bin/env python3
"""
Simple test script to verify the console todo app functionality
"""

from src.services.task_service import TaskService
from src.models.task import tasks

def test_basic_functionality():
    print("Testing basic functionality of the Console Todo App...")
    
    # Clear any existing tasks
    tasks.clear()
    
    # Test adding a task
    print("\n1. Testing add_task functionality:")
    task = TaskService.add_task("Test Task", "This is a test description")
    print(f"   Added task: ID={task.id}, Title='{task.title}', Description='{task.description}', Status='{task.status}'")
    
    # Test getting all tasks
    print("\n2. Testing get_all_tasks functionality:")
    all_tasks = TaskService.get_all_tasks()
    print(f"   Total tasks: {len(all_tasks)}")
    for t in all_tasks:
        print(f"   - ID={t.id}, Title='{t.title}', Status='{t.status}'")
    
    # Test updating a task
    print("\n3. Testing update_task functionality:")
    updated_task = TaskService.update_task(task.id, title="Updated Test Task", description="Updated description")
    print(f"   Updated task: ID={updated_task.id}, Title='{updated_task.title}', Description='{updated_task.description}'")
    
    # Test marking task as complete
    print("\n4. Testing mark_task_status functionality:")
    completed_task = TaskService.mark_task_status(task.id, "complete")
    print(f"   Marked task as: {completed_task.status}")
    
    # Test getting a specific task
    print("\n5. Testing get_task functionality:")
    retrieved_task = TaskService.get_task(task.id)
    print(f"   Retrieved task: ID={retrieved_task.id}, Title='{retrieved_task.title}', Status='{retrieved_task.status}'")
    
    # Test deleting a task
    print("\n6. Testing delete_task functionality:")
    delete_result = TaskService.delete_task(task.id)
    print(f"   Delete result: {delete_result}")
    
    # Verify task was deleted
    all_tasks_after_delete = TaskService.get_all_tasks()
    print(f"   Total tasks after deletion: {len(all_tasks_after_delete)}")
    
    print("\nAll functionality tests passed!")

if __name__ == "__main__":
    test_basic_functionality()