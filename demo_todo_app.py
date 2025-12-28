#!/usr/bin/env python3
"""Demo script to showcase the todo application functionality."""

from src.services.task_service import TaskService

def print_separator():
    print("\n" + "="*60 + "\n")

def display_tasks(service):
    """Display all tasks in a formatted list."""
    tasks = service.get_all_tasks()
    if not tasks:
        print("No tasks in the list.")
        return

    print("\n--- Task List ---")
    for task in tasks:
        status = "[X]" if task.is_complete else "[ ]"
        print(f"{status} [ID: {task.id}] {task.description}")
    print()

def main():
    print("=== Todo List Application Demo ===")
    print("Demonstrating all features...")

    # Initialize service
    service = TaskService()

    # 1. Add Tasks
    print_separator()
    print("1. ADDING TASKS")
    print("-" * 60)

    tasks_to_add = [
        "Complete project documentation",
        "Review code changes",
        "Update dependencies",
        "Write unit tests",
        "Fix bug in login module"
    ]

    for desc in tasks_to_add:
        success, message, task = service.add_task(desc)
        print(f"[+] {message}")

    display_tasks(service)

    # 2. View Tasks
    print_separator()
    print("2. VIEWING ALL TASKS")
    print("-" * 60)
    display_tasks(service)

    # 3. Update a Task
    print_separator()
    print("3. UPDATING TASK")
    print("-" * 60)
    print("Updating task ID 2...")
    success, message = service.update_task(2, "Review and approve code changes")
    print(f"[+] {message}")
    display_tasks(service)

    # 4. Mark Tasks as Complete
    print_separator()
    print("4. MARKING TASKS AS COMPLETE")
    print("-" * 60)

    for task_id in [1, 3]:
        success, message, status = service.toggle_complete(task_id)
        print(f"[+] {message}")

    display_tasks(service)

    # 5. Mark a Task as Incomplete
    print_separator()
    print("5. MARKING TASK AS INCOMPLETE")
    print("-" * 60)
    print("Toggling task ID 1 back to incomplete...")
    success, message, status = service.toggle_complete(1)
    print(f"[+] {message}")
    display_tasks(service)

    # 6. Delete a Task
    print_separator()
    print("6. DELETING TASK")
    print("-" * 60)
    print("Deleting task ID 5...")
    success, message = service.delete_task(5)
    print(f"[+] {message}")
    display_tasks(service)

    # 7. Error Handling Examples
    print_separator()
    print("7. ERROR HANDLING DEMONSTRATIONS")
    print("-" * 60)

    # Try to add empty task
    print("\nAttempting to add empty task...")
    success, message, task = service.add_task("")
    print(f"[!] {message}")

    # Try to update non-existent task
    print("\nAttempting to update non-existent task (ID 999)...")
    success, message = service.update_task(999, "This won't work")
    print(f"[!] {message}")

    # Try to delete non-existent task
    print("\nAttempting to delete non-existent task (ID 999)...")
    success, message = service.delete_task(999)
    print(f"[!] {message}")

    # Try to add task exceeding max length
    print("\nAttempting to add task exceeding 500 characters...")
    long_description = "A" * 501
    success, message, task = service.add_task(long_description)
    print(f"[!] {message}")

    # Final Summary
    print_separator()
    print("8. FINAL TASK LIST")
    print("-" * 60)
    display_tasks(service)

    print("\n=== Demo Complete ===")
    print(f"Total tasks remaining: {len(service.get_all_tasks())}")
    completed = sum(1 for t in service.get_all_tasks() if t.is_complete)
    incomplete = len(service.get_all_tasks()) - completed
    print(f"Completed: {completed} | Incomplete: {incomplete}")

if __name__ == "__main__":
    main()
