---
name: qa-generate-test-cases
description: Generates comprehensive test cases from acceptance criteria in feature specifications.
agent: todo-domain-expert
---

# qa-generate-test-cases

## Purpose

Transforms acceptance criteria from feature specifications into actionable, comprehensive test cases. This skill ensures full coverage of happy paths, edge cases, error conditions, and boundary scenarios for each user story.

## When to Use

Use this skill when:

- Tasks are being generated from acceptance criteria
- Need to ensure test-driven development (TDD) compliance
- Preparing for implementation phase
- Validating that acceptance criteria are testable
- Before writing any implementation code

## Inputs

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `feature_name` | string | Yes | The name of the feature directory under `specs/` |
| `test_format` | string | No | Format: `pytest`, `unittest`, `gherkin`, or `json` (default: `pytest`) |
| `coverage_level` | string | No | `basic`, `standard`, or `comprehensive` (default: `standard`) |
| `include_integration` | boolean | No | Include integration test cases (default: true) |

## Step-by-Step Process

1. **Parse Feature Specification**
   - Read `specs/{feature_name}/spec.md`
   - Extract all user stories with their acceptance criteria
   - Identify edge cases mentioned implicitly or explicitly

2. **Analyze Acceptance Criteria**
   - Break each criterion into testable assertions
   - Identify input domains and expected outputs
   - Map criteria to specific behaviors

3. **Generate Test Case Categories**
   - **Happy Path**: Primary successful scenarios
   - **Edge Cases**: Boundary values, empty inputs, null values
   - **Error Conditions**: Invalid inputs, missing dependencies
   - **Boundary Conditions**: Min/max values, empty collections
   - **State Transitions**: Valid and invalid state changes

4. **Draft Test Cases**
   - For each category, create test case with:
     - Test ID (TC-{feature}-{story#}-{case#})
     - Description
     - Preconditions
     - Test steps
     - Expected result
     - Related acceptance criterion

5. **Format Output**
   - Convert to requested format (pytest/unittest/gherkin/json)
   - Include fixtures and setup where applicable
   - Add docstrings and comments

6. **Validate Testability**
   - Verify each test can execute autonomously
   - Confirm assertions are verifiable
   - Ensure tests are deterministic

## Output

### pytest Format Output

```python
"""
Test cases generated for feature: {feature_name}
Generated: {timestamp}
Coverage Level: {coverage_level}
"""

import pytest
from typing import Optional


class TestTodoCrudHappyPath:
    """Happy path test cases for Todo CRUD operations."""

    def test_create_todo_with_valid_input(self):
        """TC-TODO-001-001: Create todo with valid title and description."""
        # Preconditions: Empty todo list
        # Steps:
        #   1. Call create_todo(title="Buy milk", description="Get 2% milk")
        # Expected: Todo created with unique ID, returned in response
        pass

    def test_list_todos_returns_all_created(self):
        """TC-TODO-002-001: List todos returns all created todos."""
        pass


class TestTodoCrudEdgeCases:
    """Edge case test cases for Todo CRUD operations."""

    def test_create_todo_with_empty_title(self):
        """TC-TODO-001-002: Create todo with empty title should fail."""
        pass

    def test_create_todo_with_very_long_title(self):
        """TC-TODO-001-003: Create todo with title exceeding limit."""
        pass

    def test_create_todo_with_special_characters(self):
        """TC-TODO-001-004: Create todo with special characters in title."""
        pass


class TestTodoCrudErrorConditions:
    """Error condition test cases for Todo CRUD operations."""

    def test_update_nonexistent_todo(self):
        """TC-TODO-003-001: Update todo that doesn't exist returns error."""
        pass

    def test_delete_already_deleted_todo(self):
        """TC-TODO-004-001: Delete already deleted todo returns error."""
        pass


@pytest.mark.integration
class TestTodoCrudIntegration:
    """Integration test cases for Todo CRUD operations."""

    def test_full_crud_workflow(self):
        """TC-TODO-INT-001: Full create, read, update, delete workflow."""
        pass
```

### JSON Format Output

```json
{
  "feature": "todo CRUD",
  "generated_at": "2025-12-30T10:00:00Z",
  "coverage_level": "standard",
  "test_cases": [
    {
      "id": "TC-TODO-001-001",
      "story": "As a user, I can create a todo",
      "category": "happy_path",
      "description": "Create todo with valid title and description",
      "preconditions": ["Empty todo list"],
      "steps": [
        "Call create_todo(title='Buy milk', description='Get 2% milk')"
      ],
      "expected": "Todo created with unique ID, returned in response",
      "acceptance_criterion": "AC-001"
    }
  ],
  "summary": {
    "total": 24,
    "happy_path": 6,
    "edge_cases": 8,
    "error_conditions": 7,
    "integration": 3
  }
}
```

## Failure Handling

| Failure Mode | Handling |
|--------------|----------|
| Feature spec not found | Error: `Feature spec not found at specs/{feature_name}/spec.md` |
| No acceptance criteria found | Warning: `No acceptance criteria found - tests cannot be generated` |
| Ambiguous acceptance criteria | Warning: `AC-{n} is ambiguous - manual review required` |
| Invalid coverage level | Error: `Invalid coverage_level: {value}` |
| Test format not supported | Error: `Unsupported format: {format}` |

## Coverage Level Definitions

| Level | Test Categories Included |
|-------|--------------------------|
| `basic` | Happy path + primary error conditions |
| `standard` | All happy paths, edge cases, error conditions |
| `comprehensive` | All above + boundary values, state transitions, integration |

## Example Usage

```
qa-generate-test-cases feature_name="todo CRUD" test_format="pytest" coverage_level="standard"
```

```python
# Generated test file: specs/todo CRUD/tests/test_todo_crud_spec.py
```

## Quality Checklist

Each generated test case must have:
- [ ] Unique, traceable ID
- [ ] Clear description of what is tested
- [ ] Defined preconditions
- [ ] Observable assertions
- [ ] Reference to acceptance criterion
- [ ] Deterministic outcome
