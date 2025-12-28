"""Menu and user input handling for CLI interface.

This module provides functions for displaying menus and
capturing user input.
"""


def display_main_menu() -> None:
    """Display the main menu.

    Spec Reference:
        - contracts/cli-interface.md:13-22 (Main menu display)
    """
    print("\n=== Todo List Application ===")
    print("1. Add Task")
    print("2. View Task List")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Task Complete/Incomplete")
    print("6. Exit")
    print()


def get_menu_choice() -> str:
    """Capture user's menu choice.

    Returns:
        User's menu choice as string

    Spec Reference:
        - contracts/cli-interface.md:13-22 (Menu input)
    """
    return input("Enter your choice (1-6): ").strip()


def get_task_description() -> str:
    """Prompt for and capture task description.

    Returns:
        Task description entered by user

    Spec Reference:
        - contracts/cli-interface.md:27-29 (Add task input flow)
    """
    return input("Enter task description: ")


def get_task_id() -> int:
    """Prompt for and capture task ID.

    Returns:
        Task ID as integer, or -1 if invalid

    Spec Reference:
        - contracts/cli-interface.md:103-105 (Task ID input)
    """
    try:
        return int(input("Enter task ID: ").strip())
    except ValueError:
        return -1


def get_exit_confirmation() -> bool:
    """Prompt for exit confirmation.

    Returns:
        True if user confirms exit, False otherwise

    Spec Reference:
        - contracts/cli-interface.md:131-143 (Exit confirmation)
    """
    response = input("Are you sure you want to exit? (y/n): ").strip().lower()
    return response in ["y", "yes"]
