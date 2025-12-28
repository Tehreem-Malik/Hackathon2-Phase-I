# Data Model: Phase I Console Todo

**Feature**: Phase I Console Todo
**Created**: 2025-12-27
**Source**: Derived from [spec.md](spec.md) requirements

## Entity: Task

Represents a single todo item in the user's list.

### Attributes

| Attribute | Type | Constraints | Default | Description |
|-----------|------|-------------|---------|-------------|
| `id` | `int` | Positive integer, unique within session | Auto-assigned | Unique identifier for the task |
| `description` | `str` | 1-500 characters after trimming, non-empty | None (required) | What the user needs to do |
| `is_complete` | `bool` | True or False | `False` | Whether the task has been completed |

### Validation Rules

1. **ID Validation**:
   - Must be positive integer (> 0)
   - Auto-assigned by system starting from 1
   - Never reused within a session (even after deletion)

2. **Description Validation**:
   - MUST NOT be empty after stripping leading/trailing whitespace
   - MUST be trimmed (leading/trailing whitespace removed) before storage
   - MUST be ≤ 500 characters after trimming
   - MAY contain any UTF-8 characters (alphanumeric, punctuation, spaces, etc.)

3. **Completion Status Validation**:
   - MUST be boolean type (True or False)
   - Defaults to False (incomplete) on task creation

### State Transitions

```
┌─────────┐
│  NEW    │
│ (Create)│
└────┬────┘
     │ id assigned
     │ description validated
     │ is_complete = False
     ▼
┌──────────┐
│INCOMPLETE│◄─────┐
└────┬─────┘      │
     │            │
     │ Toggle     │ Toggle
     │ Complete   │ Incomplete
     │            │
     ▼            │
┌──────────┐      │
│ COMPLETE │──────┘
└────┬─────┘
     │
     │ Any state can be:
     │ - Updated (new description)
     │ - Deleted (permanent removal)
     │
     ▼
┌─────────┐
│ DELETED │ (Terminal state)
└─────────┘
```

### State Descriptions

- **NEW**: Transient state during task creation before validation
- **INCOMPLETE**: Default state after creation; task not yet done
- **COMPLETE**: User has marked task as finished
- **DELETED**: Task removed from system (permanent within session)

### Invariants

Properties that MUST always be true for a valid Task:

1. `id > 0` (positive integer)
2. `len(description.strip()) > 0` (non-empty after trimming)
3. `len(description) <= 500` (within character limit)
4. `is_complete` is either `True` or `False` (no other values)
5. Once deleted, a task cannot be recovered (no undo in Phase I)
6. Task IDs are never reused within a session

### Relationships

**Phase I**: No relationships (single entity system)

**Future Phases** (not implemented in Phase I):
- Phase III: Task → User (many-to-one)
- Phase IV: Task → Tags (many-to-many)
- Phase IV: Task → Task (subtask relationship)

### Example Instances

**Valid Tasks**:

```python
Task(id=1, description="Buy groceries", is_complete=False)
Task(id=2, description="Review PR #42", is_complete=True)
Task(id=3, description="Call dentist to schedule appointment", is_complete=False)
Task(id=100, description="A" * 500, is_complete=False)  # Maximum length
```

**Invalid Tasks** (would be rejected by validation):

```python
Task(id=0, description="Invalid ID", is_complete=False)  # ID must be > 0
Task(id=1, description="", is_complete=False)  # Empty description
Task(id=1, description="   ", is_complete=False)  # Whitespace-only description
Task(id=1, description="A" * 501, is_complete=False)  # Exceeds 500 char limit
```

### Implementation Notes

**Python Representation**:

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class Task:
    """Immutable task entity (Phase I)"""
    id: int
    description: str
    is_complete: bool = False

    def __post_init__(self):
        """Validate invariants on construction"""
        if self.id <= 0:
            raise ValueError("Task ID must be positive")
        if not self.description.strip():
            raise ValueError("Task description cannot be empty")
        if len(self.description) > 500:
            raise ValueError("Task description cannot exceed 500 characters")
```

**Design Decisions**:

1. **Immutability** (`frozen=True`):
   - Tasks are immutable once created
   - Updates create new Task instances (functional style)
   - Prevents accidental modification bugs
   - Simplifies reasoning about state

2. **No Timestamps** (Phase I):
   - Specification explicitly excludes creation date, due date, etc.
   - Keeps model minimal and focused
   - Future phases may add temporal metadata

3. **No Validation in Model** (Alternative Approach):
   - Validation could be pushed to service layer entirely
   - Model remains pure data structure
   - Service layer enforces all business rules
   - This approach may be preferred for Phase I simplicity

### Business Rules Summary

Extracted from [spec.md](spec.md):

- **FR-002**: System MUST allow users to add new tasks (requires valid description)
- **FR-003**: System MUST automatically assign unique integer ID starting from 1
- **FR-008**: System MUST validate descriptions are not empty after trimming
- **FR-011**: System MUST automatically trim leading/trailing whitespace
- **FR-015**: System MUST limit descriptions to 500 characters maximum

All business rules are enforced at the service layer, not at the model level, for Phase I.
