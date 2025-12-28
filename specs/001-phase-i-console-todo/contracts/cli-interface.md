# CLI Interface Contract: Phase I Console Todo

**Feature**: Phase I Console Todo
**Created**: 2025-12-27
**Source**: Derived from [spec.md](../spec.md) functional requirements

## Overview

This document defines the exact text-based interface contract for the Phase I console application. All prompts, menus, messages, and outputs are specified here to ensure consistency with specification requirements.

## Main Menu

### Display Format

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

### Input Expectations

- User enters a single digit (1-6)
- Invalid input triggers error message (see Error Messages section)
- Menu redisplays after each operation completes

## Operation 1: Add Task

### Input Flow

```
Enter task description: [user input]
```

### Success Response

```
✓ Task added successfully with ID [N]
```

### Error Responses

**Empty Description** (after trimming whitespace):
```
✗ Error: Task description cannot be empty. Please provide a valid description.
```

**Exceeds 500 Characters**:
```
✗ Error: Task description cannot exceed 500 characters. Current length: [N]
```

### Example Session

```
Enter task description: Buy groceries
✓ Task added successfully with ID 1

Enter task description:
✗ Error: Task description cannot be empty. Please provide a valid description.
```

## Operation 2: View Task List

### Empty List Response

```
Your todo list is empty. Use option 1 to add your first task!
```

### Non-Empty List Format

```
=== Your Tasks ===
[1] [ ] Buy groceries
[2] [✓] Review PR #42
[3] [ ] Call dentist

Total: 3 tasks (1 complete, 2 incomplete)
```

### Format Specification

- Each task: `[ID] [STATUS] Description`
- STATUS symbols:
  - `[✓]` for completed tasks
  - `[ ]` for incomplete tasks
- Tasks displayed in ID order (ascending)
- Footer shows task count summary

## Operation 3: Update Task

### Input Flow

```
Enter task ID to update: [user input]
Enter new description: [user input]
```

### Success Response

```
✓ Task [ID] updated successfully
```

### Error Responses

**Invalid Task ID**:
```
✗ Error: Task with ID [N] not found. Please use 'View Task List' to see available task IDs.
```

**Empty New Description**:
```
✗ Error: Task description cannot be empty. Please provide a valid description.
```

**No Tasks Available**:
```
✗ Error: No tasks available. Add a task first using option 1.
```

### Example Session

```
Enter task ID to update: 1
Enter new description: Buy groceries and cook dinner
✓ Task 1 updated successfully

Enter task ID to update: 99
✗ Error: Task with ID 99 not found. Please use 'View Task List' to see available task IDs.
```

## Operation 4: Delete Task

### Input Flow

```
Enter task ID to delete: [user input]
```

### Success Response

```
✓ Task [ID] deleted successfully
```

### Error Responses

**Invalid Task ID**:
```
✗ Error: Task with ID [N] not found. Please use 'View Task List' to see available task IDs.
```

**No Tasks Available**:
```
✗ Error: No tasks available. Add a task first using option 1.
```

### Example Session

```
Enter task ID to delete: 2
✓ Task 2 deleted successfully

Enter task ID to delete: 2
✗ Error: Task with ID 2 not found. Please use 'View Task List' to see available task IDs.
```

## Operation 5: Mark Task Complete/Incomplete

### Input Flow

```
Enter task ID to toggle completion: [user input]
```

### Success Response

**Marking Complete**:
```
✓ Task [ID] marked as complete
```

**Marking Incomplete**:
```
✓ Task [ID] marked as incomplete
```

### Error Responses

**Invalid Task ID**:
```
✗ Error: Task with ID [N] not found. Please use 'View Task List' to see available task IDs.
```

**No Tasks Available**:
```
✗ Error: No tasks available. Add a task first using option 1.
```

### Example Session

```
Enter task ID to toggle completion: 1
✓ Task 1 marked as complete

Enter task ID to toggle completion: 1
✓ Task 1 marked as incomplete
```

## Operation 6: Exit

### Exit Confirmation Flow

```
⚠ Warning: All tasks will be lost when you exit. Continue? (y/n): [user input]
```

**If user enters 'y' or 'Y'**:
```
Goodbye! Your todo list session has ended.
[Application terminates]
```

**If user enters 'n' or 'N'**:
```
[Return to main menu]
```

**If user enters invalid input**:
```
Please enter 'y' to exit or 'n' to continue.
[Repeat prompt]
```

### Example Session

```
⚠ Warning: All tasks will be lost when you exit. Continue? (y/n): n
[Returns to main menu]

⚠ Warning: All tasks will be lost when you exit. Continue? (y/n): y
Goodbye! Your todo list session has ended.
```

## Error Messages

### Invalid Menu Choice

```
✗ Error: Invalid choice. Please select a valid option from the menu (1-6).
```

### Non-Numeric Menu Input

```
✗ Error: Please enter a number between 1 and 6.
```

### Non-Numeric Task ID

```
✗ Error: Task ID must be a number. Please try again.
```

## Visual Elements

### Symbols Used

- `✓` (U+2713) - Checkmark for completed tasks and success messages
- `✗` (U+2717) - Cross mark for error messages
- `⚠` (U+26A0) - Warning symbol for exit confirmation
- `[ ]` - Empty checkbox for incomplete tasks
- `[✓]` - Filled checkbox for completed tasks

### Color/Styling Notes

Phase I uses plain text only (no ANSI color codes). Visual distinction relies on:
- Symbols (✓, ✗, ⚠)
- Checkbox states ([ ] vs [✓])
- Message prefixes ("Error:", "Warning:")

Future phases may add color for enhanced UX.

## Input Handling Rules

### Whitespace Handling

1. **Task Descriptions**:
   - Leading and trailing whitespace automatically trimmed
   - Internal whitespace preserved
   - Example: "  Buy milk  " → stored as "Buy milk"

2. **Menu Choices**:
   - Leading/trailing whitespace ignored
   - " 1 " treated as "1"

3. **Task IDs**:
   - Leading/trailing whitespace ignored
   - " 42 " treated as "42"

### Case Sensitivity

- Menu choices: Case-insensitive (not applicable for numbers)
- Exit confirmation: 'y'/'Y' or 'n'/'N' accepted
- Task descriptions: Preserve user's case exactly

### Empty Input Handling

- Empty string (just pressing Enter) treated as invalid input
- User prompted to provide valid input

## Accessibility Considerations

Phase I focuses on basic functionality. Accessibility features for future phases:

- Screen reader compatibility (proper line breaks)
- No reliance on color alone (symbols provide meaning)
- Clear, descriptive text messages
- Consistent terminology

## Testing Scenarios

From [spec.md](../spec.md) acceptance criteria:

1. Add task with valid description → Success message with ID
2. Add task with empty description → Error message
3. View empty list → "Your todo list is empty" message
4. View non-empty list → All tasks displayed with IDs and status
5. Update task with valid ID → Success message
6. Update task with invalid ID → Task not found error
7. Delete task with valid ID → Success message
8. Delete task with invalid ID → Task not found error
9. Toggle completion with valid ID → Success with new status
10. Toggle completion with invalid ID → Task not found error
11. Exit with confirmation → Data loss warning displayed
12. Invalid menu choice → Error message with guidance

## Implementation Notes

All messages defined here MUST be used exactly as specified to ensure:
- Consistency with specification acceptance criteria
- Predictable user experience
- Testability (integration tests can assert exact messages)
- Documentation accuracy

Message text is considered part of the contract and should not be modified without updating this document and re-validating against the specification.
