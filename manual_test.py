"""Manual testing script for Phase I console todo application.

This script programmatically tests all core functionality without requiring
interactive input, verifying that the application logic is working correctly.
"""

from src.services.task_service import TaskService
from src.cli.formatters import format_task_list, format_success, format_error

def test_add_tasks():
    """Test adding tasks."""
    print("\n=== Testing Add Task Functionality ===")
    service = TaskService()

    # Test 1: Add valid task
    success, message, task = service.add_task("Buy groceries")
    print(f"Test 1 - Add valid task: {format_success(message) if success else format_error(message)}")
    assert success == True
    assert task.id == 1
    assert task.description == "Buy groceries"
    assert task.is_complete == False

    # Test 2: Add another task
    success, message, task = service.add_task("  Write report  ")  # with whitespace
    print(f"Test 2 - Add task with whitespace: {format_success(message) if success else format_error(message)}")
    assert success == True
    assert task.id == 2
    assert task.description == "Write report"  # trimmed

    # Test 3: Add empty task (should fail)
    success, message, task = service.add_task("   ")
    print(f"Test 3 - Add empty task: {format_error(message) if not success else 'FAILED - should have been rejected'}")
    assert success == False
    assert task is None

    # Test 4: Add task exceeding 500 characters (should fail)
    long_description = "a" * 501
    success, message, task = service.add_task(long_description)
    print(f"Test 4 - Add task >500 chars: {format_error(message) if not success else 'FAILED - should have been rejected'}")
    assert success == False
    assert task is None

    print("✓ All add task tests passed!")
    return service


def test_view_tasks(service):
    """Test viewing tasks."""
    print("\n=== Testing View Task List Functionality ===")

    tasks = service.get_all_tasks()
    print(format_task_list(tasks))
    assert len(tasks) == 2
    assert tasks[0].id == 1
    assert tasks[1].id == 2

    print("✓ All view task tests passed!")


def test_toggle_complete(service):
    """Test marking tasks complete/incomplete."""
    print("\n=== Testing Mark Complete/Incomplete Functionality ===")

    # Test 1: Mark task 1 as complete
    success, message, new_status = service.toggle_complete(1)
    print(f"Test 1 - Mark task 1 complete: {format_success(message) if success else format_error(message)}")
    assert success == True
    assert new_status == True

    # Test 2: Toggle task 1 back to incomplete
    success, message, new_status = service.toggle_complete(1)
    print(f"Test 2 - Mark task 1 incomplete: {format_success(message) if success else format_error(message)}")
    assert success == True
    assert new_status == False

    # Test 3: Toggle non-existent task (should fail)
    success, message, new_status = service.toggle_complete(999)
    print(f"Test 3 - Toggle non-existent task: {format_error(message) if not success else 'FAILED - should have been rejected'}")
    assert success == False
    assert new_status is None

    print("✓ All toggle complete tests passed!")


def test_update_task(service):
    """Test updating task descriptions."""
    print("\n=== Testing Update Task Functionality ===")

    # Test 1: Update task 2
    success, message = service.update_task(2, "Complete project report")
    print(f"Test 1 - Update task 2: {format_success(message) if success else format_error(message)}")
    assert success == True
    task = service.get_task(2)
    assert task.description == "Complete project report"

    # Test 2: Update with empty description (should fail)
    success, message = service.update_task(2, "   ")
    print(f"Test 2 - Update with empty: {format_error(message) if not success else 'FAILED - should have been rejected'}")
    assert success == False

    # Test 3: Update non-existent task (should fail)
    success, message = service.update_task(999, "Some task")
    print(f"Test 3 - Update non-existent: {format_error(message) if not success else 'FAILED - should have been rejected'}")
    assert success == False

    print("✓ All update task tests passed!")


def test_delete_task(service):
    """Test deleting tasks."""
    print("\n=== Testing Delete Task Functionality ===")

    # Test 1: Delete task 1
    success, message = service.delete_task(1)
    print(f"Test 1 - Delete task 1: {format_success(message) if success else format_error(message)}")
    assert success == True
    assert service.get_task(1) is None

    # Test 2: Try to delete already deleted task (should fail)
    success, message = service.delete_task(1)
    print(f"Test 2 - Delete non-existent: {format_error(message) if not success else 'FAILED - should have been rejected'}")
    assert success == False

    # Test 3: Verify remaining tasks
    tasks = service.get_all_tasks()
    print(f"Test 3 - Remaining tasks: {len(tasks)} task(s)")
    assert len(tasks) == 1
    assert tasks[0].id == 2

    print("✓ All delete task tests passed!")


def test_empty_list_operations():
    """Test operations on empty list."""
    print("\n=== Testing Empty List Operations ===")

    service = TaskService()

    # Test 1: View empty list
    tasks = service.get_all_tasks()
    output = format_task_list(tasks)
    print(f"Empty list message: {output}")
    assert len(tasks) == 0
    assert "empty" in output.lower()

    # Test 2: Toggle on empty list (should fail)
    success, message, _ = service.toggle_complete(1)
    print(f"Toggle on empty list: {format_error(message) if not success else 'FAILED - should have been rejected'}")
    assert success == False

    # Test 3: Delete on empty list (should fail)
    success, message = service.delete_task(1)
    print(f"Delete on empty list: {format_error(message) if not success else 'FAILED - should have been rejected'}")
    assert success == False

    print("✓ All empty list operation tests passed!")


def main():
    """Run all manual tests."""
    print("="*60)
    print("Phase I Console Todo Application - Manual Test Suite")
    print("="*60)

    try:
        service = test_add_tasks()
        test_view_tasks(service)
        test_toggle_complete(service)
        test_update_task(service)
        test_delete_task(service)
        test_empty_list_operations()

        print("\n" + "="*60)
        print("✓ ALL TESTS PASSED SUCCESSFULLY!")
        print("="*60)
        print("\nThe Phase I console todo application is working correctly.")
        print("All functional requirements have been verified:")
        print("  - FR-002: Add task with auto-assigned ID")
        print("  - FR-004: View all tasks")
        print("  - FR-005: Update task description")
        print("  - FR-006: Delete task")
        print("  - FR-007: Toggle task completion status")
        print("  - FR-008: Empty description validation")
        print("  - FR-011: Whitespace trimming")
        print("  - FR-015: 500 character limit")
        print("\nTo run the interactive application, use:")
        print("  python -m src.todo_app")

    except AssertionError as e:
        print(f"\n✗ TEST FAILED: {e}")
        raise
    except Exception as e:
        print(f"\n✗ UNEXPECTED ERROR: {e}")
        raise


if __name__ == "__main__":
    main()
