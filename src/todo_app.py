"""Phase I Console Todo Application - Main Entry Point.

This is the main application orchestrator for the console todo list.
It initializes services and runs the main menu loop.

Spec Reference:
    - spec.md (all functional requirements)
    - plan.md:362-368 (Main application responsibilities)
    - contracts/cli-interface.md (CLI specifications)
"""

from src.services.task_service import TaskService
from src.cli.menu import display_main_menu, get_menu_choice, get_task_description, get_task_id, get_exit_confirmation
from src.cli.formatters import format_success, format_error, format_task_list


def handle_add_task(service: TaskService) -> None:
    """Handle add task operation.

    Args:
        service: TaskService instance

    Spec Reference:
        - spec.md:18-20 (Acceptance scenario 1)
        - contracts/cli-interface.md:27-44 (Add task flow)
    """
    description = get_task_description()
    success, message, task = service.add_task(description)

    if success:
        print(format_success(message))
    else:
        print(format_error(message))


def handle_view_tasks(service: TaskService) -> None:
    """Handle view task list operation.

    Args:
        service: TaskService instance

    Spec Reference:
        - spec.md:21-22 (Acceptance scenarios 2-3)
        - contracts/cli-interface.md:46-57 (View task list flow)
    """
    tasks = service.get_all_tasks()
    print(format_task_list(tasks))


def handle_toggle_complete(service: TaskService) -> None:
    """Handle mark complete/incomplete operation.

    Args:
        service: TaskService instance

    Spec Reference:
        - spec.md:37-40 (Acceptance scenarios)
        - contracts/cli-interface.md:99-129 (Mark complete flow)
    """
    task_id = get_task_id()
    if task_id == -1:
        print(format_error("Task ID must be a number. Please try again."))
        return

    success, message, new_status = service.toggle_complete(task_id)

    if success:
        print(format_success(message))
    else:
        print(format_error(message))


def handle_update_task(service: TaskService) -> None:
    """Handle update task operation.

    Args:
        service: TaskService instance

    Spec Reference:
        - spec.md:53-56 (Acceptance scenarios)
        - contracts/cli-interface.md:59-80 (Update task flow)
    """
    task_id = get_task_id()
    if task_id == -1:
        print(format_error("Task ID must be a number. Please try again."))
        return

    new_description = get_task_description()
    success, message = service.update_task(task_id, new_description)

    if success:
        print(format_success(message))
    else:
        print(format_error(message))


def handle_delete_task(service: TaskService) -> None:
    """Handle delete task operation.

    Args:
        service: TaskService instance

    Spec Reference:
        - spec.md:57-60 (Acceptance scenarios)
        - contracts/cli-interface.md:82-97 (Delete task flow)
    """
    task_id = get_task_id()
    if task_id == -1:
        print(format_error("Task ID must be a number. Please try again."))
        return

    success, message = service.delete_task(task_id)

    if success:
        print(format_success(message))
    else:
        print(format_error(message))


def handle_exit() -> bool:
    """Handle exit operation with confirmation.

    Returns:
        True if user confirms exit, False to continue

    Spec Reference:
        - spec.md:119 (FR-013: graceful exit)
        - contracts/cli-interface.md:131-143 (Exit confirmation flow)
    """
    if get_exit_confirmation():
        print("Goodbye! Your todo list session has ended.")
        return True
    return False


def main() -> None:
    """Main application entry point.

    Initializes TaskService and runs the main menu loop.

    Spec Reference:
        - spec.md:119 (FR-013: menu loop until exit)
        - plan.md:362-368 (Main application orchestration)
    """
    # Initialize service
    service = TaskService()

    # Main loop
    while True:
        display_main_menu()
        choice = get_menu_choice()

        if choice == "1":
            handle_add_task(service)
        elif choice == "2":
            handle_view_tasks(service)
        elif choice == "3":
            handle_update_task(service)
        elif choice == "4":
            handle_delete_task(service)
        elif choice == "5":
            handle_toggle_complete(service)
        elif choice == "6":
            if handle_exit():
                break
        else:
            print(format_error("Invalid choice. Please select a valid option from the menu (1-6)."))


if __name__ == "__main__":
    main()
