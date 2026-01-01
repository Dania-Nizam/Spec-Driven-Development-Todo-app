"""Todo entity representing a task in the todo list."""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Optional


@dataclass
class Todo:
    """Represents a task in the todo list."""

    id: Optional[int] = None
    title: str = ""
    description: str = ""
    status: str = "pending"
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def __post_init__(self) -> None:
        """Validate the todo after initialization."""
        if not self.title:
            raise ValueError("Title cannot be empty")
        if self.status not in ("pending", "complete"):
            raise ValueError("Status must be 'pending' or 'complete'")

    def mark_complete(self) -> None:
        """Mark the todo as complete."""
        self.status = "complete"
        self.updated_at = datetime.now(timezone.utc)

    def mark_pending(self) -> None:
        """Mark the todo as pending."""
        self.status = "pending"
        self.updated_at = datetime.now(timezone.utc)

    def update_title(self, new_title: str) -> None:
        """Update the todo title."""
        if not new_title:
            raise ValueError("Title cannot be empty")
        self.title = new_title
        self.updated_at = datetime.now(timezone.utc)

    def update_description(self, new_description: str) -> None:
        """Update the todo description."""
        self.description = new_description
        self.updated_at = datetime.now(timezone.utc)

    def to_dict(self) -> dict:
        """Convert todo to dictionary representation."""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "status": self.status,
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat(),
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Todo":
        """Create a Todo from a dictionary."""
        created_at = data.get("created_at")
        updated_at = data.get("updated_at")

        if isinstance(created_at, str):
            created_at = datetime.fromisoformat(created_at.replace("Z", "+00:00"))
        if isinstance(updated_at, str):
            updated_at = datetime.fromisoformat(updated_at.replace("Z", "+00:00"))

        return cls(
            id=data["id"],
            title=data["title"],
            description=data.get("description", ""),
            status=data.get("status", "pending"),
            created_at=created_at or datetime.now(timezone.utc),
            updated_at=updated_at or datetime.now(timezone.utc),
        )
