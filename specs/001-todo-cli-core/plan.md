# Implementation Plan: todo-cli-core

**Branch**: `001-todo-cli-core` | **Date**: 2025-12-31 | **Spec**: [Link](spec.md)
**Input**: Feature specification from `/specs/001-todo-cli-core/spec.md`

## Summary

Build a CLI todo application using Python standard library with in-memory storage. The application supports full CRUD operations (Create, Read, Update, Delete) for managing todos. All interactions occur via structured command-line commands with clear error messages. This follows Phase 1 constraints strictly: CLI-only, Python stdlib, in-memory storage, no external dependencies.

## Technical Context

**Language/Version**: Python 3.12+ (standard library only)
**Primary Dependencies**: None (Python standard library only)
**Storage**: In-memory (list/dictionary per Phase 1 constraints)
**Testing**: pytest (available in environment)
**Target Platform**: Linux/Windows/macOS (cross-platform CLI)
**Project Type**: Single CLI application
**Performance Goals**: All operations under 5 seconds (SC-001 through SC-004)
**Constraints**: Phase 1 - CLI-only, Python stdlib, in-memory storage, no file persistence, no external APIs
**Scale/Scope**: Single user, single session (in-memory)

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Requirement | Status | Notes |
|-----------|-------------|--------|-------|
| I. Specification is Source of Truth | Spec must exist before code | ✅ PASS | spec.md exists and is complete |
| II. Agents, Not Prompts | Work via agents/sub-agents | ✅ PASS | Using SDD workflow with /sp.plan, /sp.tasks |
| III. Quality Gates Over Speed | QA failures are hard stops | ✅ PASS | Will use pytest for validation |
| IV. Deterministic Behavior | Same input → same output | ✅ PASS | CLI commands are explicit and predictable |
| V. Phase 1 Scope | CLI-only, in-memory, Python stdlib | ✅ PASS | No prohibited technologies used |
| VI. Error Handling | Clear, actionable, no stack traces | ✅ PASS | Error messages defined in spec FR-006 |

**Overall Gate Status**: ✅ PASS - Feature complies with all Phase 1 constraints

## Project Structure

### Documentation (this feature)

```text
specs/001-todo-cli-core/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command)
```

### Source Code (repository root)

```text
src/
├── __init__.py
├── cli/
│   ├── __init__.py
│   ├── parser.py        # Argument parsing (argparse)
│   ├── commands.py      # Command handlers
│   └── formatter.py     # Output formatting
├── models/
│   ├── __init__.py
│   └── todo.py          # Todo entity class
├── services/
│   ├── __init__.py
│   └── todo_store.py    # In-memory todo storage
└── errors.py            # Custom exceptions

tests/
├── __init__.py
├── unit/
│   ├── test_todo.py
│   └── test_todo_store.py
└── integration/
    └── test_cli.py
```

**Structure Decision**: Single Python project with CLI entry point. Separated into cli/ (presentation), models/ (data), services/ (business logic), and tests/ (pytest). This follows standard Python project layout and Phase 1 constraints (no external frameworks).

## Complexity Tracking

*No Constitution Check violations requiring justification - feature fully complies with Phase 1 constraints.*

## Phase 0: Research

### Research Findings

**Language**: Python 3.12+ with argparse (stdlib)
- `argparse` provides CLI argument parsing without external dependencies
- Standard library `datetime` for timestamps
- Standard library `uuid` for unique IDs (alternative: incremental integers)

**Storage**: In-memory Python data structure
- List of Todo objects or dictionary keyed by ID
- Both options work; dictionary provides O(1) lookup for updates/deletes
- Session lifetime only (no persistence per Phase 1)

**Testing**: pytest (available)
- pytest is pre-installed in the environment
- Can use `pytest` for unit and integration tests
- No external mocking libraries needed (can use stdlib or pytest-mock if available)

**CLI Patterns**:
- Subcommand pattern: `todo add "title"`, `todo list`, `todo update <id> "new title"`, `todo delete <id>`
- Exit codes: 0 for success, 1 for errors
- Error messages to stderr, output to stdout

## Phase 1: Design

### Data Model

See `data-model.md` for detailed entity design.

### CLI Contracts

See `contracts/` directory for command specifications.

### Quickstart Guide

See `quickstart.md` for developer onboarding.

---

**Plan Status**: Phase 1 Complete - Ready for `/sp.tasks`
**Next Step**: Run `/sp.tasks` to generate implementation tasks
