"""Unit tests for the TodoStore class."""

import pytest
from src.models.todo import Todo
from src.services.todo_store import TodoStore
from src.errors import TodoNotFoundError


class TestTodoStore:
    """Tests for the TodoStore class."""

    def setup_method(self) -> None:
        """Set up a fresh TodoStore for each test."""
        self.store = TodoStore()

    def test_add_assigns_auto_increment_id(self) -> None:
        """Test that add assigns auto-incrementing IDs."""
        todo1 = Todo(title="First todo")
        todo2 = Todo(title="Second todo")

        result1 = self.store.add(todo1)
        result2 = self.store.add(todo2)

        assert result1.id == 1
        assert result2.id == 2

    def test_add_returns_todo_with_assigned_id(self) -> None:
        """Test that add returns the todo with assigned ID."""
        todo = Todo(title="Test todo")
        result = self.store.add(todo)

        assert result is todo
        assert result.id == 1

    def test_get_returns_todo(self) -> None:
        """Test retrieving a todo by ID."""
        added = self.store.add(Todo(title="Test todo"))
        retrieved = self.store.get(added.id)

        assert retrieved is added
        assert retrieved.title == "Test todo"

    def test_get_raises_error_for_nonexistent_todo(self) -> None:
        """Test that get raises TodoNotFoundError for nonexistent ID."""
        with pytest.raises(TodoNotFoundError):
            self.store.get(999)

    def test_get_or_none_returns_todo(self) -> None:
        """Test get_or_none returns todo when found."""
        added = self.store.add(Todo(title="Test"))
        result = self.store.get_or_none(added.id)

        assert result is added

    def test_get_or_none_returns_none_for_missing(self) -> None:
        """Test get_or_none returns None when not found."""
        result = self.store.get_or_none(999)

        assert result is None

    def test_list_returns_all_todos(self) -> None:
        """Test listing all todos."""
        self.store.add(Todo(title="First"))
        self.store.add(Todo(title="Second"))
        self.store.add(Todo(title="Third"))

        todos = self.store.list()

        assert len(todos) == 3

    def test_list_orders_by_creation_time(self) -> None:
        """Test that list returns todos in creation order."""
        todo1 = self.store.add(Todo(title="First"))
        todo2 = self.store.add(Todo(title="Second"))
        todo3 = self.store.add(Todo(title="Third"))

        todos = self.store.list()

        assert todos[0].id == todo1.id
        assert todos[1].id == todo2.id
        assert todos[2].id == todo3.id

    def test_list_with_status_filter_pending(self) -> None:
        """Test filtering by pending status."""
        self.store.add(Todo(title="Pending 1", status="pending"))
        self.store.add(Todo(title="Complete 1", status="complete"))
        self.store.add(Todo(title="Pending 2", status="pending"))

        todos = self.store.list(status_filter="pending")

        assert len(todos) == 2
        for todo in todos:
            assert todo.status == "pending"

    def test_list_with_status_filter_complete(self) -> None:
        """Test filtering by complete status."""
        self.store.add(Todo(title="Pending 1", status="pending"))
        self.store.add(Todo(title="Complete 1", status="complete"))
        self.store.add(Todo(title="Complete 2", status="complete"))

        todos = self.store.list(status_filter="complete")

        assert len(todos) == 2
        for todo in todos:
            assert todo.status == "complete"

    def test_list_empty_returns_empty_list(self) -> None:
        """Test that listing empty store returns empty list."""
        todos = self.store.list()

        assert len(todos) == 0

    def test_update_title(self) -> None:
        """Test updating a todo's title."""
        added = self.store.add(Todo(title="Original"))
        updated = self.store.update(added.id, title="Updated")

        assert updated.title == "Updated"
        assert updated.updated_at >= added.created_at

    def test_update_status_to_complete(self) -> None:
        """Test updating status to complete."""
        added = self.store.add(Todo(title="Test", status="pending"))
        updated = self.store.update(added.id, status="complete")

        assert updated.status == "complete"

    def test_update_status_to_pending(self) -> None:
        """Test updating status to pending."""
        added = self.store.add(Todo(title="Test", status="complete"))
        updated = self.store.update(added.id, status="pending")

        assert updated.status == "pending"

    def test_update_multiple_fields(self) -> None:
        """Test updating multiple fields at once."""
        added = self.store.add(Todo(title="Original", description="Desc", status="pending"))
        updated = self.store.update(
            added.id,
            title="New Title",
            description="New Desc",
            status="complete",
        )

        assert updated.title == "New Title"
        assert updated.description == "New Desc"
        assert updated.status == "complete"

    def test_update_raises_error_for_nonexistent(self) -> None:
        """Test that update raises error for nonexistent todo."""
        with pytest.raises(TodoNotFoundError):
            self.store.update(999, title="Updated")

    def test_delete_removes_todo(self) -> None:
        """Test deleting a todo."""
        added = self.store.add(Todo(title="To delete"))

        result = self.store.delete(added.id)

        assert result is True
        assert self.store.count() == 0

    def test_delete_raises_error_for_nonexistent(self) -> None:
        """Test that delete raises error for nonexistent todo."""
        with pytest.raises(TodoNotFoundError):
            self.store.delete(999)

    def test_count_returns_correct_number(self) -> None:
        """Test that count returns the correct number of todos."""
        assert self.store.count() == 0

        self.store.add(Todo(title="First"))
        assert self.store.count() == 1

        self.store.add(Todo(title="Second"))
        assert self.store.count() == 2

    def test_clear_removes_all_todos(self) -> None:
        """Test that clear removes all todos."""
        self.store.add(Todo(title="First"))
        self.store.add(Todo(title="Second"))
        self.store.add(Todo(title="Third"))

        self.store.clear()

        assert self.store.count() == 0
        assert self.store.list() == []

    def test_add_after_clear_continues_id_sequence(self) -> None:
        """Test that add after clear starts with ID 1."""
        self.store.add(Todo(title="First"))
        self.store.add(Todo(title="Second"))
        self.store.clear()

        todo = self.store.add(Todo(title="After clear"))

        assert todo.id == 1
