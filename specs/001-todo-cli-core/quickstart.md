# Quickstart: todo-cli-core

**Feature**: CLI Todo Application
**Date**: 2025-12-31

## Prerequisites

- Python 3.12+
- pytest (optional, for testing)

## Installation

```bash
# Clone the repository
git clone <repository-url>
cd hactodo-app

# Install in development mode (optional)
pip install -e .
```

## Usage

### Add a new todo

```bash
# Basic usage
python -m src.cli add "Buy groceries"

# With description
python -m src.cli add "Buy groceries" --description "Milk, eggs, bread"
```

### List all todos

```bash
# List all todos
python -m src.cli list

# Filter by status
python -m src.cli list --status pending
python -m src.cli list --status complete
```

### Update a todo

```bash
# Update title
python -m src.cli update 1 --title "Buy groceries"

# Mark as complete
python -m src.cli update 1 --status complete

# Update multiple fields
python -m src.cli update 1 --title "New title" --description "New description"
```

### Delete a todo

```bash
# Delete by ID
python -m src.cli delete 1
```

## Running Tests

```bash
# Run all tests
pytest

# Run unit tests only
pytest tests/unit/

# Run integration tests only
pytest tests/integration/
```

## Project Structure

```
hactodo-app/
├── src/
│   ├── __init__.py
│   ├── cli/
│   │   ├── __init__.py
│   │   ├── parser.py      # Argument parsing
│   │   ├── commands.py    # Command handlers
│   │   └── formatter.py   # Output formatting
│   ├── models/
│   │   ├── __init__.py
│   │   └── todo.py        # Todo entity
│   ├── services/
│   │   ├── __init__.py
│   │   └── todo_store.py  # In-memory storage
│   └── errors.py          # Custom exceptions
├── tests/
│   ├── __init__.py
│   ├── unit/
│   │   ├── test_todo.py
│   │   └── test_todo_store.py
│   └── integration/
│       └── test_cli.py
├── specs/001-todo-cli-core/
│   ├── spec.md            # Feature specification
│   ├── plan.md            # Implementation plan
│   ├── research.md        # Research findings
│   ├── data-model.md      # Entity design
│   ├── quickstart.md      # This file
│   └── contracts/         # CLI command contracts
│       ├── add.md
│       ├── list.md
│       ├── update.md
│       └── delete.md
└── pyproject.toml
```

## Development Workflow

1. Read the [spec](spec.md) for requirements
2. Review the [plan](plan.md) for architecture
3. Check [contracts/](contracts/) for command details
4. Implement tasks from `/sp.tasks` output
5. Run tests with `pytest`

## Common Issues

**"Todo not found"**: Verify the ID using `todo list` first.

**"Title cannot be empty"**: Provide a non-empty title string.

**Module not found**: Ensure you're running from the repository root.
