# Tasks: Phase I Console Todo

**Input**: Design documents from `/specs/001-phase-i-console-todo/`
**Prerequisites**: plan.md ✅, spec.md ✅, data-model.md ✅, contracts/cli-interface.md ✅

**Constitution Principle IV**: Test-Driven Development (TDD) - Tests MUST be written first, approved, fail, then implementation proceeds.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (US1, US2, US3, US4)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root (per plan.md)
- All tasks reference: spec.md (requirements), plan.md (architecture), data-model.md (entities), contracts/cli-interface.md (CLI spec)

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] **T001** Create project directory structure per plan.md
  - **Preconditions**: Repository root exists
  - **Actions**: Create directories: `src/`, `src/models/`, `src/services/`, `src/cli/`, `tests/`, `tests/unit/`, `tests/integration/`
  - **Expected Output**: All directories exist and are empty
  - **Artifacts Created**: Directory structure matching plan.md:68-110
  - **Spec Reference**: plan.md:83-110 (Project Structure)
  - **Test**: Run `ls -R src/ tests/` and verify structure matches plan

- [ ] **T002** Create Python package markers (__init__.py files)
  - **Preconditions**: T001 complete (directory structure exists)
  - **Actions**: Create empty `__init__.py` files in: `src/`, `src/models/`, `src/services/`, `src/cli/`, `tests/`, `tests/unit/`, `tests/integration/`
  - **Expected Output**: All packages properly marked for Python imports
  - **Artifacts Created**: 7 `__init__.py` files
  - **Spec Reference**: plan.md:86-98 (Source Code structure)
  - **Test**: Verify `python -c "import src.models; import src.services; import src.cli"` succeeds

- [ ] **T003** [P] Install pytest for testing (dev dependency only)
  - **Preconditions**: Python 3.11+ available
  - **Actions**: Create `requirements-dev.txt` with `pytest>=7.0.0`, run `pip install -r requirements-dev.txt`
  - **Expected Output**: pytest available, `pytest --version` shows 7.0.0+
  - **Artifacts Created**: `requirements-dev.txt`
  - **Spec Reference**: plan.md:17 (Testing: pytest), constitution:185 (pytest for testing)
  - **Test**: Run `pytest --version` and verify installation

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

### Foundational: Task Model

- [ ] **T004** [FOUNDATIONAL] Create Task dataclass model in src/models/task.py
  - **Preconditions**: T002 complete (package structure exists)
  - **Actions**:
    - Import dataclass from Python stdlib
    - Define Task dataclass with fields: `id: int`, `description: str`, `is_complete: bool = False`
    - Use `frozen=True` for immutability per plan.md:397
    - Add full type hints per constitution:215
  - **Expected Output**: Immutable Task dataclass with three fields
  - **Artifacts Created**: `src/models/task.py`
  - **Spec Reference**:
    - spec.md:125-129 (Task entity definition)
    - data-model.md:11-20 (Task attributes table)
    - plan.md:242-245 (Task entity design)
  - **Test**: Import Task class and instantiate: `Task(id=1, description="Test", is_complete=False)`

### Foundational: Service Layer

- [ ] **T005** [FOUNDATIONAL] Create TaskService class skeleton in src/services/task_service.py
  - **Preconditions**: T004 complete (Task model exists)
  - **Actions**:
    - Import Task from models
    - Define TaskService class
    - Initialize `self.tasks: dict[int, Task] = {}` (dictionary storage per plan.md:124, :341)
    - Initialize `self.next_id: int = 1` (ID counter per plan.md:137-147, :342)
    - Add type hints for all attributes per constitution:467-471
  - **Expected Output**: TaskService class with empty task dictionary and ID counter
  - **Artifacts Created**: `src/services/task_service.py` (skeleton only)
  - **Spec Reference**:
    - plan.md:315-342 (TaskService class design)
    - plan.md:124-135 (Data structure: Dictionary for O(1) lookup)
    - plan.md:137-147 (ID generation strategy)
  - **Test**: Instantiate TaskService and verify `tasks == {}` and `next_id == 1`

### Foundational: CLI Utilities

- [ ] **T006** [P] [FOUNDATIONAL] Create formatters module in src/cli/formatters.py
  - **Preconditions**: T004 complete (Task model exists for type hints)
  - **Actions**:
    - Import Task from models
    - Define function stubs with type hints:
      - `format_task(task: Task) -> str` (format single task with [✓]/[ ])
      - `format_task_list(tasks: list[Task]) -> str` (format all tasks)
      - `format_success(message: str) -> str` (format success messages with ✓)
      - `format_error(message: str) -> str` (format error messages with ✗)
    - Return empty strings from stubs (implementation in later tasks)
  - **Expected Output**: Module with function stubs and type signatures
  - **Artifacts Created**: `src/cli/formatters.py` (stubs only)
  - **Spec Reference**:
    - plan.md:354-360 (Formatters module responsibilities)
    - contracts/cli-interface.md:145-153 (Visual elements: ✓, ✗, [ ], [✓])
    - plan.md:189-196 (Completion status display format)
  - **Test**: Import formatters module and verify all functions exist

- [ ] **T007** [P] [FOUNDATIONAL] Create menu module skeleton in src/cli/menu.py
  - **Preconditions**: T002 complete (package structure)
  - **Actions**:
    - Define function stubs with type hints:
      - `display_main_menu() -> None` (displays menu)
      - `get_menu_choice() -> str` (captures user input)
      - `get_task_description() -> str` (prompts for description)
      - `get_task_id() -> int` (prompts for task ID)
      - `get_exit_confirmation() -> bool` (y/n confirmation)
    - Return empty/default values from stubs
  - **Expected Output**: Module with function stubs and type signatures
  - **Artifacts Created**: `src/cli/menu.py` (stubs only)
  - **Spec Reference**:
    - plan.md:346-352 (Menu module responsibilities)
    - contracts/cli-interface.md:13-22 (Main menu display format)
    - plan.md:169-185 (CLI menu structure decision)
  - **Test**: Import menu module and verify all functions exist

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add and View Tasks (Priority: P1) 🎯 MVP

**Goal**: Enable users to add tasks to the list and view all tasks with their completion status

**Independent Test**: Launch app, add 3 tasks, view list, verify all 3 appear with IDs and status

**Spec Reference**: spec.md:10-24 (User Story 1), plan.md (entire document provides implementation details)

### Tests for User Story 1 (TDD - RED Phase)

> **TDD REQUIREMENT**: Write these tests FIRST, ensure they FAIL before implementation

- [ ] **T008** [P] [US1-RED] Write unit test for Task model validation in tests/unit/test_task_model.py
  - **Preconditions**: T004 complete (Task model exists), T003 complete (pytest installed)
  - **Actions**:
    - Test Task creation with valid data
    - Test Task immutability (frozen dataclass)
    - Test type hints are present
  - **Expected Output**: Tests written and FAILING (no validation logic yet)
  - **Artifacts Created**: `tests/unit/test_task_model.py`
  - **Spec Reference**: data-model.md:23-32 (Validation rules)
  - **TDD Phase**: RED - tests must fail

- [ ] **T009** [P] [US1-RED] Write unit tests for TaskService.add_task in tests/unit/test_task_service.py
  - **Preconditions**: T005 complete (TaskService skeleton), T003 complete (pytest)
  - **Actions**:
    - Test add_task with valid description returns (True, message, Task)
    - Test add_task with empty description returns (False, error, None)
    - Test add_task with whitespace-only description returns (False, error, None)
    - Test add_task with 501-char description returns (False, error, None)
    - Test add_task generates sequential IDs (1, 2, 3...)
    - Test add_task trims whitespace from description
  - **Expected Output**: Tests written and FAILING (no add_task implementation)
  - **Artifacts Created**: `tests/unit/test_task_service.py`
  - **Spec Reference**:
    - spec.md:107-121 (FR-002, FR-003, FR-008, FR-011, FR-015)
    - plan.md:154-167 (Input validation strategy)
  - **TDD Phase**: RED - tests must fail

- [ ] **T010** [P] [US1-RED] Write unit tests for TaskService.get_all_tasks in tests/unit/test_task_service.py
  - **Preconditions**: T009 complete (test file exists)
  - **Actions**:
    - Test get_all_tasks returns empty list when no tasks
    - Test get_all_tasks returns all tasks in ID order
    - Test get_all_tasks returns list of Task objects
  - **Expected Output**: Tests written and FAILING (no get_all_tasks implementation)
  - **Artifacts Modified**: `tests/unit/test_task_service.py`
  - **Spec Reference**: spec.md:110 (FR-004: display all tasks), plan.md:327
  - **TDD Phase**: RED - tests must fail

- [ ] **T011** [P] [US1-RED] Write unit tests for format_task and format_task_list in tests/unit/test_cli_formatters.py
  - **Preconditions**: T006 complete (formatters module), T003 complete (pytest)
  - **Actions**:
    - Test format_task shows `[ID] [✓] Description` for complete task
    - Test format_task shows `[ID] [ ] Description` for incomplete task
    - Test format_task_list shows "Your todo list is empty" when empty
    - Test format_task_list formats multiple tasks correctly
    - Test format_task_list includes summary footer
  - **Expected Output**: Tests written and FAILING (formatters return empty strings)
  - **Artifacts Created**: `tests/unit/test_cli_formatters.py`
  - **Spec Reference**:
    - contracts/cli-interface.md:41-57 (View task list format)
    - plan.md:187-196 (Completion status display)
  - **TDD Phase**: RED - tests must fail

- [ ] **T012** [US1-RED] Write integration test for add and view workflow in tests/integration/test_todo_app.py
  - **Preconditions**: T008-T011 complete (all unit tests written)
  - **Actions**:
    - Test complete workflow: start app, add 3 tasks, view list, verify output
    - Mock stdin/stdout to simulate user interaction
    - Verify each task appears with correct ID, description, status
  - **Expected Output**: Integration test written and FAILING (no implementation)
  - **Artifacts Created**: `tests/integration/test_todo_app.py`
  - **Spec Reference**: spec.md:18-23 (Acceptance scenarios 1-3)
  - **TDD Phase**: RED - tests must fail

- [ ] **T013** [US1-RED] Run all User Story 1 tests and verify they FAIL
  - **Preconditions**: T008-T012 complete (all US1 tests written)
  - **Actions**: Run `pytest tests/unit/test_task_model.py tests/unit/test_task_service.py tests/unit/test_cli_formatters.py tests/integration/test_todo_app.py -v`
  - **Expected Output**: All tests FAIL with clear error messages
  - **Artifacts**: None (verification step)
  - **Spec Reference**: constitution:103-106 (TDD workflow: tests must fail first)
  - **TDD Phase**: RED - verification checkpoint

### Implementation for User Story 1 (TDD - GREEN Phase)

> **TDD REQUIREMENT**: Implement minimal code to make tests PASS

- [ ] **T014** [US1-GREEN] Implement TaskService.add_task method in src/services/task_service.py
  - **Preconditions**: T013 complete (tests failing), T005 complete (TaskService skeleton)
  - **Actions**:
    - Implement add_task(description: str) -> tuple[bool, str, Optional[Task]]
    - Strip whitespace with `description.strip()`
    - Validate: not empty after strip, length <= 500
    - Create Task with current `next_id`, stripped description, `is_complete=False`
    - Store in `self.tasks[next_id]`
    - Increment `self.next_id`
    - Return `(True, f"✓ Task added successfully with ID {task_id}", task)`
    - On validation failure return `(False, error_message, None)`
  - **Expected Output**: add_task passes all unit tests (T009)
  - **Artifacts Modified**: `src/services/task_service.py`
  - **Spec Reference**:
    - spec.md:108 (FR-002), spec.md:109 (FR-003), spec.md:114 (FR-008), spec.md:117 (FR-011), spec.md:121 (FR-015)
    - plan.md:154-167 (Input validation strategy)
    - contracts/cli-interface.md:27-44 (Add task flow)
  - **TDD Phase**: GREEN - make tests pass

- [ ] **T015** [US1-GREEN] Implement TaskService.get_all_tasks method in src/services/task_service.py
  - **Preconditions**: T014 complete (add_task implemented)
  - **Actions**:
    - Implement get_all_tasks() -> list[Task]
    - Return `sorted(self.tasks.values(), key=lambda t: t.id)`
    - Return empty list if no tasks
  - **Expected Output**: get_all_tasks passes all unit tests (T010)
  - **Artifacts Modified**: `src/services/task_service.py`
  - **Spec Reference**: spec.md:110 (FR-004), plan.md:327
  - **TDD Phase**: GREEN - make tests pass

- [ ] **T016** [P] [US1-GREEN] Implement format_task function in src/cli/formatters.py
  - **Preconditions**: T011 complete (formatter tests written), T004 complete (Task model)
  - **Actions**:
    - Implement format_task(task: Task) -> str
    - Return `f"[{task.id}] [{'✓' if task.is_complete else ' '}] {task.description}"`
  - **Expected Output**: format_task passes unit tests (T011)
  - **Artifacts Modified**: `src/cli/formatters.py`
  - **Spec Reference**:
    - contracts/cli-interface.md:49-51 (Format: [ID] [STATUS] Description)
    - plan.md:189-196 (Completion status display)
  - **TDD Phase**: GREEN - make tests pass

- [ ] **T017** [P] [US1-GREEN] Implement format_task_list function in src/cli/formatters.py
  - **Preconditions**: T016 complete (format_task implemented)
  - **Actions**:
    - Implement format_task_list(tasks: list[Task]) -> str
    - If empty: return "Your todo list is empty. Use option 1 to add your first task!"
    - Otherwise: format with header, each task, footer with counts
    - Format: contracts/cli-interface.md:46-57
  - **Expected Output**: format_task_list passes unit tests (T011)
  - **Artifacts Modified**: `src/cli/formatters.py`
  - **Spec Reference**: contracts/cli-interface.md:41-57 (View task list format)
  - **TDD Phase**: GREEN - make tests pass

- [ ] **T018** [P] [US1-GREEN] Implement format_success and format_error in src/cli/formatters.py
  - **Preconditions**: T006 complete (formatters skeleton)
  - **Actions**:
    - Implement format_success(message: str) -> str, return `f"✓ {message}"`
    - Implement format_error(message: str) -> str, return `f"✗ Error: {message}"`
  - **Expected Output**: Formatters return properly prefixed messages
  - **Artifacts Modified**: `src/cli/formatters.py`
  - **Spec Reference**: contracts/cli-interface.md:145-153 (Visual elements)
  - **TDD Phase**: GREEN - make tests pass

- [ ] **T019** [US1-GREEN] Implement display_main_menu in src/cli/menu.py
  - **Preconditions**: T007 complete (menu skeleton)
  - **Actions**:
    - Implement display_main_menu() -> None
    - Print exact menu text from contracts/cli-interface.md:13-22
    - Use multi-line string with exact formatting
  - **Expected Output**: Menu displays when function called
  - **Artifacts Modified**: `src/cli/menu.py`
  - **Spec Reference**: contracts/cli-interface.md:13-22 (Main menu display)
  - **TDD Phase**: GREEN - make tests pass

- [ ] **T020** [US1-GREEN] Implement get_task_description in src/cli/menu.py
  - **Preconditions**: T007 complete (menu skeleton)
  - **Actions**:
    - Implement get_task_description() -> str
    - Display prompt: "Enter task description: "
    - Return user input from stdin
  - **Expected Output**: Function captures and returns user input
  - **Artifacts Modified**: `src/cli/menu.py`
  - **Spec Reference**: contracts/cli-interface.md:27-29 (Add task input flow)
  - **TDD Phase**: GREEN - make tests pass

- [ ] **T021** [US1-GREEN] Implement add task operation handler in src/todo_app.py
  - **Preconditions**: T014 complete (add_task), T018 complete (formatters), T020 complete (get_task_description)
  - **Actions**:
    - Create handle_add_task(service: TaskService) -> None function
    - Call get_task_description()
    - Call service.add_task(description)
    - Print format_success or format_error based on result
  - **Expected Output**: Add task operation fully functional
  - **Artifacts Modified**: `src/todo_app.py`
  - **Spec Reference**: spec.md:18-20 (Acceptance scenario 1), contracts/cli-interface.md:27-44
  - **TDD Phase**: GREEN - make tests pass

- [ ] **T022** [US1-GREEN] Implement view task list operation handler in src/todo_app.py
  - **Preconditions**: T015 complete (get_all_tasks), T017 complete (format_task_list)
  - **Actions**:
    - Create handle_view_tasks(service: TaskService) -> None function
    - Call service.get_all_tasks()
    - Print format_task_list(tasks)
  - **Expected Output**: View task list operation fully functional
  - **Artifacts Modified**: `src/todo_app.py`
  - **Spec Reference**: spec.md:21-22 (Acceptance scenario 2-3), contracts/cli-interface.md:46-57
  - **TDD Phase**: GREEN - make tests pass

- [ ] **T023** [US1-GREEN] Implement basic main loop in src/todo_app.py
  - **Preconditions**: T019 complete (display_main_menu), T021-T022 complete (handlers)
  - **Actions**:
    - Create main() function
    - Initialize TaskService
    - Implement menu loop: display menu, get choice, route to handlers
    - Handle choices 1 (add) and 2 (view) only for US1
    - Temporary exit on choice 6 (will implement properly in later US)
    - Handle invalid choices with error message
  - **Expected Output**: Basic app runs with add and view functionality
  - **Artifacts Modified**: `src/todo_app.py`
  - **Spec Reference**:
    - spec.md:119 (FR-013: menu loop)
    - plan.md:362-368 (Main application responsibilities)
  - **TDD Phase**: GREEN - make tests pass

- [ ] **T024** [US1-GREEN] Run all User Story 1 tests and verify they PASS
  - **Preconditions**: T014-T023 complete (all US1 implementation done)
  - **Actions**: Run `pytest tests/unit/test_task_model.py tests/unit/test_task_service.py tests/unit/test_cli_formatters.py tests/integration/test_todo_app.py -v`
  - **Expected Output**: All US1 tests PASS
  - **Artifacts**: None (verification step)
  - **Spec Reference**: constitution:107 (TDD: implement minimal code to pass tests)
  - **TDD Phase**: GREEN - verification checkpoint

**Checkpoint**: User Story 1 complete and independently testable. MVP delivered: users can add and view tasks.

---

## Phase 4: User Story 2 - Mark Tasks Complete or Incomplete (Priority: P2)

**Goal**: Enable users to toggle task completion status

**Independent Test**: Add tasks, mark some complete, view list to see [✓] vs [ ], toggle back to incomplete

**Spec Reference**: spec.md:27-41 (User Story 2)

### Tests for User Story 2 (TDD - RED Phase)

- [ ] **T025** [P] [US2-RED] Write unit tests for TaskService.toggle_complete in tests/unit/test_task_service.py
  - **Preconditions**: T010 complete (test file exists)
  - **Actions**:
    - Test toggle_complete with valid ID changes False→True, returns (True, message, True)
    - Test toggle_complete with valid ID changes True→False, returns (True, message, False)
    - Test toggle_complete with invalid ID returns (False, error, None)
    - Test toggle_complete with empty task list returns (False, error, None)
  - **Expected Output**: Tests written and FAILING (no toggle_complete method)
  - **Artifacts Modified**: `tests/unit/test_task_service.py`
  - **Spec Reference**: spec.md:113 (FR-007), spec.md:37-40 (Acceptance scenarios)
  - **TDD Phase**: RED - tests must fail

- [ ] **T026** [US2-RED] Write integration test for mark complete workflow in tests/integration/test_todo_app.py
  - **Preconditions**: T012 complete (integration test file exists)
  - **Actions**:
    - Test: add 2 tasks, mark first complete, view list, verify [✓] on first task
    - Test: mark same task incomplete again, verify [ ] restored
  - **Expected Output**: Integration test written and FAILING
  - **Artifacts Modified**: `tests/integration/test_todo_app.py`
  - **Spec Reference**: spec.md:37-40 (Acceptance scenarios 1-4)
  - **TDD Phase**: RED - tests must fail

- [ ] **T027** [US2-RED] Run User Story 2 tests and verify they FAIL
  - **Preconditions**: T025-T026 complete (all US2 tests written)
  - **Actions**: Run `pytest tests/ -k "toggle_complete or mark_complete" -v`
  - **Expected Output**: All US2 tests FAIL
  - **Artifacts**: None (verification)
  - **TDD Phase**: RED - verification checkpoint

### Implementation for User Story 2 (TDD - GREEN Phase)

- [ ] **T028** [US2-GREEN] Implement TaskService.get_task method in src/services/task_service.py
  - **Preconditions**: T015 complete (TaskService has tasks dict)
  - **Actions**:
    - Implement get_task(task_id: int) -> Optional[Task]
    - Return `self.tasks.get(task_id, None)`
  - **Expected Output**: Helper method for retrieving tasks by ID
  - **Artifacts Modified**: `src/services/task_service.py`
  - **Spec Reference**: plan.md:329 (get_task method signature)
  - **TDD Phase**: GREEN

- [ ] **T029** [US2-GREEN] Implement TaskService.toggle_complete method in src/services/task_service.py
  - **Preconditions**: T028 complete (get_task implemented), T025 complete (tests written)
  - **Actions**:
    - Implement toggle_complete(task_id: int) -> tuple[bool, str, Optional[bool]]
    - Get task with self.get_task(task_id)
    - If not found: return (False, "Task with ID {id} not found...", None)
    - If empty list: return (False, "No tasks available. Add a task first.", None)
    - Create new Task with toggled is_complete (immutable replacement)
    - Store updated task: `self.tasks[task_id] = new_task`
    - Return success with new status
  - **Expected Output**: toggle_complete passes all unit tests (T025)
  - **Artifacts Modified**: `src/services/task_service.py`
  - **Spec Reference**: spec.md:113 (FR-007), contracts/cli-interface.md:99-129
  - **TDD Phase**: GREEN

- [ ] **T030** [US2-GREEN] Implement get_task_id in src/cli/menu.py
  - **Preconditions**: T007 complete (menu skeleton)
  - **Actions**:
    - Implement get_task_id() -> int
    - Display prompt: "Enter task ID to toggle completion: "
    - Capture input, convert to int, handle ValueError
    - Return -1 on invalid input (caller handles error)
  - **Expected Output**: Function captures and returns task ID
  - **Artifacts Modified**: `src/cli/menu.py`
  - **Spec Reference**: contracts/cli-interface.md:103-105 (Mark complete input flow)
  - **TDD Phase**: GREEN

- [ ] **T031** [US2-GREEN] Implement mark complete/incomplete handler in src/todo_app.py
  - **Preconditions**: T029 complete (toggle_complete), T030 complete (get_task_id), T018 complete (formatters)
  - **Actions**:
    - Create handle_toggle_complete(service: TaskService) -> None
    - Call get_task_id()
    - Call service.toggle_complete(task_id)
    - Print format_success or format_error based on result
  - **Expected Output**: Mark complete operation fully functional
  - **Artifacts Modified**: `src/todo_app.py`
  - **Spec Reference**: spec.md:37-40 (Acceptance scenarios), contracts/cli-interface.md:99-129
  - **TDD Phase**: GREEN

- [ ] **T032** [US2-GREEN] Add menu option 5 to main loop in src/todo_app.py
  - **Preconditions**: T023 complete (main loop exists), T031 complete (handler)
  - **Actions**: Add case for choice '5' that calls handle_toggle_complete(service)
  - **Expected Output**: Option 5 functional in menu
  - **Artifacts Modified**: `src/todo_app.py`
  - **Spec Reference**: contracts/cli-interface.md:13-22 (Menu option 5)
  - **TDD Phase**: GREEN

- [ ] **T033** [US2-GREEN] Run all User Story 2 tests and verify they PASS
  - **Preconditions**: T028-T032 complete (all US2 implementation)
  - **Actions**: Run `pytest tests/ -k "toggle_complete or mark_complete" -v`
  - **Expected Output**: All US2 tests PASS
  - **Artifacts**: None (verification)
  - **TDD Phase**: GREEN - verification checkpoint

**Checkpoint**: User Story 2 complete. Users can now track progress by marking tasks complete.

---

## Phase 5: User Story 3 - Update Task Details (Priority: P3)

**Goal**: Enable users to modify task descriptions

**Independent Test**: Add task, update its description, view list to verify change

**Spec Reference**: spec.md:44-58 (User Story 3)

### Tests for User Story 3 (TDD - RED Phase)

- [ ] **T034** [P] [US3-RED] Write unit tests for TaskService.update_task in tests/unit/test_task_service.py
  - **Preconditions**: T010 complete (test file exists)
  - **Actions**:
    - Test update_task with valid ID and description returns (True, message)
    - Test update_task with invalid ID returns (False, error)
    - Test update_task with empty description returns (False, error)
    - Test update_task trims whitespace
    - Test update_task preserves is_complete status
  - **Expected Output**: Tests written and FAILING (no update_task method)
  - **Artifacts Modified**: `tests/unit/test_task_service.py`
  - **Spec Reference**: spec.md:111 (FR-005), spec.md:53-56 (Acceptance scenarios)
  - **TDD Phase**: RED

- [ ] **T035** [US3-RED] Write integration test for update task workflow in tests/integration/test_todo_app.py
  - **Preconditions**: T012 complete (integration test file)
  - **Actions**: Test: add task, update description, view list, verify new description
  - **Expected Output**: Integration test written and FAILING
  - **Artifacts Modified**: `tests/integration/test_todo_app.py`
  - **Spec Reference**: spec.md:53-56 (Acceptance scenarios)
  - **TDD Phase**: RED

- [ ] **T036** [US3-RED] Run User Story 3 tests and verify they FAIL
  - **Preconditions**: T034-T035 complete
  - **Actions**: Run `pytest tests/ -k "update_task" -v`
  - **Expected Output**: All US3 tests FAIL
  - **TDD Phase**: RED - verification

### Implementation for User Story 3 (TDD - GREEN Phase)

- [ ] **T037** [US3-GREEN] Implement TaskService.update_task method in src/services/task_service.py
  - **Preconditions**: T028 complete (get_task), T034 complete (tests)
  - **Actions**:
    - Implement update_task(task_id: int, new_description: str) -> tuple[bool, str]
    - Validate new_description (strip, not empty, <= 500 chars)
    - Get existing task, return error if not found
    - Create new Task with updated description, preserving id and is_complete
    - Store: `self.tasks[task_id] = updated_task`
    - Return success message
  - **Expected Output**: update_task passes all unit tests (T034)
  - **Artifacts Modified**: `src/services/task_service.py`
  - **Spec Reference**: spec.md:111 (FR-005), contracts/cli-interface.md:59-80
  - **TDD Phase**: GREEN

- [ ] **T038** [US3-GREEN] Implement update task handler in src/todo_app.py
  - **Preconditions**: T037 complete (update_task), T030 complete (get_task_id), T020 complete (get_task_description)
  - **Actions**:
    - Create handle_update_task(service: TaskService) -> None
    - Prompt "Enter task ID to update: " with get_task_id()
    - Prompt "Enter new description: " with get_task_description()
    - Call service.update_task(task_id, new_description)
    - Print result with formatters
  - **Expected Output**: Update operation fully functional
  - **Artifacts Modified**: `src/todo_app.py`
  - **Spec Reference**: spec.md:53-56 (Acceptance scenarios), contracts/cli-interface.md:59-80
  - **TDD Phase**: GREEN

- [ ] **T039** [US3-GREEN] Add menu option 3 to main loop in src/todo_app.py
  - **Preconditions**: T023 complete (main loop), T038 complete (handler)
  - **Actions**: Add case for choice '3' calling handle_update_task(service)
  - **Expected Output**: Option 3 functional
  - **Artifacts Modified**: `src/todo_app.py`
  - **TDD Phase**: GREEN

- [ ] **T040** [US3-GREEN] Run all User Story 3 tests and verify they PASS
  - **Preconditions**: T037-T039 complete
  - **Actions**: Run `pytest tests/ -k "update_task" -v`
  - **Expected Output**: All US3 tests PASS
  - **TDD Phase**: GREEN - verification

**Checkpoint**: User Story 3 complete. Users can refine task descriptions.

---

## Phase 6: User Story 4 - Delete Tasks (Priority: P4)

**Goal**: Enable users to remove tasks from the list

**Independent Test**: Add tasks, delete one by ID, view list to verify removal

**Spec Reference**: spec.md:61-75 (User Story 4)

### Tests for User Story 4 (TDD - RED Phase)

- [ ] **T041** [P] [US4-RED] Write unit tests for TaskService.delete_task in tests/unit/test_task_service.py
  - **Preconditions**: T010 complete (test file exists)
  - **Actions**:
    - Test delete_task with valid ID returns (True, message)
    - Test delete_task with invalid ID returns (False, error)
    - Test delete_task removes task from storage
    - Test deleted ID cannot be used again (get_task returns None)
  - **Expected Output**: Tests written and FAILING (no delete_task method)
  - **Artifacts Modified**: `tests/unit/test_task_service.py`
  - **Spec Reference**: spec.md:112 (FR-006), spec.md:70-73 (Acceptance scenarios)
  - **TDD Phase**: RED

- [ ] **T042** [US4-RED] Write integration test for delete task workflow in tests/integration/test_todo_app.py
  - **Preconditions**: T012 complete (integration test file)
  - **Actions**: Test: add 3 tasks, delete middle one, view list, verify only 2 remain
  - **Expected Output**: Integration test written and FAILING
  - **Artifacts Modified**: `tests/integration/test_todo_app.py`
  - **Spec Reference**: spec.md:70-73 (Acceptance scenarios)
  - **TDD Phase**: RED

- [ ] **T043** [US4-RED] Run User Story 4 tests and verify they FAIL
  - **Preconditions**: T041-T042 complete
  - **Actions**: Run `pytest tests/ -k "delete_task" -v`
  - **Expected Output**: All US4 tests FAIL
  - **TDD Phase**: RED - verification

### Implementation for User Story 4 (TDD - GREEN Phase)

- [ ] **T044** [US4-GREEN] Implement TaskService.delete_task method in src/services/task_service.py
  - **Preconditions**: T028 complete (get_task), T041 complete (tests)
  - **Actions**:
    - Implement delete_task(task_id: int) -> tuple[bool, str]
    - Check if task exists, return error if not
    - If empty list: return (False, "No tasks available. Add a task first.")
    - Use `del self.tasks[task_id]` to remove
    - Return (True, f"✓ Task {task_id} deleted successfully")
  - **Expected Output**: delete_task passes all unit tests (T041)
  - **Artifacts Modified**: `src/services/task_service.py`
  - **Spec Reference**: spec.md:112 (FR-006), contracts/cli-interface.md:82-97
  - **TDD Phase**: GREEN

- [ ] **T045** [US4-GREEN] Implement delete task handler in src/todo_app.py
  - **Preconditions**: T044 complete (delete_task), T030 complete (get_task_id)
  - **Actions**:
    - Create handle_delete_task(service: TaskService) -> None
    - Prompt for task ID
    - Call service.delete_task(task_id)
    - Print result with formatters
  - **Expected Output**: Delete operation fully functional
  - **Artifacts Modified**: `src/todo_app.py`
  - **Spec Reference**: spec.md:70-73 (Acceptance scenarios), contracts/cli-interface.md:82-97
  - **TDD Phase**: GREEN

- [ ] **T046** [US4-GREEN] Add menu option 4 to main loop in src/todo_app.py
  - **Preconditions**: T023 complete (main loop), T045 complete (handler)
  - **Actions**: Add case for choice '4' calling handle_delete_task(service)
  - **Expected Output**: Option 4 functional
  - **Artifacts Modified**: `src/todo_app.py`
  - **TDD Phase**: GREEN

- [ ] **T047** [US4-GREEN] Run all User Story 4 tests and verify they PASS
  - **Preconditions**: T044-T046 complete
  - **Actions**: Run `pytest tests/ -k "delete_task" -v`
  - **Expected Output**: All US4 tests PASS
  - **TDD Phase**: GREEN - verification

**Checkpoint**: User Story 4 complete. All CRUD operations implemented.

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Complete the application with exit flow, error handling, and edge cases

### Exit Flow Implementation

- [ ] **T048** Implement get_exit_confirmation in src/cli/menu.py
  - **Preconditions**: T007 complete (menu skeleton)
  - **Actions**:
    - Implement get_exit_confirmation() -> bool
    - Display: "⚠ Warning: All tasks will be lost when you exit. Continue? (y/n): "
    - Read input, return True for 'y'/'Y', False for 'n'/'N'
    - Re-prompt on invalid input
  - **Expected Output**: Function returns boolean confirmation
  - **Artifacts Modified**: `src/cli/menu.py`
  - **Spec Reference**: spec.md:120 (FR-014), contracts/cli-interface.md:131-143

- [ ] **T049** Implement exit handler in src/todo_app.py
  - **Preconditions**: T048 complete (get_exit_confirmation)
  - **Actions**:
    - Create handle_exit() -> bool
    - Call get_exit_confirmation()
    - If True: print "Goodbye! Your todo list session has ended.", return True
    - If False: return False (continue main loop)
  - **Expected Output**: Exit with confirmation functional
  - **Artifacts Modified**: `src/todo_app.py`
  - **Spec Reference**: contracts/cli-interface.md:131-143

- [ ] **T050** Complete main loop with exit handling in src/todo_app.py
  - **Preconditions**: T023 complete (basic loop), T049 complete (exit handler)
  - **Actions**:
    - Modify main loop to call handle_exit() on choice '6'
    - Break loop if handle_exit() returns True
    - Continue loop if returns False
  - **Expected Output**: Menu option 6 properly exits app
  - **Artifacts Modified**: `src/todo_app.py`
  - **Spec Reference**: spec.md:119 (FR-013: loop until exit)

### Error Handling Enhancement

- [ ] **T051** [P] Add invalid menu choice handling in src/todo_app.py
  - **Preconditions**: T023 complete (main loop)
  - **Actions**:
    - Add else/default case for invalid menu choices
    - Print format_error("Invalid choice. Please select a valid option from the menu (1-6).")
  - **Expected Output**: Invalid menu choices handled gracefully
  - **Artifacts Modified**: `src/todo_app.py`
  - **Spec Reference**: spec.md:96-97 (Edge case: menu navigation), contracts/cli-interface.md:161-165

- [ ] **T052** [P] Add non-numeric task ID handling in src/cli/menu.py
  - **Preconditions**: T030 complete (get_task_id)
  - **Actions**:
    - Wrap int() conversion in try/except ValueError
    - On error: print format_error("Task ID must be a number. Please try again.")
    - Return -1 to signal error (handlers check for this)
  - **Expected Output**: Non-numeric IDs handled gracefully
  - **Artifacts Modified**: `src/cli/menu.py`
  - **Spec Reference**: contracts/cli-interface.md:171-173

### Integration & Validation

- [ ] **T053** Write comprehensive integration tests in tests/integration/test_todo_app.py
  - **Preconditions**: All implementation tasks complete (T001-T052)
  - **Actions**:
    - Test complete end-to-end workflows for all user stories
    - Test all edge cases from spec.md:78-101
    - Test error paths for each operation
    - Mock stdin/stdout for automated testing
  - **Expected Output**: Full integration test suite
  - **Artifacts Modified**: `tests/integration/test_todo_app.py`
  - **Spec Reference**: spec.md:78-101 (Edge cases), all acceptance scenarios

- [ ] **T054** Run complete test suite and verify 100% pass rate
  - **Preconditions**: T053 complete (all tests written)
  - **Actions**: Run `pytest tests/ -v --tb=short`
  - **Expected Output**: All tests PASS, no failures
  - **Artifacts**: None (verification)
  - **Spec Reference**: constitution:456-459 (Test coverage: 100% of FRs)

- [ ] **T055** Manual testing against quickstart.md workflows
  - **Preconditions**: T054 complete (automated tests pass)
  - **Actions**:
    - Run application: `python src/todo_app.py`
    - Execute all workflows from quickstart.md:75-155
    - Verify application matches all contracts in cli-interface.md
    - Test on Python 3.11, 3.12 if available
  - **Expected Output**: All manual tests pass, UX matches specification
  - **Artifacts**: None (verification)
  - **Spec Reference**: quickstart.md:75-155 (Complete workflow example)

- [ ] **T056** Verify constitutional compliance checklist
  - **Preconditions**: T055 complete (all testing done)
  - **Actions**:
    - Verify Principle I: No code without spec (all code traces to spec.md/plan.md) ✓
    - Verify Principle III: No future-phase features (no persistence, auth, etc.) ✓
    - Verify Principle IV: TDD followed (RED-GREEN-REFACTOR cycle for all features) ✓
    - Verify Principle V: Clean architecture (3 layers: CLI, Service, Model) ✓
    - Verify Principle VII: Python 3.11+ stdlib only, no external dependencies ✓
  - **Expected Output**: All constitutional principles verified
  - **Artifacts**: None (verification)
  - **Spec Reference**: constitution:24-207, plan.md:24-66 (Constitution Check)

---

## Dependencies & Execution Order

### Phase Dependencies

1. **Setup (Phase 1)**: T001-T003 - No dependencies, start immediately
2. **Foundational (Phase 2)**: T004-T007 - Depends on Setup, BLOCKS all user stories
3. **User Story 1 (Phase 3)**: T008-T024 - Depends on Foundational
4. **User Story 2 (Phase 4)**: T025-T033 - Depends on US1 (uses add/view)
5. **User Story 3 (Phase 5)**: T034-T040 - Depends on US1 (uses add/view)
6. **User Story 4 (Phase 6)**: T041-T047 - Depends on US1 (uses add/view)
7. **Polish (Phase 7)**: T048-T056 - Depends on all US implementations

### TDD Workflow for Each User Story

1. **RED Phase**: Write tests FIRST, ensure they FAIL
2. **GREEN Phase**: Implement code to make tests PASS (minimal code)
3. **Refactor** (optional): Improve code quality while keeping tests passing
4. **Verification**: Run full test suite to confirm

### Parallel Opportunities

- T001-T003 can run in parallel (setup tasks)
- T004-T007 can run in parallel (foundational: different modules)
- Within RED phases: all test writing tasks marked [P] can run parallel
- Within GREEN phases: tasks marked [P] (different files) can run parallel
- User Stories 2, 3, 4 can be implemented in parallel after US1 complete (by different developers)

### Critical Path

**Shortest path to MVP** (User Story 1 only):
T001 → T002 → T003 → T004 → T005 → T006 → T007 → T008-T013 (RED) → T014-T024 (GREEN) → MVP Complete

**Full Phase I completion**:
MVP → US2 (T025-T033) → US3 (T034-T040) → US4 (T041-T047) → Polish (T048-T056) → Phase I Complete

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup (T001-T003)
2. Complete Phase 2: Foundational (T004-T007) - CRITICAL
3. Complete Phase 3: User Story 1 (T008-T024)
4. **STOP and VALIDATE**: Run app, add tasks, view list
5. Decision point: deploy MVP or continue to US2

### Incremental Delivery

1. Foundation → US1 (MVP) → Test independently
2. US1 → US2 → Test toggle completion
3. US2 → US3 → Test update functionality
4. US3 → US4 → Test deletion
5. US4 → Polish → Complete Phase I

### Parallel Team Strategy

With 3 developers after Foundational complete:
- Dev A: User Story 1 (T008-T024)
- Wait for Dev A → Dev B: User Story 2 (T025-T033)
- Wait for Dev A → Dev C: User Story 3 (T034-T040)
- After B & C → Any Dev: User Story 4 (T041-T047)
- After all → Any Dev: Polish (T048-T056)

---

## Notes

- **TDD Mandatory**: Per constitution:99-117, all user story implementation follows RED-GREEN-REFACTOR
- **Phase Isolation**: No Phase II+ features (persistence, web, auth) per constitution:74-97
- **Atomic Tasks**: Each task is small, testable, and has clear acceptance criteria
- **Traceability**: Every task references spec.md, plan.md, data-model.md, or contracts/
- **Test Coverage**: 100% of FR-001 through FR-015, all edge cases, all acceptance scenarios
- **File Paths**: All paths are explicit and match plan.md:83-110 structure
- **Dependencies**: Clearly marked; foundational phase blocks all user stories
- **Verification**: Multiple checkpoints ensure quality (T013, T024, T027, T033, T036, T040, T043, T047, T054, T055, T056)

**Total Tasks**: 56 atomic, testable, sequential tasks
**Estimated Completion**: MVP (US1) = 24 tasks, Full Phase I = 56 tasks
**Ready for Implementation**: All tasks defined, `/sp.implement` can begin
