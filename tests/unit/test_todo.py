"""Unit tests for the Todo class."""

import pytest
from src.models.todo import Todo


class TestTodo:
    """Tests for the Todo class."""

    def test_todo_initialization_with_minimal_fields(self) -> None:
        """Test creating a todo with only required fields."""
        todo = Todo(id=1, title="Buy groceries")

        assert todo.id == 1
        assert todo.title == "Buy groceries"
        assert todo.description == ""
        assert todo.status == "pending"
        assert todo.created_at is not None
        assert todo.updated_at is not None

    def test_todo_initialization_with_all_fields(self) -> None:
        """Test creating a todo with all fields."""
        todo = Todo(
            id=1,
            title="Buy groceries",
            description="Milk, eggs, bread",
            status="complete",
        )

        assert todo.id == 1
        assert todo.title == "Buy groceries"
        assert todo.description == "Milk, eggs, bread"
        assert todo.status == "complete"

    def test_todo_title_cannot_be_empty(self) -> None:
        """Test that a todo cannot have an empty title."""
        with pytest.raises(ValueError, match="Title cannot be empty"):
            Todo(id=1, title="")

    def test_todo_status_must_be_valid(self) -> None:
        """Test that status must be 'pending' or 'complete'."""
        with pytest.raises(ValueError, match="Status must be 'pending' or 'complete'"):
            Todo(id=1, title="Test", status="invalid")

    def test_mark_complete(self) -> None:
        """Test marking a todo as complete."""
        todo = Todo(id=1, title="Test")
        todo.mark_complete()

        assert todo.status == "complete"
        assert todo.updated_at >= todo.created_at

    def test_mark_pending(self) -> None:
        """Test marking a todo as pending."""
        todo = Todo(id=1, title="Test", status="complete")
        todo.mark_pending()

        assert todo.status == "pending"
        assert todo.updated_at >= todo.created_at

    def test_update_title(self) -> None:
        """Test updating the todo title."""
        todo = Todo(id=1, title="Original")
        todo.update_title("Updated")

        assert todo.title == "Updated"
        assert todo.updated_at >= todo.created_at

    def test_update_title_empty_raises_error(self) -> None:
        """Test that updating with empty title raises error."""
        todo = Todo(id=1, title="Original")

        with pytest.raises(ValueError, match="Title cannot be empty"):
            todo.update_title("")

    def test_update_description(self) -> None:
        """Test updating the todo description."""
        todo = Todo(id=1, title="Test")
        todo.update_description("New description")

        assert todo.description == "New description"
        assert todo.updated_at >= todo.created_at

    def test_to_dict(self) -> None:
        """Test converting todo to dictionary."""
        todo = Todo(id=1, title="Test", description="Desc", status="pending")
        result = todo.to_dict()

        assert result["id"] == 1
        assert result["title"] == "Test"
        assert result["description"] == "Desc"
        assert result["status"] == "pending"
        assert "created_at" in result
        assert "updated_at" in result

    def test_from_dict(self) -> None:
        """Test creating todo from dictionary."""
        data = {
            "id": 1,
            "title": "Test",
            "description": "Desc",
            "status": "complete",
            "created_at": "2025-01-01T12:00:00Z",
            "updated_at": "2025-01-01T12:30:00Z",
        }

        todo = Todo.from_dict(data)

        assert todo.id == 1
        assert todo.title == "Test"
        assert todo.description == "Desc"
        assert todo.status == "complete"

    def test_from_dict_with_minimal_data(self) -> None:
        """Test creating todo from dictionary with minimal data."""
        data = {"id": 1, "title": "Test"}

        todo = Todo.from_dict(data)

        assert todo.id == 1
        assert todo.title == "Test"
        assert todo.description == ""
        assert todo.status == "pending"

    def test_roundtrip_to_dict_from_dict(self) -> None:
        """Test that to_dict and from_dict are inverse operations."""
        original = Todo(id=1, title="Test", description="Desc", status="complete")
        data = original.to_dict()
        restored = Todo.from_dict(data)

        assert restored.id == original.id
        assert restored.title == original.title
        assert restored.description == original.description
        assert restored.status == original.status
