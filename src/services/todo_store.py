import json
from pathlib import Path
from typing import Optional
from src.models.todo import Todo
from src.errors import TodoNotFoundError

class TodoStore:
    FILE_PATH = Path("todos.json")

    def __init__(self) -> None:
        self._todos: dict[int, Todo] = {}
        self._next_id: int = 1
        self.load()  # Load existing todos from JSON

    def load(self) -> None:
        """Load todos from JSON file."""
        if self.FILE_PATH.exists():
            with open(self.FILE_PATH, "r") as f:
                data = json.load(f)
                self._todos = {}
                max_id = 0
                for item in data:
                    todo = Todo.from_dict(item)
                    self._todos[todo.id] = todo
                    if todo.id > max_id:
                        max_id = todo.id
                self._next_id = max_id + 1
        else:
            self._todos = {}
            self._next_id = 1

    def save(self) -> None:
        """Save todos to JSON file."""
        with open(self.FILE_PATH, "w") as f:
            json.dump([t.to_dict() for t in self._todos.values()], f, indent=2)

    def add(self, todo: Todo) -> Todo:
        todo.id = self._next_id
        self._next_id += 1
        self._todos[todo.id] = todo
        self.save()  # Save after adding
        return todo

    def get(self, todo_id: int) -> Todo:
        if todo_id not in self._todos:
            raise TodoNotFoundError(todo_id)
        return self._todos[todo_id]

    def get_or_none(self, todo_id: int) -> Optional[Todo]:
        return self._todos.get(todo_id)

    def list(self, status_filter: Optional[str] = None) -> list[Todo]:
        todos = list(self._todos.values())
        todos.sort(key=lambda t: t.created_at)
        if status_filter:
            todos = [t for t in todos if t.status == status_filter]
        return todos

    def update(self, todo_id: int, **kwargs) -> Todo:
        todo = self.get(todo_id)
        if "title" in kwargs:
            todo.update_title(kwargs["title"])
        if "description" in kwargs:
            todo.update_description(kwargs["description"])
        if "status" in kwargs:
            new_status = kwargs["status"]
            if new_status == "complete":
                todo.mark_complete()
            elif new_status == "pending":
                todo.mark_pending()
        self.save()  # Save after updating
        return todo

    def delete(self, todo_id: int) -> bool:
        if todo_id not in self._todos:
            raise TodoNotFoundError(todo_id)
        del self._todos[todo_id]
        self.save()  # Save after deleting
        return True

    def count(self) -> int:
        return len(self._todos)

    def clear(self) -> None:
        self._todos.clear()
        self._next_id = 1
        self.save()  # Save after clearing
