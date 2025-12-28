# Quickstart Guide: Phase I Console Todo

**Feature**: Phase I Console Todo
**Created**: 2025-12-27
**Target Users**: End users running the console application

## Prerequisites

- Python 3.11 or higher installed
- Terminal/console access (Windows Command Prompt, PowerShell, macOS Terminal, or Linux shell)
- UTF-8 console encoding support

## Installation

Phase I requires no installation steps. Simply ensure you have Python 3.11+ available:

```bash
python --version
# Should display: Python 3.11.x or higher
```

## Running the Application

### From Repository Root

```bash
python src/todo_app.py
```

### Expected Output

You should see the main menu:

```
=== Todo List Application ===
1. Add Task
2. View Task List
3. Update Task
4. Delete Task
5. Mark Task Complete/Incomplete
6. Exit

Enter your choice (1-6):
```

## Basic Usage

### Adding Your First Task

1. Enter `1` at the main menu
2. Type your task description (e.g., "Buy groceries")
3. Press Enter
4. You'll see: `✓ Task added successfully with ID 1`

### Viewing Your Tasks

1. Enter `2` at the main menu
2. Your tasks will be displayed:
   ```
   === Your Tasks ===
   [1] [ ] Buy groceries

   Total: 1 tasks (0 complete, 1 incomplete)
   ```

### Marking a Task Complete

1. Enter `5` at the main menu
2. Enter the task ID (e.g., `1`)
3. You'll see: `✓ Task 1 marked as complete`
4. View your list again to see the checkmark: `[1] [✓] Buy groceries`

### Updating a Task

1. Enter `3` at the main menu
2. Enter the task ID you want to update
3. Enter the new description
4. You'll see: `✓ Task [ID] updated successfully`

### Deleting a Task

1. Enter `4` at the main menu
2. Enter the task ID you want to delete
3. You'll see: `✓ Task [ID] deleted successfully`

### Exiting the Application

1. Enter `6` at the main menu
2. You'll see a warning: `⚠ Warning: All tasks will be lost when you exit. Continue? (y/n):`
3. Enter `y` to exit or `n` to return to the menu
4. If you exit, all your tasks are lost (no persistence in Phase I)

## Complete Workflow Example

```
=== Todo List Application ===
1. Add Task
2. View Task List
3. Update Task
4. Delete Task
5. Mark Task Complete/Incomplete
6. Exit

Enter your choice (1-6): 1
Enter task description: Buy groceries
✓ Task added successfully with ID 1

Enter your choice (1-6): 1
Enter task description: Review PR #42
✓ Task added successfully with ID 2

Enter your choice (1-6): 1
Enter task description: Call dentist
✓ Task added successfully with ID 3

Enter your choice (1-6): 2
=== Your Tasks ===
[1] [ ] Buy groceries
[2] [ ] Review PR #42
[3] [ ] Call dentist

Total: 3 tasks (0 complete, 3 incomplete)

Enter your choice (1-6): 5
Enter task ID to toggle completion: 2
✓ Task 2 marked as complete

Enter your choice (1-6): 2
=== Your Tasks ===
[1] [ ] Buy groceries
[2] [✓] Review PR #42
[3] [ ] Call dentist

Total: 3 tasks (1 complete, 2 incomplete)

Enter your choice (1-6): 3
Enter task ID to update: 1
Enter new description: Buy groceries and cook dinner
✓ Task 1 updated successfully

Enter your choice (1-6): 4
Enter task ID to delete: 3
✓ Task 3 deleted successfully

Enter your choice (1-6): 2
=== Your Tasks ===
[1] [ ] Buy groceries and cook dinner
[2] [✓] Review PR #42

Total: 2 tasks (1 complete, 1 incomplete)

Enter your choice (1-6): 6
⚠ Warning: All tasks will be lost when you exit. Continue? (y/n): y
Goodbye! Your todo list session has ended.
```

## Common Issues and Solutions

### Issue: "python: command not found"

**Solution**: Python may not be installed or not in your PATH. Try:
- Windows: `py --version` or install Python from python.org
- macOS/Linux: `python3 --version` or install via package manager

### Issue: "ModuleNotFoundError" when running the application

**Solution**: Make sure you're running from the repository root directory, not from inside the `src/` directory.

```bash
# Correct (from repo root):
python src/todo_app.py

# Incorrect (from src/ directory):
cd src
python todo_app.py  # This may fail with import errors
```

### Issue: Checkmark symbols not displaying correctly

**Solution**: Your console may not support UTF-8 encoding. Try:
- Windows: Run `chcp 65001` before starting the application
- macOS/Linux: Ensure your terminal is set to UTF-8 encoding

### Issue: Cannot see previous tasks after restarting

**Solution**: This is expected behavior in Phase I. All data is stored in memory only and is lost when the application exits. Future phases will add persistence.

## Tips and Best Practices

### Task ID Management

- Task IDs are automatically assigned starting from 1
- IDs increment with each new task (never reuse deleted IDs)
- Always use "View Task List" (option 2) to verify current IDs before updating/deleting

### Description Guidelines

- Descriptions can be up to 500 characters
- Keep descriptions concise and actionable
- Leading/trailing spaces are automatically trimmed
- Use clear, specific language (e.g., "Buy milk" not just "Shopping")

### Workflow Tips

1. **Add all your tasks first**: Get everything out of your head
2. **View the list**: See the big picture
3. **Mark tasks complete as you finish them**: Track your progress
4. **Review before exiting**: Remember that all data will be lost

### Keyboard Shortcuts

- **Ctrl+C**: Emergency exit (terminates immediately without warning)
- **Ctrl+D** (Unix/macOS) or **Ctrl+Z** (Windows): End-of-file signal (may behave unpredictably)

**Recommendation**: Always use option 6 to exit gracefully.

## Understanding Phase I Limitations

Phase I is intentionally minimal to validate core functionality:

**What Phase I Provides**:
- Basic todo list management
- In-memory storage (session-based)
- Five core operations (add, view, update, delete, mark complete)
- Clear error messages

**What Phase I Does NOT Provide** (coming in future phases):
- No data persistence (files or database)
- No user accounts or authentication
- No due dates, priorities, or categories
- No search or filter capabilities
- No web interface
- No synchronization across devices

## Testing the Application

If you want to verify the application works correctly, try these test scenarios:

### Test 1: Basic CRUD Operations
1. Add 3 tasks
2. View the list (should show 3 tasks)
3. Mark 1 task complete
4. Update 1 task description
5. Delete 1 task
6. View the list (should show 2 tasks, 1 complete)

### Test 2: Error Handling
1. Try to add a task with an empty description (should show error)
2. Try to update a task with ID 999 (should show "not found" error)
3. Try to delete a task from an empty list (should show error)
4. Enter an invalid menu choice like "7" (should show error)

### Test 3: Toggle Completion
1. Add a task
2. Mark it complete (checkbox should change from [ ] to [✓])
3. Mark it incomplete again (checkbox should change back to [ ])
4. Verify the status persists when viewing the list

## Next Steps

Phase I establishes the foundation. Future phases will add:

- **Phase II**: Persistence (save tasks to a file or database) and web interface
- **Phase III**: User authentication and multi-user support
- **Phase IV**: Advanced features (search, priorities, due dates, categories)
- **Phase V**: Cloud deployment and mobile access

## Getting Help

If you encounter issues:

1. Verify you're using Python 3.11+
2. Check that you're running from the repository root
3. Try the example workflow above to verify functionality
4. Review the error message - they include guidance on what to do

## Feedback

This is Phase I - a minimal viable product. Your feedback will shape future phases!

Note areas where you'd like:
- Better error messages
- Additional features
- Improved user experience
