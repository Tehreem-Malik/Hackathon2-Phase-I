#!/usr/bin/env python3
"""Script to add tasks to the todo application."""

from src.models.task import Task
from src.services.task_service import TaskService
from datetime import datetime

def main():
    # Initialize the task service
    service = TaskService()

    # Example tasks to add
    tasks_to_add = [
        "Complete project documentation",
        "Review code changes",
        "Update dependencies",
        "Write unit tests",
        "Fix bug in login module"
    ]

    print("Adding tasks to the todo list...\n")

    for description in tasks_to_add:
        success, message, task = service.add_task(description)
        if success:
            print(f"[+] {message}: {task.description}")
        else:
            print(f"[!] Failed: {message}")

    print(f"\nTotal tasks: {len(service.get_all_tasks())}")

    # Display all tasks
    print("\n=== Current Task List ===")
    for task in service.get_all_tasks():
        status = "[X]" if task.is_complete else "[ ]"
        print(f"{status} [ID: {task.id}] {task.description}")

if __name__ == "__main__":
    main()
