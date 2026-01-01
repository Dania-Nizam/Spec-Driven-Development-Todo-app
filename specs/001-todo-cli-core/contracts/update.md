# Contract: `todo update`

**Command**: `todo update <ID> [--title "NEW_TITLE"] [--description "NEW_DESCRIPTION"] [--status STATUS]`

**Purpose**: Modify an existing todo item

## Input

| Argument | Type | Required | Description |
|----------|------|----------|-------------|
| `ID` | integer | Yes | The todo ID to update |
| `--title` / `-t` | string | No | New title for the todo |
| `--description` / `-d` | string | No | New description for the todo |
| `--status` / `-s` | string | No | New status: `pending` or `complete` |

## Output (stdout)

**Success (title update)**:

```
Updated todo [ID: 1]
Title: "Buy milk" -> "Buy groceries"
```

**Success (status update)**:

```
Updated todo [ID: 1]
Status: pending -> complete
```

**Success (multiple fields)**:

```
Updated todo [ID: 1]
Title: "Buy milk" -> "Buy groceries"
Status: pending -> complete
```

## Errors (stderr)

| Error Code | Message | Exit Code |
|------------|---------|-----------|
| `NOT_FOUND` | "Todo with ID {id} not found" | 1 |
| `VALIDATION_ERROR` | "Title cannot be empty" | 1 |
| `INVALID_STATUS` | "Invalid status. Use 'pending' or 'complete'" | 1 |
| `NO_CHANGES` | "No changes specified" | 1 |
| `GENERIC_ERROR` | "Failed to update todo: {reason}" | 1 |

## Examples

```bash
# Update title
todo update 1 --title "Buy groceries"

# Mark as complete
todo update 1 --status complete
todo update 1 -s complete

# Update description
todo update 1 --description "Milk, eggs, bread"
todo update 1 -d "Milk, eggs, bread"

# Multiple updates
todo update 1 --title "Buy groceries" --status complete
```

## Implementation Notes

- At least one of `--title`, `--description`, or `--status` is required
- Only update specified fields (partial update)
- Update `updated_at` timestamp on any change
- Show before/after for changed fields
- Return exit code 1 if no changes specified
