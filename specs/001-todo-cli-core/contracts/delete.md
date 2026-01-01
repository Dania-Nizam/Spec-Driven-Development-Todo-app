# Contract: `todo delete`

**Command**: `todo delete <ID>`

**Purpose**: Remove a todo item from the list

## Input

| Argument | Type | Required | Description |
|----------|------|----------|-------------|
| `ID` | integer | Yes | The todo ID to delete |

## Output (stdout)

**Success**:

```
Deleted todo [ID: 1] "Buy groceries"
```

Or simple format:

```
Removed "Buy groceries" (ID: 1)
```

## Errors (stderr)

| Error Code | Message | Exit Code |
|------------|---------|-----------|
| `NOT_FOUND` | "Todo with ID {id} not found" | 1 |
| `GENERIC_ERROR` | "Failed to delete todo: {reason}" | 1 |

## Examples

```bash
# Delete by ID
todo delete 1

# With confirmation (optional, for safety)
todo delete 1 --force  # Skip confirmation if implemented
```

## Implementation Notes

- Remove todo from in-memory store
- Confirm deletion to user with ID and title
- If confirmation is implemented, prompt before deletion
