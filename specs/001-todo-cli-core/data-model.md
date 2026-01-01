# Data Model: todo-cli-core

**Feature**: CLI Todo Application
**Date**: 2025-12-31
**Phase**: Phase 1 - Design

## Entities

### Todo

Represents a task in the todo list.

**Attributes**:

| Field | Type | Required | Default | Description |
|-------|------|----------|---------|-------------|
| `id` | integer | Yes | auto-increment | Unique identifier for the todo |
| `title` | string | Yes | N/A | Brief description of the task |
| `description` | string | No | `""` | Detailed information about the task |
| `status` | string | No | `"pending"` | Completion state: `"pending"` or `"complete"` |
| `created_at` | datetime | Yes | auto-now | Timestamp when the todo was created |
| `updated_at` | datetime | Yes | auto-now | Timestamp when the todo was last modified |

**Validation Rules**:
- `title`: Must be non-empty string (max length TBD by implementation)
- `status`: Must be either `"pending"` or `"complete"`
- `id`: Must be positive integer, unique within the store

**State Transitions**:

```
pending --mark_complete--> complete
complete --mark_pending--> pending
(title/description can be updated in either state)
```

**Example**:

```json
{
  "id": 1,
  "title": "Buy groceries",
  "description": "Milk, eggs, bread",
  "status": "pending",
  "created_at": "2025-12-31T10:00:00Z",
  "updated_at": "2025-12-31T10:00:00Z"
}
```

## Data Stores

### TodoStore

In-memory storage for Todo entities.

**Implementation**:

```python
class TodoStore:
    def __init__(self):
        self._todos: dict[int, Todo] = {}
        self._next_id: int = 1

    def add(self, todo: Todo) -> Todo:
        """Add a new todo with auto-assigned ID."""

    def get(self, id: int) -> Todo | None:
        """Retrieve todo by ID."""

    def list(self) -> list[Todo]:
        """Return all todos ordered by creation time."""

    def update(self, id: int, **kwargs) -> Todo:
        """Update todo fields, update updated_at timestamp."""

    def delete(self, id: int) -> bool:
        """Remove todo by ID. Returns True if deleted."""

    def count(self) -> int:
        """Return total number of todos."""
```

**Design Notes**:
- Dictionary keyed by ID for O(1) lookups
- Auto-incrementing ID counter
- In-memory only (session duration per Phase 1)

## Error Types

| Error Type | Condition | User Message |
|------------|-----------|--------------|
| `TodoNotFoundError` | ID not found | "Todo with ID {id} not found" |
| `ValidationError` | Invalid input | "Title cannot be empty" |
| `DuplicateTodoError` | Duplicate add | (Not applicable with auto-ID) |
