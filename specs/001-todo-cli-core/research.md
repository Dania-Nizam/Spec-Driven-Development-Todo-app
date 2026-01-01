# Research: todo-cli-core

**Feature**: CLI Todo Application
**Date**: 2025-12-31
**Phase**: Phase 0 - Research

## Language Selection

**Decision**: Python 3.12+

**Rationale**:
- Python standard library includes all needed functionality (argparse, datetime, uuid)
- Cross-platform support (Linux, Windows, macOS)
- Pytest available for testing (already installed in environment)
- Simple, readable syntax ideal for CLI tools

**Alternatives Considered**:
- Rust: Overkill for Phase 1 scope, no stdlib equivalent of argparse
- Go: Good stdlib but learning curve higher than Python
- Node.js: Requires npm dependencies, not pure stdlib

## CLI Framework Selection

**Decision**: Python argparse (stdlib)

**Rationale**:
- Built into Python standard library (no external dependencies)
- Supports subcommands naturally
- Handles help generation automatically
- Cross-platform compatible

**Alternatives Considered**:
- click: External dependency, not allowed per Phase 1
- sys.argv manual parsing: Error-prone, no built-in help

## Storage Strategy

**Decision**: In-memory dictionary keyed by auto-incrementing integer ID

**Rationale**:
- O(1) lookup time for get/update/delete operations
- Simple session-based storage (no persistence per Phase 1)
- Auto-incrementing IDs are CLI-friendly (easy to type)

**Alternatives Considered**:
- List-based storage: O(n) lookup, less convenient for CLI
- UUID-based IDs: More robust but harder to type in CLI

## Timestamp Handling

**Decision**: Python datetime.utcnow() for created_at and updated_at

**Rationale**:
- Built into stdlib
- Consistent ordering for sorting
- Simple string formatting for display

## Error Handling Strategy

**Decision**: Custom exception classes with user-friendly messages

**Rationale**:
- Clear separation of error types (not found, validation, etc.)
- User-friendly messages (no stack traces per constitution)
- Exit codes: 0 for success, 1 for errors

## Testing Approach

**Decision**: pytest (available in environment)

**Rationale**:
- pytest already installed
- Supports unit and integration tests
- pytest-mock available for mocking

**Test Structure**:
- Unit tests: Todo model, TodoStore
- Integration tests: CLI command execution

## Project Layout Research

**Decision**: Standard Python project layout

**Rationale**:
- Familiar to Python developers
- Clear separation of concerns
- Easy to package and distribute

**Structure**:
```
src/
  cli/       - Presentation layer
  models/    - Data layer
  services/  - Business logic
  errors.py  - Exception definitions
tests/
  unit/      - Component tests
  integration/ - Full workflow tests
```
