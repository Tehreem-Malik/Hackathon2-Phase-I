"""Task domain model for Phase I console todo application.

This module defines the Task entity per data-model.md specifications.
Task is an immutable dataclass representing a todo item.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Task:
    """Immutable task entity.

    Attributes:
        id: Unique integer identifier (auto-assigned, starting from 1)
        description: Task description (1-500 characters, trimmed)
        is_complete: Completion status (default: False)

    Spec Reference:
        - spec.md:125-129 (Task entity definition)
        - data-model.md:11-20 (Task attributes)
        - plan.md:242-245 (Task entity design)
    """
    id: int
    description: str
    is_complete: bool = False
