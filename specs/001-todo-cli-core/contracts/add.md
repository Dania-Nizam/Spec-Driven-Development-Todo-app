# Contract: `todo add`

**Command**: `todo add "TITLE" [--description "DESCRIPTION"]`

**Purpose**: Create a new todo item

## Input

| Argument | Type | Required | Description |
|----------|------|----------|-------------|
| `TITLE` | string | Yes | Brief description of the task |
| `--description` / `-d` | string | No | Detailed information about the task |

## Output (stdout)

**Success**:

```text
Created todo [ID: 1]
Title: Buy groceries
Status: pending
```

Or simple format:

```text
Added todo "Buy groceries" (ID: 1)
```

## Errors (stderr)

| Error Code | Message | Exit Code |
|------------|---------|-----------|
| `VALIDATION_ERROR` | "Title cannot be empty" | 1 |
| `GENERIC_ERROR` | "Failed to create todo: {reason}" | 1 |

## Examples

```bash
# Basic usage
todo add "Buy groceries"

# With description
todo add "Buy groceries" --description "Milk, eggs, bread"
todo add "Buy groceries" -d "Milk, eggs, bread"
```

## Implementation Notes

- Auto-assign next available ID (starting from 1)
- Set status to "pending" by default
- Set created_at and updated_at to current time
- Display newly created todo to user
