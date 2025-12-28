# Evolution of Todo - Phase I: Console Application

A simple, elegant console-based todo list application built following Spec-Driven Development principles.

## Overview

Phase I implements a Python console application for managing todo tasks with the following capabilities:
- Add tasks with auto-generated IDs
- View all tasks with completion status
- Update task descriptions
- Delete tasks
- Mark tasks as complete/incomplete
- Graceful exit with confirmation

This phase establishes the foundational architecture for future phases (FastAPI backend, Next.js frontend, AI agents, cloud deployment).

## Requirements

- Python 3.11 or higher
- No external dependencies for running the application
- pytest for running tests (development only)

## Installation

1. Clone or download this repository
2. Ensure Python 3.11+ is installed:
   ```bash
   python --version
   ```

3. (Optional) Install development dependencies for testing:
   ```bash
   pip install -r requirements-dev.txt
   ```

## Running the Application

From the project root directory:

```bash
python -m src.todo_app
```

## Using the Application

### Main Menu
```
=== Todo List Application ===
1. Add Task
2. View Task List
3. Update Task
4. Delete Task
5. Mark Task Complete/Incomplete
6. Exit
```

### Adding a Task
1. Select option `1`
2. Enter task description (1-500 characters)
3. Task receives auto-assigned ID

### Viewing Tasks
1. Select option `2`
2. View all tasks with:
   - Task ID
   - Completion status (✓ = complete, [ ] = incomplete)
   - Task description
   - Summary statistics

### Updating a Task
1. Select option `3`
2. Enter task ID
3. Enter new description

### Deleting a Task
1. Select option `4`
2. Enter task ID to delete

### Marking Complete/Incomplete
1. Select option `5`
2. Enter task ID to toggle status

### Exiting
1. Select option `6`
2. Confirm exit (y/n)

## Testing

### Automated Test Suite

Run the comprehensive test suite:

```bash
python manual_test.py
```

This validates:
- All CRUD operations (Create, Read, Update, Delete)
- Input validation (empty descriptions, length limits, invalid IDs)
- Edge cases (empty list operations, whitespace trimming)
- All functional requirements

### Manual Interactive Testing

Run the application and test each menu option:

```bash
python -m src.todo_app
```

## Architecture

Phase I follows Clean Architecture principles:

```
src/
├── todo_app.py          # Main entry point, menu handlers
├── models/
│   └── task.py          # Immutable Task entity (domain model)
├── services/
│   └── task_service.py  # Business logic layer
└── cli/
    ├── menu.py          # Menu display and input capture
    └── formatters.py    # Output formatting utilities
```

### Key Design Patterns
- **Immutable Domain Models**: `Task` uses frozen dataclass
- **Service Layer Pattern**: All business logic in `TaskService`
- **Dictionary Storage**: O(1) lookup performance
- **Explicit Error Handling**: Service methods return `(success, message, data)` tuples

## Validation Rules

- Task descriptions must not be empty after trimming
- Task descriptions must be ≤ 500 characters
- Leading/trailing whitespace is automatically trimmed
- Task IDs must exist for update/delete/toggle operations

## Project Structure

```
BONCAI/
├── src/                          # Source code
│   ├── models/                   # Domain models
│   ├── services/                 # Business logic
│   ├── cli/                      # CLI interface
│   └── todo_app.py               # Main application
├── tests/                        # Test infrastructure
│   ├── unit/                     # Unit tests (future)
│   └── integration/              # Integration tests (future)
├── specs/                        # Specifications
│   └── 001-phase-i-console-todo/ # Phase I specs
├── .specify/                     # SpecKit Plus templates
├── manual_test.py                # Test suite
├── requirements-dev.txt          # Development dependencies
├── .gitignore                    # Git exclusions
└── README.md                     # This file
```

## Compliance

This implementation adheres to the project constitution (`.specify/memory/constitution.md`):

✓ Spec-Driven Development (all code follows approved specifications)
✓ Agent Behavior & Autonomy (implemented by AI agent following specs)
✓ Phase Governance (Phase I scope only, no future-phase features)
✓ Clean Architecture (clear separation of concerns)
✓ Stateless Services (service layer is stateless)
✓ Technology Stack Compliance (Python 3.11+, pytest)

See `COMPLIANCE_REPORT.md` for detailed compliance analysis.

## Next Steps

**Phase II** will introduce:
- FastAPI backend with REST API
- Neon DB (PostgreSQL) for persistent storage
- Next.js frontend for web interface
- Authentication and authorization

## Documentation

- `specs/001-phase-i-console-todo/spec.md` - Feature specification
- `specs/001-phase-i-console-todo/plan.md` - Implementation plan
- `specs/001-phase-i-console-todo/tasks.md` - Task breakdown
- `COMPLIANCE_REPORT.md` - Constitutional compliance report
- `.specify/memory/constitution.md` - Project principles

## License

[Specify your license here]

## Contributors

Built by Claude AI Agent following Spec-Driven Development principles.
