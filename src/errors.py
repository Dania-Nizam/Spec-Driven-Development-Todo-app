"""Custom exceptions for the todo CLI application."""


class TodoError(Exception):
    """Base exception for todo-related errors."""

    def __init__(self, message: str) -> None:
        self.message = message
        super().__init__(self.message)


class TodoNotFoundError(TodoError):
    """Raised when a todo with the given ID is not found."""

    def __init__(self, todo_id: int) -> None:
        self.todo_id = todo_id
        message = f"Todo with ID {todo_id} not found"
        super().__init__(message)


class ValidationError(TodoError):
    """Raised when validation fails for a todo operation."""

    def __init__(self, message: str) -> None:
        super().__init__(message)


class DuplicateTodoError(TodoError):
    """Raised when attempting to add a duplicate todo."""

    def __init__(self, message: str = "Todo already exists") -> None:
        super().__init__(message)
