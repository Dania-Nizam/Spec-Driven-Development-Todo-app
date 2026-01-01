# Tasks: todo-cli-core

**Input**: Design documents from `/specs/001-todo-cli-core/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), data-model.md, contracts/
**Tests**: Tests are included for quality gates (pytest)

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3, US4)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below assume single project

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create src/ directory structure per plan.md (cli/, models/, services/)
- [X] T002 Create tests/ directory structure (unit/, integration/)
- [X] T003 Create __init__.py files for all Python packages
- [X] T004 Create pyproject.toml or setup.py for project configuration

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**CRITICAL**: No user story work can begin until this phase is complete

- [X] T005 [P] Create Todo class in src/models/todo.py (id, title, description, status, created_at, updated_at)
- [X] T006 [P] Create custom exceptions in src/errors.py (TodoNotFoundError, ValidationError)
- [X] T007 Create TodoStore class in src/services/todo_store.py with in-memory dictionary storage
- [X] T008 [P] Implement TodoStore.add() method with auto-increment ID
- [X] T009 [P] Implement TodoStore.get() method for ID lookup
- [X] T010 Implement TodoStore.list() method for ordered retrieval

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Create a new todo (Priority: P1) 🎯 MVP

**Goal**: Users can add new tasks to their todo list

**Independent Test**: Run `python -m src.cli add "Buy groceries"` and verify todo appears in list with correct content

### Tests for User Story 1

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T011 [P] [US1] Unit test for Todo class initialization in tests/unit/test_todo.py
- [X] T012 [P] [US1] Unit test for TodoStore.add() in tests/unit/test_todo_store.py
- [X] T013 [P] [US1] Integration test for `todo add` command in tests/integration/test_cli.py

### Implementation for User Story 1

- [X] T014 [US1] Implement argparse subcommand structure in src/cli/parser.py for `add`
- [X] T015 [US1] Create add command handler in src/cli/commands.py
- [X] T016 [US1] Add validation for empty title in command handler (raises ValidationError)
- [X] T017 [US1] Connect parser to command handler in src/cli/__init__.py or main entry point
- [X] T018 [US1] Add success output formatting in src/cli/formatter.py for created todo

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - List all todos (Priority: P1)

**Goal**: Users can see all their tasks with key information

**Independent Test**: Add 3 todos, run `python -m src.cli list`, verify all 3 display correctly

### Tests for User Story 2

- [X] T019 [P] [US2] Unit test for TodoStore.list() in tests/unit/test_todo_store.py
- [X] T020 [P] [US2] Integration test for `todo list` command in tests/integration/test_cli.py

### Implementation for User Story 2

- [X] T021 [US2] Add argparse subcommand for `list` in src/cli/parser.py
- [X] T022 [US2] Create list command handler in src/cli/commands.py
- [X] T023 [US2] Add optional --status filter to list command
- [X] T024 [US2] Add empty list message handling in command handler
- [X] T025 [US2] Add list output formatting in src/cli/formatter.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Update an existing todo (Priority: P1)

**Goal**: Users can modify task title, description, and completion status

**Independent Test**: Create a todo, update its title, verify change is reflected

### Tests for User Story 3

- [X] T026 [P] [US3] Unit test for TodoStore.update() in tests/unit/test_todo_store.py
- [X] T027 [P] [US3] Integration test for `todo update` command in tests/integration/test_cli.py

### Implementation for User Story 3

- [X] T028 [US3] Implement TodoStore.update() method with timestamp update
- [X] T029 [US3] Add argparse subcommand for `update` in src/cli/parser.py
- [X] T030 [US3] Create update command handler in src/cli/commands.py
- [X] T031 [US3] Add --title, --description, --status flags to update command
- [X] T032 [US3] Add TodoNotFoundError handling for invalid ID
- [X] T033 [US3] Add update success output formatting in src/cli/formatter.py

**Checkpoint**: At this point, User Stories 1, 2, AND 3 should all work independently

---

## Phase 6: User Story 4 - Delete a todo (Priority: P1)

**Goal**: Users can remove completed or obsolete tasks

**Independent Test**: Create a todo, delete it, verify it no longer appears in list

### Tests for User Story 4

- [X] T034 [P] [US4] Unit test for TodoStore.delete() in tests/unit/test_todo_store.py
- [X] T035 [P] [US4] Integration test for `todo delete` command in tests/integration/test_cli.py

### Implementation for User Story 4

- [X] T036 [US4] Implement TodoStore.delete() method
- [X] T037 [US4] Add argparse subcommand for `delete` in src/cli/parser.py
- [X] T038 [US4] Create delete command handler in src/cli/commands.py
- [X] T039 [US4] Add TodoNotFoundError handling for invalid ID
- [X] T040 [US4] Add delete success output formatting in src/cli/formatter.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T041 [P] Add --help and --version flags to CLI
- [X] T042 Run all tests with pytest to verify functionality
- [X] T043 Verify quickstart.md commands work as documented
- [X] T044 [P] Add type hints throughout codebase (Python 3.12+)

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-6)**: All depend on Foundational phase completion
  - User stories can proceed in parallel (if staffed)
  - Or sequentially in order (P1 → P2 → P3 → P4)
- **Polish (Phase 7)**: Depends on all user stories being complete

### User Story Dependencies

- **User Story 1 (Create)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (List)**: Can start after Foundational (Phase 2) - Independently testable
- **User Story 3 (Update)**: Can start after Foundational (Phase 2) - Independently testable
- **User Story 4 (Delete)**: Can start after Foundational (Phase 2) - Independently testable

### Within Each User Story

- Tests MUST be written and FAIL before implementation
- Models before services
- Services before CLI commands
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel
- All tests for a user story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together:
Task: "Unit test for Todo class initialization in tests/unit/test_todo.py"
Task: "Unit test for TodoStore.add() in tests/unit/test_todo_store.py"
Task: "Integration test for `todo add` command in tests/integration/test_cli.py"

# Launch all model/service tasks for User Story 1 together:
Task: "Create Todo class in src/models/todo.py" (Phase 2 - already done)
Task: "Implement argparse subcommand structure in src/cli/parser.py"
Task: "Create add command handler in src/cli/commands.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Polish phase → Final validation
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1 (Create)
   - Developer B: User Story 2 (List)
   - Developer C: User Story 3 (Update)
   - Developer D: User Story 4 (Delete)
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at each checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
