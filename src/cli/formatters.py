"""Output formatting utilities for CLI interface.

This module provides functions for formatting task displays,
success messages, and error messages with visual symbols.
"""

from src.models.task import Task


def format_task(task: Task) -> str:
    """Format a single task for display.

    Args:
        task: Task to format

    Returns:
        Formatted string: "[ID] [✓] Description" or "[ID] [ ] Description"

    Spec Reference:
        - contracts/cli-interface.md:49-51 (Format specification)
        - plan.md:189-196 (Completion status display)
    """
    status = "✓" if task.is_complete else " "
    return f"[{task.id}] [{status}] {task.description}"


def format_task_list(tasks: list[Task]) -> str:
    """Format all tasks for display.

    Args:
        tasks: List of tasks to format

    Returns:
        Formatted task list with header and footer, or empty list message

    Spec Reference:
        - contracts/cli-interface.md:41-57 (View task list format)
    """
    if not tasks:
        return "Your todo list is empty. Use option 1 to add your first task!"

    # Header
    lines = ["=== Your Tasks ==="]

    # Format each task
    for task in tasks:
        lines.append(format_task(task))

    # Footer with summary
    total = len(tasks)
    complete = sum(1 for t in tasks if t.is_complete)
    incomplete = total - complete
    lines.append(f"\nTotal: {total} tasks ({complete} complete, {incomplete} incomplete)")

    return "\n".join(lines)


def format_success(message: str) -> str:
    """Format a success message with checkmark symbol.

    Args:
        message: Success message text

    Returns:
        Formatted string: "✓ message"

    Spec Reference:
        - contracts/cli-interface.md:145-153 (Visual elements)
    """
    return f"✓ {message}"


def format_error(message: str) -> str:
    """Format an error message with cross symbol.

    Args:
        message: Error message text

    Returns:
        Formatted string: "✗ Error: message"

    Spec Reference:
        - contracts/cli-interface.md:145-153 (Visual elements)
    """
    return f"✗ Error: {message}"
