# Implementation Plan: Phase I Console Todo

**Branch**: `001-phase-i-console-todo` | **Date**: 2025-12-27 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `/specs/001-phase-i-console-todo/spec.md`

## Summary

Phase I delivers an in-memory Python console application for basic todo list management. The application provides five core CRUD operations (add, view, update, delete, mark complete/incomplete) through a text-based menu interface. All data is stored in memory during runtime only - no persistence beyond application lifetime. The implementation follows clean architecture principles with clear separation between domain logic, business services, and CLI presentation.

**Technical Approach**: Single Python module with three-layer architecture (CLI → Service → Model), using Python's standard library dataclasses for the Task model, a simple in-memory list for storage, and a menu-driven interface loop for user interaction.

## Technical Context

**Language/Version**: Python 3.11+
**Primary Dependencies**: None (Python standard library only)
**Storage**: In-memory Python list (no persistence)
**Testing**: pytest (for TDD workflow)
**Target Platform**: Cross-platform console (Windows, macOS, Linux)
**Project Type**: Single project (console application)
**Performance Goals**: Instant response (<1 second for up to 100 tasks)
**Constraints**: No external dependencies, no persistence, synchronous execution only
**Scale/Scope**: Single user, 0-100 tasks per session, session-based lifetime

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### Principle I: Spec-Driven Development Mandate
- ✅ **PASS**: Plan derives strictly from approved spec.md
- ✅ **PASS**: No invented features - only specified CRUD operations
- ✅ **PASS**: Technical approach aligns with specification constraints

### Principle II: Agent Behavior & Autonomy
- ✅ **PASS**: Implementation details within boundaries (dataclasses, lists, input())
- ✅ **PASS**: No future-phase concepts introduced
- ✅ **PASS**: Architectural decisions support spec requirements only

### Principle III: Phase Governance & Isolation
- ✅ **PASS**: No persistence mechanisms (Phase II feature)
- ✅ **PASS**: No authentication or multi-user support (Phase III features)
- ✅ **PASS**: No advanced features like search, priorities, or metadata (Phase IV features)
- ✅ **PASS**: No preparatory code for future phases

### Principle IV: Test-Driven Development (TDD)
- ✅ **PASS**: Test structure defined (unit, integration tests planned)
- ✅ **PASS**: TDD workflow will be followed during implementation
- ⚠️ **NOTE**: Tests will cover all functional requirements and edge cases from spec

### Principle V: Clean Architecture & Separation of Concerns
- ✅ **PASS**: Three-layer architecture defined (CLI → Service → Model)
- ✅ **PASS**: Domain model (Task) independent of CLI and storage
- ✅ **PASS**: Service layer contains business logic, not CLI or model
- ✅ **PASS**: Clear responsibility boundaries established

### Principle VI: Stateless Services & Cloud-Native Design
- ⚠️ **EXCEPTION GRANTED**: Phase I is inherently stateful (in-memory storage)
- **Rationale**: Phase I specification explicitly requires in-memory state for the console session
- **Mitigation**: Architecture designed for easy transition to stateless in Phase II (service layer abstracts storage)
- **Future**: Phase II will refactor to stateless services with external persistence

### Principle VII: Technology Stack Compliance
- ✅ **PASS**: Python 3.11+ as specified in constitution
- ✅ **PASS**: No frameworks used (standard library only per Phase I constraints)
- ✅ **PASS**: pytest for testing as specified

**Constitution Check Result**: ✅ **PASS** (with documented exception for Principle VI per Phase I specification)

## Project Structure

### Documentation (this feature)

```text
specs/001-phase-i-console-todo/
├── spec.md              # Feature specification (completed)
├── plan.md              # This file (implementation plan)
├── data-model.md        # Task entity definition (Phase 1 output)
├── quickstart.md        # User guide for running the application (Phase 1 output)
├── contracts/           # CLI "contract" (menu interface specification)
│   └── cli-interface.md
└── tasks.md             # Task breakdown (created by /sp.tasks command)
```

### Source Code (repository root)

```text
src/
├── __init__.py          # Package marker
├── todo_app.py          # Main entry point and CLI loop
├── models/
│   ├── __init__.py
│   └── task.py          # Task dataclass (domain model)
├── services/
│   ├── __init__.py
│   └── task_service.py  # Task management business logic
└── cli/
    ├── __init__.py
    ├── menu.py          # Menu display and input handling
    └── formatters.py    # Output formatting utilities

tests/
├── __init__.py
├── unit/
│   ├── __init__.py
│   ├── test_task_model.py        # Task dataclass tests
│   ├── test_task_service.py      # Service layer tests
│   └── test_cli_formatters.py    # Formatter tests
└── integration/
    ├── __init__.py
    └── test_todo_app.py          # End-to-end workflow tests
```

**Structure Decision**: Single project structure selected because Phase I is a standalone console application with no frontend/backend separation. All code resides in `src/` with clear module boundaries. The `cli/` module handles all user interaction, `services/` contains business logic, and `models/` defines domain entities. This structure supports clean architecture principles and will facilitate Phase II transition to web-based architecture.

## Complexity Tracking

No constitutional violations requiring justification. All gates passed with one documented exception (Principle VI - stateless services) which is explicitly permitted by Phase I specification requirements.

---

## Phase 0: Research & Technical Decisions

### Decision: Data Structure for Task Storage

**Chosen**: Python dictionary mapping task ID (int) to Task object

**Rationale**:
- O(1) lookup by ID for update/delete/toggle operations
- Maintains insertion order (Python 3.7+) for consistent display
- Simple to implement with standard library
- Easy to iterate for "view all" operation
- No external dependencies required

**Alternatives Considered**:
- **List of Task objects**: Would require O(n) search for operations by ID, but simpler structure. Rejected because FR-009 requires efficient ID-based lookup for error handling.
- **List with ID as index**: Would create gaps when tasks deleted (IDs don't reuse). Rejected because it complicates ID generation and wastes memory.

### Decision: ID Generation Strategy

**Chosen**: Simple counter that increments for each new task (never reuses IDs)

**Rationale**:
- Meets FR-003 requirement: "automatically assign unique integer ID starting from 1 and incrementing"
- Simple to implement and understand
- No collision risk within a single session
- IDs remain unique even after deletions (important for user trust)

**Implementation**: Track `next_id` counter in TaskService, increment after each add

**Alternatives Considered**:
- **UUID**: Overkill for Phase I, not required by spec, violates simplicity principle
- **Reuse deleted IDs**: Would confuse users and complicate logic unnecessarily

### Decision: Input Validation Strategy

**Chosen**: Validate at service layer entry points, return Result-style tuples (success: bool, message: str, data: Optional[Task])

**Rationale**:
- Service layer owns business rules (FR-008, FR-011, FR-015)
- CLI layer can focus on presentation logic
- Consistent error handling across all operations
- Easy to test validation logic in isolation

**Validation Rules** (from spec):
1. Description not empty after trim (FR-008)
2. Description ≤ 500 characters (FR-015)
3. Task ID exists for update/delete/toggle (FR-009)
4. Automatic whitespace trimming (FR-011)

### Decision: CLI Menu Structure

**Chosen**: Numbered menu (1-6) with input loop until exit

**Rationale**:
- Meets FR-001: "text-based menu interface with numbered options"
- Industry-standard pattern for console applications
- Self-documenting (FR-014: new users understand without docs)
- Simple to implement with input() and match/case (Python 3.10+)

**Menu Options**:
1. Add Task
2. View Task List
3. Update Task
4. Delete Task
5. Mark Task Complete/Incomplete
6. Exit

### Decision: Completion Status Display

**Chosen**: Use checkmark symbols: `[✓]` for complete, `[ ]` for incomplete

**Rationale**:
- Meets FR-012: "visually distinguish between completed and incomplete tasks"
- Clear at-a-glance recognition (SC-005)
- UTF-8 supported in modern terminals (per spec assumptions)
- Familiar convention from markdown checklists

**Format**: `[ID] [✓] Description` or `[ID] [ ] Description`

### Decision: Error Message Strategy

**Chosen**: User-friendly messages with actionable guidance

**Examples**:
- Empty description: "Task description cannot be empty. Please provide a valid description."
- Invalid ID: "Task with ID [X] not found. Please use 'View Task List' to see available task IDs."
- Empty list operation: "No tasks available. Add a task first."

**Rationale**: Meets SC-004 requirement (95% of inputs result in clear, actionable error messages)

### Decision: Exit Confirmation

**Chosen**: Display warning before exit, require y/n confirmation

**Implementation**:
```
Warning: All tasks will be lost when you exit. Continue? (y/n):
```

**Rationale**: Meets FR-014 requirement and prevents accidental data loss

### Technology Decisions Summary

| Decision | Choice | Rationale |
|----------|--------|-----------|
| Data Structure | Dictionary (ID → Task) | O(1) lookup, maintains order, stdlib |
| ID Generation | Incrementing counter | Simple, unique, no reuse |
| Task Model | dataclass with type hints | Immutable, type-safe, built-in |
| Input Validation | Service layer with Result tuples | Separation of concerns, testable |
| CLI Framework | None (raw input/print) | No dependencies per Phase I constraints |
| Menu Pattern | Numbered menu (1-6) + loop | Standard console UI pattern |
| Completion Display | [✓]/[ ] checkmarks | Visual distinction, familiar |
| Error Handling | Friendly messages + guidance | User-focused, actionable |

---

## Phase 1: Design & Contracts

### Data Model

See [data-model.md](data-model.md) for complete entity definitions.

**Task Entity**:
- `id: int` - Unique identifier (auto-assigned, starting from 1)
- `description: str` - Task description (1-500 chars, trimmed)
- `is_complete: bool` - Completion status (default: False)

**Validation Rules**:
1. Description must not be empty after stripping whitespace
2. Description must be ≤ 500 characters after stripping
3. ID must be positive integer
4. is_complete must be boolean

**State Transitions**:
- New → Incomplete (default state on creation)
- Incomplete ↔ Complete (toggle operation)
- Any State → Deleted (delete operation is permanent within session)

### CLI Interface Contract

See [contracts/cli-interface.md](contracts/cli-interface.md) for complete interface specification.

**Main Menu**:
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

**Operation Flows**:

1. **Add Task Flow**:
   - Input: Task description
   - Validation: Non-empty, ≤500 chars
   - Output: Confirmation with assigned ID
   - Error: "Task description cannot be empty"

2. **View Task List Flow**:
   - Input: None
   - Output: Formatted list of all tasks with IDs, status, descriptions
   - Empty state: "Your todo list is empty"
   - Format: `[1] [✓] Complete task description` or `[2] [ ] Incomplete task`

3. **Update Task Flow**:
   - Input: Task ID, new description
   - Validation: ID exists, new description valid
   - Output: Confirmation message
   - Errors: "Task with ID [X] not found" / "Description cannot be empty"

4. **Delete Task Flow**:
   - Input: Task ID
   - Validation: ID exists
   - Output: Confirmation message
   - Error: "Task with ID [X] not found"

5. **Mark Complete/Incomplete Flow**:
   - Input: Task ID
   - Validation: ID exists
   - Output: Confirmation with new status
   - Error: "Task with ID [X] not found"

6. **Exit Flow**:
   - Input: None (menu choice 6)
   - Warning: "All tasks will be lost when you exit. Continue? (y/n):"
   - If 'y': Exit application
   - If 'n': Return to main menu

### Service Layer Design

**TaskService Class** (src/services/task_service.py):

Responsibilities:
- Manage task collection (dictionary storage)
- Generate unique IDs
- Enforce business rules and validation
- Provide CRUD operations
- Return results with success/error information

**Public Methods**:

```python
def add_task(description: str) -> tuple[bool, str, Optional[Task]]
def get_all_tasks() -> list[Task]
def get_task(task_id: int) -> Optional[Task]
def update_task(task_id: int, new_description: str) -> tuple[bool, str]
def delete_task(task_id: int) -> tuple[bool, str]
def toggle_complete(task_id: int) -> tuple[bool, str, Optional[bool]]
```

**Return Conventions**:
- Success operations: `(True, "Success message", data)`
- Failed operations: `(False, "Error message", None)`
- toggle_complete returns new status as third element

**Internal State**:
- `tasks: dict[int, Task]` - Storage dictionary
- `next_id: int` - ID counter for new tasks

### CLI Layer Design

**Menu Module** (src/cli/menu.py):

Responsibilities:
- Display main menu
- Capture user input
- Route to appropriate operation handlers
- Handle invalid menu choices

**Formatters Module** (src/cli/formatters.py):

Responsibilities:
- Format task list for display
- Format individual task with status symbols
- Format confirmation messages
- Format error messages

**Main Application** (src/todo_app.py):

Responsibilities:
- Initialize TaskService
- Run main menu loop
- Orchestrate CLI interactions
- Handle exit confirmation

### Quickstart Guide

See [quickstart.md](quickstart.md) for complete user instructions.

**Running the Application**:
```bash
python src/todo_app.py
```

**Basic Workflow**:
1. Launch application
2. Add tasks using option 1
3. View tasks using option 2
4. Mark tasks complete using option 5
5. Update or delete tasks as needed (options 3-4)
6. Exit using option 6 (confirms data loss warning)

---

## Architecture Principles Applied

### Clean Architecture Layers

**1. Domain Layer** (models/):
- Task dataclass defines business entity
- No dependencies on CLI or services
- Pure data structure with validation properties
- Immutable design (frozen dataclass)

**2. Service Layer** (services/):
- TaskService contains all business logic
- Manages task collection and ID generation
- Enforces all validation rules from specification
- Independent of CLI implementation details
- Returns structured results for CLI consumption

**3. Interface Layer** (cli/):
- Menu handles user interaction
- Formatters handle output presentation
- No business logic (delegates to service layer)
- Translates service responses to user messages

**4. Application Entry Point** (todo_app.py):
- Thin orchestration layer
- Initializes services
- Runs main loop
- Handles graceful shutdown

### Separation of Concerns

**What CLI Does**:
- Display menus and prompts
- Capture user input
- Format output for console
- Handle display of errors

**What CLI Does NOT Do**:
- Validate business rules (service responsibility)
- Store or manipulate tasks (service responsibility)
- Generate IDs (service responsibility)
- Determine task state transitions (service responsibility)

**What Service Does**:
- Manage task storage
- Generate IDs
- Validate inputs
- Enforce business rules
- Provide CRUD operations

**What Service Does NOT Do**:
- Display messages (CLI responsibility)
- Handle user input (CLI responsibility)
- Format output (CLI responsibility)

### Testability Strategy

**Unit Tests**:
- Task model: Validation, immutability, state
- TaskService: Each CRUD operation, validation, edge cases
- Formatters: Output format correctness

**Integration Tests**:
- End-to-end workflows simulating user interactions
- Test all acceptance scenarios from specification
- Verify error handling paths

**Test Coverage Goals**:
- 100% of functional requirements (FR-001 through FR-015)
- All edge cases from specification
- All acceptance scenarios from user stories

---

## Implementation Notes

### Type Safety

All code will use Python 3.11+ type hints:
- Function signatures fully annotated
- dataclass fields typed
- Return types explicit
- Optional types for nullable values

This supports mypy --strict mode compliance per constitution.

### Error Handling Philosophy

**No Exceptions for Business Logic**:
- Use return tuples: `(success: bool, message: str, data: Optional[T])`
- Exceptions only for programmer errors (not user errors)
- Every user action has a success or error path

**Rationale**: Makes error paths explicit, forces CLI to handle all cases, improves testability

### No Premature Abstraction

Phase I avoids:
- Abstract base classes (not needed for single implementation)
- Repository pattern (overkill for in-memory list)
- Dependency injection frameworks (manual instantiation sufficient)
- Configuration files (no configurable behavior in Phase I)

**Rationale**: YAGNI principle - Phase I scope doesn't justify these patterns. Phase II will reevaluate based on actual needs.

### Future Phase Compatibility

While not implementing future features, the architecture supports easy evolution:

**Phase II Transition** (Persistence):
- Service layer interface stays same
- Swap dictionary storage for database-backed repository
- No changes to CLI layer needed

**Phase III Transition** (Multi-user):
- Add user context to service methods
- Service layer adds user filtering
- CLI may add login flow, but core operations unchanged

**Phase IV Transition** (Advanced Features):
- Service layer extends with new methods
- CLI adds new menu options
- Task model adds optional metadata fields

---

## Constitutional Compliance Summary

✅ **Spec-Driven Development**: Plan derives entirely from spec.md, no invented features
✅ **Agent Boundaries**: Technical decisions within specification constraints
✅ **Phase Governance**: No future-phase features or preparatory code
✅ **TDD Ready**: Test structure defined, workflow follows Red-Green-Refactor
✅ **Clean Architecture**: Three-layer separation with clear responsibilities
⚠️ **Stateless Services**: Exception granted per Phase I spec (in-memory requirement)
✅ **Technology Stack**: Python 3.11+ only, no external dependencies

**Ready for Task Generation**: `/sp.tasks` can proceed to create concrete implementation tasks
