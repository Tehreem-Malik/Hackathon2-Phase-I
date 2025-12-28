"""Task service layer for Phase I console todo application.

This module provides business logic for task management including
CRUD operations, validation, and ID generation.
"""

from typing import Optional
from src.models.task import Task


class TaskService:
    """Service layer for task management.

    Manages in-memory task storage, ID generation, validation,
    and all CRUD operations.

    Attributes:
        tasks: Dictionary mapping task IDs to Task objects
        next_id: Counter for generating unique task IDs

    Spec Reference:
        - plan.md:315-342 (TaskService class design)
        - plan.md:124-135 (Data structure: Dictionary for O(1) lookup)
        - plan.md:137-147 (ID generation strategy)
    """

    def __init__(self) -> None:
        """Initialize TaskService with empty storage and ID counter."""
        self.tasks: dict[int, Task] = {}
        self.next_id: int = 1

    def add_task(self, description: str) -> tuple[bool, str, Optional[Task]]:
        """Add a new task to the list.

        Args:
            description: Task description (will be trimmed)

        Returns:
            Tuple of (success, message, task):
                - success: True if added, False if validation failed
                - message: Success or error message
                - task: Created Task object, or None if failed

        Validation:
            - Description must not be empty after trimming
            - Description must be <= 500 characters after trimming

        Spec Reference:
            - spec.md:108 (FR-002), spec.md:109 (FR-003)
            - spec.md:114 (FR-008), spec.md:117 (FR-011), spec.md:121 (FR-015)
            - plan.md:154-167 (Input validation strategy)
        """
        # Trim whitespace per FR-011
        description = description.strip()

        # Validate: not empty after trim (FR-008)
        if not description:
            return (False, "Task description cannot be empty. Please provide a valid description.", None)

        # Validate: <= 500 characters (FR-015)
        if len(description) > 500:
            return (False, f"Task description cannot exceed 500 characters. Current length: {len(description)}", None)

        # Create task with auto-assigned ID (FR-003)
        task = Task(id=self.next_id, description=description, is_complete=False)

        # Store task
        self.tasks[self.next_id] = task

        # Prepare success message
        message = f"Task added successfully with ID {self.next_id}"

        # Increment ID counter for next task
        self.next_id += 1

        return (True, message, task)

    def get_all_tasks(self) -> list[Task]:
        """Get all tasks sorted by ID.

        Returns:
            List of all tasks in ID order

        Spec Reference:
            - spec.md:110 (FR-004: display all tasks)
            - plan.md:327 (get_all_tasks method)
        """
        return sorted(self.tasks.values(), key=lambda t: t.id)

    def get_task(self, task_id: int) -> Optional[Task]:
        """Get a task by ID.

        Args:
            task_id: ID of the task to retrieve

        Returns:
            Task object if found, None otherwise

        Spec Reference:
            - plan.md:329 (get_task method signature)
        """
        return self.tasks.get(task_id, None)

    def toggle_complete(self, task_id: int) -> tuple[bool, str, Optional[bool]]:
        """Toggle task completion status.

        Args:
            task_id: ID of the task to toggle

        Returns:
            Tuple of (success, message, new_status):
                - success: True if toggled, False if task not found
                - message: Success or error message
                - new_status: New completion status (True/False), or None if failed

        Spec Reference:
            - spec.md:113 (FR-007: toggle completion)
            - contracts/cli-interface.md:99-129 (Mark complete flow)
        """
        # Check if list is empty
        if not self.tasks:
            return (False, "No tasks available. Add a task first.", None)

        # Get existing task
        task = self.get_task(task_id)
        if task is None:
            return (False, f"Task with ID {task_id} not found. Please use 'View Task List' to see available task IDs.", None)

        # Create new task with toggled status (immutable replacement)
        new_task = Task(id=task.id, description=task.description, is_complete=not task.is_complete)

        # Store updated task
        self.tasks[task_id] = new_task

        # Prepare success message
        status_text = "complete" if new_task.is_complete else "incomplete"
        message = f"Task {task_id} marked as {status_text}"

        return (True, message, new_task.is_complete)

    def update_task(self, task_id: int, new_description: str) -> tuple[bool, str]:
        """Update a task's description.

        Args:
            task_id: ID of the task to update
            new_description: New description (will be trimmed)

        Returns:
            Tuple of (success, message):
                - success: True if updated, False if validation failed or task not found
                - message: Success or error message

        Validation:
            - Description must not be empty after trimming
            - Description must be <= 500 characters after trimming

        Spec Reference:
            - spec.md:111 (FR-005: update task)
            - contracts/cli-interface.md:59-80 (Update task flow)
        """
        # Trim whitespace
        new_description = new_description.strip()

        # Validate: not empty after trim
        if not new_description:
            return (False, "Task description cannot be empty. Please provide a valid description.")

        # Validate: <= 500 characters
        if len(new_description) > 500:
            return (False, f"Task description cannot exceed 500 characters. Current length: {len(new_description)}")

        # Get existing task
        task = self.get_task(task_id)
        if task is None:
            return (False, f"Task with ID {task_id} not found. Please use 'View Task List' to see available task IDs.")

        # Create new task with updated description (immutable replacement)
        updated_task = Task(id=task.id, description=new_description, is_complete=task.is_complete)

        # Store updated task
        self.tasks[task_id] = updated_task

        return (True, f"Task {task_id} updated successfully")

    def delete_task(self, task_id: int) -> tuple[bool, str]:
        """Delete a task by ID.

        Args:
            task_id: ID of the task to delete

        Returns:
            Tuple of (success, message):
                - success: True if deleted, False if task not found
                - message: Success or error message

        Spec Reference:
            - spec.md:112 (FR-006: delete task)
            - contracts/cli-interface.md:82-97 (Delete task flow)
        """
        # Check if list is empty
        if not self.tasks:
            return (False, "No tasks available. Add a task first.")

        # Get existing task
        task = self.get_task(task_id)
        if task is None:
            return (False, f"Task with ID {task_id} not found. Please use 'View Task List' to see available task IDs.")

        # Delete task
        del self.tasks[task_id]

        return (True, f"Task {task_id} deleted successfully")
