"""Output formatting for the todo CLI."""

from typing import Optional

from src.models.todo import Todo


def format_todo_created(todo: Todo) -> str:
    """Format output for a newly created todo.

    Args:
        todo: The todo that was created.

    Returns:
        Formatted string for display.
    """
    return f"Created todo [ID: {todo.id}]\nTitle: {todo.title}\nStatus: {todo.status}"


def format_todo_list(todos: list[Todo], status_filter: Optional[str] = None) -> str:
    """Format output for listing todos.

    Args:
        todos: List of todos to display.
        status_filter: Optional status filter that was applied.

    Returns:
        Formatted string for display.
    """
    if not todos:
        if status_filter:
            return f"No {status_filter} todos found. Add one with: todo add \"Your task\""
        return "No todos found. Add one with: todo add \"Your task\""

    lines = []
    if status_filter:
        lines.append(f"Showing {len(todos)} {status_filter} todos:")

    # Header
    lines.append(f"{'ID':<4} | {'Status':<8} | Title")
    lines.append("-" * 4 + "-+-" + "-" * 8 + "-+-" + "-" * 30)

    # Todo rows
    for todo in todos:
        status_indicator = "[x]" if todo.status == "complete" else "[ ]"
        truncated_title = todo.title[:28] + ".." if len(todo.title) > 30 else todo.title
        lines.append(f"{todo.id:<4} | {status_indicator:<8} | {truncated_title}")

    return "\n".join(lines)


def format_todo_updated(todo: Todo, changes: dict) -> str:
    """Format output for an updated todo.

    Args:
        todo: The todo that was updated.
        changes: Dictionary of changed fields with old and new values.

    Returns:
        Formatted string for display.
    """
    lines = [f"Updated todo [ID: {todo.id}]"]
    for field, (old_val, new_val) in changes.items():
        lines.append(f'{field.capitalize()}: "{old_val}" -> "{new_val}"')
    return "\n".join(lines)


def format_todo_deleted(todo: Todo) -> str:
    """Format output for a deleted todo.

    Args:
        todo: The todo that was deleted.

    Returns:
        Formatted string for display.
    """
    return f'Deleted todo [ID: {todo.id}] "{todo.title}"'


def format_error(message: str) -> str:
    """Format an error message.

    Args:
        message: The error message to display.

    Returns:
        Formatted error string.
    """
    return f"Error: {message}"


def format_not_found(todo_id: int) -> str:
    """Format a 'not found' message.

    Args:
        todo_id: The ID that was not found.

    Returns:
        Formatted not found string.
    """
    return f"Todo with ID {todo_id} not found"
