# Contract: `todo list`

**Command**: `todo list [--status STATUS]`

**Purpose**: Display all todos in the user's list

## Input

| Argument | Type | Required | Description |
|----------|------|----------|-------------|
| `--status` / `-s` | string | No | Filter by status: `pending` or `complete` |

## Output (stdout)

**Success (with todos)**:

```
ID  | Status    | Title
----|-----------|----------------
1   | pending   | Buy groceries
2   | complete  | Call dentist
```

Or simple list format:

```
1. [ ] Buy groceries
2. [x] Call dentist
```

**Success (empty list)**:

```
No todos found. Add one with: todo add "Your task"
```

**Filtered results**:

```
Showing 2 pending todos:
1. [ ] Buy groceries
2. [ ] Finish report
```

## Errors (stderr)

| Error Code | Message | Exit Code |
|------------|---------|-----------|
| `INVALID_STATUS` | "Invalid status. Use 'pending' or 'complete'" | 1 |
| `GENERIC_ERROR` | "Failed to list todos: {reason}" | 1 |

## Examples

```bash
# List all todos
todo list

# List only pending todos
todo list --status pending
todo list -s pending

# List only completed todos
todo list --status complete
todo list -s complete
```

## Implementation Notes

- Sort todos by creation time (oldest first)
- Include ID, status indicator, and title in output
- If filtering, show filter context in output
- Handle empty list with helpful message
