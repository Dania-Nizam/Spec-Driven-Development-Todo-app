"""Main entry point for the todo CLI application with Interactive Menu."""

import sys
import os
from src.cli.commands import CommandHandlers

def clear_screen():
    """Screen saaf karne ke liye function."""
    os.system('cls' if os.name == 'nt' else 'clear')

def print_header():
    """Main Application ka header print karta hai."""
    print("========================================")
    print("          TODO CLI APPLICATION          ")
    print("========================================")

def print_menu():
    """User ko options dikhane ke liye."""
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Task Complete / Incomplete")
    print("6. Search Tasks")
    print("7. Sort Tasks")
    print("8. Clear Completed Tasks")
    print("9. View Statistics")
    print("0. Exit")
    print("========================================")

def main() -> int:
    handlers = CommandHandlers()
    
    while True:
        clear_screen()
        print_header()
        print_menu()
        
        choice = input("Enter your choice: ")

        # 1. Add Task
        if choice == '1':
            title = input("Enter title: ")
            desc = input("Enter description: ")
            success, message = handlers.handle_add(title, desc)
            print(f"\n{message}")
            input("\nPress Enter to continue...")

        # 2. View Tasks (Sub-menu)
        elif choice == '2':
            print("\n--- View Tasks ---")
            print("1. View All Tasks")
            print("2. View Completed Tasks")
            print("3. View Pending Tasks")
            sub_choice = input("Enter your choice (1-3): ")
            
            status = None
            if sub_choice == '2': status = "completed"
            elif sub_choice == '3': status = "pending"
            
            success, message = handlers.handle_list(status)
            print(f"\n{message}")
            input("\nPress Enter to continue...")

        # 3. Update Task
        elif choice == '3':
            task_id = input("Enter Task ID to update: ")
            title = input("New title (blank to skip): ")
            status = input("New status (pending/completed): ")
            success, message = handlers.handle_update(task_id, title or None, None, status or None)
            print(f"\n{message}")
            input("\nPress Enter to continue...")

        # 4. Delete Task
        elif choice == '4':
            task_id = input("Enter Task ID to delete: ")
            success, message = handlers.handle_delete(task_id)
            print(f"\n{message}")
            input("\nPress Enter to continue...")

        # 5. Mark Complete / Incomplete
        elif choice == '5':
            task_id = input("Enter Task ID to toggle status: ")
            # Note: Ensure handle_toggle_status exists in your CommandHandlers
            success, message = handlers.handle_toggle_status(task_id)
            print(f"\n{message}")
            input("\nPress Enter to continue...")

        # 6. Search Tasks
        elif choice == '6':
            query = input("Enter search keyword: ")
            success, message = handlers.handle_search(query)
            print(f"\n{message}")
            input("\nPress Enter to continue...")

        # 7. Sort Tasks
        elif choice == '7':
            print("\nSort by: 1. Priority | 2. Created Date")
            s_choice = input("Choice: ")
            criteria = "priority" if s_choice == '1' else "date"
            success, message = handlers.handle_sort(criteria)
            print(f"\n{message}")
            input("\nPress Enter to continue...")

        # 8. Clear Completed
        elif choice == '8':
            confirm = input("Clear all completed tasks? (y/n): ")
            if confirm.lower() == 'y':
                success, message = handlers.handle_clear_completed()
                print(f"\n{message}")
            input("\nPress Enter to continue...")

        # 9. View Statistics
        elif choice == '9':
            success, message = handlers.handle_view_stats()
            print(f"\n{message}")
            input("\nPress Enter to continue...")

        # 0. Exit
        elif choice == '0':
            print("\nExiting... Goodbye!")
            break

        else:
            print("\nInvalid selection! Please try again.")
            input("Press Enter...")

    return 0

if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print("\nProgram stopped by user.")
        sys.exit(0)