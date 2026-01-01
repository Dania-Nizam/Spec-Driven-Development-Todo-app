"""Command handlers for the todo CLI."""

from typing import Optional
from datetime import datetime

from src.errors import TodoNotFoundError, ValidationError
from src.models.todo import Todo
from src.services.todo_store import TodoStore


class CommandHandlers:
    """Handler class for todo CLI commands."""

    def __init__(self) -> None:
        """Initialize the command handlers with a fresh TodoStore."""
        self.store = TodoStore()

    def handle_add(self, title: str, description: str = "") -> tuple[bool, str]:
        try:
            if not title.strip():
                return False, "Title cannot be empty"

            todo = Todo(
                id=0,
                title=title,
                description=description,
                status="pending",
                # Agar aapki model mein priority aur created_at hai to yahan add karein
            )
            added = self.store.add(todo)
            return True, f'Added todo "{added.title}" (ID: {added.id})'
        except Exception as e:
            return False, f"Failed to create todo: {e}"

    def handle_list(self, status_filter: Optional[str] = None) -> tuple[bool, str]:
        """Handle the 'list' command with Table UI."""
        try:
            todos = self.store.list(status_filter=status_filter)
            
            if not todos:
                return True, "No tasks found."

            # Header jaisa image mein tha
            filter_text = status_filter.capitalize() if status_filter else "All"
            output = f"\n--- {filter_text} Tasks ({len(todos)} tasks) ---\n"
            output += f"{'ID':<5} {'Title':<20} {'Status':<15} {'Priority':<10} {'Created At'}\n"
            output += "-" * 75 + "\n"

            for t in todos:
                # Note: 'low' aur date dummy hain agar aapke model mein nahi hain
                priority = getattr(t, 'priority', 'low')
                created = getattr(t, 'created_at', datetime.now().strftime("%Y-%m-%d %H:%M"))
                
                output += f"{t.id:<5} {t.title[:18]:<20} {t.status:<15} {priority:<10} {created}\n"
            
            return True, output
        except Exception as e:
            return False, f"Failed to list todos: {e}"

    # --- NAYE FEATURES JO AAPNE SCREENSHOT MEIN DIKHAYE ---

    def handle_toggle_status(self, todo_id: str) -> tuple[bool, str]:
        """Option 5: Mark Task Complete / Incomplete"""
        try:
            t_id = int(todo_id)
            todo = self.store.get(t_id)
            new_status = "completed" if todo.status == "pending" else "pending"
            self.store.update(t_id, status=new_status)
            return True, f"Task {t_id} marked as {new_status}."
        except Exception as e:
            return False, f"Error: {e}"

    def handle_search(self, query: str) -> tuple[bool, str]:
        """Option 6: Search Tasks"""
        try:
            todos = self.store.list()
            results = [t for t in todos if query.lower() in t.title.lower()]
            # Yahan handle_list wala formatting logic reuse kar sakte hain
            return True, f"Found {len(results)} matches for '{query}'"
        except Exception as e:
            return False, str(e)

    def handle_view_stats(self) -> tuple[bool, str]:
        """Option 9: View Statistics"""
        try:
            todos = self.store.list()
            total = len(todos)
            done = len([t for t in todos if t.status == "completed"])
            pending = total - done
            
            stats = f"\n--- Statistics ---\n"
            stats += f"Total Tasks:     {total}\n"
            stats += f"Completed:       {done}\n"
            stats += f"Pending:         {pending}\n"
            if total > 0:
                stats += f"Completion Rate: {(done/total)*100:.1f}%\n"
            return True, stats
        except Exception as e:
            return False, str(e)

    def handle_clear_completed(self) -> tuple[bool, str]:
        """Option 8: Clear Completed Tasks"""
        try:
            todos = self.store.list(status_filter="completed")
            count = 0
            for t in todos:
                self.store.delete(t.id)
                count += 1
            return True, f"Cleared {count} completed tasks."
        except Exception as e:
            return False, str(e)

    # --- EXISTING HANDLERS ---

    def handle_update(self, todo_id: str, title=None, description=None, status=None) -> tuple[bool, str]:
        try:
            t_id = int(todo_id)
            self.store.update(t_id, title=title, description=description, status=status)
            return True, f"Task {t_id} updated successfully."
        except TodoNotFoundError:
            return False, f"ID {todo_id} nahi mila."
        except Exception as e:
            return False, str(e)

    def handle_delete(self, todo_id: str) -> tuple[bool, str]:
        try:
            t_id = int(todo_id)
            self.store.delete(t_id)
            return True, f"Task {t_id} deleted."
        except Exception as e:
            return False, str(e)

    def handle_sort(self, criteria: str) -> tuple[bool, str]:
        """Option 7: Sort Tasks by Priority or Date"""
        try:
            todos = self.store.list()
            
            if not todos:
                return True, "No tasks to sort."

            if criteria == "priority":
                # Priority mapping (High=1, Medium=2, Low=3) taake sahi order mein aaye
                priority_map = {"high": 1, "medium": 2, "low": 3}
                # Jis task ki priority map mein nahi usse 4 (sab se niche) rakhin
                todos.sort(key=lambda x: priority_map.get(getattr(x, 'priority', 'low').lower(), 4))
                sort_msg = "Priority"
            else:
                # Date ke hisaab se sort karein
                todos.sort(key=lambda x: getattr(x, 'created_at', ''))
                sort_msg = "Created Date"

            # Sorting ke baad formatted list dikhane ke liye handle_list jaisa logic
            output = f"\n--- Sorted by {sort_msg} ---\n"
            output += f"{'ID':<5} {'Title':<20} {'Status':<15} {'Priority':<10} {'Created At'}\n"
            output += "-" * 75 + "\n"

            for t in todos:
                priority = getattr(t, 'priority', 'low')
                # Date ko clean dikhane ke liye (agar datetime object hai)
                created = getattr(t, 'created_at', '')
                if hasattr(created, 'strftime'):
                    created = created.strftime("%Y-%m-%d %H:%M")
                
                output += f"{t.id:<5} {t.title[:18]:<20} {t.status:<15} {priority:<10} {created}\n"
            
            return True, output
        except Exception as e:
            return False, f"Failed to sort: {e}"